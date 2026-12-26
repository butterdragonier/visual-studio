#!/usr/bin/env python3
"""Export an infographic HTML to PNG via Playwright.

Usage:
    python scripts/export.py path/to/file.html

Optional:
    --scale N          device scale factor (default: 2)
    --out DIR          output directory (default: same dir as input)
    --selector CSS     element to capture (default: .infographic-canvas, then .canvas)

Dependencies:
    pip install playwright>=1.40.0
    playwright install chromium
"""

from __future__ import annotations

import argparse
import http.server
import socket
import socketserver
import sys
import threading
import time
from contextlib import contextmanager
from dataclasses import dataclass, field
from pathlib import Path
from urllib.parse import quote

try:
    from playwright.sync_api import TimeoutError as PlaywrightTimeout
    from playwright.sync_api import sync_playwright
except ImportError:
    sys.stderr.write(
        "playwright is not installed. Run:\n"
        "    pip install playwright>=1.40.0\n"
        "    playwright install chromium\n"
    )
    sys.exit(2)


CANVAS_SELECTORS = (".infographic-canvas", ".canvas")
NETWORK_IDLE_TIMEOUT_MS = 8000
CHART_READY_TIMEOUT_MS = 5000
SETTLE_MS = 150


def _find_free_port() -> int:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


class _SilentHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, format, *args):  # noqa: A002 - stdlib signature
        pass


def _start_static_server(root: Path) -> tuple[socketserver.TCPServer, int]:
    port = _find_free_port()
    handler = lambda *a, **kw: _SilentHandler(*a, directory=str(root), **kw)
    httpd = socketserver.TCPServer(("127.0.0.1", port), handler)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    return httpd, port


# Animations jump to their end state instead of being removed, so fade-in
# keyframes that start at opacity 0 still finish visible.
_FREEZE_CSS = """
*, *::before, *::after {
    transition: none !important;
    animation-duration: 0.001s !important;
    animation-delay: 0s !important;
    animation-iteration-count: 1 !important;
    scroll-behavior: auto !important;
}
[data-creator-tools],
.creator-tools,
.ct-toolbar,
.ct-color-editor,
.ct-png-hint,
.ct-toast,
.ct-restore-toast,
.theme-toggle {
    display: none !important;
}
[contenteditable] { outline: none !important; }
html { scrollbar-width: none !important; }
html::-webkit-scrollbar { display: none !important; }
"""

# Counter text is restored from the HTML source, because the page's own
# count-up animation may already have overwritten it. Each counter is swapped
# for a clone so a still-running animation writes to a detached node.
_FREEZE_JS = """
async () => {
    document.querySelectorAll(
        '[data-creator-tools], .creator-tools, .ct-toolbar, .ct-color-editor, ' +
        '.ct-png-hint, .ct-toast, .ct-restore-toast, .theme-toggle'
    ).forEach(el => el.remove());

    const counterSel = '[data-counter-to], [data-count]';
    let pristine = [];
    try {
        const src = await (await fetch(location.href)).text();
        const doc = new DOMParser().parseFromString(src, 'text/html');
        pristine = [...doc.querySelectorAll(counterSel)].map(el => el.textContent);
    } catch (e) {
        pristine = [];
    }
    [...document.querySelectorAll(counterSel)].forEach((el, i) => {
        const clone = el.cloneNode(true);
        if (pristine[i] !== undefined && pristine[i].trim() !== '') {
            clone.textContent = pristine[i];
        }
        clone.dataset.counted = '1';
        el.replaceWith(clone);
    });

    document.querySelectorAll('.section, .bento-card, .reveal').forEach(
        el => el.classList.add('visible')
    );
    document.querySelectorAll('[data-expanded]').forEach(
        el => { el.dataset.expanded = 'true'; }
    );
}
"""

_CHARTS_READY_JS = """
() => [...document.querySelectorAll('canvas')].every(
    c => c.dataset.canvasReady === 'true' || c.closest('[data-canvas-ready="true"]')
)
"""


@dataclass
class PageDiagnostics:
    console_errors: list[str] = field(default_factory=list)
    failed_requests: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)


def _resolve_selector(page, selector: str | None) -> str:
    candidates = (selector,) if selector else CANVAS_SELECTORS
    for candidate in candidates:
        if page.query_selector(candidate) is not None:
            return candidate
    raise RuntimeError(f"Canvas element not found: {' or '.join(candidates)}")


def _fit_viewport_to(page, selector: str) -> None:
    box = page.evaluate(
        """(sel) => {
            const r = document.querySelector(sel).getBoundingClientRect();
            return { w: Math.ceil(r.width), h: Math.ceil(r.height) };
        }""",
        selector,
    )
    page.set_viewport_size({"width": max(box["w"], 1), "height": max(box["h"], 1)})


@contextmanager
def prepared_page(html_path: Path, scale: float = 2.0, selector: str | None = None):
    """Yield (page, selector, diagnostics) with the infographic frozen in its final state."""
    diagnostics = PageDiagnostics()
    httpd, port = _start_static_server(html_path.parent)
    try:
        url = f"http://127.0.0.1:{port}/{quote(html_path.name)}"
        with sync_playwright() as pw:
            browser = pw.chromium.launch()
            context = browser.new_context(
                device_scale_factor=scale, viewport={"width": 1920, "height": 1080}
            )
            page = context.new_page()
            page.on(
                "console",
                lambda m: diagnostics.console_errors.append(m.text) if m.type == "error" else None,
            )
            page.on("pageerror", lambda e: diagnostics.console_errors.append(str(e)))
            page.on("requestfailed", lambda r: diagnostics.failed_requests.append(r.url))
            page.on(
                "response",
                lambda r: diagnostics.failed_requests.append(f"{r.url} (HTTP {r.status})")
                if r.status >= 400
                else None,
            )

            page.goto(url, wait_until="load")
            try:
                page.wait_for_load_state("networkidle", timeout=NETWORK_IDLE_TIMEOUT_MS)
            except PlaywrightTimeout:
                diagnostics.warnings.append("network did not go idle; external assets may be missing")
            page.wait_for_function("document.fonts.ready.then(() => true)")
            try:
                page.wait_for_function(_CHARTS_READY_JS, timeout=CHART_READY_TIMEOUT_MS)
            except PlaywrightTimeout:
                diagnostics.warnings.append(
                    'a <canvas> chart never set data-canvas-ready="true"; it may be blank'
                )

            resolved = _resolve_selector(page, selector)
            page.add_style_tag(content=_FREEZE_CSS)
            page.evaluate(_FREEZE_JS)
            page.wait_for_timeout(SETTLE_MS)
            _fit_viewport_to(page, resolved)
            page.wait_for_timeout(SETTLE_MS)
            try:
                yield page, resolved, diagnostics
            finally:
                browser.close()
    finally:
        httpd.shutdown()
        httpd.server_close()


def export_png(
    html_path: Path, out_dir: Path, scale: float, selector: str | None
) -> tuple[Path, PageDiagnostics]:
    out_path = out_dir / f"{html_path.stem}.png"
    with prepared_page(html_path, scale, selector) as (page, resolved, diagnostics):
        page.locator(resolved).first.screenshot(path=str(out_path), type="png")
    return out_path, diagnostics


def main() -> int:
    p = argparse.ArgumentParser(description="Export infographic HTML to PNG")
    p.add_argument("html", help="path to the HTML file")
    p.add_argument("--png", action="store_true", help="accepted for compatibility; PNG is the only format")
    p.add_argument("--scale", type=float, default=2.0, help="device scale factor (default: 2)")
    p.add_argument("--out", type=str, default=None, help="output directory (default: same as input)")
    p.add_argument(
        "--selector",
        type=str,
        default=None,
        help="element to capture (default: .infographic-canvas, then .canvas)",
    )
    args = p.parse_args()

    html_path = Path(args.html).resolve()
    if not html_path.is_file():
        sys.stderr.write(f"Input file not found: {html_path}\n")
        return 1

    out_dir = Path(args.out).resolve() if args.out else html_path.parent
    out_dir.mkdir(parents=True, exist_ok=True)

    t0 = time.time()
    try:
        png, diagnostics = export_png(html_path, out_dir, args.scale, args.selector)
    except Exception as e:  # noqa: BLE001
        sys.stderr.write(f"PNG_EXPORT_FAILED: {e}\n")
        return 1

    print(f"\nExport complete ({time.time() - t0:.1f}s):")
    print(f"  HTML: {html_path}")
    print(f"  PNG:  {png}")
    for message in diagnostics.warnings:
        print(f"  WARNING: {message}")
    for url in diagnostics.failed_requests:
        print(f"  WARNING: failed to load {url}")
    for message in diagnostics.console_errors:
        print(f"  WARNING: page error: {message}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

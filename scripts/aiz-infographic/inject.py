#!/usr/bin/env python3
"""Insert the fixed viewer-features and creator-tools code into an infographic.

Usage:
    python scripts/inject.py path/to/file.html
    python scripts/inject.py --no-creator-tools path/to/file.html   (agent / clean output)
    python scripts/inject.py --strip path/to/file.html              (remove both)

Safe to run repeatedly: earlier injected blocks are replaced, never duplicated.
The code lives in assets/ so it is never retyped by hand.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ASSETS = Path(__file__).resolve().parents[2] / "assets" / "aiz-infographic"
PHOSPHOR_LINK = '<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@phosphor-icons/web@2.1.2/src/bold/style.css">'
BLOCK_RE = re.compile(r"\n?<!-- aiz:(viewer|creator) -->.*?<!-- /aiz:\1 -->\n?", re.S)


def _block(kind: str, filename: str) -> str:
    body = (ASSETS / filename).read_text(encoding="utf-8").strip()
    return f"\n<!-- aiz:{kind} -->\n{body}\n<!-- /aiz:{kind} -->\n"


def inject(html: str, viewer: bool, creator: bool) -> str:
    html = BLOCK_RE.sub("\n", html)
    if "</body>" not in html:
        raise ValueError("no </body> tag found")
    addition = ""
    if viewer:
        addition += _block("viewer", "viewer-features.html")
    if creator:
        addition += _block("creator", "creator-tools.html")
        if "phosphor-icons" not in html:
            html = html.replace("</head>", f"{PHOSPHOR_LINK}\n</head>", 1)
    head, _, tail = html.rpartition("</body>")
    return f"{head.rstrip()}\n{addition}</body>{tail}"


def main() -> int:
    p = argparse.ArgumentParser(description="Inject viewer features and creator tools")
    p.add_argument("html", help="path to the HTML file (edited in place)")
    p.add_argument("--no-creator-tools", action="store_true", help="viewer features only")
    p.add_argument("--no-viewer", action="store_true", help="creator tools only")
    p.add_argument("--strip", action="store_true", help="remove both injected blocks")
    args = p.parse_args()

    path = Path(args.html).resolve()
    if not path.is_file():
        sys.stderr.write(f"Input file not found: {path}\n")
        return 1

    viewer = not (args.no_viewer or args.strip)
    creator = not (args.no_creator_tools or args.strip)
    try:
        result = inject(path.read_text(encoding="utf-8"), viewer, creator)
    except ValueError as e:
        sys.stderr.write(f"INJECT_FAILED: {e}\n")
        return 1
    path.write_text(result, encoding="utf-8", newline="\n")

    parts = [name for name, on in (("viewer features", viewer), ("creator tools", creator)) if on]
    print(f"Injected {' + '.join(parts) if parts else 'nothing (stripped)'}: {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

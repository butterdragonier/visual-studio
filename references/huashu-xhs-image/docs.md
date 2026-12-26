# huashu-xhs-image — merged reference docs

Every reference, style, palette, preset, prompt, snippet, README, and license file of the `huashu-xhs-image` module, other than its playbook (`references/huashu-xhs-image/playbook.md`), is concatenated below. Each original file is one section headed `## File: <path>`, where <path> is the file's path relative to `references/huashu-xhs-image/` (the module's original folder). To find a file a playbook mentions, search for `## File: ` followed by that path.

## Contents (2 files)

- `## File: references/design-guidelines.md`
- `## File: references/style-gallery.md`

## File: references/design-guidelines.md

# 小红书平台设计规范

> 基于 2025-2026 调研数据，针对小红书平台的图片设计规范。

## 一、尺寸规范

### 推荐尺寸

| 比例 | 尺寸 | 用途 | 优先级 |
|------|------|------|--------|
| **3:4** | 1080 x 1440 px | 标准笔记图（首选） | 最高 |
| 3:4 高清 | 1242 x 1660 px | 高清版本 | 高 |
| 1:1 | 1080 x 1080 px | 商品主图 | 中 |
| 16:9 | 1080 x 608 px | 横版（不推荐） | 低 |

### 平台限制
- 最大分辨率：1280 x 1706 px
- 最小分辨率：300 x 600 px
- 单篇笔记只支持**一种比例**，不能混用
- 图片数量：1-18张（推荐 6-9 张）

### 为什么首选 3:4
- 信息流中占屏面积比横版大 40%
- 更多展示空间 = 更多信息 = 更高停留
- 竖版是小红书原生阅读体验

---

## 二、封面图设计要点

### 六大高互动封面类型

| 类型 | 特点 | 适合 | 互动率 |
|------|------|------|--------|
| **纯文字大字报** | 文字占 70%+，高对比 | 观点、金句 | 极高 |
| **数据截图+文字** | 真实截图+标注 | 评测、对比 | 高 |
| **人物+文字** | 表情包/人像+标题 | 个人IP | 高 |
| **清单/列表** | 序号+条目，一目了然 | 干货、推荐 | 高 |
| **对比图** | 左右/前后对比 | before/after | 中高 |
| **信息图** | 结构化数据展示 | 科普、分析 | 中 |

### 封面设计黄金法则
1. **3秒法则** — 用户在信息流中只看3秒决定是否点击
2. **缩略图测试** — 标题在 iPhone 信息流缩略图（约 170x227 px）下是否可读
3. **信息前置** — 核心信息放在图片上半部分（下方会被标题文字遮挡）
4. **对比反差** — 颜色/大小/内容的反差是最有效的吸引策略
5. **避免模板感** — 2025年起，千篇一律的 Canva 模板互动率持续下降

---

## 三、排版规范

### 文字层级

| 层级 | 字号范围 | 占比 | 用途 |
|------|---------|------|------|
| 主标题 | 80-120px | 30-50% | 核心信息 |
| 副标题 | 40-60px | 10-20% | 补充说明 |
| 正文 | 28-36px | 20-30% | 详细内容 |
| 标注 | 20-24px | < 10% | 来源/备注 |

### 中文排版要点
- 主标题 3-7 字，不超过 10 字
- 知识类封面：文字应占页面 60-70% 空间
- 使用 3-4 种字号创造层级感
- 行间距 1.5-1.8 倍（比默认宽松）
- 字间距适当加大（中文默认间距偏紧）

### 安全区域
- 上下各留 80px 安全边距
- 左右各留 60px 安全边距
- 底部 120px 会被标题/用户名遮挡，不放重要信息

---

## 四、配色指南

### 科技/AI 内容推荐配色

| 方案 | 底色 | 主色 | 强调色 | 情绪 |
|------|------|------|--------|------|
| 暖灰专业 | #F5F0EB | #D97706 | #4A90D9 | 温暖、专业 |
| 极简专业 | #F5F5F5 | #4A90D9 | #FF6B35 | 专业、可信 |
| 暗夜金 | #1A1A2E | #E2B714 | #FFFFFF | 高端、权威 |
| 终端绿 | #1A1A1A | #00FF41 | #888888 | 极客、编程 |
| 清新蓝白 | #F0F4FF | #2563EB | #10B981 | 轻松、入门 |

### 配色原则
- **固定账号色板** — 2-3 种固定配色方案形成品牌认知
- **高对比度** — 信息流中低对比图片会被淹没
- **深色底 + 亮色字** 或 **浅色底 + 深色字** — 二选一，不混用
- **避免**：低饱和灰色（看不清）、纯白底+浅灰字（没存在感）

### 2025-2026 色彩趋势
- **Y3K 未来主义**：银白 + 淡紫 + 荧光
- **暖色大地系**：米白 + 棕 + 焦糖（传递信任感）
- **哑光宝石色调**：翡翠绿 + 酒红 + 琥珀
- **玻璃拟态 Glassmorphism**：毛玻璃效果 + 半透明色块

---

## 五、轮播内页设计

### 结构建议

| 页码 | 内容 | 设计要点 |
|------|------|---------|
| 第1页 | 封面（决定点击率） | 标题醒目、信息量大、强视觉冲击 |
| 第2页 | 引入/背景 | 建立问题或需求 |
| 第3-7页 | 核心内容 | 每页一个要点，信息密度适中 |
| 倒数第2页 | 总结/关键收获 | 回顾要点 |
| 最后1页 | 互动引导 | "关注获取更多"、评论引导 |

### 一致性规则
- 所有页面统一色板（不超过 4 色）
- 标题位置、字号、字体全组统一
- 背景/纹理/边框风格统一
- 页码标注（01/02/03... 或 1/N、2/N...）
- 品牌元素（logo/水印）位置固定

---

## 六、字体推荐

### 安全免费商用字体

| 字体 | 用途 | 风格 |
|------|------|------|
| 阿里巴巴普惠体 Bold | 标题 | 现代、专业 |
| 思源黑体 Bold | 标题（替代） | 中性、通用 |
| 思源黑体 Regular | 正文 | 清晰、易读 |
| 站酷庆科黄油体 | 标题（活泼场景） | 圆润、可爱 |
| 站酷快乐体 | 标题（轻松场景） | 手写、亲切 |

### 版权风险提醒
- 已有博主因未授权字体被索赔 2 万元
- 避免使用：方正系列（商用需授权）、汉仪系列（部分需授权）、华文系列
- AI 生成图片中的字体由模型决定，一般不涉及版权问题

---

## 七、NBP 生成的特殊注意事项

### 长宽比控制
- Gemini 3 Pro Image 通过 prompt 描述控制长宽比
- 必须在 prompt 中明确写：`3:4 portrait aspect ratio, 1080x1440 pixels`
- 使用 `--resolution 2K` 确保足够清晰
- 偶尔 AI 会忽略长宽比，生成正方形 → 重新生成即可

### 中文渲染限制
- 标题 ≤ 7 字最可靠
- 单行正文 ≤ 20 字
- 生僻字/低频字容易出错
- 数字和英文渲染比中文更稳定
- 每张图必须人工验证文字准确性

### 生成建议
- 2K 分辨率下生成，后续可在手机上验证显示
- 一次生成 2-3 个变体供选择
- 套图各页保持同一 Base Style Prompt
- 如果文字出错，简化文字后重新生成（不要在原图上编辑）

## File: references/style-gallery.md

# 小红书配图风格库

> 经过调研和适配的小红书配图风格。核心原则与 image-to-slides 一致：**描述情绪和美学参考，不要微操布局细节。**

## 第一梯队：强烈推荐

### 1. 极简信息图 Clean Infographic

**一句话**：干净白底 + 结构化布局 + 色块强调，干货之王。

**Base Style Prompt：**
```
VISUAL REFERENCE: Clean data dashboard meets editorial infographic from Monocle magazine.
CANVAS: 3:4 portrait aspect ratio, 1080x1440 pixels, high quality rendering.
COLOR SYSTEM: Crisp white or light gray background, tech blue (#4A90D9) as primary accent, warm orange (#FF6B35) for emphasis, charcoal (#333333) for text. Clean, breathable, professional.
TEXT RENDERING: Clear typographic hierarchy — large bold heading, medium subheading, small body text. Information is king.
```

**封面 Prompt 示例：**
```
Create a clean infographic-style Xiaohongshu cover.

[Base Style]

DESIGN INTENT: The viewer should think "this looks organized and useful, I need to save this."

TEXT TO RENDER:
- Title: "Claude vs GPT"
- Subtitle: "重度用户的真实对比"

Structured layout with clear visual hierarchy. Data feels trustworthy and well-organized.
```

**适用**：教程、对比、数据、工具推荐
**注意**：信息密度要高，但不能杂乱

---

### 2. 大字报 Bold Typography

**一句话**：文字就是画面，高对比，一眼抓住注意力。

**Base Style Prompt：**
```
VISUAL REFERENCE: Brutalist magazine cover meets street poster typography.
CANVAS: 3:4 portrait aspect ratio, 1080x1440 pixels, high quality rendering.
COLOR SYSTEM: High contrast — either dark background with bright text, or bright background with dark text. Color is used sparingly but dramatically. The text IS the design.
TEXT RENDERING: Title occupies 50-70% of the image area. Typography is the primary visual element, not decoration.
```

**封面 Prompt 示例：**
```
Create a bold typography-driven Xiaohongshu cover.

[Base Style]

DESIGN INTENT: Stop the scroll. The viewer reads the title before they even decide to look at the image.

TEXT TO RENDER:
- Title: "别再用ChatGPT了"
- Subtitle: "这3个平替更强"

The title should hit like a headline. Minimal decoration — the words carry all the weight.
```

**适用**：观点输出、标题党、金句、争议性话题
**注意**：文字越少越好（3-5字最佳），留白很重要

---

### 3. 杂志排版 Magazine Layout

**一句话**：高级感编辑排版，留白考究，字体层级清晰。

**Base Style Prompt：**
```
VISUAL REFERENCE: Kinfolk magazine meets Apple product page — elegant, minimal, editorial.
CANVAS: 3:4 portrait aspect ratio, 1080x1440 pixels, high quality rendering.
COLOR SYSTEM: Muted sophisticated palette — warm whites, soft grays, one muted accent color. Feels expensive and curated.
TEXT RENDERING: Elegant typography with clear hierarchy — display title, deck text, body. Generous letter-spacing and line-height.
```

**适用**：知识分享、生活方式、品牌内容
**注意**：内容要精炼，不能塞太多信息

---

### 4. Snoopy 温暖漫画

**一句话**：Peanuts 风格温暖插画，亲和力强，适合个人 IP。

**Base Style Prompt：**
```
VISUAL REFERENCE: Charles Schulz Peanuts comic strip — warm, philosophical, charming.
Characters include round-headed kids, a lovable beagle dog, and a small yellow bird.
CANVAS: 3:4 portrait aspect ratio, 1080x1440 pixels, high quality rendering.
COLOR SYSTEM: Warm cream/newspaper tone background, soft muted pastels, warm ink lines. Sunday morning comic page feeling.
TEXT RENDERING: Hand-lettered style title, warm and inviting.
```

**适用**：个人 IP 打造、故事分享、温暖话题
**详细指南**：参见 `image-to-slides/references/proven-styles-snoopy.md`

---

## 第二梯队：特定场景推荐

### 5. 新波普 Neo-Pop

**一句话**：高饱和色块 + 粗边框，潮流年轻感。

**Base Style Prompt：**
```
VISUAL REFERENCE: Supreme lookbook meets HYPEBEAST editorial — bold, playful, street.
CANVAS: 3:4 portrait aspect ratio, 1080x1440 pixels, high quality rendering.
COLOR SYSTEM: Cream background with aggressive color blocking — hot pink, cyan, yellow. Thick black borders frame everything. Typography is the visual.
TEXT RENDERING: Headlines as graphic art — oversized, bold, with thick black outlines.
```

**适用**：年轻受众、潮流科技、品牌联名
**注意**：信息量不能太高，以视觉冲击为主

---

### 6. 手绘白板 Whiteboard Sketch

**一句话**：xkcd/手绘风，极简但有趣。

**Base Style Prompt：**
```
VISUAL REFERENCE: xkcd meets a professor's whiteboard — extreme minimalism, humor, clarity.
CANVAS: 3:4 portrait aspect ratio, 1080x1440 pixels, high quality rendering.
COLOR SYSTEM: White background, black ink, ONE accent color for emphasis (red or blue). 85% white space.
TEXT RENDERING: Hand-drawn/handwritten feel, rough baselines, arrows and annotations.
```

**适用**：技术解释、概念科普、趣味教程

---

### 7. 学习漫画 Educational Manga

**一句话**：日式学习漫画，角色引导理解概念。

**Base Style Prompt：**
```
VISUAL REFERENCE: Japanese educational manga (学習漫画) — a character guides you through the concept.
CANVAS: 3:4 portrait aspect ratio, 1080x1440 pixels, high quality rendering.
COLOR SYSTEM: Bright warm palette, white background with selective color panels, screen-tone gray.
TEXT RENDERING: Bold manga-style titles, speech bubbles for key points, onomatopoeia as decoration.
```

**适用**：教程、培训、知识科普

---

## 第三梯队：偶尔使用

| 风格 | 一句话 | 适用 |
|------|--------|------|
| 苏联构成主义 | 革命海报风，几何+有限色彩 | 产品发布、keynote风 |
| 像素画 | 8-bit复古游戏感 | 游戏相关、怀旧 |
| 孔版印刷 | 错版套色、纸张质感 | 文艺、设计 |
| 浮世绘 | 日本传统木版画 | 东方美学 |
| 达达拼贴 | 混搭拼贴、反主流 | 创意、实验性 |

---

## 轮播套图的一致性规则

1. **同一 Base Style** — 所有页面共享同一个 Base Style Prompt
2. **色板固定** — 整组不超过 4 种颜色
3. **布局框架一致** — 标题位置、字号层级保持一致
4. **封面最抢眼** — 第1张信息密度最高、视觉冲击最强
5. **末页做引导** — 最后一张放互动引导（关注/收藏/评论）
6. **序号感** — 如果是步骤类，每页标注页码（01/02/03...）

## Prompt 反模式（小红书特有）

| 反模式 | 为什么不好 | 替代方案 |
|--------|-----------|---------|
| "professional modern clean" | AI 生成出来毫无特色 | 引用具体美学/出版物 |
| 指定文字像素位置 | AI 不按坐标放 | 描述信息层级 |
| 横版构图描述 | 生成出来是横图 | 明确写 "3:4 portrait" |
| 一次渲染超过 30 字 | 中文乱码概率大增 | 分拆成多行短文字 |
| 封面和内页用不同风格 | 套图观感割裂 | 统一 Base Style |


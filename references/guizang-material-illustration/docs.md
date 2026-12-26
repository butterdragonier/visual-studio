# guizang-material-illustration — merged reference docs

Every reference, style, palette, preset, prompt, snippet, README, and license file of the `guizang-material-illustration` module, other than its playbook (`references/guizang-material-illustration/playbook.md`), is concatenated below. Each original file is one section headed `## File: <path>`, where <path> is the file's path relative to `references/guizang-material-illustration/` (the module's original folder). To find a file a playbook mentions, search for `## File: ` followed by that path.

## Contents (9 files)

- `## File: HANDOFF.md`
- `## File: PRODUCT.md`
- `## File: README.md`
- `## File: references/chart-beautify.md`
- `## File: references/prompt-patterns.md`
- `## File: references/qa-checklist.md`
- `## File: references/reference-gathering.md`
- `## File: references/use-cases-and-routing.md`
- `## File: references/visual-style.md`

## File: HANDOFF.md

# Handoff — guizang-material-illustration

最后更新：2026-07-07 · 版本：v0.1

这份文档只记录当前 Skill 的事实：文件结构、分工、验证方式、测试案例和已知坑。产品定位看 `PRODUCT.md`。

远端仓库：`https://github.com/op7418/guizang-material-illustration.git`

---

## 1. 目录结构

```
guizang-material-illustration/
├── SKILL.md                         # Skill 入口：何时调用、工作流、交付规则
├── HANDOFF.md                       # 本文件
├── PRODUCT.md                       # 产品文档
├── agents/
│   └── openai.yaml                  # Codex / OpenAI Skill 展示配置
├── assets/
│   └── prompt-template.md           # 可复用提示词模板
└── references/
    ├── visual-style.md              # 归藏材质插画风格、比例、安全区、图内文字规则
    ├── prompt-patterns.md           # 常用图解结构：循环、管线、对比、分层、场景
    ├── chart-beautify.md            # 图表语义抽取、数据优先重画、图标参考
    ├── use-cases-and-routing.md     # 支持场景和内部路由
    ├── reference-gathering.md       # 生僻概念 / 品牌 / 科学装置的参考信息规则
    └── qa-checklist.md              # 图内文字、数据、裁切、参考准确性检查
```

---

## 2. Skill 分工

这个 Skill 只做**配图层**：带中文标签的解释图、概念图、机制图、教育图、人文配图、工作场景图、材质化图表和参考信息辅助图。

它不负责完整社交卡片、PPT 页面或公众号封面排版。需要外层排版时，把它生成的图片交给社交媒体卡片 Skill 或 PPT Skill。

关键约定：

- 图像本身可以有字。只要这张图承担解释任务，图内短标签就是内容的一部分。
- 不把图解降级成无字装饰图。
- 不把提示词、Skill 名称、内部模式、制作过程写进给观众看的成品。
- 模式由 Agent 自己判断，用户不需要先选「图表模式 / 教育模式 / 人文模式」。

---

## 3. 工作流事实

1. 读用户材料，拆出要解释的核心关系、对象、流程、数据或情绪。
2. 内部判断图型：概念图、流程图、图表、人文场景、教育机制、工作流、参考信息辅助图等。
3. 如果出现生僻概念、品牌、模型、科学装置、历史文化物件或专业图标，先搜参考信息和参考图，只提取事实与稳定视觉线索。
4. 图表输入只保留语义：图表类型、标题、数据、坐标轴、单位、类别顺序、误差线、重要标注；不复刻糟糕截图的布局。
5. 写图像提示词，把图内中文标签、数值、构图安全区和风格限制写清楚。
6. 用 GPT-Image / imagegen 生成图片。
7. 检查文字、数据、裁切、主体大小、图例和标签；错了优先重新生成，不靠 HTML 硬贴一堆标签补救。
8. 交付图片路径、必要时交付对应提示词记录。

---

## 4. 测试案例

本轮已经做过三组测试。测试产物属于本地临时文件，不随 Skill 分发；这里保留案例类型，方便后续重建 gallery。

### 教育 / 人文 / 图表混合测试

- 小学物理杠杆：`支点 / 用力点 / 阻力点 / 力臂`
- 中学物理电磁感应：`磁铁 / 线圈 / 运动方向 / 感应电流 / 小灯泡`
- 丝绸之路文化交流：`长安 / 商队 / 绿洲 / 交流`
- 古诗月光与思乡：`月光 / 床前 / 远望 / 思乡`
- 科学展甘特图、一天时间桑基图、酶活性热力图

### 打工人和内容生产者场景

- 周报汇报、项目管理、运营指标
- Andon 异常升级、PKCE 产品说明
- Zettelkasten 内容生产、Kirkpatrick 培训评估
- Panopticon 职场隐喻、累计流图

### 配图 Skill × 社交卡片 Skill 联动

- IKB Blue：AI 协作
- Lemon Yellow：内容生产
- Lemon Green：专注管理
- Safety Orange：风险分流

---

## 5. 已知坑

- 3:4 社交卡片里如果主角是配图，图片区域必须足够大；小图缩放后，图内标签和细节会读不清。
- 不要在图像已经生成后用 HTML 贴一堆解释字来补救。图内标签错了或缺了，优先重生图。
- 不要让用户硬选模式。除非上下文真的不足，否则直接基于材料判断。
- 参考搜索不是找风格。只能提取事实、结构、图标和视觉线索，再统一转成归藏材质插画。
- 科学教育图不能只好看，方向、关系、部件标签要对。
- 图表不能只追求漂亮，数据和坐标含义必须先对。

---

## 6. 验证

Skill 结构验证命令：

```bash
python3 /Users/guohao/.codex/skills/.system/skill-creator/scripts/quick_validate.py /Users/guohao/Documents/code/HyperFrames-test/guizang-material-illustration
```

期望输出：

```text
Skill is valid!
```

## File: PRODUCT.md

# Product — guizang-material-illustration

这份文档讲这个 Skill 为什么存在、面向谁、边界在哪里。实现事实看 `HANDOFF.md`。

---

## 1. 这个 Skill 解决什么问题

很多内容不是缺「封面」，而是缺一张能把意思讲明白的配图。

常见情况是：文章、周报、PPT、教程、数据图表都有了，但中间那张图要么只是装饰，要么是密密麻麻的截图，要么是 AI 画的一张漂亮但没人看懂的图。

这个 Skill 要解决的是：

- 把抽象概念变成能一眼读懂的图解。
- 把糟糕图表或原始数据变成更有材质、更适合传播的视觉。
- 给文章、社交卡片、PPT、文档提供可嵌入的中心图片。
- 在图里直接生成必要的中文标签，而不是只画一个无字插画。

---

## 2. 产品定位

> 生成「归藏材质插画」：带中文标签、有空间关系、有图标隐喻、能解释内容的配图资产。

它不是完整社交卡片工具，也不是 PPT 工具。更准确的分工是：

- 配图 Skill：生成中心图。
- 社交媒体卡片 Skill：把中心图、标题、正文、主题色排成可发布卡片。
- PPT Skill：把中心图放进演示页面。

对外名字采用「归藏的材质插画 skill」：像一句人会自然说出口的话，也更容易传播。

---

## 3. 目标用户与场景

主要用户是打工人、内容生产者、知识博主、产品 / 技术作者、老师，以及需要把复杂内容讲清楚的人。

典型场景：

- **工作汇报**：周报、项目进度、风险分流、复盘、路线图。
- **内容生产**：选题流程、资料卡片、观点结构、发布链路。
- **产品说明**：登录流程、权限机制、API 结构、功能对比。
- **数据图表**：柱状图、折线图、甘特图、桑基图、热力图、累计流图、漏斗图。
- **教育解释**：小学科学、中学物理、生物、化学、地理机制。
- **人文配图**：历史路线、文学意象、哲学概念、社会学隐喻。
- **冷门概念**：模型 Logo、专业术语、管理方法、科学装置、历史物件。

人文类可以支持，但边界要清楚：适合做「意象 + 结构 + 标签」的解释图，不适合伪造历史现场、真实人物照片或把复杂争议压成一句口号。

---

## 4. 关键产品决策

### 决策 1：配图层和排版层拆开

图像模型擅长生成有材质、有空间、有符号关系的中心图；HTML/CSS 更擅长稳定控制标题、正文、平台尺寸和主题色。

所以这个 Skill 只负责中心图，不把整张社交卡片都包进来。这样和社交媒体卡片 Skill 配合时，职责更清楚。

### 决策 2：图内可以有字

解释图没有字，经常就变成猜谜。只要图片本身承担解释任务，就应该直接生成短中文标签、箭头说明、数据标注或图例。

但图内文字要短，外层卡片负责一句话介绍和正文节奏。不要把整段文章塞进图片。

### 决策 3：模式由 Agent 自己判断

用户不该被迫回答「你要图表模式还是教育模式」。Skill 应该根据输入判断：这是一段文章、一个图表截图、一组数据、一套工作流，还是一个需要参考搜索的冷门概念。

只有当关键信息缺失，并且会明显影响结果时，才问用户。

### 决策 4：参考搜索补事实，不抄风格

参考图和参考信息的价值是让模型知道「这个东西到底长什么样、有哪些部件不能错、观众靠什么识别它」。

参考搜索不用于复制外部图的画风，也不用于拼贴来源素材。最后仍然统一生成归藏材质插画。

### 决策 5：图表重画，不截图换皮

遇到图表截图时，只抽取图表语义：标题、图表类型、数据、单位、横纵坐标、类别顺序、误差线和重点结论。

原截图排版差，就不要继承它。最终图可以有更大的标题区、更多说明插画、更少但更清楚的数据呈现。

---

## 5. 支持类型

这个 Skill 当前重点支持：

- 概念拆解图：一个概念由哪些部分组成。
- 流程图解：从输入到输出的步骤。
- 循环机制图：增长循环、反馈回路、飞轮。
- 对比图：前后对比、两种路径、两类策略。
- 场景解释图：办公室、课堂、实验台、历史路线、城市系统。
- 教育机制图：力、电、磁、生态、化学反应、生物结构。
- 人文意象图：诗歌、历史、哲学、社会学概念。
- 材质化图表：柱状图、折线图、甘特图、桑基图、热力图、漏斗图、累计流图。
- 参考辅助图：模型、品牌、专业术语、科学装置、管理框架。

---

## 6. 反模式

下面这些是成品质量的边界：

1. **无字装饰图**：明明要解释概念，却只画一个漂亮场景。
2. **图内塞长文**：标签应该短，长解释留给外层卡片或正文。
3. **错字和乱码**：中文标签不对就重生图，不要硬交付。
4. **小图硬缩放**：如果配图是主角，卡片里必须给足面积。
5. **假数据**：图表数值、坐标、排名和单位不能编。
6. **截图换皮**：不要复刻原图糟糕排版。
7. **模式审讯**：不要让用户先选一堆内部模式。
8. **暴露幕后信息**：提示词、Skill 调用、生成流程不能出现在观众可见成品里。
9. **参考拼贴**：参考只用于理解，不用于照搬画面。

---

## 7. 下一步

- 把测试案例整理成可浏览 gallery，方便后续判断风格是否跑偏。
- 给图表类补更多类型：雷达图、矩阵图、泳道图、时间轴、组织结构图、地图型数据。
- 给参考搜索做一个更稳定的记录格式：查了什么、提取了什么、不采用什么。
- 补一份和社交媒体卡片 Skill 联动的最小 recipe：图片多大、外层文字放多少、什么时候不要缩图。

## File: README.md

# 歸藏的材质插画 skill

![GitHub stars](https://img.shields.io/github/stars/op7418/guizang-material-illustration?style=flat-square)
![Skill](https://img.shields.io/badge/Skill-Agent-111111?style=flat-square)
![Material Illustration](https://img.shields.io/badge/Material-Illustration-002FA7?style=flat-square)
![Charts](https://img.shields.io/badge/Chart-Beautify-FF6B35?style=flat-square)
![Codex](https://img.shields.io/badge/Codex-Supported-222222?style=flat-square)
![Claude Code](https://img.shields.io/badge/Claude%20Code-Supported-6B5B95?style=flat-square)

一个适配 Claude Code / Codex 等 Agent 环境的配图 Skill，用来把文章、笔记、图表截图、产品概念、工作汇报、教学材料和人文观点，生成**带中文标签的歸藏材质插画**。

<img width="1600" height="900" alt="歸藏的材质插画 skill 顶部封面" src="https://github.com/user-attachments/assets/fc24c36d-197e-4689-abe8-feb0471ac4e5" />

它解决的是「中间那张图」的问题：社交卡片、PPT、文章和文档里经常需要一张能把意思讲清楚的中心配图，而不是一张漂亮但看不懂的装饰图。

这个 Skill 专注做三件事：

- **解释图**：把抽象概念、流程、机制、系统关系画成带标签的图。
- **图表美化**：从截图或原始数据里抽取语义，重新生成更适合传播的材质化图表。
- **参考辅助出图**：遇到冷门概念、品牌、模型、科学装置、历史物件时，先查参考信息和参考图，再统一转成歸藏材质风格。

> 这是 [guizang-social-card-skill](https://github.com/op7418/guizang-social-card-skill) 的配套项目。Social Card Skill 负责整张卡片的标题、正文、主题色和尺寸；这个 Skill 负责卡片里的中心插画。

## 30 秒开始

```bash
npx skills add https://github.com/op7418/guizang-material-illustration --skill guizang-material-illustration
```

也可以直接把这段话发给有 shell 权限的 AI Agent：

```text
帮我安装 guizang-material-illustration。请把 https://github.com/op7418/guizang-material-illustration 克隆到 ~/.claude/skills/guizang-material-illustration，安装完成后检查 SKILL.md、assets/、references/ 是否存在。
```

已经安装过的话，用这段话更新：

```text
帮我更新 guizang-material-illustration。请进入 ~/.claude/skills/guizang-material-illustration 执行 git pull，然后告诉我当前最新 commit。
```

安装后直接对 Agent 说：

```text
用歸藏的材质插画 skill，帮我把这段产品说明做成一张带中文标签的机制图。
```

也可以试这些请求：

```text
把这篇文章挑 3 个核心概念，各生成一张带字配图。
帮我把这张柱状图重新画成歸藏材质风格，数据和坐标不要改。
这段讲 PKCE 的说明太抽象了，先查一下参考信息，再做一张流程图。
给这篇小学科学课文做一张杠杆原理图，图里标出支点、用力点、阻力点和力臂。
把这个周报整理成一张项目状态配图，包含进展、风险、决策、下周。
先生成中心配图，再交给社交媒体卡片 Skill 排成 3:4 小红书卡片。
```

## 效果

- **图内可以有字**：解释图需要短标签、箭头、图例和数据标注时，直接生成在图片里，不把图片降级成无字装饰。
- **材质化 3D 图解**：克制的 Swiss editorial 构图、柔和 3D 材质、清楚的空间关系和少量高亮色。
- **图表语义重画**：输入是糟糕截图时，只保留图表类型、标题、数据、坐标、单位、误差线和结论，不复刻原图排版。
- **参考搜索辅助**：模型 Logo、技术术语、历史文化物件、科学装置、管理框架等内容，先补事实和视觉线索，再统一风格。
- **教育与人文都能接**：小学科学、中学物理、生物化学机制、历史路线、文学意象、社会学概念都可以做成解释图。
- **适配外层排版**：生成的图片可以放进小红书 3:4 卡片、公众号封面、PPT、文档、知识库和文章配图。
- **主题色可扩展**：默认 IKB 蓝，也支持柠檬黄、柠檬绿、安全橙、石墨黑等主题方向。
- **QA 优先**：交付前检查中文标签、数据、裁切、参考准确性和社交卡片尺寸下的可读性。

## 适合 / 不适合

**合适**：文章配图 / 知识解释图 / 产品机制图 / 工作汇报配图 / 数据图表美化 / 教学材料配图 / 人文观点配图 / 社交卡片中心图 / PPT 中心插画 / 冷门概念视觉解释

**不合适**：完整小红书卡片排版（用 Social Card Skill）/ 完整 PPT 结构设计（用 PPT Skill）/ 真实摄影修图 / 人像写真 / 长文海报排版 / 需要严格出版级数据制图的科研图

## 常见使用场景

| 任务 | 推荐方式 |
|------|---------|
| 长文章 → 配图 | 先拆出 1-4 个核心概念，每个概念生成一张解释图 |
| 产品 / 技术说明 | 先查参考信息，再做流程图、层级图、系统关系图 |
| 图表截图美化 | 抽取数据和坐标语义，重新生成材质化图表 |
| 工作汇报 | 用进展、风险、决策、下一步做四象限或流程配图 |
| 内容生产 | 把选题、素材、草稿、发布、复盘画成工作流 |
| 教育解释 | 明确部件、方向、关系和短标签，避免只画氛围 |
| 人文观点 | 用意象 + 结构 + 少量标签，不伪造真实历史现场 |
| 社交卡片联动 | 先生成中心图，再让 Social Card Skill 负责标题和版式 |

## 支持类型

| 类型 | 适合内容 |
|------|---------|
| 概念拆解图 | 一个概念由哪些部分组成 |
| 流程图解 | 输入、步骤、判断、输出 |
| 循环机制图 | 增长循环、反馈回路、迭代飞轮 |
| 对比图 | 前后对比、两条路径、两种策略 |
| 层级 / 架构图 | 系统、依赖、组织、模块关系 |
| 场景解释图 | 办公室、课堂、实验台、城市、历史路线 |
| 科学机制图 | 力、电、磁、生态、生物结构、化学反应 |
| 人文意象图 | 诗歌、历史、哲学、社会学隐喻 |
| 材质化图表 | 柱状图、折线图、甘特图、桑基图、热力图、漏斗图、累计流图 |
| 参考辅助图 | 品牌、模型、专业术语、管理框架、科学装置 |

## 图表美化怎么做

输入可以是一张图表截图，也可以是一组数据。Agent 会先抽取：

- 图表类型
- 标题和结论
- 横轴、纵轴、单位和刻度
- 类别顺序
- 数值、百分比、误差线
- 需要强调的最高值、最低值、瓶颈或异常点

然后重新生成一张更适合传播的图：图表可以更小，旁边可以加入小场景、图标、解释标签和视觉重点。目标不是「给原截图换皮」，而是让读者更快看懂。

## 参考搜索怎么用

参考搜索不是找画风，也不是复制外部图片。

它只解决三个问题：

1. 这个东西是什么。
2. 哪些结构、部件、流程或图标不能画错。
3. 观众靠什么稳定视觉线索一眼识别它。

例如 PKCE、Andon、Zettelkasten、Kirkpatrick、Panopticon、某个模型 Logo、某个科学装置或历史物件，都适合先查参考信息，再进入统一的歸藏材质插画风格。

## 安装

### 方式一：一行命令安装

```bash
npx skills add https://github.com/op7418/guizang-material-illustration --skill guizang-material-illustration
```

### 方式二：把下面这段话直接发给 AI

> 帮我安装 `guizang-material-illustration` 这个 Claude Code / Codex skill。请按下面步骤做：
>
> 1. 确保 `~/.claude/skills/` 目录存在，不存在就创建
> 2. 执行 `git clone https://github.com/op7418/guizang-material-illustration.git ~/.claude/skills/guizang-material-illustration`
> 3. 验证：`ls ~/.claude/skills/guizang-material-illustration/` 应该看到 `SKILL.md`、`assets/`、`references/` 三项
> 4. 告诉我装好了，之后我说「做一张带字配图」「图表美化」「生成材质插画」之类的话就会触发这个 skill

### 方式三：手动命令行

```bash
git clone https://github.com/op7418/guizang-material-illustration.git ~/.claude/skills/guizang-material-illustration
```

## 触发方式

装好后，可以这样说：

- 「帮我生成一张配图」
- 「做一张带字解释图」
- 「把这个概念画成图解插画」
- 「把这张图表美化一下」
- 「给这段工作汇报做一张材质风配图」
- 「这个概念比较冷门，先搜参考信息再生成图」
- 「给这篇小学科学课文做一张解释图」
- 「做一张能放进小红书卡片里的中心图」

## 使用流程

Skill 本身会按下面的方式工作：

1. **理解材料**：读文章、截图、数据或说明，找出真正需要被画出来的关系。
2. **内部判断类型**：不让用户硬选模式，自动判断是流程图、机制图、图表、人文场景还是教育解释图。
3. **必要时查参考**：冷门概念、具体品牌、科学装置、历史物件先补参考信息。
4. **压缩文案**：把每张图压成一句说明和 3-5 个短标签。
5. **写生成提示词**：明确标签、数据、比例、安全区、视觉风格和参考线索。
6. **生成图片**：调用 GPT-Image / imagegen 或当前 Agent 可用的图像生成能力。
7. **检查并重生**：中文标签、数据、裁切、图例、参考线索错了，优先重新生成。
8. **交付资产**：保存图片路径和提示词，方便放进社交卡片、PPT 或文档。

详细执行规则见 [`SKILL.md`](./SKILL.md)。视觉风格、图表、参考搜索和 QA 规则在 `references/*.md` 里。

## 目录结构

```text
guizang-material-illustration/
├── SKILL.md                         # Skill 主文件：触发条件、工作流、交付规则
├── README.md                        # 本文件
├── HANDOFF.md                       # 交接文档：事实、结构、测试案例、验证方式
├── PRODUCT.md                       # 产品文档：定位、场景、边界、roadmap
├── agents/
│   └── openai.yaml                  # Codex / OpenAI Skill 展示配置
├── assets/
│   └── prompt-template.md           # 可复用图像提示词模板
└── references/
    ├── visual-style.md              # 歸藏材质插画风格、比例、安全区、主题色
    ├── prompt-patterns.md           # 循环、流程、Hub、对比、层级等提示结构
    ├── chart-beautify.md            # 图表语义抽取、数据优先重画、图标参考
    ├── use-cases-and-routing.md     # 支持场景与内部路由
    ├── reference-gathering.md       # 生僻概念 / 品牌 / 科学装置参考规则
    └── qa-checklist.md              # 图内文字、数据、裁切、参考准确性检查
```

## 核心设计原则

1. **图要讲人话**：图内标签短、具体、能指向对象，不用抽象名词堆砌。
2. **图内可以有字**：解释图不是纯装饰，必要标签应该直接生成在图里。
3. **数据不能编**：图表类先保证数值、坐标和单位正确，再谈风格。
4. **参考只补事实**：查参考是为了画对，不是为了抄风格。
5. **不让用户选内部模式**：Agent 自己判断类型，只有关键信息缺失时才问。
6. **中心图和外层排版分工**：这个 Skill 生成配图，社交卡片 / PPT Skill 负责整页排版。
7. **小图也要读得清**：最终会进社交卡片时，标签和主体必须能在缩放后看懂。

## 和 Social Card Skill 怎么配合

推荐链路：

1. 用 `guizang-material-illustration` 先生成中心图。
2. 检查图内标签、数据和裁切。
3. 把图片交给 `guizang-social-card-skill`。
4. Social Card Skill 负责 3:4 / 1:1 / 21:9 的标题、正文、主题色和导出。

如果一张卡片的重点是这张图，外层卡片要给图片足够大的区域；不要把中心图缩得太小，否则图内标签会读不清。

## Roadmap

- 整理一组可浏览案例 gallery，覆盖工作、教育、人文、图表四类。
- 扩展图表类型：雷达图、矩阵图、泳道图、时间轴、组织结构图、地图型数据。
- 补参考搜索记录模板：查了什么、提取了什么、哪些线索不采用。
- 增加和 Social Card Skill 联动的最小 recipe。
- 补更多中文图内标签的稳定提示模板。

## FAQ

**这个 Skill 会直接排完整小红书卡片吗？**  
不会。它只生成中心配图。整张卡片的标题、正文、主题色和平台尺寸交给 Social Card Skill。

**图里真的可以有中文字吗？**  
可以，而且这是这个 Skill 的核心。只要图片承担解释任务，短中文标签、箭头说明、数据标注就应该在图里。

**如果中文字生成错了怎么办？**  
优先缩短标签并重新生成，不建议靠 HTML 往图上贴一堆字补救。

**能不能只给数据，不给原图？**  
可以。只要提供图表类型、类别、数值、单位和想强调的结论，就能生成材质化图表。

**能不能查参考图？**  
可以。冷门概念、具体模型、品牌、科学装置、历史文化物件都适合先查参考。参考只用于理解事实和视觉线索。

**支持英文图吗？**  
支持，但默认优先中文图内标签，因为这个项目主要服务中文内容生产。

## 贡献

欢迎开 Issue 或 PR。比较有价值的改动包括：

- 补充新的图表类型和提示模板。
- 补充教育、人文、工作场景案例。
- 改进 `references/reference-gathering.md` 的参考搜索边界。
- 改进 `references/qa-checklist.md` 的图内文字和数据检查规则。
- 给 `assets/prompt-template.md` 增加更稳定的中文标签写法。

测试和 demo 请放在 `local-tests/` 下，不要把一次性输出放进 Skill 根目录。

## File: references/chart-beautify.md

# Chart Beautify

Use this reference when the user provides a chart screenshot, table, benchmark result, or metric list and wants a more polished Guizang-style chart.

## Principle

Let the image model handle visual material, depth, icons, and atmosphere. Do not let it infer the data.

When the input is a screenshot, extract the chart's semantic structure only. Do not inherit the screenshot's visual style.

Keep:

- Chart type.
- Title.
- Data values.
- Category order.
- X-axis and Y-axis labels.
- Axis range, tick labels, and units.
- Error bars or confidence ranges.

Discard:

- Source colors.
- Source typography.
- Source bar shape, line style, spacing, shadows, and background.
- Source screenshot crop and export artifacts.

After extraction, redraw the chart in the Guizang material illustration style.

Do not assume the source layout is worth preserving. If the source chart is plain, cramped, ugly, or the user only provides raw data, compose a new editorial data illustration from scratch.

Before prompting, extract or define:

- Chart title.
- Chart type: bar, line, scatter, ranking, matrix, etc.
- Axis range and tick labels.
- Category order.
- Exact values and value labels.
- Error bars or confidence ranges if present.
- Any rule such as "lower is better" or "higher is better".

If the exact data cannot be read from a screenshot, say so and either ask for the data or mark uncertain values as approximate.

## Composition Strategy

Choose one of two chart composition modes.

### Faithful Chart Redraw

Use this only when the original chart layout is already good and the user mainly wants polish.

- Keep the same chart type and approximate chart footprint.
- Preserve the original reading order and emphasis.
- Redraw the chart with Guizang materials, icons, and cleaner hierarchy.
- Do not inherit source colors, typography, shadows, or background.

### Data-First Editorial Composition

Use this by default when:

- The source chart layout is weak, generic, or too screenshot-like.
- The user only provides data.
- The chart topic has a clear scene or metaphor.
- The final image should feel more like a shareable data illustration than a report screenshot.

In this mode:

- Let the chart occupy roughly 45-70% of the image, not necessarily the whole canvas.
- Build a small scene around the chart: people, devices, product objects, workflow props, location cues, materials, or domain-specific objects.
- Treat the title as part of the scene when useful: terminal header, lab label, dashboard placard, shipping tag, field notebook, etc.
- Keep data marks readable and accurate. The scene must support the chart, not compete with it.
- Use asymmetry, depth, layers, and foreground/background props to avoid a plain chart screenshot.

Prompt pattern:

```text
Design a new composition from the extracted data: a compact [chart type] panel should occupy about [45-70%] of the image, while the rest is an illustrated [topic scene]. The title can be stylized as [scene object]. The image should feel like [metaphor], not a plain chart screenshot.
```

Examples:

- Coding benchmark: terminal testing lab with small operators, terminal screens, servers, cables, model icons.
- Travel spend chart: tabletop route map with luggage tags, receipts, tiny landmarks.
- Fitness progress chart: training mat, timer, weights, recovery icons around a compact chart panel.
- Finance chart: ledger desk, coins/cards, tiny risk flags, clean dashboard panel.

## Reference Lookup For Entity Icons

When chart categories contain concrete entities, enrich the chart with small semantic icons if they help the viewer scan the data.

Look up reference images when:

- The entity is a brand, model family, product, app, dataset, city, material, object, animal, food, or other visual concept.
- The model may not know the current logo, icon, object shape, or visual convention.
- Multiple categories come from different vendors or domains and would benefit from distinguishable icons.

Do not look up references when:

- All categories share the same visual identity and icons would add noise.
- The user asks for a purely abstract chart.
- The data is sensitive and visual branding could imply endorsement.

Reference workflow:

1. Search for 1-3 reference images per icon family, preferably official or widely recognized sources.
2. Extract only the stable visual cue: silhouette, symbol type, geometry, motif, or icon metaphor.
3. Prompt the image model to create a stylized 3D material icon based on that cue.
4. Keep all icons in the same Guizang material system: off-white / light gray base, one accent color, soft studio shadows.
5. Do not paste flat logos into the final chart unless the user explicitly asks for exact logos.

Prompt pattern:

```text
Reference-informed icons: include a small 3D icon beneath each category, styled in the same white/gray/IKB blue material system. [Entity group A] uses a simplified [visual cue]. [Entity group B] uses a simplified [visual cue]. These are stylized brand cues, not pasted flat logos.
```

Example:

```text
GPT/OpenAI categories use a simplified interlocking knot icon. Claude categories use a simplified radial starburst icon. Gemini category uses a simplified four-point sparkle icon. These should be stylized brand cues, not pasted flat logos.
```

## Prompt Requirements

For chart generation, include a `Required chart accuracy` block in the prompt. List every value explicitly.

Example:

```text
Required chart accuracy: y-axis tick labels must be exactly 1.0, 1.5, 2.0, 2.5, 3.0. Bar heights must match the values relative to this axis. Category labels must be exactly: "Sonnet 4.6", "Mythos Preview", "Opus 4.8", "Sonnet 5". Value labels must be exactly: "2.89", "1.95", "2.10", "2.53".
```

Also include:

- `Do not add extra categories.`
- `Do not swap bar order.`
- `Do not invent extra tick labels.`
- `All text must be crisp, readable, and spelled exactly as specified.`

## Visual Treatment

Use the same visual language as labeled material illustrations:

- Off-white background.
- Black ink axes and clean gridlines.
- Material bars or data marks with rounded edges and soft studio shadows.
- One Guizang accent system. Use source colors only when the colors encode meaning that is not otherwise represented.
- Small 3D icons may sit under category labels or beside row labels.
- Keep the chart recognizable as a chart, not a decorative poster.

Good chart enhancements:

- Material columns for bars.
- Tiny 3D icons representing each model, row, or category.
- Soft shadows that do not hide the coordinate system.
- Value labels above marks.
- Minimal callout for a highlighted point.

Avoid:

- Overly cinematic backgrounds.
- Perspective that distorts the axis.
- Decorative 3D objects that obscure bars, labels, or error bars.
- Extra explanatory text inside the plot area.
- Preserving a weak screenshot layout just because a screenshot was provided.

## QA Checklist

After generation, inspect the image and verify:

- Axis range and tick labels are correct.
- Category order is correct.
- Every value label is exact.
- Bar heights or data marks visually match the numbers.
- Error bars are present when requested and roughly match the specified ranges.
- Text has no spelling mistakes.
- No source watermark or fake logo was added.

If any number, category, or tick label is wrong, regenerate. Do not accept an attractive chart with wrong data.

## Example Prompt: Benchmark Bar Chart

```text
Use case: infographic-diagram
Asset type: 16:9 polished benchmark chart illustration
Primary request: Create a polished material-style bar chart titled "Misaligned behavior". The chart must show four model scores on a y-axis from 1.0 to 3.0. Lower score is better. Preserve these exact data values and print the value above each bar: Sonnet 4.6 = 2.89, Mythos Preview = 1.95, Opus 4.8 = 2.10, Sonnet 5 = 2.53. Use vertical bars with subtle 3D material depth, soft studio shadows, rounded top edges, and small 3D model icons beneath each category.
Required chart accuracy: y-axis tick labels must be exactly 1.0, 1.5, 2.0, 2.5, 3.0. Bar heights must match the values relative to this axis. Category labels must be exactly: "Sonnet 4.6", "Mythos Preview", "Opus 4.8", "Sonnet 5". Value labels must be exactly: "2.89", "1.95", "2.10", "2.53".
Style/medium: clean Swiss editorial 3D vector-like chart, off-white background, black ink axis lines, refined gray surfaces, material columns, soft contact shadows, one vivid IKB blue accent (#002FA7), and restrained Guizang material colors.
Composition/framing: wide 16:9 chart, generous margins, no cropped labels, title centered at top, axis label on the left, clean gridlines.
Text constraints: all text must be crisp, readable, and spelled exactly as specified. Do not add extra words beyond the title, axis label, tick labels, category labels, and value labels.
Avoid: wrong numbers, wrong tick labels, extra categories, swapped bar order, distorted coordinate system, watermark, logo, decorative blobs, gradient background.
```

## File: references/prompt-patterns.md

# Prompt Patterns

Use these patterns after reading `visual-style.md`. Replace bracketed fields; keep the final prompt direct and concrete.

## Base Prompt Shell

```text
Use case: stylized-concept
Asset type: [wide horizontal 1.9:1 / 16:9 / 1:1] labeled material illustration for [final use]
Primary request: [plain English description of the concept and visual metaphor].
Chinese labels: Add [3-5] short Simplified Chinese labels as clean printed callouts inside the illustration: "[label 1]", "[label 2]", "[label 3]", "[label 4]". Place each label near the matching object; keep labels horizontal, large, high-contrast, readable, and away from edges.
Style/medium: clean Swiss editorial 3D vector-like illustration, off-white background, black ink lines, refined gray surfaces, one vivid [accent name] accent ([hex]).
Composition/framing: [ratio] composition, subject fills the width naturally, centered vertically, generous safe margins on all sides, full subject visible, no crop, designed for [known image well if any].
Lighting/mood: crisp studio light, calm analytical mood.
Constraints: no extra words beyond the specified Chinese labels, no English labels, no numbers unless requested, no logo, no watermark, no poster frame, no page title, no decorative blobs, no gradient background.
```

## Cycle Diagram

Use for loops, feedback, repeated work, iteration, recurring behavior.

```text
Primary request: [Concept] shown as a simple cycle. Arrange [object A], [object B], [object C], and [object D] around a circular arrow path so the viewer sees how work repeats until it returns to the start.
Chinese labels: Add four short Simplified Chinese labels as clean printed callouts inside the illustration: "[start label]", "[work label]", "[check label]", "[return label]".
```

Example labels: `用户提示`, `AI 执行`, `结果检查`, `下一轮`.

## Pipeline Diagram

Use for step-by-step work, transformation, routing, review, lifecycle.

```text
Primary request: [Concept] shown as a left-to-right pipeline. A clear input object enters on the left, passes through [step 1 object], [step 2 object], and [step 3 object], then exits as a completed result on the right.
Chinese labels: Add four short Simplified Chinese labels as clean printed callouts inside the illustration: "[input]", "[step 1]", "[step 2]", "[output]".
```

Example labels: `事件进入`, `工作流分流`, `子代理处理`, `复查收口`.

## Goal And Evaluator Diagram

Use for goals, success criteria, judging, retry loops.

```text
Primary request: Goal-based agent loop illustration. A clear target or finish condition sits on the left, an AI builder iterates through small task blocks in the middle, and a neutral evaluator gate checks whether the target is met on the right. Add a subtle return arrow from the evaluator back to the AI builder for failed attempts.
Chinese labels: Add four short Simplified Chinese labels as clean printed callouts inside the illustration: "明确目标", "AI 尝试", "评估器", "未过重试".
```

## Time Check Diagram

Use for scheduled checks, polling, recurring summaries, CI/PR monitoring.

```text
Primary request: Time-based agent loop illustration. A clock and calendar on the left trigger a small AI inspector in the center to periodically check an external system on the right, represented by abstract cards, status dots, and a small queue. Add a return line that waits for the next scheduled check.
Chinese labels: Add four short Simplified Chinese labels as clean printed callouts inside the illustration: "时间触发", "AI 巡检", "外部系统", "等下次".
```

## Hub-And-Spoke Diagram

Use for orchestration, multiple agents, classification, parallel work.

```text
Primary request: [Concept] shown as a central routing hub. Incoming items arrive from the left, the hub splits them into several parallel branches, each branch has a small agent working on a task, and the branches merge into a reviewed output on the right.
Chinese labels: Add four short Simplified Chinese labels as clean printed callouts inside the illustration: "[input]", "[hub]", "[branch work]", "[review/output]".
```

## Before/After Diagram

Use for transformation, migration, upgrade, cleanup, contrast.

```text
Primary request: [Concept] shown as a before-and-after transformation. The left side shows [old state] as messy or unresolved, the center shows [intervention/process], and the right side shows [new state] as organized and complete.
Chinese labels: Add three short Simplified Chinese labels as clean printed callouts inside the illustration: "[before]", "[process]", "[after]".
```

## Label Repair Prompt

If the image is visually good but labels are wrong, regenerate. Do not try to patch text with HTML unless the user asks for external overlay text.

```text
Regenerate the same illustration with the same composition and style, but make the Chinese labels exactly: "[label 1]", "[label 2]", "[label 3]", "[label 4]". Use large printed callouts on quiet white plates, horizontal text, high contrast, and place them away from all edges. No other text.
```

## File: references/qa-checklist.md

# QA Checklist

Run this before delivering final images.

## Universal

- The image answers the user's actual content need, not merely the production method.
- The composition improves weak source screenshots into a clear, readable visual.
- The whole subject fits; no important text, label, icon, object, or axis is cropped.
- Text is readable at intended display size.
- No accidental logos, watermarks, extra English, or misspelled Chinese.
- The style is consistent with the Guizang material / Swiss editorial visual system.
- Negative constraints in the prompt protect the main risk: wrong data, clutter, wrong tone, unsupported facts, or cropped labels.

## Labels And Explainers

- Labels are short and attached to the correct objects.
- The viewer can understand the main relationship without reading a paragraph.
- The image does not contain a dense in-image legend.
- If labels are wrong or garbled, regenerate rather than patching with unrelated overlay text unless the user wants external layout text.

## Charts

- Chart type matches the data.
- Axis range and tick labels are correct.
- Category order is correct.
- Every value label is exact.
- Data marks visually match the numbers.
- Error bars or uncertainty ranges appear when requested.
- Scene elements do not block chart reading.
- If a chart is attractive but numerically wrong, reject it.

## Reference-Informed Images

- Reference cues are accurate enough for the intended audience.
- Brand/model/entity icons are stylized into the shared material system.
- The image does not paste flat logos unless explicitly requested.
- Historical, cultural, scientific, or biological details do not imply unsupported certainty.

## Education And Science

- Labels point to the correct part or process.
- Mechanism, scale, direction, or sequence is not misleading.
- Cute scene elements do not distract from the concept.
- Uncertain details are noted in `PROMPTS.md`.

## File: references/reference-gathering.md

# Reference Gathering

Use references to improve conceptual and visual accuracy. References can be information, not only images.

## When To Gather References

Gather references when:

- The topic is niche, new, technical, historical, biological, chemical, physical, regional, or culturally specific.
- The image needs a recognizable object, species, apparatus, logo cue, model family, map, artifact, costume, or building.
- The model may not know the concept well enough to draw it accurately.
- The user provides only a name but expects a concrete visual.

Do not gather references when:

- The concept is generic and references would not change the image.
- The user asks for a fast rough concept and accuracy is not important.
- The requested image is intentionally abstract.

## What To Gather

Use the web or local source material to collect:

- Short factual description: what it is, what parts matter, what process happens.
- Stable visual cues: silhouette, shape, color convention, icon geometry, material, environment.
- Relationships: cause/effect, hierarchy, sequence, comparison, map position, organism/part relation.
- Constraints: what must not be confused with a similar concept.

For brands and model families:

- Prefer official brand pages, docs, or widely recognized references.
- Extract geometry or motif only. Do not paste flat logos unless explicitly requested.
- Use "inspired by" language and convert into a unified Guizang material icon.

For science:

- Prefer educational/reference sources, diagrams, textbooks, official institutions, or standard descriptions.
- Extract mechanism and part names before prompting.
- Avoid decorative objects that distort the science.

For humanities:

- Prefer reliable summaries, museum pages, historical references, primary source context, or encyclopedic references.
- Extract setting, era, social relation, artifact, clothing/tool cues, and symbolic motifs.
- Use symbolic scenes when exact depiction would imply unsupported certainty.

## Prompting With References

Do not dump references into the image prompt. Convert them into concise guidance:

```text
Reference-informed visual cues: [entity] should use [stable cue], [object] should include [important part], [scene] should suggest [era/context]. Translate these cues into the same Guizang white/gray/IKB blue material style, with unified lighting, materials, and icon geometry.
```

## Record Keeping

In `PROMPTS.md`, record:

- References searched or consulted.
- Extracted visual/factual cues.
- Final prompt.
- Any uncertainty that remains.

## File: references/use-cases-and-routing.md

# Use Cases And Routing

Use this reference to decide what kind of supporting image to create. The user should not need to pick a mode. Infer the best mode from the input and the intended use.

## Boundary

This skill generates supporting images. It does not own:

- Full PPT structure or slide systems. Use the user's PPT skill for that.
- Full Xiaohongshu / WeChat 3:4 text layout. Use the Guizang social-card skill for that.
- Exact editable vector diagrams or engineering CAD.
- Pure logo design or brand identity systems.

It can generate the visual asset that those other skills place into a final layout.

## Decision Logic

Pick the mode internally:

- If the input is an article or long note, pick 1-6 "cognitive anchors" instead of illustrating every paragraph.
- If the input is a chart, table, or metric list, use chart beautify or data-first editorial composition.
- If the input is a process, use cycle, pipeline, or hub-and-spoke.
- If the input is a scientific mechanism, show the object/process directly with labels and simple spatial logic.
- If the input is a literary, historical, social, or philosophical idea, build a scene or symbolic arrangement that clarifies the idea without over-explaining it.
- If the input is vague but usable, proceed with the most likely mode and keep the prompt record. Ask only when the missing choice changes the image materially.

## Supported Image Types

### Workplace / Knowledge Work

Use this skill for everyday work visuals when the user needs an image that makes a report, note, or deck easier to understand:

- Weekly/monthly reports: progress, blockers, wins, risks, next steps.
- Project management: roadmap, milestones, dependencies, ownership, RACI, handoff, review flow.
- Meeting outputs: decision trees, action-item maps, issue follow-up, before/after alignment.
- Strategy and planning: goal breakdown, OKR maps, priority matrices, trade-off diagrams.
- Operations: funnel, ticket flow, SLA, incident timeline, escalation path, support load, process bottlenecks.
- Sales / customer success: customer journey, pipeline stages, objections, renewal risks, account maps.
- HR / recruiting / training: onboarding path, role expectations, interview funnel, competency model, learning path.
- Finance / business: budget split, cost structure, unit economics, waterfall changes, scenario comparison.

### Content Creator / Editorial

Use this skill when a writer, creator, educator, or marketer needs article/post visuals:

- Article header or section image that anchors one key idea.
- Explainer image for a concept, framework, method, habit, or mental model.
- Comparison image: old vs new, A vs B, common mistake vs better approach.
- Checklist/process image: creator workflow, publishing pipeline, research method, editing loop.
- Social commentary or humanities idea: symbolic scene, relationship map, timeline, motif board.
- Product education: feature mechanism, user journey, use-case scene, value chain.
- Trend/data interpretation: small chart embedded in a topical scene.
- Newsletter/blog recurring columns: same visual system with different weekly topics.

For content creators, prefer one strong cognitive anchor over illustrating every sentence.

### Internet / Tech / Product

- Agent loops and workflows.
- Product feature diagrams.
- SaaS / devtool / AI model comparisons.
- Architecture or system diagrams.
- Benchmark charts and data scenes.
- Bug triage, CI, PR review, migration, dependency updates.

### Data And Charts

- Bar, line, area, ranking, scatter, bubble, matrix, funnel, timeline, and comparison charts.
- Gantt, roadmap, Kanban summary, calendar heatmap, milestone map, dependency map.
- Sankey, waterfall, treemap, radar, cohort, retention curve, burn-up/burn-down, box plot.
- Priority matrix, quadrant chart, decision tree, org chart, flowchart, swimlane, RACI map.
- Data-first editorial scenes where the chart is embedded in a lab, desk, map, dashboard, or tabletop environment.
- Multi-entity comparisons with reference-informed icons.
- Raw data turned into a shareable benchmark visual.

### Education

- 小学课文配图: scene images that help understand characters, setting, conflict, mood, or everyday objects.
- Biology: cells, organs, ecosystems, life cycles, food chains, genetics basics, anatomy, microscope scenes.
- Chemistry: molecules, reactions, lab setups, pH, mixtures, phase changes, periodic-table ideas.
- Physics: force, energy, circuits, optics, waves, motion, pressure, heat transfer.
- Geography: landforms, climate, maps, water cycles, city/region comparisons.
- Math: geometric relationships, fractions, probability, number lines, word-problem scenes.

### Humanities

Support humanities when the image can clarify a concept, scene, relationship, or contrast:

- History: timelines, trade routes, social structures, artifact-centered scenes, cause/effect chains.
- Literature: scenes, motifs, character relationships, narrative turning points, mood boards.
- Philosophy: conceptual contrasts, argument structure, thought experiments, schools of thought.
- Sociology / anthropology: social roles, rituals, institutions, networks, urban/rural contrasts.
- Art / design history: composition principles, movement comparisons, museum/tabletop artifact scenes.

Limits for humanities:

- Do not fabricate a "real" portrait, artifact, or event detail when accuracy matters.
- Use reference information for historical clothing, tools, maps, architecture, and cultural symbols.
- Prefer "inspired symbolic scene" over pretending to reproduce a historical photograph.

### Science And Technical Accuracy

For science, accuracy is more important than decoration:

- Search reference information when the mechanism, species, apparatus, or formula is not obvious.
- Keep labels short and placed on the correct parts.
- Avoid unnecessary cute characters if they distract from the mechanism.
- State uncertain details in the prompt record.

## Output Patterns

- Single supporting image for one concept.
- Two or three illustration variants for the same concept.
- Shot list only: describe image candidates without generating.
- Article image set: pick cognitive anchors and generate several images.
- Chart redesign: turn raw data or a screenshot into an editorial data visual.
- Reference-informed icon set inside a chart or diagram.

## Negative Constraints

Use negative constraints to protect clarity and accuracy:

- Do not turn every sentence into a separate label.
- Do not fill the image with paragraph text, legends, or UI-like panels unless the user asks for a dashboard.
- Do not preserve cramped screenshot layouts when a clearer editorial composition is possible.
- Do not let decorative props block labels, axes, values, arrows, or the main mechanism.
- Do not invent facts, scores, dates, citations, historical details, scientific parts, or brand marks.
- Do not use cute characters when the topic needs a serious work, science, finance, or policy tone.
- Do not make charts numerically approximate when exact values are provided.

## File: references/visual-style.md

# Visual Style

Use this reference when generating Guizang-style labeled material illustrations.

## Default Look

Use a clean Swiss editorial 3D illustration style:

- Off-white studio background.
- Black ink outlines and subtle gray physical surfaces.
- One vivid accent color used for arrows, dots, active blocks, and label connectors.
- Soft studio light, mild contact shadows, no dramatic gradients.
- Diagram objects should feel like small physical models, not flat app UI.
- The image should work as the central illustration inside a social card, slide, or article graphic.

Do not use:

- Decorative blobs, bokeh, gradient orbs, stock-photo backgrounds.
- Logos, watermarks, fake app chrome, fake brand marks.
- Dense legends or paragraph text inside the image.
- Tiny labels placed on busy surfaces.
- Pure poster decoration that does not explain the user's idea.
- Overly cute characters for serious business, scientific, financial, legal, or policy topics.

## Accent Colors

Pick one accent per image set. Do not mix accents inside the same set unless the user asks for comparison.

- IKB Blue `#002FA7`: default; best for technical systems, AI, workflows.
- Safety Orange `#FF6B35`: best for alerts, decision points, migration, risk, "watch this" content.
- Lemon Green `#C5E803`: best for growth, compounding loops, health, finance, optimization.
- Lemon Yellow `#FFD500`: best for teaching, summaries, highlights, beginner guides.
- Signal Red `#E60012`: use sparingly for failure states, blockers, or strict review gates.

In prompts, describe the accent in words and hex value, for example: `one vivid IKB blue accent (#002FA7)`.

## Ratios And Safe Area

Choose the ratio before prompting:

- Social card image well: `wide horizontal 1.9:1`, designed for a `936x500` image well.
- Slide/doc hero: `16:9`.
- Square post inset: `1:1`, but only if the final layout really needs square.

Always ask the image model for:

- Full subject visible.
- Generous safe margins on all sides.
- Labels away from edges.
- No crop.
- Centered vertically.

If the final card has a known image well, name it in the prompt.

## Text Inside The Image

Use image-generated text when the labels are part of the diagram. The labels should be printed callouts attached to objects or arrows.

Label rules:

- Use Simplified Chinese unless the user asks otherwise.
- Keep labels short: 2-5 Chinese characters.
- Use 3-5 labels per illustration.
- Use clear spatial placement: top-left, top-center, top-right, bottom-center, right edge.
- Ask for labels to be horizontal, large, high contrast, and readable.
- Place labels on quiet off-white areas or simple white callout plates.

Good labels:

- `用户提示`
- `AI 执行`
- `结果检查`
- `下一轮`
- `明确目标`
- `AI 尝试`
- `评估器`
- `未过重试`
- `时间触发`
- `AI 巡检`
- `外部系统`
- `等下次`

Avoid long labels:

- `系统自动化地执行任务`
- `根据评价结果进行下一轮迭代`
- `用户输入的提示词内容`

## Common Composition Patterns

- Cycle: arrange 3-4 objects in a circular flow with arrows.
- Pipeline: place objects left-to-right with arrows and a return line only if needed.
- Hub-and-spoke: put a routing hub in the middle, branches around it.
- Before/after: left state and right state, with a transformation object in the middle.
- Layer stack: vertical layers with labels beside each layer.

Prefer one simple metaphor per illustration. Do not combine a cycle, a dashboard, a factory, and a roadmap in one image.

## Tone Matching

Match the subject:

- Workplace reports should feel clear, calm, and credible.
- Creator posts can be more editorial and metaphorical, but still explain one idea.
- Education images can be friendly, but the mechanism should remain correct.
- Humanities images can be symbolic, but should not pretend uncertain details are factual.


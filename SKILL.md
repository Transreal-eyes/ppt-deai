---
name: ppt-deai
description: 给 AI 生成的 PPT 去 AI 味。两种用法——①生成时就避开 AI 味：从素材做出不像 AI 做的原生可编辑 PPTX 或 HTML deck，带字体配对（12 套）、配图能力（图位/生图 prompt/实拍图库/来源台账）与程序化背景底纹（纸纹/网点/网格/淡彩，告别纯白平底），可选 GordenPPTSkill 二十套中文模板当底层版式库；②对已有的 .pptx / .html / 大纲文本做体检、改前报告与最小改写。覆盖文案、版式、叙事、交付四层，附零依赖审计脚本 scripts/audit.py。触发词：去PPT味、PPT去AI味、AI做的PPT太假、PPT太人机、配图、字体、背景、纯白、PPT改文案、PPT版式优化、deck、幻灯片、汇报材料。
metadata:
  version: "1.3.0"
  origin: 融合自 power-design / huashu-design / ppt-master / dsh-guizang-design / lieflat-less-ai-tone；v1.1 接入 GordenPPTSkill 作为可选底层模板底座；v1.2 补实拍/图库配图规范与示例 deck；v1.3 补背景底纹生成（scripts/bg.py）与全套背景规则，详见 NOTICE.md
---

# PPT 去 AI 味

## 一句话标准

**别人看到这份 PPT，会以为是人——最好是某个工作室——做的。**

AI 味不是"丑"，是**默认值**：不主动做选择，模型就会滑回紫蓝渐变、圆角卡片加左彩条、emoji 标题、一页六条要点、三列等宽卡片、全 deck 一个黑体、没有任何一张图、结尾一行"感谢聆听"。

去 AI 味也不是做丑、做怪、做花。是让每一个决定都能回答一句：**它是从这份内容和题材里长出来的**。

## 先判断走哪条路

| 用户给的东西 | 走哪条 | 第一步 |
|---|---|---|
| 主题 / 文档 / 数据，要做 PPT | **G · 生成** | 读 `references/design-principles.md`、`references/anti-slop.md`；有 Gorden 模板底座可走 Step 1.5 |
| 已有的 .pptx / .html / .md 要体检或改写 | **F · 修复** | 跑 `python <SKILL_ROOT>/scripts/audit.py <文件> --json` |
| 只要改文案 / 选字体 / 加配图 | 直接读 `references/copy-deai.md`、`typography.md`、`visuals.md` | — |

`<SKILL_ROOT>` = 本 SKILL.md 所在目录。Windows 用 `python`，macOS/Linux 用 `python3`。

## 四层病灶：判断任何一处要不要改

1. **文案层**——这页的话像不像人说的：翻案腔、提示语冒号、三段式、同义重命名、空话大词、伪深度。
2. **版式层**——像不像默认模板：模板装饰、**整份 deck 只有一个字体声音**、多 accent 色、没有留白、字号失控、emoji 图标、**一页图都没有**。
3. **叙事层**——有没有"每页一个观点"：名词短语标题、并列要点堆砌、目录页 + 感谢聆听、数据页三件套。
4. **交付层**——是不是"假 PPT"：整页截图、文字不可编辑、字体缺失跑版、没渲染检查就交付。

---

## G · 生成工作流（7 步）

**Step 0 · 先看料，不编造**
- 素材里没有的数据、评价、logo 墙一律不补。缺就留诚实占位，标 `[待补：xxx]`。
- 产品、版本、事件等事实先核实再写进 PPT。
- 找出能当"主角素材"的真图、真数据、真界面。**该是图的地方放真图**——不拿 emoji、手画 SVG 人像、灰色占位块顶替。

**Step 1 · 先定叙事，再做设计**
- 写一句 communication contract：给谁看 / 要他们记住哪一句话 / 看完做什么。
- 每页一个**行动式标题**（完整结论句，不是"项目背景""方案概述"这类名词短语）＋一个叙事角色（封面 / 定调 / 主体 / 转折 / 收束），一页一个角色、版式跟着角色变。
- 没有大纲时按这条弧搭：钩子 1 页 → 定调 1–2 页 → 主体 3–5 页 → 转折 1 页 → 收束 1–2 页。
- 一页只让一个观点当主角；这一页的视觉块 3–5 个，最多 7 个。

**Step 1.5 · 选底座（可选）：模板骨架还是自建版式**
- 想快点出成品、题材是汇报 / 开题 / 教学 / 竞聘 / 运营：用 GordenPPTSkill 的 21 套中文模板当底层版式库——`python scripts/gorden.py list` → 挑 2–3 套（把 `preview.png` 给用户看）→ `gorden.py show <slug>` 读 `intro.md` / `detail.json` → 写 `edits.json` → `gorden.py build <slug> edits.json out.pptx`。没装就 `gorden.py fetch`（约 90 MB，一次性）。细节与许可边界见 `references/template-packs.md`。
- 题材是设计 / 文化 / 极客 / 演讲型短 deck，或用户明确不要模板：自建版式，走 Step 2 的方向系统。
- **用了模板也必须走完 Step 2–6 的去味三件套**：模板只给骨架，不给文案、字体和配图。

**Step 2 · 三方向门**
任何新视觉，先给 3 个**彼此不同**的方向卡，让用户选：
- 每张卡：风格锚点（参考作品名）＋ 底色/主色/一个 accent ＋ **字体配对 id**（`typography.md` 的 12 套）＋ 版式母题 ＋ **主角图片 + 图风** ＋ 1 个代表页的草图或描述。
- 三个方向不许挤在同一个外观家族（暖纸衬线 / 深底单点缀 / 卡片套件…）里；最多一张用力过头。
- 用户选定后才做完整版；用户本次明说"跳过/直接做"时，把原话记进 `direction-approved.md`。
- 降级（上下文或预算吃紧）：1 个主方向 ＋ 2 个一句话备选，也照样让用户选。

**Step 3 · 先把设计系统写下来**
复制 `templates/design-system.md` → 项目根 `design-system.md`，填完再动手：色（≤3 色＋中性色，只有一个 accent）、**背景底纹（`bg.py` 样式：paper / halftone / grid / wash + 强度 + 铺在哪些页，不许留纯白平底）**、**字（`python scripts/fonts.py plan <id>` 的 display / body / mono 三行 ＋ 5 档字号阶梯）**、网格（12 列 + 8pt 间距）、节奏（hero 页与普通页交替）、**图（图风一句 + 每页图位表：F/R/S/B/T/W + 来源：实拍 / 生成 / 图表 / 图示）**。系统里每个数都要过 `references/design-principles.md` 与 `typography.md`、`visuals.md` 的硬指标。

**Step 4 · 逐页做（带配图）**
- 按叙事角色挑版式，每页版式应不同。不默认"大标题＋副标题＋三卡片"。
- 数据页不默认"三个大数字＋柱状图"：先问这组数字说的是比例 / 变化 / 构成 / 对比 / 规模里的哪一种，再选呈现。
- 写文案时同步过 `references/copy-deai.md` 的红线。
- **字体**：display 与 body 分两套写（`a:latin` 西文字体、`a:ea` 中文字体，见 `typography.md` §3）；同一页不出现第三种字体声音。
- **配图**：按 `visuals.md` 的配额（≥8 页 deck：主视觉 ≥1、有视觉锚点的页 ≥40%、纯文字页 ≤60%、不连排 3 页纯文字）。真实对象找实拍/截图（实拍/图库按 `visuals.md` 取材、统一调色，图注写「实拍图：… Pexels / 作者」），抽象概念走 AI 生图（六段式 prompt + 全 deck 同一图风），数据走原生图表，流程走原生图示。图片进 pptx 一律用 `python scripts/art.py add … --box …`（cover 自动裁切，不拉伸；叠字加 `--scrim`）；每张外部图登记进 `assets/SOURCES.md`。
- **背景**：**每一页都要有底纹，不留默认纯白 / 纯纸色平底**。用 `python scripts/bg.py make <paper|halftone|grid|wash> --paper <底色> --ink <墨色> --accent <强调色> --out assets/bg-xxx.png` 生成（纯标准库，1920×1080 一张 2–5 秒）；hero 页可换 `halftone --corner bl` 或 `wash` 换气口，正文页用 `paper`。落位：`python scripts/art.py add deck.pptx --slide all --image assets/bg-paper.png --box 0,0,13.333,7.5 --fit cover --back --name "bg-paper"`，hero 专用底先放、全 deck 纸纹后放（后放的更靠底）。底纹只做质感：对比极低（±3–5% 明度）、同色系、不抢字；正文对比度仍需 ≥4.5:1。背景图 `name` 必须以 `bg` 开头（`audit.py` 据此不算内容图片，也不影响纯文字页占比）；程序化底纹同样登记进 `assets/SOURCES.md`。详见 `visuals.md` §2b。
- 产出原生可编辑 `.pptx`（或 HTML deck），遵守 `references/pptx-delivery.md`：真文本框、真形状、真图表，不交付整页截图。

**Step 5 · 打磨环（渲染 → 看 → 改）**
- 每轮：逐页渲染成图 → 逐张看 → 写下最伤的三处 → 改 → 再渲染。
- 正式版至少 2 轮，直到认真看完找不出值得改的三处；每轮记录写进 `polish-log.md`。
- 看：溢出截断、对齐网格、字号层级、对比度、留白、图片变形与裁切（人脸 / 主体有没有被切）、这页是不是只有一个主角。

**Step 6 · 交付前体检**
```
python <SKILL_ROOT>/scripts/audit.py <最终文件>
python <SKILL_ROOT>/scripts/fonts.py check <最终文件>
```
红灯必修，黄灯默认删，提示项（L06 纯文字页、L07 无图、外观家族）自己判断——但 v1.1 起 L06/L07 命中要先问自己"这页是不是真该有图"。`fonts.py check` 里带 ✗ 的字体要么换要么附安装说明。再对照 `references/audit-checklist.md` 与 `visuals.md` §7 逐项打勾。

---

## F · 修复工作流（给已有的 AI PPT 去味，4 步）

1. **体检**
   ```
   python <SKILL_ROOT>/scripts/audit.py <文件> --json > audit-before.json
   python <SKILL_ROOT>/scripts/audit.py <文件> --dump-text > slides-text.md
   python <SKILL_ROOT>/scripts/fonts.py check <文件> --json > fonts-before.json
   ```
2. **改前报告，然后停下**
   给用户看：总风险分 → 按页/按类型的命中清单（原始命中、拟改、保留及理由）→ 原文例句 → 具体改法 → 排除项。报告写完**结束本轮，等用户回复**，不先改原文。用户回「按建议改」再进第 3 步。
3. **改写**
   顺序：先文案（`copy-deai.md`）→ 再版式（`anti-slop.md`：换掉单一字体声音、补配图位）→ 最后叙事（标题与页序）。每处改动记「原文 → 改后 ＋ 规则编号」。
   四条铁律：**最小改动、信息守恒、不制造参差、结构不动**。
4. **复测**
   再跑 audit（+ fonts check），给前后对比：分数变化、剩余红灯、未改项及理由。

用户说"全部改" = 拟改的红灯 ＋ 黄灯，不包括提示项和需人审项（比喻贴切度等）。

---

## 最锋利 18 条（速查）

**文案**
1. 删"不是……而是……""你以为……其实……"，直接下判断。
2. 删"核心是 / 原因如下 / 一句话总结："这类提示语冒号。
3. 不为凑数写三段式；三件事各自提供独立信息才留三项。
4. "赋能 / 闭环 / 抓手 / 无缝 / 全新高度 / 里程碑"要么换成具体事实，要么删。
5. "感谢聆听 / 谢谢聆听 / 谢谢观看"结尾页直接删，用结论页或行动页收尾。

**版式**
6. 不用全屏紫蓝渐变；渐变只在必要处、同色系、低饱和。
7. 不用"圆角卡片 ＋ 左侧彩色边条"。
8. 标题里不放 emoji；图标用真图标库，一个页面 ≤3 个。
9. 一个 deck 一个 accent 色，60-30-10 分配；别用色相单独表达意义。
10. 每页 ≤4 档字号、全 deck ≤6 档；正文 PPT ≥14pt、HTML（1920×1080）≥24px。
11. 留白 ≥40%，5% 安全边；每页视觉块 3–5 个、最多 7 个。
12. 不让 Inter / Roboto / Arial / Fraunces / Space Grotesk 当默认答案；用有特点的 display＋body 配对（`typography.md` 的 12 套里选，别再全 deck 一个黑体）。
13. 不用"全大写小标签 ＋ A·B·C 中点 ＋ 01/02/03"当装饰（除非内容真是序列）。
14. 一页图都不长＝系统输出；≥8 页 deck 要有主视觉，≥40% 的页有视觉锚点，纯文字页 ≤60%；图用 `art.py` cover 裁切，不拉伸。
15. 背景不留纯白平底：全 deck 铺 `bg.py` 纸纹（paper），hero 页可换 `halftone --corner bl` / `wash` 拉开节奏；`art.py --slide all --back --name bg-…` 落位，底纹 ±3–5% 明度、同色系、不压字。

**叙事与交付**
16. 每页标题写成结论句（行动式标题），不是"背景 / 方案 / 总结"。
17. 不做整页截图式假 PPT；原生文本框 / 形状 / 图表可编辑；交付前渲染逐页检查。
18. 字体名要装在目标机器上：交付前 `fonts.py check`，✗ 的换本机同气质字体或附安装说明。

---

## 检查点文件（物化到项目目录，文件不在 = 环节没做）

| 文件 | 什么时候必须有 |
|---|---|
| `design-system.md` | 动手设计前（含字体配对三行、背景底纹、图风、图位表） |
| `direction-approved.md` | 三方向门之后（记用户选择原话；跳过写理由） |
| `assets/SOURCES.md` | 用了任何外部图片 / 生成图 / Gorden 模板时 |
| `audit-before.json` / `audit-after.json` | 修复模式的改前 / 改后 |
| `polish-log.md` | 每轮打磨的最伤三处与改动 |

## 文件导览

| 要什么 | 读 |
|---|---|
| 20＋ 条带数字的幻灯片硬规则 | `references/design-principles.md` |
| 4 套风格系统 ＋ 9 套主题色预设 | `references/style-systems.md` |
| 视觉层 AI 味症状表与处方 | `references/anti-slop.md` |
| 文案层去 AI 味规则（含 X 级禁改清单） | `references/copy-deai.md` |
| **字体配对、装字、可移植、字号阶梯** | `references/typography.md` ＋ `assets/font-pairings.json` |
| **配图配额、六种图位、生图 prompt、实拍图库、来源台账、背景底纹** | `references/visuals.md` |
| **GordenPPTSkill 21 套底层模板怎么选、怎么接、许可边界** | `references/template-packs.md` |
| PPTX 交付与可编辑性纪律 | `references/pptx-delivery.md` |
| 终检清单（红 / 黄 / 提示分级） | `references/audit-checklist.md` |
| 零依赖审计脚本（.pptx / .html / .md / .txt） | `scripts/audit.py` |
| 字体列表 / 字体体检 | `scripts/fonts.py` |
| 配图落位（cover/contain、蒙版、底层、`--slide all`） | `scripts/art.py`（需 python-pptx） |
| 背景底纹生成（纸纹 / 网点 / 网格 / 淡彩，纯标准库） | `scripts/bg.py` |
| 底层模板桥接（fetch / list / show / build） | `scripts/gorden.py` |
| 设计系统模板 | `templates/design-system.md` |
| 跑通的示例 deck（10 页，实拍 + AI 混合配图，体检 100） | `docs/demo/README.md` |
| 来源、许可与致谢 | `NOTICE.md` |

## 不要做什么

- 不要为了"去 AI 味"把 PPT 改成丑的、怪的、花里胡哨的。克制而准确才是人做的。
- 不要编造数据、引用、用户评价、logo 墙。
- 不要把外观家族（暖纸衬线、深底单点缀、卡片套件）本身当罪——它们好看；错的是每个项目都长一样。
- 不要在 F 模式用户回复前改写原文。
- 不要动引文、数字、日期、来源和限定词（可能 / 通常 / 约）。
- 不要把 AI 生成的图冒充真实照片、真实的界面截图或真实人物；生成图必须登记为 AI 生成。
- 不要把 GordenPPTSkill 的模板文件打包进本仓库或拿去商用（见 `NOTICE.md`）。
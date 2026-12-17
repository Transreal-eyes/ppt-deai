# 融合地图：每个项目贡献了什么、落在了哪里

| 来源 | 拿走的东西 | 落在本 skill 的哪里 |
|---|---|---|
| **power-design** | 20 条带数值阈值的幻灯片规则（一页一观点、留白 ≥40%、视觉块 ≤7、字号 ≤4 档、8pt 网格、12 列、60-30-10、data-ink ≥80%、F 型视线……） | `references/design-principles.md` 全文；`SKILL.md` 速查 6–13；`audit.py` 的 L01/L02/L03 阈值 |
| | 品牌 DNA 思路（6 个值：背景、前景、accent、display 字体、圆角、一句语气样本） | `templates/design-system.md` 的色彩/字体 token 表 |
| | pre-emit checklist → 终检清单 | `references/audit-checklist.md` |
| **huashu-design** | "产出要让人认不出是 AI 做的"标准；模型默认审美（暖奶油底＋衬线＋陶土橙）警告 | `SKILL.md` 一句话标准；`references/anti-slop.md` §一 |
| | 三方向门（3 个跨家族方向，用户选定后才做；允许降级）＋ Gate 文件 | `SKILL.md` Step 2；`direction-approved.md` |
| | 素材先行、该是图的地方放真图、诚实占位 / data slop / quote slop | `references/anti-slop.md` §二、§五；`SKILL.md` Step 0 |
| | 2026 默认外观 vs 模板装饰的"两类分开对待"；外观家族不算错 | `references/anti-slop.md` §一；`audit-checklist.md` 的"⚪ 提示"级 |
| | 模板装饰黑名单（全大写小标签、A·B·C、01/02/03、标题一词换色、→） | `audit.py` T11/T12；`anti-slop.md` §一-5 |
| | 字体陷阱 / 色彩陷阱 / layout 陷阱 / "犹豫时问三句" | `references/anti-slop.md` §三–§七；`design-principles.md` §2–§3 |
| | 打磨环（渲染→看→记三处→改，≥2 轮）＋ polish-log | `SKILL.md` Step 5；`polish-log.md` |
| | Scale 规范（HTML 正文 ≥24px、标签 ≥16px、标题 60–120px、对比度 4.5:1） | `references/design-principles.md` §0；`audit-checklist.md` 红灯 |
| | "数据页别默认三个大数字＋柱状图"；form 五问（叙事角色/观众距离/温度/容量/母题） | `SKILL.md` Step 1、Step 4；`design-principles.md` §5 |
| **ppt-master** | 原生可编辑 PPTX 纪律（真文本框、真形状、真图表、不交整页截图） | `references/pptx-delivery.md` §二；`SKILL.md` 第 15 条 |
| | 模板继承（保留母版/版式，只换内容）；字体可移植（只选目标机有的字） | `references/pptx-delivery.md` §三、§四 |
| | 段落/行距/分组/溢出的工程细规 + 渲染评审 | `references/pptx-delivery.md` §五、§七；`audit-checklist.md` §四 |
| | communication contract、三方向策略、阅读模式/页数/色彩/图标/字体的确认项 | `templates/design-system.md` §1–§4；`SKILL.md` Step 1 |
| | 演讲者备注（提词要点）、转场/动画克制 | `references/pptx-delivery.md` §六 |
| **dsh-guizang-design** | 电子杂志 × 电子墨水风格的 7 条设计哲学 + 5 套主题色 | `references/style-systems.md` §A |
| | 瑞士国际主义风格的 7 条哲学 + 4 套主题色 + 共享灰阶 | `references/style-systems.md` §B |
| | humanizer-zh 的病灶分类思想（空话/拔高/三段式/伪深度/客服腔/首尾套话等） | `references/copy-deai.md` §五-4（重写为幻灯片版，未复制原文） |
| | 模板装饰与"数据大字报/hero 交替/单一锚点色/hairline"等视觉母题 | `style-systems.md`；`anti-slop.md` §六 |
| **lieflat-less-ai-tone** | 8 条跨模型规则（翻案腔、提示语冒号、起手式、翻译腔四种、顿号罗列、相邻句同构、破折号、分号）＋ 实测倍率 | `references/copy-deai.md` §二；`audit.py` T01–T06 |
| | 语义层 4 条（同义重命名、衔接连环、结论提示冒号、高度同构三连）＋判读纪律 | `references/copy-deai.md` §三；`audit.py` 报告"模型自行判读"项 |
| | X 级永不改清单（9 类特征与反转数据） | `references/copy-deai.md` §四；`audit-checklist.md` "未误改" |
| | 改写六原则（最小改动、信息守恒、不制造参差、结构不动、先读风格参考、三查） | `references/copy-deai.md` §一；`SKILL.md` F 模式 |
| | "先检测→改前报告→等用户回复→改写→复测前后对比"的流程 | `SKILL.md` F 模式；`audit-before.json` / `audit-after.json` |
| | 人审区（比喻贴切度、拟人喻体、凑数案例、参差质量） | `references/copy-deai.md` §六 |
| **GordenPPTSkill**（v1.1，可选底层模板） | 21 套中文 PPT 成品模板（选页 + 槽位换字的编辑模型、detail.json 的 slot / capacity / type_scale 结构） | `references/template-packs.md`；`scripts/gorden.py` 桥接（fetch / list / show / build），模板文件不随本仓库分发 |
| | 从 21 套模板里按场景 / 规模 / 主色选骨架的做法 → "选底座"一步 | `SKILL.md` Step 1.5；`template-packs.md` §3 |

## v1.1 的新增（来源与五个仓库里都没有的）

- **字体系统**：`references/typography.md` + `assets/font-pairings.json`（12 套 display / body / mono 配对，只用预装或 OFL / 免费商用字体）+ `scripts/fonts.py`（list / plan / check / sources）。核心规则"display 与 body 必须是两种声音、全 deck ≤3 个 typeface、交付前扫字体"。
- **配图系统**：`references/visuals.md`（配额、六种图位及英寸坐标、来源决策表、AI 生图六段式 prompt 与四个图位模板、素材台账、自检）+ `scripts/art.py`（cover/contain 自动裁切落位、蒙版压字、放底层、alt 文本）。
- **模板底座桥接**：`scripts/gorden.py` + `references/template-packs.md`（含许可边界）；`SKILL.md` 新增 Step 1.5，速查 15 条扩成 17 条（第 12、14、17 条为字体与配图）。

## v1.3 的新增

- **背景底纹系统**（原创）：`scripts/bg.py` 生成 `paper` / `halftone` / `grid` / `wash` 四种低对比底纹（纯标准库）；`references/visuals.md` §2b 规定每页都要有底纹、强度纪律（±3–5% 明度、同色系、正文对比 ≥4.5:1）与 `bg` 命名；`scripts/art.py` `--slide all` 一次铺全套并置底；`scripts/audit.py` 按 `bg` 名排除背景图，保持 L06 / L07 口径诚实。
- 同步改 `style-systems.md`（纯净底色 ≠ 纯白平底）、`design-principles.md`、`anti-slop.md`、`templates/design-system.md`、`SKILL.md` 速查 18 条；示例 deck 实铺纸纹 + hero 网点，`audit.py` 仍 100/100。

## v1.2 的新增

- **实拍 / 图库配图流程**：`references/visuals.md` §3 补「实拍 / 图库照片（Pexels 等）：取材、统一处理、署名」——按题材搜物件与动作、同一套低饱和暖调参数、图注写「实拍图：… Pexels / 作者」、`assets/SOURCES.md` 实拍与 AI 分表。
- **示例 deck**：`docs/demo/` 收录 10 页项目介绍 `ppt-deai-intro.pptx` 与 `design-system.md`、`SOURCES.md`、`polish-log.md`——G 工作流 + `editorial-song` 字体配对 + 实拍 / AI 混合配图的对照样本，`audit.py` 100/100。

## v1.0 融合时的新增（五个仓库里都没有的）

- `scripts/audit.py`：零依赖（仅标准库）体检脚本，直接解析 `.pptx` 的 `ppt/slides/slide*.xml`，也支持 `.html` / `.md` / `.txt`；输出分级命中 + 版式指标 + 启发式风险分。
- 幻灯片版"行动式标题"改写示例表；PPT 专属的红/黄/提示三级终检清单。
- 两个工作流（G 生成 / F 修复）合并进同一份 SKILL.md，共用同一套规则与文件检查点。
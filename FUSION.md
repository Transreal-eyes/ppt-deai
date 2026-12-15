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

## 本次融合时的新增（五个仓库里都没有的）

- `scripts/audit.py`：零依赖（仅标准库）体检脚本，直接解析 `.pptx` 的 `ppt/slides/slide*.xml`，也支持 `.html` / `.md` / `.txt`；输出分级命中 + 版式指标 + 启发式风险分。
- 幻灯片版"行动式标题"改写示例表；PPT 专属的红/黄/提示三级终检清单。
- 两个工作流（G 生成 / F 修复）合并进同一份 SKILL.md，共用同一套规则与文件检查点。
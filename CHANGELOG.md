# 更新记录

## v1.2.1 — 2026-12-17

- 示例 deck `docs/demo/ppt-deai-intro.pptx`：去掉 P3 / P9 两张 AI 图下的「AI 生成图：…」配文（图下留白），P9 恢复页脚 `09`；`audit.py` 仍为 100/100（字数 1740，单页最多 7 段）。
- 同步 `docs/demo/SOURCES.md`、`design-system.md`、`polish-log.md`（新增第 6 轮）与 `docs/demo/README.md`；脚本未改。

## v1.2.0 — 2026-12-17

把「实拍 / 图库配图」从一句原则补成可执行的流程，并收进一份用本 skill 做出来的示例 deck。

**新增 · 实拍 / 图库配图**
- `references/visuals.md` §3 新增「实拍 / 图库照片（Pexels 等）：取材、统一处理、署名」：按题材搜物件与动作，避开商务摆拍、带水印图库预览图与无关正脸；统一调色参数（冲突色相单独去饱和、整体降饱和 ~0.55、暖白平衡、色阶压缩黑 20 白 244，不做双色调海报化）；1:1 裁切先定中心；图注写「实拍图：… Pexels / 作者」，封面放不下就写页脚；`assets/SOURCES.md` 把「实拍 / 图库」与「AI 生成」分两张表，逐张记作者、链接、许可、处理。
- `references/visuals.md` §5 图注与 §7 自检补实拍署名与「不把实拍和 AI 图混标」检查项。
- `SKILL.md`：G 工作流 Step 4 配图补实拍取材 / 调色 / 图注写法；文件导览加示例 deck；description 加「实拍图库」；版本 → 1.2.0。

**新增 · 示例 deck（`docs/demo/`）**
- `docs/demo/ppt-deai-intro.pptx`：10 页项目介绍，用 G 工作流 + `editorial-song` 字体配对做出；2 张 Pexels 实拍（P1 印刷纸卷 / Brett Sayles、P10 手捏印相 / Lisa Fotios）+ 2 张 AI riso 插画（P3 四层、P9 五源）+ 1 张原生条形图；`audit.py` 100/100（0 红 0 黄 0 提示），约 0.99 MB。
- 过程物：`design-system.md`、`SOURCES.md`（逐张作者 / 链接 / 许可 / 处理）、`polish-log.md`（5 轮）、`preview-cover.png`、`README.md`（案例说明）。

**兼容性**
- 未改任何脚本；`audit.py` / `fonts.py` / `art.py` / `gorden.py` 的命令行与输出口径不变，原有 deck 无需迁移。

## v1.1.0 — 2026-12-16

补上"人味"最缺的两块：**字体**与**配图**；并把 GordenPPTSkill 的 21 套中文模板接成可选底层模板底座。

**新增 · 字体**
- `references/typography.md`：三条硬规矩（≤3 个 typeface、display 与 body 必须是两种声音、字体必须装在目标机）、12 套 pairing 表、字号阶梯、python-pptx 中西分家写法、装字与可移植、反模式。
- `assets/font-pairings.json`：12 套 pairing（editorial-song / stzhong-paper / yaoti-weekly / kaiti-notes / swiss-din / keynote-hei / consulting-bold / academic-cambria / retro-cooper / mono-tech / dengxian-min / humanist-gill）＋可装的开源/免费商用字体清单。
- `scripts/fonts.py`：`list` / `plan <id>` / `check <pptx>` / `sources`；直接读 pptx 里的 typeface，对照本机已装字体报缺。

**新增 · 配图**
- `references/visuals.md`：配额（≥8 页 deck 主视觉 ≥1、有视觉锚点的页 ≥40%、纯文字页 ≤60%、不连排 3 页纯文字）、六种图位 F/R/S/B/T/W 及英寸坐标、来源决策表、AI 生图六段式 prompt 与四个图位模板、落位与压字纪律、`assets/SOURCES.md` 台账、自检。
- `scripts/art.py`：给 pptx 指定页指定 box 放图，`cover`/`contain` 自动裁切不拉伸；`--scrim` 蒙版压字、`--back` 置底、`--alt` 描述、`--out` 另存。

**新增 · 底层模板底座（GordenPPTSkill）**
- `scripts/gorden.py`：`fetch`（从原仓库拉取到 `~/.ppt-deai/packs/GordenPPTSkill`，支持 `--only` 与多通道镜像）/ `status` / `list` / `show <slug>` / `build <slug> edits.json out.pptx` / `render`。
- `references/template-packs.md`：许可边界（模板素材第三方版权、非商业、不随本仓库分发）、21 套模板速查、`edits.json` 最小 schema、接入 G 工作流的 Step 1.5、什么时候别用模板。
- `SKILL.md`：description 加字体/配图/模板触发词；G 工作流新增 Step 1.5，Step 3/4/6 补字体与配图动作；速查 15 条 → 17 条；检查点新增 `assets/SOURCES.md`；文件导览补三篇参考与三个脚本。
- `templates/design-system.md`：§4 改为字体配对各角色 token，§7 改为图风 + 图位 + 来源台账。

**兼容性**
- `scripts/audit.py` 未改动，旧版命令行与输出口径不变；新增的 fonts.py / art.py / gorden.py 互不依赖（art.py 需要 python-pptx，其余仅标准库）。
- 模板底座不打包进 release 附件，首次使用需自行 `gorden.py fetch`（约 90 MB）。

## v1.0.0 — 2026-12-16

首个公开版本。

**规则与流程**
- 融合 5 个开源项目：power-design（20 条带数值阈值的幻灯片原则）、huashu-design（"认不出是 AI 做的"标准、三方向门、AI slop 清单、打磨环）、ppt-master（PPTX 工程纪律、可编辑性与字体可移植、渲染评审）、dsh-guizang-design（电子杂志 / 瑞士国际主义两套风格哲学与 9 套主题色）、lieflat-less-ai-tone（520 万字语料实测的文案规则、语义层判据、X 级永不改清单）。
- 双工作流：**G 生成**（看料 → 定叙事 → 三方向门 → 设计系统 → 逐页 → 打磨环 → 体检）与 **F 修复**（体检 → 改前报告 → 最小改写 → 复测）。
- 四层病灶模型：文案 / 版式 / 叙事 / 交付。
- 改写四铁律：最小改动、信息守恒、不制造参差、结构不动。

**新增（五个来源都没有的部分）**
- `scripts/audit.py`：零依赖（仅标准库）体检脚本，直接解析 `.pptx` 的 `ppt/slides/slideN.xml`，同时支持 `.html` / `.md` / `.txt`；输出分级命中、版式指标与启发式风险分；支持 `--json` / `--dump-text` / `--max-hits`。
- 幻灯片版"行动式标题"改写示例表。
- 红 / 黄 / 提示三级的 PPT 专属终检清单。
- `docs/install.md`、`docs/usage.md` 两份面向使用者的教程。
- `FUSION.md`：逐条标注每个来源的贡献落在哪个文件。

**已知限制**
- 母版/版式继承的字号与字体不会写入 `slideN.xml`，字号统计可能偏低。
- 留白、对齐、对比度、图片变形、整页截图等视觉项脚本判不了，需 Agent 看图或人工核对。
- 语义层四条（同义重命名、衔接连环、结论提示冒号、高度同构三连）需模型按 `references/copy-deai.md` 的判据逐条判读。
- 文案规则源自 CC BY-NC 4.0 项目，仅限非商业使用。
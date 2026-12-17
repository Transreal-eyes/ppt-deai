# ppt-deai · 给 AI 生成的 PPT 去 AI 味

[![release](https://img.shields.io/github/v/release/Transreal-eyes/ppt-deai?color=1f1f1f)](https://github.com/Transreal-eyes/ppt-deai/releases)
[![license](https://img.shields.io/badge/license-MIT%20%2B%20CC%20BY--NC-1f1f1f)](NOTICE.md)
[![python](https://img.shields.io/badge/python-3.8%2B%20stdlib-1f1f1f)](scripts/audit.py)

![ppt-deai](docs/assets/banner.png)

一个可以直接装进 AI Agent 的开源 Skill：**让 AI 做 PPT 时就避开那股"AI 味"，或者把已经做歪的 PPT 体检、出报告、最小改写、复测。**

不是"换个好看模板"的皮肤工程。它管四层：

| 层 | 管什么 | 典型病灶 |
|---|---|---|
| **文案** | 这一页的话像不像人说的 | "不是…而是…"、提示语冒号、强凑三段式、同义重命名、空话大词、"感谢聆听" |
| **版式** | 像不像默认模板 | 紫蓝渐变、圆角卡片＋左彩条、emoji 标题、多 accent 色、没有留白、字号失控、全 deck 一个字体声音、一页图都没有 |
| **叙事** | 有没有"每页一个观点" | 名词短语标题、要点堆砌、目录页＋感谢页、数据页三件套 |
| **交付** | 是不是"假 PPT" | 整页截图、文字不可编辑、字体缺失跑版、没渲染就交付 |

## v1.1 新补的三块（人味从哪来）

- **字体**：12 套 display / body / mono 配对（`assets/font-pairings.json`），不是全 deck 一个黑体；`scripts/fonts.py` 扫 pptx 里实际用到的字体并对照本机是否安装。详见 [references/typography.md](references/typography.md)。
- **配图**：配额（≥8 页 deck：主视觉 ≥1、有视觉锚点的页 ≥40%、纯文字页 ≤60%）+ 六种图位（全出血 / 右半出血 / 半版 / 通栏 / 方图 / 淡水印）+ AI 生图六段式 prompt + 来源台账；`scripts/art.py` 把图按图位 cover 裁切放进 pptx，不拉伸。详见 [references/visuals.md](references/visuals.md)。
- **底层模板底座（可选）**：把 [GordenSun/GordenPPTSkill](https://github.com/GordenSun/GordenPPTSkill) 的 21 套中文成品模板当版式骨架——`scripts/gorden.py` 按需从原仓库拉到你本机（不随本仓库分发），选模板 → 槽位换字 → 再走字体 / 配图 / 体检。详见 [references/template-packs.md](references/template-packs.md)。

## v1.2 新增：实拍图库配图 + 一份示例 deck

- **实拍 / 图库照片怎么用**：真实物件、手、现场优先 Pexels / Unsplash / Wikimedia 实拍，别拿 AI 图冒充；`references/visuals.md` 补了取材、统一调色（去环境色、降饱和 0.55、暖白平衡、色阶压缩）、署名（图注写「实拍图：… Pexels / 作者」）与分表台账的完整流程。
- **示例 deck**：[docs/demo/ppt-deai-intro.pptx](docs/demo/ppt-deai-intro.pptx)——用本 skill 的 G 工作流做的 10 页项目介绍：2 张 Pexels 实拍 + 2 张 AI riso 插画 + 1 张原生图表，`audit.py` 100/100；配套 [设计系统](docs/demo/design-system.md)、[素材台账](docs/demo/SOURCES.md)、[6 轮打磨日志](docs/demo/polish-log.md)。

![示例 deck 封面](docs/demo/preview-cover.png)

## v1.3 新增：背景底纹（不再每页纯白平底）

- **每页都要有底纹**：默认 `fill.solid()` 一个底色铺到底，每页长得一模一样，也是系统输出。`references/visuals.md` 新增 §2b「背景底纹」，全 deck 一律铺程序化纸纹；`design-principles.md` / `style-systems.md` / `anti-slop.md` / `templates/design-system.md` 同步加上背景规则与填写位。
- **新脚本 `scripts/bg.py`**（仅标准库，零依赖）：四种低对比底纹——`paper` 暖纸纤维（正文页默认）、`halftone` 一角渐隐印刷网点（hero 页）、`grid` 极淡 12 列竖线、`wash` 一角淡彩晕染；1920×1080 一张约 2–5 秒。`--paper / --ink / --accent` 直接抄设计系统 token，`--strength` 控强度，`--corner tl/tr/bl/br` 控着重点。
- **`scripts/art.py` 支持一次铺全套**：`--slide all` / `1,3,5` / `1-5`；配 `--back --name "bg-paper"` 落到底层。`scripts/audit.py` 识别 `bg` 前缀背景图，不计入内容图片——纯文字页占比（L06）、图片数（L07）照旧诚实。
- **示例 deck 同步**：`docs/demo/ppt-deai-intro.pptx` 全 deck 铺 `paper` 纸纹，P1 / P10 左下角渐隐 `halftone` 网点，`audit.py` 仍 100/100；`docs/demo/` 过程文档更新到第 7 轮。

## 为什么值得用

- **规则是带数字的**，不是"要简洁大气"：留白 ≥40%、每页 ≤4 档字号、一页视觉块 3–5、data-ink ≥80%、正文对比度 ≥4.5:1、全 deck 一个 accent、纯文字页 ≤60%。
- **文案规则有实测依据**：翻案腔 3.4×、提示语冒号 3.8×、顿号罗列 1.8×……同时给出一份 **X 级"永不改"清单**（序数词小标题、"这意味着"、空转引列表等实测反转项），防止过度改写。
- **流程是硬门槛**：三方向门、设计系统文件、渲染→看→改的打磨环、改前报告等用户确认，不是让模型一口气生成完事。
- **带一个零依赖体检脚本**，能直接扫 `.pptx` / `.html` / `.md`，输出分级命中和风险分。

## 30 秒上手

```bash
git clone https://github.com/Transreal-eyes/ppt-deai.git
```

把 `ppt-deai` 整个文件夹放进你的 Agent skills 目录（Claude Code：`~/.claude/skills/`；Codex：`~/.codex/skills/`），然后：

```text
用 ppt-deai 帮我看看这份汇报 PPT 的 AI 味
```

想用底层模板底座（可选，约 90 MB，一次性）：

```bash
python scripts/gorden.py fetch      # 拉到 ~/.ppt-deai/packs/GordenPPTSkill
python scripts/gorden.py list       # 21 套模板速查
```

详细步骤见 **[下载与安装教程](docs/install.md)**，用法见 **[使用教程](docs/usage.md)**。

### 三种装法

| 方式 | 命令 | 适合 |
|---|---|---|
| git clone | `git clone https://github.com/Transreal-eyes/ppt-deai.git` | 想 `git pull` 持续更新 |
| ZIP 包 | 下 [Releases 里的 `ppt-deai-v1.3.0.zip`](https://github.com/Transreal-eyes/ppt-deai/releases/download/v1.3.0/ppt-deai-v1.3.0.zip) 解压 | 没装 git |
| 只要脚本 | `curl -L -o audit.py https://raw.githubusercontent.com/Transreal-eyes/ppt-deai/main/scripts/audit.py` | 只想扫文件 |

国内网络可用镜像前缀：把 `https://github.com/...` 换成 `https://ghproxy.net/https://github.com/...`。

## 脚本一览

| 脚本 | 依赖 | 干什么 |
|---|---|---|
| `scripts/audit.py` | 仅标准库 | 体检 `.pptx` / `.html` / `.md` / `.txt`：分级命中、版式指标、风险分；`--json` / `--dump-text` |
| `scripts/fonts.py` | 仅标准库 | `list` 12 套配对 · `plan <id>` 打字体 token · `check deck.pptx` 看用了哪些字、本机缺哪些 · `sources` 开源字体清单 |
| `scripts/art.py` | python-pptx | `add` 把图按 box 放进指定页（`--slide 1/1,3,5/1-5/all`；cover/contain 自动裁切，`--scrim` 蒙版，`--back` 置底，`--alt`）· `info` 看每页图片落位 |
| `scripts/bg.py` | 仅标准库 | 背景底纹生成：`list` · `make <paper\|halftone\|grid\|wash> --out assets/bg-paper.png`（`--paper/--ink/--accent/--strength/--corner/--seed`） |
| `scripts/gorden.py` | 仅标准库 | GordenPPTSkill 底座：`fetch` / `status` / `list` / `show <slug>` / `build <slug> edits.json out.pptx` / `render` |

```bash
# 体检（Markdown 报告，默认）
python scripts/audit.py 我的汇报.pptx
python scripts/audit.py 我的汇报.pptx --json > audit-before.json
python scripts/audit.py 我的汇报.pptx --dump-text > slides-text.md

# 字体
python scripts/fonts.py list
python scripts/fonts.py plan editorial-song
python scripts/fonts.py check 我的汇报.pptx

# 配图落位（16:9，单位英寸）
python scripts/art.py add deck.pptx --slide 1 --image assets/cover.png \
    --box 0,0,13.333,7.5 --fit cover --scrim 000000:55
python scripts/art.py info deck.pptx

# 背景底纹：先生成，再全 deck 铺底
python scripts/bg.py make paper --paper F7F5F0 --ink 1A1A1A --accent C4342A --out assets/bg-paper.png
python scripts/art.py add deck.pptx --slide all --image assets/bg-paper.png \
    --box 0,0,13.333,7.5 --fit cover --back --name "bg-paper" --no-backup
```

`audit.py` 的输出示例：

```
风险分：38 / 100
🔴 E02 标题含 emoji        p1：🚀 项目背景：AI 时代的新机遇
🔴 T10 感谢聆听式结尾       p2：感谢聆听
🟡 T01 翻案腔（不是…而是…） p1：说白了，这不是一个工具，而是一场革命。
🟡 L01 单页字号档数 >4      第 1 页有 5 档字号
🟡 T06 破折号 9.62/千字     密度 >2/千字：逐处检查是否装饰性停顿
```

脚本是**启发式标注**，不是 AI 检测器，也不判断作者身份。语义层规则（同义重命名、衔接连环、高度同构三连）留给模型按判据判读。

## 目录结构

```
ppt-deai/
├── SKILL.md                    # 主入口：G 生成（7 步，含 Step 1.5 选底座）/ F 修复 + 18 条速查
├── docs/
│   ├── install.md              # 下载与安装教程
│   ├── usage.md                # 使用教程（含字体、配图、模板底座示例）
│   ├── assets/banner.png       # README 顶部横幅
│   └── demo/                   # 示例 deck：ppt-deai-intro.pptx + 设计系统 / 素材台账 / 打磨日志
├── references/
│   ├── design-principles.md    # 20+ 条带数字的幻灯片硬规则
│   ├── style-systems.md        # 4 套风格系统 + 9 套主题色
│   ├── anti-slop.md            # 视觉层 AI 味症状表与处方
│   ├── copy-deai.md            # 文案层规则 + X 级禁改清单
│   ├── typography.md           # v1.1 字体配对、字号阶梯、装字与可移植
│   ├── visuals.md              # v1.1–1.3 配图配额、六种图位、生图 prompt、实拍图库、背景底纹、来源台账
│   ├── template-packs.md       # v1.1 GordenPPTSkill 底层模板怎么选 / 怎么接 / 许可
│   ├── pptx-delivery.md        # PPTX 可编辑性与交付纪律
│   └── audit-checklist.md      # 红/黄/提示三级终检清单
├── scripts/
│   ├── audit.py                # 零依赖体检脚本
│   ├── fonts.py                # 字体配对库与字体体检
│   ├── art.py                  # 配图落位（cover/contain、蒙版、置底、--slide all）
│   ├── bg.py                   # 背景底纹生成（paper / halftone / grid / wash，零依赖）
│   └── gorden.py               # GordenPPTSkill 模板底座桥接
├── assets/font-pairings.json   # 12 套字体配对数据 + 可装开源字体清单
├── templates/design-system.md  # 设计系统模板（含字体三行、图风、图位表）
├── FUSION.md                   # 融合地图：每个来源贡献了什么
└── NOTICE.md                   # 来源、许可证、致谢
```

## 两条工作流

**G · 生成**：看料（不编造）→ 定叙事（行动式标题、一页一观点）→ 选底座（Gorden 模板或自建版式）→ 三方向门（3 个跨家族方向让用户选，每卡带字体配对与图风）→ 写 `design-system.md` → 逐页做（字体中西分家、配图落位、背景铺底纹）→ 打磨环（渲染→看→改，≥2 轮）→ 跑 audit ＋ fonts check ＋ 终检清单。

**F · 修复**：跑 audit 存 JSON → 出改前报告并**停下等用户回复** → 最小改写（文案→版式→叙事）→ 复测出前后对比。

四条改写铁律：**最小改动、信息守恒、不制造参差、结构不动**。

## 它不做什么

- **不是 AI 检测器**。报告里的"AI 味"是写作与设计痕迹，不能用来判断某份材料是不是 AI 写的，更不能拿来指认作者。
- **不替你想内容**。缺数据就留 `[待补：xxx]`，不会给你编一个"提升 300%"。
- **不追求"更像人随手写的"**。故意打乱句长、拆碎段落、加语气词，是另一种 AI 味。
- **不做纯视觉炫技**。花哨动效、渐变光效、玻璃拟态，先过不了 `anti-slop.md` 那一关。
- **不打包 GordenPPTSkill 的模板**（第三方版权、非商业）。想用请在本机 `gorden.py fetch`，从原仓库拉。
- **判不了的东西就明说**。留白比例、是否对齐网格、图片有没有拉伸、标题是不是结论句，脚本扫不出来，靠逐页看图或人来定。

## 规则从哪来

融合 5 个开源项目的规则、阈值与流程，v1.1 接入第 6 个（可选底层模板）：

| 来源 | 主要贡献 |
|---|---|
| [power-design](https://github.com/ItsssssJack/power-design) | 20 条带数值阈值的幻灯片设计原则 |
| [huashu-design](https://github.com/alchaincyf/huashu-design) | "让人认不出是 AI 做的"标准、三方向门、AI slop 清单、打磨环 |
| [ppt-master](https://github.com/hugohe3/ppt-master) | PPTX 工程纪律、可编辑性、字体可移植、渲染评审 |
| [dsh-guizang-design](https://github.com/op7418/dsh-guizang-design) | 电子杂志风 / 瑞士国际主义两套风格哲学与 9 套主题色 |
| [lieflat-less-ai-tone](https://github.com/larashero3-dotcom/lieflat-less-ai-tone) | 基于 520 万字语料实测的文案规则、语义层判据、X 级永不改清单 |
| [GordenPPTSkill](https://github.com/GordenSun/GordenPPTSkill) | 21 套中文成品模板 → 可选底层版式库（脚本 MIT；模板素材仅限个人学习研究，不随本仓库分发） |

逐条对应关系见 [FUSION.md](FUSION.md)。

## 许可证

原创文本与脚本采用 **MIT**。借鉴自第三方的规则保留其原许可：lieflat 的规则与统计数字来自 **CC BY-NC 4.0**（仅限个人 / 研究 / 非商业）；GordenPPTSkill 的模板素材版权属原模板作者、仅限非商业，本仓库不包含它们。商用前请自行取得授权。完整说明见 [NOTICE.md](NOTICE.md)。

## 参考

- 示例 deck：[docs/demo/README.md](docs/demo/README.md)
- 使用教程：[docs/usage.md](docs/usage.md)
- 安装教程：[docs/install.md](docs/install.md)
- 更新记录：[CHANGELOG.md](CHANGELOG.md)
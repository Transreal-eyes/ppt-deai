# ppt-deai · 给 AI 生成的 PPT 去 AI 味

一个可以直接装进 AI Agent 的开源 Skill：**让 AI 做 PPT 时就避开那股"AI 味"，或者把已经做歪的 PPT 体检、出报告、最小改写、复测。**

不是"换个好看模板"的皮肤工程。它管四层：

| 层 | 管什么 | 典型病灶 |
|---|---|---|
| **文案** | 这一页的话像不像人说的 | "不是…而是…"、提示语冒号、强凑三段式、同义重命名、空话大词、"感谢聆听" |
| **版式** | 像不像默认模板 | 紫蓝渐变、圆角卡片＋左彩条、emoji 标题、多 accent 色、没有留白、字号失控 |
| **叙事** | 有没有"每页一个观点" | 名词短语标题、要点堆砌、目录页＋感谢页、数据页三件套 |
| **交付** | 是不是"假 PPT" | 整页截图、文字不可编辑、字体缺失跑版、没渲染就交付 |

## 为什么值得用

- **规则是带数字的**，不是"要简洁大气"：留白 ≥40%、每页 ≤4 档字号、一页视觉块 3–5、data-ink ≥80%、正文对比度 ≥4.5:1、全 deck 一个 accent。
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

详细步骤见 **[下载与安装教程](docs/install.md)**，用法见 **[使用教程](docs/usage.md)**。

## 体检脚本

```bash
# Markdown 报告（默认）
python scripts/audit.py 我的汇报.pptx

# 存档 JSON，改前/改后对比用
python scripts/audit.py 我的汇报.pptx --json > audit-before.json

# 导出逐页文本，方便逐页改写
python scripts/audit.py 我的汇报.pptx --dump-text > slides-text.md

# 也支持 HTML deck / Markdown 大纲
python scripts/audit.py deck.html
python scripts/audit.py outline.md
```

只用 Python 标准库（3.8+），不需要 `python-pptx`。输出示例：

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
├── SKILL.md                    # 主入口：G 生成 / F 修复 两条工作流 + 15 条速查
├── docs/
│   ├── install.md              # 下载与安装教程
│   └── usage.md                # 使用教程（含完整示例）
├── references/
│   ├── design-principles.md    # 20+ 条带数字的幻灯片硬规则
│   ├── style-systems.md        # 4 套风格系统 + 9 套主题色
│   ├── anti-slop.md            # 视觉层 AI 味症状表与处方
│   ├── copy-deai.md            # 文案层规则 + X 级禁改清单
│   ├── pptx-delivery.md        # PPTX 可编辑性与交付纪律
│   └── audit-checklist.md      # 红/黄/提示三级终检清单
├── scripts/audit.py            # 零依赖体检脚本
├── templates/design-system.md  # 设计系统模板
├── FUSION.md                   # 融合地图：每个来源贡献了什么
└── NOTICE.md                   # 来源、许可证、致谢
```

## 两条工作流

**G · 生成**：看料（不编造）→ 定叙事（行动式标题、一页一观点）→ 三方向门（3 个跨家族方向让用户选）→ 写 `design-system.md` → 逐页做 → 打磨环（渲染→看→改，≥2 轮）→ 跑 audit ＋ 终检清单。

**F · 修复**：跑 audit 存 JSON → 出改前报告并**停下等用户回复** → 最小改写（文案→版式→叙事）→ 复测出前后对比。

四条改写铁律：**最小改动、信息守恒、不制造参差、结构不动**。

## 规则从哪来

融合 5 个开源项目的规则、阈值与流程，重写为一份可执行的 skill：

| 来源 | 主要贡献 |
|---|---|
| [power-design](https://github.com/ItsssssJack/power-design) | 20 条带数值阈值的幻灯片设计原则 |
| [huashu-design](https://github.com/alchaincyf/huashu-design) | "让人认不出是 AI 做的"标准、三方向门、AI slop 清单、打磨环 |
| [ppt-master](https://github.com/hugohe3/ppt-master) | PPTX 工程纪律、可编辑性、字体可移植、渲染评审 |
| [dsh-guizang-design](https://github.com/op7418/dsh-guizang-design) | 电子杂志风 / 瑞士国际主义两套风格哲学与 9 套主题色 |
| [lieflat-less-ai-tone](https://github.com/larashero3-dotcom/lieflat-less-ai-tone) | 基于 520 万字语料实测的文案规则、语义层判据、X 级永不改清单 |

逐条对应关系见 [FUSION.md](FUSION.md)。

## 许可证

原创文本与脚本采用 **MIT**。借鉴自第三方的规则保留其原许可，其中 lieflat 的规则与统计数字来自 **CC BY-NC 4.0**，仅限个人 / 研究 / 非商业使用——商用前请自行取得授权。完整说明见 [NOTICE.md](NOTICE.md)。

## 参考

- 使用教程：[docs/usage.md](docs/usage.md)
- 安装教程：[docs/install.md](docs/install.md)
- 更新记录：[CHANGELOG.md](CHANGELOG.md)
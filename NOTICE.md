# 来源、许可与致谢

本 skill 是由五个开源项目融合改写而成的合成作品：规则思想、阈值、流程来自下列仓库，文本与脚本为本次重新撰写。
v1.1 起另有一个**可选底层模板底座**（GordenPPTSkill，不随本仓库分发）；v1.2 起补入实拍 / 图库配图规范，并收入一份示例 deck（`docs/demo/`）；v1.3 起新增程序化背景底纹生成（`scripts/bg.py`，原创）与背景规则。

| 来源仓库 | 作者 | 许可证 | 借鉴了什么 |
|---|---|---|---|
| [ItsssssJack/power-design](https://github.com/ItsssssJack/power-design) | Jack Roberts | MIT | 20 条带数值阈值的幻灯片设计原则、品牌 DNA、pre-emit checklist |
| [alchaincyf/huashu-design](https://github.com/alchaincyf/huashu-design) | 花叔（alchaincyf） | MIT | "让人认不出是 AI 做的"标准、三方向门、素材先行、AI slop 清单、内容诚实准则、打磨环、Gate 文件、Scale 规范 |
| [hugohe3/ppt-master](https://github.com/hugohe3/ppt-master) | Hugo He | MIT | PPTX 工程纪律、可编辑性/字体可移植/分组与渲染评审、沟通契约与三方向策略 |
| [op7418/dsh-guizang-design](https://github.com/op7418/dsh-guizang-design) | 歸藏（op7418） | AGPL-3.0 | 电子杂志风 / 瑞士国际主义两套风格哲学与 9 套主题色预设；humanizer-zh 的中文病灶分类思路（**仅借鉴思想，未复制原文**） |
| [larashero3-dotcom/lieflat-less-ai-tone](https://github.com/larashero3-dotcom/lieflat-less-ai-tone) | shiujan | CC BY-NC 4.0 | 基于 520 万字语料的两轮实测规则：翻案腔、提示语冒号、起手式、翻译腔、顿号罗列、相邻句同构、破折号指纹、语义层四条、X 级永不改清单、改写六原则 |
| [GordenSun/GordenPPTSkill](https://github.com/GordenSun/GordenPPTSkill) | GordenSun | 脚本与元数据 MIT；模板素材为第三方作者版权，仅限个人学习研究、非商业 | **可选底层模板底座**（v1.1）：`scripts/gorden.py` 在本机按需从原仓库拉取 21 套中文模板，调用其 `build_pptx.py`；`references/template-packs.md` 写了选模板与去味的接法。**本仓库不包含、不再分发任何 Gorden 模板文件** |

## 许可说明

- 本 skill 的原创文本与 `scripts/audit.py`、`scripts/fonts.py`、`scripts/art.py`、`scripts/bg.py`、`scripts/gorden.py` 采用 MIT License（见 `LICENSE`）。`bg.py` 为原创纯标准库实现，生成的纸纹 / 网点 / 网格 / 淡彩底纹无第三方版权，可随项目自由使用。
- 从 `lieflat-less-ai-tone` 借鉴的规则与统计数字来自 CC BY-NC 4.0 作品：**仅限个人、研究、非商业用途**；商用前请自行联系原作者取得授权（<https://lieflat.work>）。
- 从 `dsh-guizang-design` 借鉴的是设计思想与色板数据（色值本身不受版权保护），未复制其 AGPL 代码或文本；如需再分发本 skill，请保留本 NOTICE。
- 统计数字（3.4×、3.8× 等）出自 lieflat 的两轮实测语料，是研究参照，不是对某篇文本的作者身份判定。
- **GordenPPTSkill 的模板**：`templates/<slug>/template.pptx` 与 `preview.png` 的版权属于原模板作者（来源为公开模板分享渠道），仅限个人学习研究、禁止商用；GordenPPTSkill 的维护者不持有其商业授权。ppt-deai 只在用户本机运行 `scripts/gorden.py fetch` 时从原仓库下载，不在本仓库或任何 release 附件里打包它们。商用前请自行联系原作者授权。
- `assets/font-pairings.json` 只记录字体名称与公开下载地址，不包含任何字体文件。各字体的授权以字体官方页面为准（OFL-1.1 / 系统自带 / 各自免费商用声明）。
- `docs/demo/` 示例 deck 的两张实拍来自 Pexels（Brett Sayles #3724811、Lisa Fotios #1942489），遵循 Pexels License（免费可商用、可修改；已在图注 / 页脚署名），详见 `docs/demo/SOURCES.md`；两张 riso 插画为 AI 生成，背景纸纹 / 网点由 `scripts/bg.py` 程序化生成（自有，无第三方素材），其余文案与版式为原创，随本仓库 MIT。

## 修改记录

- v1.3.0（2026-12-17）：新增 `scripts/bg.py`（背景底纹：paper / halftone / grid / wash，纯标准库）；`references/visuals.md` 新增 §2b 背景底纹并同步 style-systems / design-principles / anti-slop / design-system 模板；`scripts/art.py` `--slide` 支持 `all` / 列表；`scripts/audit.py` 识别 `bg` 前缀背景图不计入内容图片；示例 deck 全 deck 铺纸纹并更新过程文档。
- v1.2.1（2026-12-17）：示例 deck 去掉 P3 / P9 两张 AI 图下的配文并同步过程文档；脚本未改。
- v1.2.0（2026-12-17）：`references/visuals.md` 补实拍 / 图库配图流程（取材、统一调色、署名、分表台账）；新增示例 deck `docs/demo/`（10 页，2 张 Pexels 实拍 + 2 张 AI riso 插画 + 1 张原生图表，audit 100/100）；更新 `SKILL.md` / `README.md` 与 `/docs/usage.md`。脚本未改。
- v1.1.0（2026-12-16）：新增字体配对库（12 套，`references/typography.md` + `scripts/fonts.py`）、配图系统（`references/visuals.md` + `scripts/art.py`）、GordenPPTSkill 底层模板桥接（`references/template-packs.md` + `scripts/gorden.py`）。
- v1.0.0（2026-12-15）：首次融合五个仓库，加入零依赖审计脚本 `scripts/audit.py` 与设计系统模板。
# 来源、许可与致谢

本 skill 是由五个开源项目融合改写而成的合成作品：规则思想、阈值、流程来自下列仓库，文本与脚本为本次重新撰写。

| 来源仓库 | 作者 | 许可证 | 借鉴了什么 |
|---|---|---|---|
| [ItsssssJack/power-design](https://github.com/ItsssssJack/power-design) | Jack Roberts | MIT | 20 条带数值阈值的幻灯片设计原则、品牌 DNA、pre-emit checklist |
| [alchaincyf/huashu-design](https://github.com/alchaincyf/huashu-design) | 花叔（alchaincyf） | MIT | "让人认不出是 AI 做的"标准、三方向门、素材先行、AI slop 清单、内容诚实准则、打磨环、Gate 文件、Scale 规范 |
| [hugohe3/ppt-master](https://github.com/hugohe3/ppt-master) | Hugo He | MIT | PPTX 工程纪律、可编辑性/字体可移植/分组与渲染评审、沟通契约与三方向策略 |
| [op7418/dsh-guizang-design](https://github.com/op7418/dsh-guizang-design) | 歸藏（op7418） | AGPL-3.0 | 电子杂志风 / 瑞士国际主义两套风格哲学与 9 套主题色预设；humanizer-zh 的中文病灶分类思路（**仅借鉴思想，未复制原文**） |
| [larashero3-dotcom/lieflat-less-ai-tone](https://github.com/larashero3-dotcom/lieflat-less-ai-tone) | shiujan | CC BY-NC 4.0 | 基于 520 万字语料的两轮实测规则：翻案腔、提示语冒号、起手式、翻译腔、顿号罗列、相邻句同构、破折号指纹、语义层四条、X 级永不改清单、改写六原则 |

## 许可说明

- 本 skill 的原创文本与 `scripts/audit.py` 采用 MIT License（见 `LICENSE`）。
- 从 `lieflat-less-ai-tone` 借鉴的规则与统计数字来自 CC BY-NC 4.0 作品：**仅限个人、研究、非商业用途**；商用前请自行联系原作者取得授权（<https://lieflat.work>）。
- 从 `dsh-guizang-design` 借鉴的是设计思想与色板数据（色值本身不受版权保护），未复制其 AGPL 代码或文本；如需再分发本 skill，请保留本 NOTICE。
- 统计数字（3.4×、3.8× 等）出自 lieflat 的两轮实测语料，是研究参照，不是对某篇文本的作者身份判定。

## 修改记录

- v1.0.0（2026-12-15）：首次融合五个仓库，加入零依赖审计脚本 `scripts/audit.py` 与设计系统模板。
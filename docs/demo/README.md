# 示例 deck · 《ppt-deai 项目介绍》

这份 PPT 本身就是用本 skill 的 **G · 生成** 工作流做出来的：共 10 页，13.333 × 7.5 in（16:9），走过 6 轮「渲染 → 逐页看图 → 改 → 重建 → 体检」。

![封面](preview-cover.png)

## 文件

| 文件 | 是什么 |
|---|---|
| [`ppt-deai-intro.pptx`](ppt-deai-intro.pptx) | 成品（原生可编辑：全部文本为真文本框，图表为原生条形图；约 0.99 MB） |
| [`preview-cover.png`](preview-cover.png) | 封面渲染图（1600×900） |
| [`design-system.md`](design-system.md) | 动工前写下的设计系统：瑞士国际主义、色彩 token、`editorial-song` 字体配对、图位表 |
| [`SOURCES.md`](SOURCES.md) | 素材台账：2 张 Pexels 实拍 + 2 张 AI 生成 riso 插画，逐张记作者、链接、许可、处理 |
| [`polish-log.md`](polish-log.md) | 6 轮打磨日志：每轮「最伤的三处」与改法 |

## 体检单（交付版）

- `scripts/audit.py`：**100 / 100**，🔴 0 ／ 🟡 0 ／ ⚪ 0
- 页面 10 ｜ 图片 4 ｜ 原生图表 1 ｜ 纯文字页 50%
- 字体 3 家族（Noto Serif SC / Noto Sans SC / Consolas）本机全装 ✓；全 deck 5 档字号，单页 ≤4 档
- 单页最多 7 段；字数 1795

## 这份示例演示了什么

1. **字体有声音**：`editorial-song` 配对——宋体做标题与判断、黑体做事实正文、等宽做命令与文件。
2. **配图分来源**：真实物件 / 人手用 Pexels 实拍（P1 印刷纸卷、P10 手捏印相），抽象概念（四层、五源）用 AI riso 插画；实拍统一走低饱和暖调（去环境色、降饱和 0.55、暖白平衡、色阶压到 20–244），和纸色 / 朱红用同一套色温。
3. **来源诚实**：P10 图注写「实拍图：… Pexels / Lisa Fotios」，P1 页脚写「封面图 Pexels / Brett Sayles」；P3 / P9 两张 AI 图下不放配文（AI 生成登记在 `SOURCES.md` 与 `alt` 文本里）；不拿 AI 图冒充照片。
4. **数据走原生**：P5 的 6 条倍率是内嵌数据表的原生条形图，不是截图。
5. **打磨环真的跑**：`polish-log.md` 里每轮都是先渲染看图再改——压线、折行、孤字、段数超线都在里面。

## 许可

- 两张实拍来自 Pexels，遵循 [Pexels License](https://www.pexels.com/license/)（免费可商用、可修改；本示例已署名，不得原样转售或暗示人物 / 品牌背书）。
- 两张 riso 插画由 AI 生成（image_gen），随本仓库 MIT 许可。
- 其余文案与版式原创，MIT。
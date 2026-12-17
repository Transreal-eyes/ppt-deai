# 素材来源台账 · ppt-deai 项目介绍（v1.1）

> 图位、配额与压字纪律见 skill 的 `references/visuals.md`。本 deck 4 张配图 = **2 张 Pexels 实拍 + 2 张 AI 生成 riso 插画**；没有未授权素材、带水印商业图或人物背书暗示。

## 实拍 / 图库（Pexels License：免费可商用、可修改，无需署名；仍逐张署名）

| 页 | 图位 | 落位文件（嵌入 pptx） | 原图存档 | 原图尺寸 | 来源 / 作者 | 来源链接 | 许可 | 日期 | 处理 |
|---|---|---|---|---|---|---|---|---|---|
| P1 封面 | R（右栏满高，cover 裁切 ~2%） | `p01-paper-rolls.jpg`（665×1000） | `raw/pexels-3724811-brett-sayles.jpg`（CDN w=2000） | 3822×5745 | Pexels / **Brett Sayles**（photo 3724811） | https://www.pexels.com/photo/3724811/ | Pexels License | 上传 2020-02-12；取用 2026-12-17 | `treat_photos.py` 统一调色：绿色墙去饱和至近灰、整体降饱和 0.55、暖调白平衡（R×1.04 / B×0.90）、色阶黑点 20 白点 244；长边缩 1000px，JPEG q90 4:4:4；cover 裁切不拉伸。出处写在封面页脚「封面图 Pexels / Brett Sayles」 |
| P10 收束 | T（右上 3.22 in 方图） | `p10-hand-prints.jpg`（1000×1000） | `raw/pexels-1942489-lisa-fotios.jpg`（CDN w=2000） | 4000×5024 | Pexels / **Lisa Fotios**（photo 1942489） | https://www.pexels.com/photo/photo-of-person-holding-polaroid-1942489/ | Pexels License | 上传 2019-02-23；取用 2026-12-17 | `treat_photos.py` 同一套调色（同上）；1:1 裁切（纵向从 62% 处取，保住相纸顶部、手与朱红袖口）；JPEG q90 4:4:4。图注「实拍图：一只手捏着印相，底下散着一叠。Pexels / Lisa Fotios」 |

- 为什么是这两张：纸卷 =「印刷/纸」这个题材最直接的实拍物证（承担气质，不是摆拍商务图）；手与印相 = 收束句「每个决定从内容里长出来」的人手痕迹，红袖口恰好接住全 deck 的朱红 accent。
- 许可边界：Pexels License 允许免费使用、修改与商用；不可原样转售 / 上传到其他图库，不可暗示图中人物或品牌为项目背书——本 deck 仅作说明性配图，不涉商用售卖。

## AI 生成（risograph 编辑插画）

| 页 | 图位 | 落位文件（嵌入 pptx） | 原图 | 尺寸（原图） | 来源 | 日期 | 提示词核心约束 |
|---|---|---|---|---|---|---|---|
| P3 四层 | T（右上 3.22 in 方图） | `p03-four-layers.jpg` | `p03-four-layers.png` | 1536×1536 | AI 生成（image_gen / seedream） | 2026-12-17 | risograph 丝网印刷质感；米白纸底 `#F7F5F0`；黑色油墨 `#111` 与朱红 `#C4342A` 双专色；颗粒、轻微错版、无渐变；四张边缘略不齐、彼此错位叠放的纸样叠成四层，一枚朱红色图钉从上往下钉穿四层，左侧与上方留白，无文字 |
| P9 来源账本 | T（右上 3.22 in 方图） | `p09-five-sources.jpg` | `p09-five-sources.png` | 1536×1536 | AI 生成（image_gen / seedream） | 2026-12-16 | 同上；五条纹路各异的墨线（粗实线、网点、细斜纹、灰排线、虚线）从左侧汇入右侧一个朱红方块，纸底留白，无文字 |

## 程序化背景底纹（`scripts/bg.py`，自有，无第三方素材）

| 铺在 | 文件（嵌入 pptx） | 类型 | 来源 / 生成脚本 | 许可 | 参数 / 处理 |
|---|---|---|---|---|---|
| P2–P9 正文页（P1/P10 也在其下打底） | `bg-paper.png`（1920×1080） | 程序化底纹（paper） | `scripts/bg.py make paper`（纯标准库，seed 7） | 自有（MIT） | `--paper F7F5F0 --ink 1A1A1A --accent C4342A --strength 1.0`；暖纸云斑 + 细颗粒 + 极淡纤维；均值几乎不变（±3% 明度）；`art.py add --slide all --box 0,0,13.333,7.5 --fit cover --back --name "bg-paper"` |
| P1 封面、P10 收束 | `bg-halftone.png`（1920×1080） | 程序化底纹（halftone） | `scripts/bg.py make halftone`（同上） | 自有（MIT） | 同上参数 + `--corner bl`；左下角渐隐印刷网点；先于纸纹落位（`--back` 后放的更靠底，网点浮在纸纹上）；`--name "bg-halftone"` |

- 底纹只做质感，不承担信息：对比度极低、同色系、不抢字；正文对比仍 ≥4.5:1。`bg` 前缀让 `audit.py` 把背景图记入独立 `bgs` 字段，不计入内容图片（图片 4 / 图表 1 / 纯文字页 50% 口径不变）。

## 统一与纪律

- 四张图统一在同一套「暖纸 `#F7F5F0` + 黑墨 + 朱红 `#C4342A`」色温里：两张实拍走低饱和暖调，两张 AI 图走 risograph 丝网印刷语汇；实拍承担真实物件 / 人手的气质，AI 图承担抽象概念（四层、五源）的隐喻，按 `references/visuals.md` §3 来源决策表分工。
- 来源明示：P3 / P9 页面上不放配文（AI 生成信息只写进本台账与 `alt` 文本），P10 caption 写「实拍图：… Pexels / Lisa Fotios」，P1 页脚写「封面图 Pexels / Brett Sayles」；不拿 AI 图冒充真实照片，也不把实拍照片标成 AI。
- 退役素材：`retired/p01-riso-hand-cover.png`、`retired/p10-riso-two-hands.png` 是第 3–4 轮 P1 / P10 用过的 AI 原图，已不嵌入 deck，留档备查。
- 落位用 `.jpg`：P3 / P9 由原图长边等比缩到 1000px，P1 / P10 由 `treat_photos.py` 从 `raw/` 生成，JPEG q90（sRGB、4:4:4）；原图（`*.png` / `raw/*.jpg`）留在 `assets/` 备查。
- 图在 PPTX 内为嵌入 + crop 裁切（不拉伸）；重建只跑 `pwsh -NoProfile -File make_deck.ps1`（调色 → 生成底纹 → build → 4 图落位 → hero 网点 + 全 deck 纸纹 → 体检）；只换 `assets/` 下的文件与 `treat_photos.py` / `bg.py` 参数即可。
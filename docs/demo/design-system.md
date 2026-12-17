# 设计系统 · ppt-deai 项目介绍

> 三方向门：已选方向 = B · 瑞士国际主义，记录见 `direction-approved.md`

## 1. 沟通契约

- 给谁看：用 AI 做 PPT 的人、做 Agent Skill 的开发者、第一次点进这个 GitHub 仓库的访客
- 要他们记住的一句话：**AI 味是默认值，ppt-deai 把每一层默认值换成带数字的规则。**
- 看完要做什么：clone 仓库，把 `ppt-deai/` 放进自己的 skills 目录，拿 `audit.py` 给手上一份 PPT 跑一遍
- 阅读模式：演讲版（presenter）——每页一个观点、字少、主角突出
- 页数：10（约 10–12 分钟；hero 页 2 张：封面、P4 Data Hero）

## 2. 风格系统

- 系统：B · 瑞士国际主义（swiss）
- 风格锚点：Massimo Vignelli 的纽约地铁标识 / Müller-Brockmann 的网格 / 项目自家 README 横幅
- 为什么是它：项目横幅已经是这套视觉；内容以阈值数字、命令行输出、目录树为主，正好是网格与字号对比的题材

## 3. 色彩 token

| 角色 | 值 | 说明 |
|---|---|---|
| 底色 background | `#F7F5F0` | 项目横幅的纸色（不是 #F4F1EA 暖奶油） |
| 主文字 ink | `#000000` | 对底色 19.3:1 |
| 次文字 muted | `#6B675E` | 对底色 5.17:1；标签、脚注、次要说明 |
| 分割线 line | `#CBC6BA` | 只用于 hairline 与图表灰条（非文字，1.56:1） |
| accent（全 deck 唯一） | `#C4342A` | 项目横幅的朱红；对底色 4.98:1 |
| 反白字（黑底/红底上的字） | `#F7F5F0` | 终端面板文字；对黑 19.3:1 |

- 配色比例：60 纸色 / 30 墨色 / 10 朱红
- 禁止色：紫蓝渐变、Claude 橙、#111 假黑、任何第二 accent
- 对比度实测：ink 19.27、muted 5.17、accent 4.98、纸色 on 黑 19.27、white on accent 5.42
- 背景底纹（v1.3）：全 deck 不铺纯白 / 纯纸色平底，统一由 `scripts/bg.py` 生成 1920×1080 低对比底纹铺在最底层（`art.py add --slide all --back --name bg-…`）。共享 token 仍为 paper `#F7F5F0` / ink `#1A1A1A` / accent `#C4342A`：
  - 正文页（P2–P9）：`paper` 样式，strength 1.0（暖纸云斑 + 细颗粒 + 极淡纤维；均值几乎不变，起伏约 ±3% 明度）
  - hero 页（P1 封面 / P10 收束）：`halftone` 样式，`--corner bl`，strength 1.0（左下角渐隐的印刷网点，呼应印刷 / 纸题材，避开文字最密的右侧）
  - 叠放顺序：先铺 P1/P10 的 `bg-halftone`，再铺全 deck 的 `bg-paper`（`--back` 后放的更靠底，网点浮在纸纹上）；内容图与文字都在它们之上
  - 对比度复核：paper 底纹最深约 `#E3`（227）、halftone 网点最深约 `#CB`（203），对 ink 黑仍 >12:1、对 16pt 正文 >9:1，正文对比 ≥4.5:1 不破

## 4. 字体与字号阶梯（v1.1 · 配对 `editorial-song`）

字体配对取自 skill 的 `assets/font-pairings.json`：`display = Noto Serif SC`、`body = Noto Sans SC`、`mono = Consolas`，三个 typeface，中英文各自同族（英文也用衬线 / 黑体，不混搭）。

| 角色 | 字体 | 字号 (PPT pt) | 字重 | 行高 |
|---|---|---|---|---|
| 封面主字 / Data Hero | Noto Serif SC | 96 | Bold | 1.0 |
| 页面主标题 / 封面副标 | Noto Serif SC | 40 | Bold | 1.15 |
| 导语 / 层名 / 列头 / 收束句 | Noto Serif SC | 26 | Bold 或 Regular | 1.25 |
| 正文 / 列表 / 表格 / 图注 | Noto Sans SC | 16（图注 12） | Regular | 1.45 |
| 标签 / 页脚 / 序号 / 许可 | Noto Sans SC | 12 | Regular | 1.3 |
| 代码 / 命令行 / 目录树 | Consolas | 16 | Regular | 1.4 |

- 整份 deck 只用以上 **5 档**字号（96 / 40 / 26 / 16 / 12），单页最多 4 档
- 对比逻辑：**宋体做「标题与判断」，黑体做「事实与正文」，等宽做「命令与文件」**——读者不看颜色也能分清层级
- 字体可移植：Noto Serif SC / Noto Sans SC 为开源字体（SIL OFL），Consolas 为 Windows 自带；换机前先跑 `python scripts/fonts.py check <deck>`
- 页面标题里有数字、英文时沿用同一衬线体（由 `set_latin_ea` 把 latin 与 ea 都写成同一族）

## 5. 网格与间距

- 画布：13.333 × 7.5 in（960 × 540 pt，16:9）
- 页边距：左右各 0.667 in（5%）；上 0.5；下 0.38（页脚底边）
- 栅格：12 列，列距 1.0 in，栏宽 0.875 in，栏间距 0.125 in
- 间距只用：8 / 16 / 24 / 32 / 48 / 64 / 96 pt（0.11 / 0.22 / 0.33 / 0.44 / 0.67 / 0.89 / 1.33 in）
- 页眉：页标题 40pt 于 (0.667, 0.50)；其下 1.42 in 处一条 12 in 全宽 hairline（0.012 in 高）
- 页脚：左 `github.com/Transreal-eyes/ppt-deai` 或 `v1.1.0 / MIT` 12pt muted（P1 页脚追加封面图出处「封面图 Pexels / Brett Sayles」）；右页码 `02` 12pt muted；y = 6.9（第 6 轮起 P9 恢复页脚 `09`，与其他页一致）

## 6. 节奏与版式母题

- 节奏：普通页（P2–P3）→ hero 数据页（P4）→ 普通页（P5–P9）→ 收束（P10）。封面与 P4 是大留白页
- 每类叙事角色用哪种版式：
- 封面（P1）：左文（96pt 宋体主字 + 40pt 副标 + 朱红短线 + 26pt 引语）右图（R 位满高实拍主视觉：印刷纸卷，Pexels / Brett Sayles），左文占 7.4 in
- 定调 / 问题（P2）：左 96pt 一个词 + 右四条「默认值 改成 人做的选择」对照账本（默认 muted，改成 accent，选择 ink 粗体）
- 主体（P3）：四行账本（左栏宽 8.45 in，层名 26pt + 一句 16pt，每行一条 hairline）+ 右上 T 位方图 + 图注
- 主体（P4）：Data Hero（40%）+ 右四条阈值
- 主体（P5）：原生条形图（6 条，首条 accent 其余灰）+ 右侧永不改清单
- 主体（P6）：黑底终端面板（等宽）+ 右侧三条事实
- 主体（P7）：双栏（G 7 步 / F 4 步）+ 底部四条铁律
- 主体（P8）：左目录树（等宽）+ 右四条文件说明（九篇手册逐项点名）
- 主体（P9）：五行来源账本（右栏宽 8.35 in）+ 右上 T 位方图 + 图注
- 收束（P10）：三条命令（等宽）+ 一句主张 + 右上 T 位方图（实拍：手捏印相，Pexels / Lisa Fotios）+ 图注
- 重复母题：**只有一条**——标题下的全宽 hairline；每页同一位置
- 每页版式都不同；没有一页是"大标题 + 三卡片"

## 7. 图像与素材

| 页 | 主角素材 | 来源 | 状态 |
|---|---|---|---|
| P1 | R 位满高实拍 `p01-paper-rolls.jpg`（印刷纸卷，暖调） | Pexels / Brett Sayles，`assets/SOURCES.md` | 已落位 |
| P3 | T 位方图 `p03-four-layers.jpg`（四层纸样与朱红图钉） | AI 生成，`assets/SOURCES.md` | 已落位 |
| P4 | 数字 40%（96pt 宋体，排版即视觉锚点） | 项目规则原文 | 已取 |
| P5 | 原生条形图（6 条倍率） | `copy-deai.md` 实测倍率，内嵌数据表 | 已取 |
| P6 | 终端输出（原样文本，界面式图示） | `audit.py` 对 `季度汇报.pptx` 的真实输出格式 | 已取 |
| P8 | 目录树（原样文本） | 仓库文件树 | 已取 |
| P9 | T 位方图 `p09-five-sources.jpg`（五源合流） | AI 生成，`assets/SOURCES.md` | 已落位 |
| P10 | T 位方图 `p10-hand-prints.jpg`（手捏印相，红袖口） | Pexels / Lisa Fotios，`assets/SOURCES.md` | 已落位 |

- 图风：**混合媒介，同一套色温**——2 张 Pexels 实拍（低饱和暖调：纸卷、手与印相）+ 2 张 risograph 编辑插画（暖纸 `#F7F5F0` + 黑墨 + 朱红专色，颗粒与轻微错版）；按 `visuals.md` §3 来源决策表分工：真实物件 / 人手用实拍，抽象概念（四层、五源）用 AI 图；都只做气质与隐喻，不承载数据
- 背景底纹（`scripts/bg.py`，v1.3 第 7 轮加）：正文页 `bg-paper.png`（1920×1080，paper `#F7F5F0` / ink `#1A1A1A` / accent `#C4342A`，strength 1.0）；P1 / P10 `bg-halftone.png`（`--corner bl`，左下角渐隐网点）；`bg` 命名的背景图由 `audit.py` 单独计数，不计入内容图片，因此图片 4 / 图表 1 / 纯文字页 50% 的口径不变
- 配额自检（`references/visuals.md`）：≥8 页 deck 主视觉 ≥1 ✓；视觉锚点页 = P1 图 / P3 图 / P4 大字 / P5 图表 / P9 图 / P10 图 → 60% ✓；纯文字页 50%（audit 口径，≤70%）✓；连续纯文字 ≤2 页 ✓（P6–P8 中 P6 为终端面板图示，P7–P8 两页）
- 图位：P1 `8.45,0,4.883,7.5`（R 窄版）；P3/P9/P10 `9.45,1.95,3.22,3.22`（T 位）；全部 `fit=cover` 用 crop 裁切、不拉伸；每图配 `alt` 文本，P3 / P9 图下不放配文，P10 caption 写「实拍图：… Pexels / Lisa Fotios」，P1 页脚写「封面图 Pexels / Brett Sayles」
- 实拍统一处理：`treat_photos.py`（原图在 `assets/raw/`）——绿色色相单独去饱和、整体降饱和 0.55、暖调白平衡、色阶黑 20 白 244；不双色调海报化，仍是实拍照片
- 嵌入图用 `.jpg`（长边 1000px、q90）：`p01-paper-rolls.jpg`、`p10-hand-prints.jpg` 由 `treat_photos.py` 生成；`p03 / p09` 原图 `.png` 留在 `assets/` 备查；退役的旧 P1/P10 AI 原图在 `assets/retired/`；deck 约 1.0 MB
- 没有使用截图：所有文本都是真文本框，可编辑
- 本 deck 的"真图"补充：命令行输出、目录树、实测数字仍是事实锚点；两张实拍负责封面与收束的气质，两张 AI 图只负责四层 / 五源的概念位

## 9. 外观账本（防撞车）

- 上一个项目用的外观家族：无（首次使用本 skill）
- 本项目主动避开的家族：暖奶油底 + 衬线 + 陶土橙（2026 默认）、深底单点缀、SaaS 卡片套件
- 备注：纸色 `#F7F5F0` 与朱红 accent 来自项目横幅，属于项目自有资产，不是模型默认色
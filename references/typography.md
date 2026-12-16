# 字体系统：别再全 deck 一个黑体走天下

**人机感的第一来源是字体只有一个声音。** 整份 deck 如果只有"微软雅黑 + 默认等线 + 系统西文"这一层，
标题和正文同一个嗓子，页面就长得像 Office 默认输出。人做的 deck 至少有 **两种声音**：
一个 display（标题、大字、封面）负责态度，一个 body（正文、表格、注释）负责清楚，
再加上 mono 负责代码、命令、目录树和数据标签。

## 1. 三条硬规矩

1. **一个 deck 最多 3 个字体家族**（按 `a:latin` / `a:ea` 实际写的 typeface 计，含中文与西文）：
   display（1 个中文 + 1 个西文，可同族）＋ body（可与 display 共用）＋ mono（可选）。
   目标是 ≤3；第 4 个开始 `audit.py` 的 L02 会亮黄灯。
2. **display 与 body 必须不是同一个声音**：衬线 / 无衬线、粗黑 / 细黑、宋 / 楷 / 姚 / 圆，
   选一个差别能被一眼看出来的组合。只有 mono 可以与 body 同族。
3. **字必须装在目标机器上**。交付 .pptx 之前，用 `python scripts/fonts.py check deck.pptx` 扫一遍：
   缺哪个字，要么换同气质的本机字体，要么在交付说明里附安装指引（§4）。

## 2. 十二套现成配对（`assets/font-pairings.json`）

`python scripts/fonts.py list` 随时可查；`python scripts/fonts.py plan <id>` 打印可直接粘进
`design-system.md` 的 token。全部只用 Windows / 中文 Office 预装字体，或 OFL 免费开源字体。

| id | 名称 | 标题字（中文 / 西文） | 正文字（中文 / 西文） | 等宽 | 适合 |
|---|---|---|---|---|---|
| `editorial-song` | 杂志宋 | Noto Serif SC / Georgia | Noto Sans SC / Segoe UI | Consolas | 人文、出版、深度报道、品牌故事（A） |
| `stzhong-paper` | 老报刊中宋 | 华文中宋 / Palatino Linotype | Noto Sans SC / Segoe UI | Consolas | 正式、公文、年度报告、研究院（A / C） |
| `yaoti-weekly` | 姚体副刊 | 方正姚体 / Georgia | Noto Sans SC / Segoe UI | Consolas | 文化、评论、专题、非虚构（A） |
| `kaiti-notes` | 手记楷 | 楷体 / Palatino Linotype | Noto Sans SC / Segoe UI | Consolas | 人文、教育、手记、书信体（A） |
| `swiss-din` | 瑞士 DIN | Noto Sans SC / Bahnschrift | Noto Sans SC / Bahnschrift | Consolas | 科技、工程、设计、年度总结（B） |
| `keynote-hei` | 发布会黑 | HarmonyOS Sans SC / Segoe UI Black | Noto Sans SC / Segoe UI | Consolas | 发布会、产品、大屏、年轻（B） |
| `consulting-bold` | 咨询报告 | Noto Sans SC / Segoe UI Semibold | Noto Sans SC / Segoe UI | Consolas | 高管汇报、战略、投融资（C） |
| `academic-cambria` | 学术衬线 | Noto Serif SC / Cambria | Noto Sans SC / Segoe UI | Consolas | 开题答辩、组会、论文（D） |
| `retro-cooper` | 复古招贴 | Noto Serif SC / Cooper Black | Noto Sans SC / Segoe UI | Consolas | 活动、消费品牌、招贴（A） |
| `mono-tech` | 等宽终端 | Noto Sans SC / Consolas | Noto Sans SC / Segoe UI | Consolas | 开发者、命令行、数据、极客（B） |
| `dengxian-min` | 等线极简 | 等线 / Gill Sans MT | 等线 / Segoe UI | Consolas | 极简商务总结、培训、内部汇报（C） |
| `humanist-gill` | 人文无衬线 | Noto Sans SC / Gill Sans MT | Noto Sans SC / Segoe UI | Consolas | 通用说明、培训课件、团队分享（A / D） |

选法：先由风格系统（A 杂志 / B 瑞士 / C 咨询 / D 学术）圈定 `styles` 命中的 2–3 个 pairing，
再按题材气质定 1 个。**和三方向门绑在一起**：每张方向卡必须写明自己的字体配对 id（或自选配对 + 理由）。

要给"手写感 / 海报感 / 更狠的衬线"时，再装下面这些 OFL 或免费商用字体（`python scripts/fonts.py sources` 有链接）：

| 字体 | 适合 | 许可 |
|---|---|---|
| 霞鹜文楷 LXGW WenKai | 人文正文、手记感正文 | OFL-1.1 |
| 得意黑 Smiley Sans | 大标题、海报、运动感 | OFL-1.1 |
| 思源宋体 / 思源黑体 Source Han | 替代 Noto（同一套字，跨平台） | OFL-1.1 |
| Playfair Display / Bodoni Moda | 西文衬线大标题 | OFL-1.1 |
| JetBrains Mono / IBM Plex Mono | 代码与数据标签 | OFL-1.1 |
| MiSans / 阿里巴巴普惠体 / OPPO Sans | 现代中文无衬线 | 各自免费商用声明 |
| 阿里妈妈东方大楷 | 中文大标题、楷体海报 | 阿里免费商用 |

## 3. 字号阶梯与角色

全 deck 共用一条 5 档阶梯（≤6）：

| 角色 | 用哪个字 | 字号 | 写法 |
|---|---|---|---|
| 封面主字 / Data Hero | display | 96pt | 粗，行高 1.0–1.1 |
| 页标题 | display | 40pt | 粗；一页只出现一次 |
| 导语 / 列头 / 收束句 | display 或 body 粗 | 26pt | 行高 1.2–1.3 |
| 正文 / 列表 / 表格 | body | 16pt | 行高 1.4–1.5（PowerPoint 倍数 1.15–1.3）|
| 标签 / 页脚 / 注释 | body 或 mono | 12pt | muted 色 |

- **数字和西文别用中文黑体的拉丁部分**：设 `a:latin` 为西文字体、`a:ea` 为中文，两边各管各的。
- **等宽只用在它就是内容的地方**：命令行、代码、目录树、文件名、版本号、数据表的数字列。不要整页等宽。
- **大数字用 display 字体**；Data Hero 与正文比例 ≥8:1。
- 强调优先换字重或换字体（display 粗），不是换第三个字号。

### 在 python-pptx 里怎么设（中西分家）

```python
from pptx.oxml.ns import qn
from pptx.oxml import parse_xml

def set_latin_ea(run, latin="Bahnschrift", ea="微软雅黑"):
    run.font.name = latin                     # 写入 a:latin
    rPr = run._r.get_or_add_rPr()
    if rPr.find(qn("a:ea")) is None:
        ea_el = parse_xml('<a:ea xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" typeface="%s"/>' % ea)
        rPr.append(ea_el)                     # 选好顺序：latn 之后
```

（HTML deck 里就是 CSS `font-family: "Noto Serif SC", Georgia, serif;`；display 与 body 各自一个 class。）

## 4. 装字与可移植

- **Windows 预装就能用的**：微软雅黑、等线、华文中宋、华文宋体 / 楷体 / 细黑、方正姚体 / 舒体、楷体、黑体、仿宋、宋体；
  西文 Georgia、Palatino Linotype、Cambria、Constantia、Rockwell、Gill Sans MT、Bahnschrift、Segoe UI 系列、Consolas、Cooper Black。
- **本机没装的字体**（例如在 Mac 上做 deck 却选了华文中宋）：
  1. `python scripts/fonts.py check deck.pptx` 会列出来；
  2. 换同气质本机字体（对照 §2 的 `portable` 列）；或
  3. 在项目里放 `fonts/README.md`，写给接收方的一行安装命令，并在正文里说明。
- Windows 装字体（当前用户，无需管理员）：

```powershell
$dir = "$env:LOCALAPPDATA\Microsoft\Windows\Fonts"
New-Item -ItemType Directory -Force $dir | Out-Null
Copy-Item .\LXGWWenKai-Regular.ttf $dir
New-ItemProperty -Path "HKCU:\Software\Microsoft\Windows NT\CurrentVersion\Fonts" `
  -Name "LXGW WenKai Regular (TrueType)" -Value "$dir\LXGWWenKai-Regular.ttf" -PropertyType String -Force
```

- macOS：把 `.ttf/.otf` 放进 `~/Library/Fonts`；Linux：`~/.local/share/fonts` 后 `fc-cache -f`。
- PowerPoint 的"嵌入字体"（文件 → 选项 → 保存 → 将字体嵌入文件）能带走字形，但 **python-pptx 无法程序化嵌入**；
  所以默认走"目标机预装 + 备选回退"路线。写进 pptx 的字体名不存在时，PowerPoint 会用回退字体替换，版面会跑。
- 交付前最后一步：`python scripts/fonts.py check <最终.pptx>`，确认 `✗` 数量为 0 或已有安装说明。

## 5. 字体反模式（一眼人机 / 一眼土）

- 整份 deck 只有 1 个字体家族（哪怕字重很多）——audit L02 不报，但读起来只有一个声音。
- 用 Calibri / 等线 Light / Arial / 默认宋体的"无设计版式"。
- Inter、Roboto、Space Grotesk、Fraunces 当默认答案（不是说它们丑，是大家都用）。
- 把中文黑体的拉丁字母直接当西文显示（字距、比例都不对）。
- 微软雅黑加粗再描边 / 阴影 / 渐变，或者 WordArt 立体字。
- 每页换一个标题字体；或花体字做正文。
- 用 9pt / 10pt 小字塞满页脚——低于 12pt 的正文在投影上就是不可读。

## 6. 速查流程

1. 选风格系统（A / B / C / D）→ 在 §2 找 2–3 个 pairing；
2. 三方向卡里各写一个 pairing（display / body / mono 三行）；
3. 用户选定后 `python scripts/fonts.py plan <id>` 贴进 `design-system.md` 的字 token 表；
4. 做页时 display 与 body 分开写 `a:latin` / `a:ea`；
5. 交付前 `python scripts/fonts.py check deck.pptx`；缺字 → 换或附安装说明。
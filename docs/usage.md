# 使用教程

装好之后，这个 skill 有两条路：

- **F · 修复**：你手上已经有 AI（或人）做的 PPT，要体检、出报告、改。
- **G · 生成**：从主题 / 文档 / 数据从头做一份，做的时候就不沾 AI 味。

只想改文字？直接说"只改文案"，跳到 [第四节](#四只改文案)。
只想加字体 / 配图 / 用底层模板？跳到 [第三节](#三字体配图与底层模板v11)。

---

## 一、F 模式：给已有的 PPT 去 AI 味

### 1. 先让它体检

对话里这样说：

```text
用 ppt-deai 给 @季度汇报.pptx 做一次去 AI 味体检，先出报告不要改。
```

Agent 会做三件事：

```bash
python scripts/audit.py 季度汇报.pptx --json > audit-before.json
python scripts/audit.py 季度汇报.pptx --dump-text > slides-text.md
```

然后逐页读文本，补齐脚本判不了的项（留白、对齐、对比度、标题是否是结论句、是否整页截图）。

### 2. 你会拿到一份改前报告

结构固定为五段：

1. **总风险分 ＋ 分级统计**（🔴 硬伤 / 🟡 模板装饰 / ⚪ 提示）
2. **命中清单**：规则编号、次数、原文例句（带页码）、具体改法
3. **版式指标**：平均字数/页、单页字号档数、字体家族、纯文字页占比
4. **模型判读项**：语义层四条 ＋ 人审区（比喻贴切度等只列不评）
5. **排除项**：为什么有些命中不改

报告里每个例句都带页码，方便你回原文件定位。

### 3. 你说怎么改

| 你的回复 | Agent 的行为 |
|---|---|
| "按建议改" | 只改报告里标"拟改"的红灯＋黄灯 |
| "全部改" | 拟改的红/黄全改，不动提示项和人审项 |
| "只改文案" | 只走 `references/copy-deai.md` |
| "第 3 页标题重写，其他别动" | 按你的范围改 |
| "先别改" | 停住，只回答问题 |

**这一步是硬门槛**：没收到你的回复，它不会先动你的原文。

### 4. 改写与复测

改完会再跑一次 audit，给你前后对比：

```bash
python scripts/audit.py 季度汇报-去味版.pptx --json > audit-after.json
```

对比看三个数：风险分变化、剩余红灯、未改项及理由。

### 改写遵守的四条铁律

- **最小改动**：一处命中只改解决它必需的部分，不顺便润色。
- **信息守恒**：观点、数字、日期、引语、来源、"可能/通常"这类限定词全部保留。
- **不制造参差**：不会为了"像人写的"把句子改得忽长忽短、把段落拆碎。
- **结构不动**：页序、标题层级、列表、表格、引用位置原样。

---

## 二、G 模式：从零做一份不像 AI 做的 PPT

### 1. 交料

```text
用 ppt-deai 做一份 8 页的校内打印服务创业方案，给创新创业学院的老师看，
素材是 @调研笔记.md 和 @问卷数据.xlsx。
```

Agent 第一步不是排版，是**看料**：找出真数据、真图、真实结论；没有的地方留 `[待补：xxx]`，不编。

### 2. 它会先给你的三个方向

不是一上来生成 8 页，而是三张方向卡，各带风格锚点、配色、字体、版式母题、代表页：

```
方向 A · 电子杂志（墨水经典）：Monocle 式衬线标题 + 大留白 + 纪实照片
方向 B · 瑞士国际主义（克莱因蓝）：无衬线 + 12 列网格 + Data Hero 数字
方向 C · 咨询汇报：行动式标题 + 结论条 + 2×2 框架
```

三个方向必须跨外观家族，不许都是暖纸衬线。你选一个（或说"B 的结构 ＋ A 的配色"）。

> 想跳过？明说"直接做"，它会记下你的原话再开工。没明说时不会替你选。

### 3. 定设计系统，再逐页做

选定后先生成 `design-system.md`：色 token（含对比度）、字号阶梯、网格与间距、每类叙事角色用哪种版式、素材清单。这份文件就是后面所有页面的约束。

然后逐页做，每页一个**行动式标题**：

| ❌ 名词短语 | ✅ 行动式标题 |
|---|---|
| 项目背景 | 校内打印排队平均 12 分钟，需求真实存在 |
| 市场分析 | 华东贡献 62% 新增营收，是增长主引擎 |
| 未来展望 | 下一步：先拿下 3 个试点，再谈规模化 |

### 4. 打磨环（这步最容易被偷懒，也最值钱）

每轮：**逐页渲染 → 打开看 → 写下最伤的三处 → 改 → 再渲染**。正式版至少两轮，直到看完找不出值得改的三处。每轮记录进 `polish-log.md`。

看什么：文字溢出、对齐网格、字号层级、对比度、留白、图片变形、这页是不是只有一个主角。

### 5. 交付前体检

```bash
python scripts/audit.py 打印服务方案.pptx
```

红灯必修、黄灯默认删、提示项自己判断，再对照 `references/audit-checklist.md` 打勾。

---

## 三、字体、配图与底层模板（v1.1）

### 1. 字体：别让整份 deck 只有一个声音

对话里直接说：

```text
用 ppt-deai 给 @季度汇报.pptx 换一套字体配对，现在全篇微软雅黑太人机了。
```

Agent 会做：

```bash
python scripts/fonts.py list                 # 12 套配对：editorial-song / swiss-din / yaoti-weekly …
python scripts/fonts.py plan editorial-song  # 打印 display / body / mono 三行 token，贴进 design-system.md
python scripts/fonts.py check 季度汇报-字体版.pptx
```

`fonts.py check` 输出长这样：

```
字体家族：3 个（≤3 最佳，>3 会触发 audit L02）
  ✓ Noto Serif SC          出现 42 次
  ✓ Georgia                出现 18 次
  ✓ Consolas               出现 12 次
所有字体本机都已安装。
```

有 `✗` 的字体 = 本机没装，PowerPoint 会拿回退字体硬顶、版面会跑。要么换成同气质本机字体，要么在交付说明里附安装指引（`references/typography.md` §4）。

十二条速记：`editorial-song` 杂志宋 ｜ `stzhong-paper` 老报刊中宋 ｜ `yaoti-weekly` 姚体副刊 ｜ `kaiti-notes` 手记楷 ｜ `swiss-din` 瑞士 DIN ｜ `keynote-hei` 发布会黑 ｜ `consulting-bold` 咨询报告 ｜ `academic-cambria` 学术衬线 ｜ `retro-cooper` 复古招贴 ｜ `mono-tech` 等宽终端 ｜ `dengxian-min` 等线极简 ｜ `humanist-gill` 人文无衬线。

### 2. 配图：一页图都没有 = 系统输出

对话里这样说：

```text
给 @产品汇报.pptx 加配图：封面要主视觉，第 4、7 页各加一张图，风格统一成"编辑纪实摄影"。
```

Agent 的动作（详见 `references/visuals.md`）：

1. **先填配额**：≥8 页 deck → 主视觉 ≥1、有视觉锚点的页 ≥40%、纯文字页 ≤60%、不连排 3 页纯文字。
2. **选图位**（16:9，单位英寸，直接给 `art.py --box`）：

   | 图位 | box | 用于 |
   |---|---|---|
   | F 全出血 | `0,0,13.333,7.5` | 封面、转折页（加 `--scrim 000000:55` 压字） |
   | R 右半出血 | `6.9,0,6.43,7.5` | 左文右图 |
   | S 半版对开 | `0,0,6.2,7.5` | 左图右文 |
   | B 通栏横幅 | `0,1.75,13.333,3.35` | 插一页全景 |
   | T 方图侧栏 | `9.45,1.9,3.2,3.2` | 正文右配 1:1 方图 |
   | W 淡水印 | `0,0,13.333,7.5` + `--scrim F7F5F0:88` | 底纹 |

3. **选来源**：真实产品 / 界面 / 人物 → 实拍或截图（`image_search` 或自截）；实拍 / 图库图按 `visuals.md` §3 的流程走——选物件与动作、统一降饱和暖调、图注写「实拍图：… Pexels / 作者」；抽象概念 / 氛围 → AI 生图（六段式 prompt，全 deck 同一图风、同一组色值）；数据 → 原生图表；流程 → 原生图示；没有 → 诚实占位 `[待补图：xxx]`。
4. **落位**（cover 自动裁切，不拉伸）：

```bash
python scripts/art.py add deck.pptx --slide 1 --image assets/p01-cover.png \
    --box 0,0,13.333,7.5 --fit cover --scrim 000000:55 --alt "封面主视觉：……"
python scripts/art.py add deck.pptx --slide 4 --image assets/p04.png \
    --box 6.9,0,6.43,7.5 --fit cover
python scripts/art.py info deck.pptx     # 看每页图片落位
```

5. **登记台账** `assets/SOURCES.md`：把「实拍 / 图库（作者、链接、许可、处理）」与「AI 生成」分两张表登记，AI 生成的图不能冒充真实照片，实拍也不标成 AI。

### 3. 底层模板：GordenPPTSkill 的 21 套中文模板

适合"明天要交、题材是汇报 / 开题 / 教学 / 竞聘 / 运营"的场合，把成品模板当骨架：

```bash
# 一次性：从 GordenSun/GordenPPTSkill 原仓库拉到你本机（约 90 MB，不随 ppt-deai 分发）
python scripts/gorden.py fetch

python scripts/gorden.py list                    # 21 套：slug / 页数 / 主色 / 风格
python scripts/gorden.py show mckinsey-style     # 读 intro.md + 每页角色/版式 + 文件路径
```

然后写一个 `edits.json`（选页 + 槽位换字）：

```json
{
  "template_slug": "mckinsey-style",
  "selected_slides": [1, 2, 4, 6, 9, 14, 37],
  "edits": [
    {"slide": 1, "slot_id": "cover_title_cn", "new_text": "校园打印服务：从 12 分钟排队到 90 秒取件"},
    {"slide": 4, "slot_id": "b1_title", "new_text": "三个学院已经出现排队拥堵"}
  ]
}
```

```bash
python scripts/gorden.py build mckinsey-style edits.json 骨架.pptx
python scripts/audit.py 骨架.pptx                    # 换完字照样要体检
python scripts/fonts.py check 骨架.pptx              # 模板多半全篇微软雅黑，至少把 display 换掉
```

- `slot_id` 来自 `detail.json`，找不到就用 `address`（shape_id / paragraph / run）；所有占位字（Question、Vivamus…）都要换掉，不留 lorem。
- `max_chars` 是软容量：超了改写，别加省略号截断，也别改字号。
- 模板只给骨架：**文案、字体、配图、体检、打磨环照样全走一遍**，否则只是"换了套默认模板"。
- 许可：模板素材是第三方作者版权，仅限个人学习研究、**禁止商用**；ppt-deai 不打包、不再分发。详见 `references/template-packs.md` §1 与 `NOTICE.md`。

### 4. 示例 deck：`docs/demo/`

想先看成品长什么样：[docs/demo/ppt-deai-intro.pptx](demo/ppt-deai-intro.pptx)——10 页项目介绍，2 张 Pexels 实拍 + 2 张 AI riso 插画 + 1 张原生条形图，全 deck 铺程序化纸纹底（P1 / P10 左下角渐隐网点），`audit.py` 100/100。配套 [design-system.md](demo/design-system.md)、[SOURCES.md](demo/SOURCES.md)、[polish-log.md](demo/polish-log.md) 展示了从设计系统到 7 轮打磨环的全过程，说明见 [demo/README.md](demo/README.md)。

### 5. 背景底纹：别让每页都是纯白平底（v1.3）

对话里这样说：

```text
用 ppt-deai 给 @季度汇报.pptx 加背景质感，现在每页都是白底，太像系统生成的。
```

Agent 的动作（详见 `references/visuals.md` §2b）：

1. **判断**：纯平底（默认纯白或单一纸色）= 每页长得一样，补底纹只加一张底层图，不动版式与文字。
2. **生成**（`scripts/bg.py`，纯标准库，零依赖；一张 1920×1080 约 2–5 秒）：

   ```bash
   python scripts/bg.py list
   python scripts/bg.py make paper    --paper F7F5F0 --ink 1A1A1A --accent C4342A --strength 1.0 --out assets/bg-paper.png
   python scripts/bg.py make halftone --paper F7F5F0 --ink 1A1A1A --accent C4342A --corner bl --out assets/bg-halftone.png
   ```

   | 样式 | 观感 | 铺哪 |
   |---|---|---|
   | `paper` | 暖纸云斑 + 细颗粒 + 极淡纤维 | 正文页，全 deck 打底 |
   | `halftone` | 纸纹 + 一角渐隐网点（`--corner tl/tr/bl/br`） | 封面 / 收束等 hero 页 |
   | `grid` | 纸纹 + 极淡 12 列竖线 | 瑞士风 / 数据页 |
   | `wash` | 纸纹 + 一角极淡 accent 晕染（alpha ≤8%） | 想带主题色温度的内容页 |

3. **落位**（`--slide all`，背景图 `name` 以 `bg` 开头）：

   ```bash
   # 先放 hero 专用底，再给全 deck 铺纸纹（--back 每次插到最底层，后放的更靠底）
   python scripts/art.py add deck.pptx --slide 1,10 --image assets/bg-halftone.png \
       --box 0,0,13.333,7.5 --fit cover --back --name "bg-halftone" --no-backup
   python scripts/art.py add deck.pptx --slide all --image assets/bg-paper.png \
       --box 0,0,13.333,7.5 --fit cover --back --name "bg-paper" --no-backup
   ```

4. **纪律**：纹理起伏 ±3–5% 明度；同色系（用 design-system 的 paper / ink / accent）；正文对比仍 ≥4.5:1；网点 / 晕染只在一角渐隐，避开文字最密的一角。背景图 `name` 以 `bg` 开头，`audit.py` 不计入内容图片，纯文字页占比与图片数照旧诚实。
5. **登记**：写进 `design-system.md` §7「背景底纹」，`assets/SOURCES.md` 记 `程序化生成 · scripts/bg.py · 自有 · 参数`。

---

## 四、只改文案

不用整份体检，直接说范围：

```text
用 ppt-deai 只改 @路演稿.md 的文案，保留结构和数据，别动措辞没问题的句子。
```

会走文案层规则。常见改法示例：

| 病灶 | 改前 | 改后 |
|---|---|---|
| 翻案腔 | 真正的壁垒不是技术，而是认知。 | 真正的壁垒是认知。 |
| 提示语冒号 | 一句话总结：这个方案成本太高。 | 这个方案成本太高。 |
| 起手式 | 说白了，用户只在乎能不能马上用。 | 用户首先在乎能不能马上用。 |
| 话题壳 | 对于早期团队来说，招人是最难的事。 | 早期团队最难的事是招人。 |
| 破折号 | 答案其实很简单——专注。 | 答案是专注。 |
| 三段式 | 带来了创新、突破和全新的可能。 | 新增导出、搜索和批量重命名。 |
| 意义拔高 | 周三开放导出，标志着协作新时代的到来。 | 团队在周三开放了文件导出。 |
| 结尾 | 感谢聆听 | （换成一页结论或行动页） |

它同时守着一份 **X 级"永不改"清单**：序数词小标题、"这意味着"、空转引列表、设问句、精确数字堆砌等——这些实测反而不是 AI 特征，删了更像 AI 改的。

---

## 五、audit.py 参数速查

| 参数 | 作用 |
|---|---|
| `<路径>` | 文件或目录（`.pptx` / `.html` / `.md` / `.txt`），目录会递归扫描 |
| `--json` | 输出 JSON，用于改前/改后存档对比 |
| `--dump-text` | 导出逐页文本（`--- 第 N 页 ---` 分隔），方便逐页改写 |
| `--max-hits N` | 每条规则最多保留 N 条例句，默认 3 |

不传参数默认输出 Markdown 报告。退出码：`0` 正常，`2` 文件不存在或目录无可用文件。

JSON 的主要字段：

```json
{
  "kind": "pptx",
  "pages": 12,
  "chars": 1860,
  "score": 38,
  "hits": [{ "id": "T01", "name": "翻案腔", "level": "yellow", "count": 3,
             "examples": [{"page": 2, "text": "…"}], "advice": "…" }],
  "metrics": { "avg_chars_per_page": 155, "font_family_count": 2, "max_chunks_in_page": 6 }
}
```

规则编号含义：`T` 文案、`L` 版式、`E` 符号、`S` 结构。

---

## 六、几个实际场景

**场景 1：老板说"这 PPT 一看就是 AI 做的"**
→ "用 ppt-deai 体检 @文件.pptx，出报告，重点看版式和标题。"
先看报告里的 L 类和标题问题，通常改 5 处就能救回来。

**场景 2：明天要讲，只有一晚上**
→ 先跑 audit，只修红灯（emoji、感谢聆听、字号失控、文字溢出），黄灯挑三处最扎眼的。别追求满分。

**场景 3：想让它照着公司的模板做**
→ 把模板 `.pptx` 一起给它，并说明"继承母版，只换内容"。它不会重排你的母版。

**场景 4：想抄别人的版式**
→ 给参考图 / 参考 PPT，"按这个版式重排我的内容"。注意：借机制不借外观，配色字体要按你的题材重新长。

**场景 5：答辩 PPT**
→ 走学术系统（无衬线正文、结论句标题、图表标样本量、局限单独一页），比花哨模板更像人做的。

---

## 七、边界与坑

- **它不是 AI 检测器**。报告里的"AI 味"是写作/设计痕迹，不是作者身份判定，也不能用来指控谁用了 AI。
- **脚本判不了的**：留白比例、是否对齐网格、对比度、图片是否拉伸、是否整页截图、标题是不是结论句、比喻贴切度。这些要靠 Agent 逐页看图或人来判。
- **字号统计可能偏低**：母版继承的字号不在 `slideN.xml` 里。
- **改 PPT 会另存新文件**，不覆盖你的原件（除非你要求）。
- **不会编数据**：缺数据就留 `[待补：xxx]`，不会给你填个"99.9%"。
- **商用注意**：文案规则部分源自 CC BY-NC 4.0 项目，非商业使用；详见 [NOTICE.md](../NOTICE.md)。

---

## 八、想改规则怎么办

规则都在 `references/`，是纯 Markdown，直接改：

| 想改什么 | 改哪个文件 |
|---|---|
| 数字阈值（留白 40%、字号档数） | `references/design-principles.md` |
| 加一套自己的风格 / 主题色 | `references/style-systems.md` |
| 视觉黑名单（公司禁用某种样式） | `references/anti-slop.md` |
| 文案禁用词 / 改写偏好 | `references/copy-deai.md` |
| 终检项 | `references/audit-checklist.md` |
| 脚本规则（正则、权重） | `scripts/audit.py` 的 `TEXT_RULES` 和 `weights` |

改完在 `SKILL.md` 里同步一句即可，不需要改代码逻辑。
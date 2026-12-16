# 模板底座：GordenPPTSkill 二十套中文模板怎么当"底层版式库"用

`ppt-deai` 自己不带固定模板——它靠规则现场长版式。但一个人从零画 20 页版式太慢，
所以从 v1.1 起，把 [GordenSun/GordenPPTSkill](https://github.com/GordenSun/GordenPPTSkill) 的
中文成品模板当作**可选底层模板**：选一套骨架 → 换成本次内容 → 再按 `ppt-deai` 的四层规则去 AI 味。

> 数量说明：该仓库 README 写 "17 个模板"，`templates/INDEX.md` 当前实际列了 **21 套**（v1.0.2 起拆分过）。
> 以 `python scripts/gorden.py list` 读到的为准。

## 1. 许可边界（必读）

| 部分 | 许可 | 我们怎么用 |
|---|---|---|
| GordenPPTSkill 的 scripts / references / detail.json / intro.md | MIT | 通过桥接脚本调用它的 `build_pptx.py` |
| `templates/<slug>/template.pptx` 与 `preview.png` | **第三方模板作者版权，仅限个人学习研究，禁止商用**（见其 NOTICE.md） | **不随 ppt-deai 分发**。用户自己跑 `gorden.py fetch` 从原仓库拉到自己机器 |

- 本仓库不包含、也不重新发行任何 Gorden 模板文件。
- 用 Gorden 模板做出来的 deck 若要商用，请自行联系原作者取得授权；ppt-deai 的 MIT 许可不覆盖模板素材。
- 模板文件里有作者署名 / 水印的，不要删。

## 2. 拉取与命令

```bash
# 一次拉全套（约 90 MB）到 ~/.ppt-deai/packs/GordenPPTSkill
python scripts/gorden.py fetch

# 只拉某几套（带顶层脚本 + INDEX.md）
python scripts/gorden.py fetch --only minimal-business-summary,premium-corp

python scripts/gorden.py status                       # 装在哪、多少套、版本
python scripts/gorden.py list                         # 21 套速查（也可 --json）
python scripts/gorden.py show mckinsey-style          # 打印 intro.md + 每页角色/版式表 + 文件路径
python scripts/gorden.py build mckinsey-style edits.json out.pptx
```

- 默认通道 github → ghproxy → gh-proxy 自动轮询；也可 `--mirror ghproxy` 指定。
- 默认位置 `~/.ppt-deai/packs/GordenPPTSkill`，用 `--dir` 改。
- `fetch` 是一次性动作，不联自动更新；想更新重跑一次 `fetch`。
- Windows 上没有 LibreOffice 时 `gorden.py render` 会失败——按 `references/pptx-delivery.md` 用 PowerPoint COM 导 PNG。

## 3. 这套底层库里有什么

| slug | 名称 | 页数 | 主色 | 一句话 |
|---|---|---|---|---|
| `minimal-business-summary` | 简约商务总结汇报 | 16 | 深蓝白 | 极简商务、留白多、4 章节，汇报首选 |
| `geometric-summary` | 多彩几何工作总结 | 21 | 蓝红黄绿 | 几何切片 + 大字序号，活力 |
| `quarterly-illust` | 蓝灰酸性插画季度总结 | 19 | 亮蓝 + 黑白 | Y2K 酸性 + 黑白人物插画 |
| `premium-corp` | 高级感大厂合辑 | 35 | 酱红 + 深蓝灰 | 战略 / 运营 / 数据 / 模型版式库 |
| `mckinsey-style` | 麦肯锡风专业模板 | 37 | 酱红 + 深蓝灰 | 金字塔 / 漏斗 / 对比 / 总分 |
| `architecture-deck` | 领导爱的架构图合辑 | 37 | 深蓝 | 项目 / AI / 物流 / 供应链架构图 |
| `data-viz-deck` | 数据可视化合辑 | 41 | 深蓝 + 砖红 | 20+ 原生 chart 页，可更新数据 |
| `report-massive-models` | 汇报合辑·思维模型与复盘 | 38 | 深蓝 | SWOT / PDCA / KISS / 鱼骨 / 复盘 |
| `report-massive-charts` | 汇报合辑·数据图表与业绩 | 38 | 深蓝 | 漏斗 / 树状 / 齿轮 / 转化分析 |
| `report-massive-reports` | 汇报合辑·工作汇报与竞聘 | 37 | 深蓝 | 工作汇报 + 竞聘 + 金字塔 / 漏斗 |
| `report-savior` | 汇报救命合辑 | 44 | 深蓝 + 亮红 | 商业汇报全场景 |
| `operations-deck` | 运营 PPT 合辑 | 52 | 深蓝 + 亮蓝 | 私域 / 生命周期 / 数据看板 |
| `competition-speech` | 竞聘述职合辑 | 59 | 深蓝 + 砖红 | 竞聘 / 述职 / 项目复盘 |
| `thesis-novice` | 多专业开题方法论库 | 32 | 墨绿 | 32 套研究方法范例 |
| `thesis-formula` | 开题报告万能公式 | 39 | 暖米 + 深蓝 | 4 段开题公式 |
| `top-thesis` | 名校开题报告合辑 | 39 | 酒红 | 学术酒红开题 |
| `red-patriot-youth` | 新时代新青年红色教育 | 16 | 党政红 + 金 | 思政课件、飘带 |
| `red-patriot-general` | 红色爱国主题教育通用 | 25 | 党政红 | 党课 / 主题党日 |
| `red-teaching-framework` | 高级红色教学实施框架 | 30 | 党政红 + 橙 | 满版教学图解、说课 |
| `red-teaching-models` | 高级红色数智教学图解 | 30 | 党政红 + 紫 | 漏斗 / 齿轮 / 鱼骨 / 放射 |
| `cute-orange-class` | 橙色可爱卡通教学 | 17 | 暖橙 | 幼儿 / 小学 / 培训 |

选模板的顺序：**场景**（汇报 / 开题 / 教学 / 竞聘 / 运营）→ **规模**（≤20 页 / 21–42 页 / 43+）→ **主色**。
候选 2–3 个时，把 `templates/<slug>/preview.png` 给用户看，再定（和"三方向门"一致：不让模型独断）。
三方向门阶段可以直接把"选哪套模板"当成三个方向卡（每卡一套模板 preview + 一句它要配什么字体 + 配什么图）。

## 4. 编辑 schema（`edits.json`）

详见 GordenPPTSkill 的 `references/pptx-edit-schema.md`；最小可用形态：

```json
{
  "template_slug": "minimal-business-summary",
  "selected_slides": [1, 2, 3, 5, 7, 10, 13, 16],
  "edits": [
    {"slide": 1, "slot_id": "cover_title_cn", "new_text": "2026 年度复盘：把 PPT 做回人类手工艺"},
    {"slide": 2, "slot_id": "agenda_1_title", "new_text": "三件做对的事"},
    {"slide": 5, "address": {"shape_id": 46, "paragraph": 1, "run": 0},
     "expected_text": "Question 1", "new_text": "有效线索翻倍"}
  ]
}
```

- `slot_id` 从 `detail.json` 的 `pages[].text_slots[]` 取；找不到时用 `address`（shape_id/paragraph/run）。
- **所有占位文字都要换掉**（Question / Vivamus / Key Words / 项目名称），最终 pptx 里不能留 lorem。
- `max_chars` 是软容量，超了先改写，**不要用省略号截断**；不要为了塞字改字号（同级标题字号必须一致）。
- 改章节名要同步目录页、章节扉页、面包屑。
- `detail.json` 里 `editable: false` 的装饰序号（01/02、%）不要动；模板自带的进度条/圆环/旗帜是固定形状，改文字不会改图形。

## 5. 接入 ppt-deai 的 G 工作流

在 SKILL.md 的 Step 1（定叙事）与 Step 2（三方向门）之间加一个可选步骤 **Step 1.5 · 选底座**：

```
有 Gorden 底座（~/.ppt-deai/packs/GordenPPTSkill 存在）
  ├─ 是 → gorden.py list → 按场景挑 2–3 套 → preview 给用户选 → show <slug> → 读 intro.md / detail.json
  │       → 写 edits.json（用本页真正的内容，不是把旧文案换个词）→ gorden.py build → 得到骨架 deck
  └─ 否 → 走原来"自建版式"路线（build_deck.py 式 python-pptx 脚本）
         想用就一行：gorden.py fetch（先读 §1 许可边界）
```

拿到骨架 deck 之后，**必须继续走完整的去 AI 味三件套**，模板不是免检金牌：

1. **文案层**：`audit.py --dump-text` → 按 `copy-deai.md` 重写标题与正文（行动式标题、删提示语冒号与翻案腔）。模板文案只是填充示例，逐页检查。
2. **字体层**：`fonts.py check out.pptx`——模板多半全篇微软雅黑 + Arial；至少把 display 层换成 `typography.md` 里的一套 pairing（标题槽改成 display 字体），保持 ≤4 个 family。
3. **配图层**：见 `visuals.md` §5 的 `art.py`。模板自带图示保留；空白/图片占位槽用 `art.py --box` 放进真图或生成的图（自动 cover 裁切），别把模板自带的装饰图当内容图。
4. **体检 + 打磨环**：`audit.py` 0 红 0 黄；渲染 PNG 逐页看（`polish-log.md` 记最伤三处）。
5. **收尾**：`assets/SOURCES.md` 登记模板来源（slug + GordenPPTSkill / 原作者）与新增图片来源。

## 6. 什么时候别用模板底座

- 用户说"不要模板 / 原创一点 / 别像企业的"→ 走自建版式 + `style-systems.md` 的风格系统。
- 用户素材是极客、设计、文化类，Gorden 的商务蓝/党政红会拖后腿——除非选到风格真的贴（如 `quarterly-illust`、`geometric-summary`）。
- 一页一观点的演讲型 deck（≤10 页）：模板单页信息密度偏高，用模板会稀释"一页一个主角"；更适合自建版式。

## 7. 常见坑

- `gorden.py build` 报 `expected_text mismatch`：说明模板已被改过或 slot 文本不对；不加 `--strict` 时只是警告。
- 页数对不上：`selected_slides` 用的是**模板里的原始页码**（1 起），不是最终顺序里的页码；构建时会按你给的顺序重排。
- 字体检查看到 `微软雅黑` 与 `Arial` 同时出现：正常，模板如此；`fonts.py check` 会同时告诉你它们是否已装。
- 不要把自己的 deck 又 `gorden.py` 回去当模板——模板底座只负责"骨架"，成品永远输出到新文件。

（本文档只写桥接用法，不复述 GordenPPTSkill 的全文；它的 `SKILL.md` 在 `~/.ppt-deai/packs/GordenPPTSkill/SKILL.md`。）
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ppt-deai audit — 零依赖的 PPT 去 AI 味启发式体检脚本.

用法:
    python audit.py <file-or-dir> [--json] [--dump-text] [--max-hits N]

支持:
    .pptx                     (原生 PPTX，直接解析 zip 里的 slide xml)
    .html / .htm              (HTML deck)
    .md / .markdown / .txt    (大纲 / 文案)

说明:
    - 只做启发式标注，不是 AI 检测器，也不判断作者身份。
    - 语义层规则（同义重命名 / 衔接连环 / 高度同构三连）需要模型自行判读，
      见 references/copy-deai.md。
    - 从母版/版式继承来的字号与字体不会出现在 slide xml 里，统计值可能偏低。
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
import zipfile
import xml.etree.ElementTree as ET

EMOJI_RE = re.compile(
    "[\U0001F000-\U0001FAFF\u2600-\u27BF\uFE0F\u2B50\u2B06\u2B07\u2B05\u27A1\u2B1B\u2B1C\u25AA\u25AB]"
)
ARROW_RE = re.compile(r"→|➔|➜|⇒|➤|▶")
MIDDOT_TRIPLE_RE = re.compile(
    r"[\u4e00-\u9fffA-Za-z0-9]{1,10}\s*[·•]\s*[\u4e00-\u9fffA-Za-z0-9]{1,10}\s*[·•]\s*[\u4e00-\u9fffA-Za-z0-9]{1,10}"
)
ALLCAPS_RE = re.compile(r"\b[A-Z]{2,}(?:\s+[A-Z]{2,}){1,3}\b")


def _rx(pattern: str, flags: int = 0) -> re.Pattern:
    return re.compile(pattern, flags)


TEXT_RULES = [
    {
        "id": "T01",
        "name": "翻案腔（不是…而是…）",
        "level": "yellow",
        "rx": _rx(r"不是[^。！？；\n]{1,24}[，,、]\s*(?:而|却)?是|并非[^。！？；\n]{1,24}[，,]\s*而是"
                 r"|与其说[^。！？；\n]{1,30}不如说|看似[^。！？；\n]{1,24}实则|你以为[^。！？；\n]{1,30}其实"
                 r"|表面(?:上)?[^。！？；\n]{1,16}实际(?:上)?是"),
        "advice": "直接正面下判断；先给判断再给依据。",
    },
    {
        "id": "T02",
        "name": "提示语冒号",
        "level": "yellow",
        "rx": _rx(r"(?:一句话(?:总结|概括)|核心(?:在于|是)|关键(?:在于|是)|原因(?:如下|有两个|有三)"
                  r"|总结(?:如下|一下)|结论(?:如下|是)|简而言之|简要来说|概括来说)\s*[:：]"),
        "advice": "提示语不承担信息就删掉直接写；承接上文的只把冒号换成句号或逗号。",
    },
    {
        "id": "T03",
        "name": "起手式",
        "level": "yellow",
        "rx": _rx(r"说白了|说穿了|先说结论|直白地说|说句实在话"),
        "advice": "删掉，直接给判断。",
    },
    {
        "id": "T04",
        "name": "翻译腔 / 话题壳",
        "level": "yellow",
        "rx": _rx(r"对于[^。，；\n]{1,15}来说|就[^。，；\n]{1,10}而言|在[^。，；\n]{1,12}方面"
                 r"|随着[^。，；\n]{1,24}的发展|当[^。，；\n]{1,20}的时候"),
        "advice": "删「对于/就/在…方面」壳子，让对象直接当主语；「当…时」让从句直接当前一分句。",
    },
    {
        "id": "T07",
        "name": "空话大词（看语境）",
        "level": "yellow",
        "rx": _rx(r"赋能|闭环|抓手|深度融合|全方位|多维度|显著提升|至关重要|无缝衔接|无缝对接|深入探讨"
                 r"|全新高度|里程碑|新篇章|新起点|助力|打造|引领|焕新|生态位|颗粒度|组合拳|护城河|提质增效|降本增效"),
        "advice": "换成具体事实/数字；实在没有就删。单看词表不下结论，看语境。",
    },
    {
        "id": "T08",
        "name": "套话收尾",
        "level": "yellow",
        "rx": _rx(r"综上所述|总而言之|总的来说|未来可期|拭目以待|让我们共同|相信在不久的将来|开启新篇章|迈向新高度|继往开来|再创辉煌"),
        "advice": "删掉，换成具体的下一步、收束事实或行动号召。",
    },
    {
        "id": "T09",
        "name": "起跑式铺垫",
        "level": "yellow",
        "rx": _rx(r"接下来让我们|让我们(?:一起)?(?:来)?(?:看看|走近|探索|回顾)"
                 r"|下面(?:我们)?(?:来)?(?:看|介绍|分享)|本节将|以下(?:是|为)(?:你|您)?需要知道的|在开始之前"),
        "advice": "删掉预告句，直接上内容；不要拿新知识填补删掉的字数。",
    },
    {
        "id": "T10",
        "name": "感谢聆听式结尾",
        "level": "red",
        "rx": _rx(r"感谢聆听|谢谢聆听|感谢观看|谢谢观看|谢谢大家|感谢您的聆听|thank\s*you\s*for\s*listening|thanks\s*for\s*watching", re.I),
        "advice": "删掉结尾页；换成一页结论（3 个 takeaway）、行动页或 Q&A 页。",
    },
    {
        "id": "T13",
        "name": "限定词堆叠",
        "level": "hint",
        "rx": _rx(r"也许可能|可能也许会|或许可能|大约可能|大概可能"),
        "advice": "压缩重复限定，保留「可能」「尚未验证」等真实限定。",
    },
    {
        "id": "T16",
        "name": "英文 AI 黑话",
        "level": "hint",
        "rx": _rx(r"\b(?:leverage|seamless|empower(?:ing)?|game[- ]chang(?:er|ing)|revolutioniz(?:e|ing)"
                 r"|unlock(?:ing)?|cutting[- ]edge|state[- ]of[- ]the[- ]art|robust)\b", re.I),
        "advice": "换成具体动词或数字。",
    },
]

TITLE_EMOJI_RULE = {
    "id": "E02",
    "name": "标题含 emoji",
    "level": "red",
    "advice": "删 emoji；图标用真图标库，一页 ≤3 个。",
}
EMOJI_RULE = {
    "id": "E01",
    "name": "emoji 装饰",
    "level": "yellow",
    "advice": "删掉 emoji；需要图标时用真图标库（Lucide / Heroicons / Phosphor）。",
}
MIDDOT_RULE = {
    "id": "T12",
    "name": "装饰性中点串（A·B·C）",
    "level": "hint",
    "advice": "删掉中点装饰；用正常标点或直接并排。",
}
ARROW_RULE = {
    "id": "T12b",
    "name": "箭头装饰（→）",
    "level": "hint",
    "advice": "箭头只在真的表示流程方向时保留。",
}
ALLCAPS_RULE = {
    "id": "T11",
    "name": "全大写小标签",
    "level": "hint",
    "advice": "全大写小标签是 2026 模板装饰；不承担信息的删掉。",
}
LONG_PARA_RULE = {
    "id": "T15",
    "name": "超长段落（>70 字）",
    "level": "yellow",
    "advice": "拆页、改成图，或压缩到 ≤2 行。",
}
DIR_RULE = {
    "id": "S01",
    "name": "目录页",
    "level": "hint",
    "advice": "≤20 页的 deck 不需要目录页；要就带每章一句话结论。",
}


def _local(tag: str) -> str:
    return tag.rsplit("}", 1)[-1] if "}" in tag else tag


def extract_pptx(path: str) -> dict:
    pages, fonts, colors, sizes_all = [], set(), set(), set()
    width = height = None
    with zipfile.ZipFile(path) as z:
        names = [n for n in z.namelist() if re.match(r"^ppt/slides/slide\d+\.xml$", n)]
        names.sort(key=lambda n: int(re.search(r"slide(\d+)\.xml$", n).group(1)))
        for idx, name in enumerate(names, 1):
            try:
                root = ET.fromstring(z.read(name))
            except ET.ParseError:
                continue
            paragraphs, sizes = [], []
            pics = charts = frames = shapes = bgs = 0
            for el in root.iter():
                ln = _local(el.tag)
                if ln == "p":
                    txt = "".join((t.text or "") for t in el.iter() if _local(t.tag) == "t")
                    if txt.strip():
                        paragraphs.append(txt.strip())
                elif ln == "rPr":
                    sz = el.get("sz")
                    if sz:
                        try:
                            sizes.append(round(int(sz) / 100.0, 1))
                        except ValueError:
                            pass
                elif ln in ("latin", "ea", "cs"):
                    tf = el.get("typeface")
                    if tf and not tf.startswith("+") and tf.strip():
                        fonts.add(tf.strip())
                elif ln == "srgbClr":
                    v = el.get("val")
                    if v:
                        colors.add("#" + v.upper())
                elif ln == "pic":
                    # 背景底纹（name 以 bg 开头 / 含「底纹 / 背景」）不算内容图片
                    nm = ""
                    for sub in el.iter():
                        if _local(sub.tag) == "cNvPr":
                            nm = (sub.get("name") or "").strip()
                            break
                    low = nm.lower()
                    if low.startswith("bg") or "底纹" in nm or "背景" in nm:
                        bgs += 1
                    else:
                        pics += 1
                elif ln == "chart":
                    charts += 1
                elif ln == "graphicFrame":
                    frames += 1
                elif ln == "sp":
                    shapes += 1
            sizes_all.update(sizes)
            pages.append({
                "index": idx, "paragraphs": paragraphs, "sizes": sizes,
                "pics": pics, "charts": charts, "frames": frames, "shapes": shapes, "bgs": bgs,
            })
        try:
            if "ppt/presentation.xml" in z.namelist():
                pr = ET.fromstring(z.read("ppt/presentation.xml"))
                for el in pr.iter():
                    if _local(el.tag) == "sldSz":
                        width = int(el.get("cx"))
                        height = int(el.get("cy"))
        except Exception:
            pass
    return {
        "kind": "pptx", "pages": pages,
        "fonts": sorted(fonts), "colors": sorted(colors),
        "sizes": sorted(sizes_all), "slide_emu": [width, height],
        "extra": {},
    }


def extract_html(path: str) -> dict:
    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        raw = f.read()
    body = re.sub(r"<script.*?</script>", " ", raw, flags=re.S | re.I)
    body = re.sub(r"<style.*?</style>", " ", body, flags=re.S | re.I)

    def strip(s: str) -> str:
        s = re.sub(r"<[^>]+>", "\n", s)
        s = s.replace("&nbsp;", " ").replace("&amp;", "&").replace("&lt;", "<").replace("&gt;", ">")
        return s

    sections = re.findall(r"<section\b.*?</section>", body, flags=re.S | re.I)
    parts = sections if len(sections) >= 2 else [body]
    pages = []
    for i, part in enumerate(parts, 1):
        paras = [ln.strip() for ln in strip(part).splitlines() if ln.strip()]
        pages.append({
            "index": i, "paragraphs": paras, "sizes": [],
            "pics": len(re.findall(r"<img\b", part, flags=re.I)),
            "charts": len(re.findall(r"<(?:canvas|svg)\b", part, flags=re.I)),
            "frames": 0, "shapes": 0, "bgs": 0,
        })
    css = "\n".join(re.findall(r"<style[^>]*>(.*?)</style>", raw, flags=re.S | re.I))
    css += "\n" + " ".join(re.findall(r'style="([^"]+)"', raw, flags=re.I))
    px_sizes = sorted({round(float(x), 1) for x in re.findall(r"font-size\s*:\s*([0-9.]+)\s*px", css, flags=re.I)})
    smells = {
        "linear_gradient": len(re.findall(r"linear-gradient\s*\(", css, flags=re.I)),
        "left_border_accent": len(re.findall(r"border-left\s*:\s*[^;\"']*solid", css, flags=re.I)),
        "border_radius": len(re.findall(r"border-radius\s*:", css, flags=re.I)),
    }
    return {
        "kind": "html", "pages": pages, "fonts": [], "colors": [],
        "sizes": px_sizes, "slide_emu": None, "extra": smells,
    }


def extract_text(path: str) -> dict:
    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        raw = f.read()
    chunks = re.split(r"(?m)^(?:#{1,2}\s+|={3,}\s*$|-{3,}\s*$)", raw)
    chunks = [c for c in (x.strip() for x in chunks) if c]
    if not chunks:
        chunks = [raw.strip()]
    pages = []
    for i, c in enumerate(chunks, 1):
        paras = [ln.strip(" -*\t") for ln in c.splitlines() if ln.strip(" -*\t")]
        pages.append({"index": i, "paragraphs": paras, "sizes": [], "pics": 0,
                      "charts": 0, "frames": 0, "shapes": 0, "bgs": 0})
    return {"kind": "text", "pages": pages, "fonts": [], "colors": [], "sizes": [],
            "slide_emu": None, "extra": {}}


def extract(path: str) -> dict:
    ext = os.path.splitext(path)[1].lower()
    if ext == ".pptx":
        return extract_pptx(path)
    if ext in (".html", ".htm"):
        return extract_html(path)
    return extract_text(path)


def _snippet(text: str, start: int, end: int, pad: int = 12) -> str:
    a, b = max(0, start - pad), min(len(text), end + pad)
    s = text[a:b].replace("\n", " ")
    return ("…" if a > 0 else "") + s + ("…" if b < len(text) else "")


def _add(hits: dict, rule: dict, page: int, sample: str):
    h = hits.setdefault(rule["id"], {
        "id": rule["id"], "name": rule["name"], "level": rule["level"],
        "advice": rule["advice"], "count": 0, "examples": [],
    })
    h["count"] += 1
    if len(h["examples"]) < 3 and not any(e["text"] == sample for e in h["examples"]):
        h["examples"].append({"page": page, "text": sample})


def analyze(doc: dict, max_hits: int = 3) -> dict:
    pages = doc["pages"]
    hits: dict = {}

    # 1) regex rules
    for pg in pages:
        for para in pg["paragraphs"]:
            for rule in TEXT_RULES:
                for m in rule["rx"].finditer(para):
                    _add(hits, rule, pg["index"], _snippet(para, m.start(), m.end()))
            # T05 顿号罗列过密（句级）
            for sent in re.split(r"[。！？；;\n]", para):
                if sent.count("、") >= 2:
                    _add(hits, {
                        "id": "T05", "name": "顿号罗列过密（一句 ≥2 个顿号）", "level": "yellow",
                        "advice": "能概括就概括；必须保留就改变其中一项的句法，别排成同一结构。",
                    }, pg["index"], sent.strip()[:60])
            # T15 超长段落
            if len(re.sub(r"\s", "", para)) > 70:
                _add(hits, LONG_PARA_RULE, pg["index"], para[:60] + "…")
            # 装饰符号
            for m in MIDDOT_TRIPLE_RE.finditer(para):
                _add(hits, MIDDOT_RULE, pg["index"], m.group(0)[:60])
            for m in ARROW_RE.finditer(para):
                _add(hits, ARROW_RULE, pg["index"], _snippet(para, m.start(), m.end()))
            for m in ALLCAPS_RE.finditer(para):
                _add(hits, ALLCAPS_RULE, pg["index"], m.group(0)[:60])
            # emoji 正文
            for m in EMOJI_RE.finditer(para):
                _add(hits, EMOJI_RULE, pg["index"], _snippet(para, m.start(), m.end()))
        # 标题 emoji（每页第一段视为标题）
        if pg["paragraphs"] and EMOJI_RE.search(pg["paragraphs"][0]):
            _add(hits, TITLE_EMOJI_RULE, pg["index"], pg["paragraphs"][0][:60])
        # 目录页
        for para in pg["paragraphs"][:6]:
            if para.strip() in ("目录", "目 录", "CONTENTS", "Agenda", "AGENDA", "内容目录"):
                _add(hits, DIR_RULE, pg["index"], para.strip())
                break

    # 2) 破折号密度
    dash_count = 0
    for pg in pages:
        for para in pg["paragraphs"]:
            for m in re.finditer(r"——", para):
                dash_count += 1
                if dash_count <= 3:
                    _add(hits, {
                        "id": "T06", "name": "破折号", "level": "hint",
                        "advice": "直接写完整句，或换成逗号/句号；承担插入解释时保留。",
                    }, pg["index"], _snippet(para, m.start(), m.end()))
    total_chars = sum(len(re.sub(r"\s", "", p)) for pg in pages for p in pg["paragraphs"])
    if dash_count:
        density = dash_count / max(total_chars, 1) * 1000
        h = hits.setdefault("T06", {
            "id": "T06", "name": "破折号", "level": "hint",
            "advice": "直接写完整句，或换成逗号/句号；承担插入解释时保留。",
            "count": 0, "examples": [],
        })
        h["count"] = dash_count
        h["density_per_1000"] = round(density, 2)
        if density > 2:
            h["level"] = "yellow"
            h["advice"] = "密度 >2/千字：逐处检查是否装饰性停顿，改成完整句或逗号/句号。"

    # 3) 版式指标
    n_pages = max(len(pages), 1)
    metrics = {
        "pages": len(pages),
        "chars": total_chars,
        "avg_chars_per_page": round(total_chars / n_pages, 1),
        "font_families": doc.get("fonts", []),
        "font_family_count": len(doc.get("fonts", [])),
        "colors": doc.get("colors", []),
        "color_count": len(doc.get("colors", [])),
        "font_sizes": doc.get("sizes", []),
        "font_size_count": len(doc.get("sizes", [])),
        "max_chunks_in_page": max((len(pg["paragraphs"]) for pg in pages), default=0),
        "pages_over_7_chunks": [pg["index"] for pg in pages if len(pg["paragraphs"]) > 7],
        "sizes_per_page": {str(pg["index"]): len(set(pg["sizes"])) for pg in pages if pg["sizes"]},
        "pictures": sum(pg["pics"] for pg in pages),
        "charts_or_vectors": sum(pg["charts"] for pg in pages),
        "text_only_page_ratio": round(
            sum(1 for pg in pages if pg["pics"] == 0 and pg["charts"] == 0 and pg["frames"] == 0) / n_pages, 2
        ),
        "extra": doc.get("extra", {}),
    }

    def add_layout(rid, name, level, advice, sample):
        _add(hits, {"id": rid, "name": name, "level": level, "advice": advice}, 0, sample)

    # L01 字号档数
    bad_sizes = [(int(k), v) for k, v in metrics["sizes_per_page"].items() if v > 4]
    if bad_sizes:
        worst = max(bad_sizes, key=lambda x: x[1])
        add_layout("L01", "单页字号档数 >4", "red" if worst[1] >= 6 else "yellow",
                   "每页 ≤4 档字号，全 deck ≤6 档；用同一套模块化阶梯。",
                   "第 %d 页有 %d 档字号" % worst)
    if metrics["font_size_count"] > 6:
        add_layout("L01b", "全 deck 字号档数 >6", "yellow",
                   "收拢到 ≤6 档：封面 / 标题 / 副标 / 正文 / 标签 / 数据大字。",
                   "实测 %d 档：%s" % (metrics["font_size_count"], metrics["font_sizes"][:12]))
    if metrics["font_family_count"] > 3:
        add_layout("L02", "字体家族过多", "red" if metrics["font_family_count"] > 5 else "yellow",
                   "全 deck ≤2 个字体家族（display + body，中文另配一款中文字体）。",
                   "实测 %d 个：%s" % (metrics["font_family_count"], "、".join(metrics["font_families"][:8])))
    if metrics["color_count"] > 10:
        add_layout("L03", "颜色数量过多", "yellow",
                   "一个 deck 一个 accent；文字/底色/线不超过 3 个主色 + 中性色。",
                   "实测 srgb 色值 %d 个：%s" % (metrics["color_count"], "、".join(metrics["colors"][:10])))
    if metrics["max_chunks_in_page"] > 7:
        add_layout("L04", "单页段落/要点 >7", "red" if metrics["max_chunks_in_page"] > 12 else "yellow",
                   "视觉块 ≤7（理想 3–5）；超了拆页或换版式。",
                   "第 %s 页超 7 条" % metrics["pages_over_7_chunks"][:8])
    if metrics["avg_chars_per_page"] > 260:
        add_layout("L05", "平均字数/页偏高", "red" if metrics["avg_chars_per_page"] > 420 else "yellow",
                   "一页一个观点；阅读版可密，但演讲版应 ≤100 字。",
                   "平均 %.0f 字/页" % metrics["avg_chars_per_page"])
    if metrics["text_only_page_ratio"] > 0.7 and n_pages >= 3:
        add_layout("L06", "纯文字页占比过高", "hint",
                   "该是图的地方放真图：照片、界面截图、图表、数据图；没有就留诚实占位。",
                   "%.0f%% 的页没有任何图片/图表/矢量图" % (metrics["text_only_page_ratio"] * 100))
    if n_pages >= 2 and metrics["pictures"] + metrics["charts_or_vectors"] == 0:
        add_layout("L07", "全 deck 无图", "hint",
                   "至少让数据页/封面有主角素材；纯排版也能好看，但更容易长得像默认模板。",
                   "pictures=0, charts/vectors=0")

    ex = metrics["extra"]
    if ex.get("linear_gradient", 0) > 0:
        add_layout("L08", "线性渐变", "yellow",
                   "不用全屏紫蓝渐变；渐变只做同色系、低饱和、有意图的点缀。",
                   "CSS linear-gradient ×%d" % ex["linear_gradient"])
    if ex.get("left_border_accent", 0) > 0:
        add_layout("L09", "左侧彩色边条", "yellow",
                   "「圆角卡片 + 左彩条」是 AI 卡片签名；用底色块、字重对比或分隔线。",
                   "border-left solid ×%d" % ex["left_border_accent"])

    # 4) 打分（启发式）
    weights = {"red": 12, "yellow": 4, "hint": 1}
    penalty = sum(weights.get(h["level"], 1) for h in hits.values())
    score = max(0, 100 - penalty)

    hit_list = sorted(hits.values(), key=lambda h: ({"red": 0, "yellow": 1, "hint": 2}.get(h["level"], 3), h["id"]))
    for h in hit_list:
        h["examples"] = h["examples"][:max_hits]

    return {
        "kind": doc["kind"],
        "pages": metrics["pages"],
        "chars": metrics["chars"],
        "score": score,
        "score_note": "启发式风险分（越高越安全）；不是 AI 检测器，不做作者身份判断",
        "hits": hit_list,
        "metrics": metrics,
    }


def render_md(path: str, res: dict) -> str:
    icon = {"red": "🔴", "yellow": "🟡", "hint": "⚪"}
    lines = [
        "# PPT 去 AI 味体检报告", "",
        "- 文件：`%s`" % path,
        "- 类型：%s ｜ 页面/章节：%d ｜ 字数：%d" % (res["kind"], res["pages"], res["chars"]),
        "- **风险分：%d / 100**（%s）" % (res["score"], res["score_note"]), "",
    ]
    counts = {k: sum(1 for h in res["hits"] if h["level"] == k) for k in ("red", "yellow", "hint")}
    lines.append("命中：🔴 %d ｜ 🟡 %d ｜ ⚪ %d" % (counts["red"], counts["yellow"], counts["hint"]))
    lines.append("")

    if res["hits"]:
        lines += ["## 一、命中清单", "", "| 级别 | 规则 | 次数 | 例句 | 建议 |", "|---|---|---|---|---|"]
        for h in res["hits"]:
            exs = h.get("examples") or []
            ex = " / ".join(
                ("p%s：%s" % (e["page"], e["text"]) if e.get("page") else e["text"]) for e in exs[:2]
            ).replace("|", "\\|")
            extra = ""
            if h.get("density_per_1000"):
                extra = "（%.2f/千字）" % h["density_per_1000"]
            lines.append("| %s | %s %s | %d%s | %s | %s |" % (
                icon.get(h["level"], ""), h["id"], h["name"].replace("|", "\\|"),
                h["count"], extra, ex or "—", h["advice"].replace("|", "\\|")))
        lines.append("")
    else:
        lines += ["## 一、命中清单", "", "无命中。", ""]

    m = res["metrics"]
    lines += ["## 二、版式指标", "", "| 指标 | 实测 | 参考线 |", "|---|---|---|"]
    lines.append("| 平均字数/页 | %.0f | 演讲版 ≤100–150；阅读版 ≤420 |" % m["avg_chars_per_page"])
    lines.append("| 单页最多段落/要点 | %d | ≤7（理想 3–5） |" % m["max_chunks_in_page"])
    if m["sizes_per_page"]:
        lines.append("| 单页字号档数 | %s | ≤4 |" % "，".join("p%s=%s" % (k, v) for k, v in m["sizes_per_page"].items()))
        lines.append("| 全 deck 字号档数 | %d | ≤6 |" % m["font_size_count"])
    if m["font_family_count"]:
        lines.append("| 字体家族 | %d（%s） | ≤2 理想，≤3 可接受 |" % (
            m["font_family_count"], "、".join(m["font_families"][:6])))
    if m["color_count"]:
        lines.append("| srgb 色值数 | %d | 提示：≤10；注意主题色未计入 |" % m["color_count"])
    lines.append("| 图片 / 图表 / 矢量 | %d / %d | 图文结合优于纯文字 |" % (m["pictures"], m["charts_or_vectors"]))
    lines.append("| 纯文字页占比 | %.0f%% | ≤70%% |" % (m["text_only_page_ratio"] * 100))
    lines.append("")
    lines += [
        "## 三、模型仍需自行判读的项（脚本判不了）", "",
        "- 语义层：同义重命名、衔接连环过长、高度同构三连、结论提示冒号",
        "- 人审：比喻贴切度、拟人化喻体、三个并列案例是否凑数",
        "- 版式：留白比例、对齐网格、对比度是否 <4.5:1、图片是否拉伸、是否整页截图",
        "- 叙事：标题是否为行动式结论句、是否一页一个观点、是否目录页+感谢聆听",
        "- 详见 `references/copy-deai.md` 与 `references/audit-checklist.md`", "",
        "> 本报告是启发式标注，不证明文本由 AI 写成，也不保证通过任何 AI 检测器。", "",
    ]
    return "\n".join(lines)


def dump_text(doc: dict) -> str:
    out = []
    for pg in doc["pages"]:
        out.append("--- 第 %d 页 ---" % pg["index"])
        out.extend(pg["paragraphs"])
        out.append("")
    return "\n".join(out)


def main() -> int:
    ap = argparse.ArgumentParser(description="ppt-deai audit: 零依赖 PPT 去 AI 味启发式体检")
    ap.add_argument("path", help="文件或目录 (.pptx/.html/.md/.txt)")
    ap.add_argument("--json", action="store_true", help="输出 JSON")
    ap.add_argument("--dump-text", action="store_true", help="输出逐页文本")
    ap.add_argument("--max-hits", type=int, default=3, help="每个规则最多保留的例句数")
    args = ap.parse_args()

    target = args.path
    if not os.path.exists(target):
        print("找不到文件：%s" % target, file=sys.stderr)
        return 2

    files = []
    if os.path.isdir(target):
        for root, _, names in os.walk(target):
            for n in names:
                if os.path.splitext(n)[1].lower() in (".pptx", ".html", ".htm", ".md", ".markdown", ".txt"):
                    files.append(os.path.join(root, n))
    else:
        files = [target]

    if not files:
        print("目录下没有可体检的文件。", file=sys.stderr)
        return 2

    results = []
    for f in files:
        try:
            doc = extract(f)
        except Exception as e:  # noqa: BLE001
            if args.json:
                results.append({"file": f, "error": str(e)})
            else:
                print("跳过 %s：%s" % (f, e), file=sys.stderr)
            continue
        if args.dump_text:
            print(dump_text(doc))
            continue
        res = analyze(doc, max_hits=args.max_hits)
        res["file"] = f
        results.append(res)

    if args.dump_text:
        return 0
    if args.json:
        print(json.dumps(results if len(results) > 1 else results[0], ensure_ascii=False, indent=2))
        return 0
    for res in results:
        if "error" in res:
            continue
        print(render_md(res["file"], res))
        print()
    return 0


if __name__ == "__main__":
    sys.exit(main())
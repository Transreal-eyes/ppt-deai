#!/usr/bin/env python3
"""ppt-deai · 字体配对库与字体体检（仅标准库）

用法:
  python scripts/fonts.py list                 列出 12 套字体配对
  python scripts/fonts.py plan editorial-song  打印某一套配对的 design-system 字体段
  python scripts/fonts.py check deck.pptx      看 deck 用了哪些字体、本机装没装（--json 可存盘）
  python scripts/fonts.py sources              列出可安装的开源 / 免费商用字体
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CATALOG = ROOT / "assets" / "font-pairings.json"

# PowerPoint 里显示的中文字体名 <-> 系统内部的英文名
CN2EN = {
    "微软雅黑": "Microsoft YaHei", "微软雅黑 Light": "Microsoft YaHei Light",
    "宋体": "SimSun", "新宋体": "NSimSun", "黑体": "SimHei", "楷体": "KaiTi",
    "等线": "DengXian", "等线 Light": "DengXian Light", "仿宋": "FangSong",
    "华文中宋": "STZhongsong", "华文宋体": "STSong", "华文楷体": "STKaiti",
    "华文细黑": "STXihei", "华文仿宋": "STFangsong", "华文新魏": "STXinwei",
    "华文行楷": "STXingkai", "华文隶书": "STLiti", "华文琥珀": "STHupo",
    "方正姚体": "FZYaoti", "方正舒体": "FZShuTi", "隶书": "LiSu", "幼圆": "YouYuan",
    "华文彩云": "STCaiyun", "华文中宋": "STZhongsong",
}
EN2CN = {}
for _cn, _en in CN2EN.items():
    EN2CN.setdefault(_en.lower(), _cn)


def load_catalog() -> dict:
    return json.loads(CATALOG.read_text(encoding="utf-8"))


def _norm_names(raw_names):
    """把注册表 / fc-list 里的名字拆成可比对的 family 集合。"""
    out = set()
    for raw in raw_names:
        s = re.sub(r"\((TrueType|OpenType|All Res|TrueType Collection|OpenType Collection)\)", "", raw, flags=re.I)
        parts = [s]
        if "&" in s:
            parts = s.split("&")
        for p in parts:
            p = p.strip()
            if not p:
                continue
            out.add(p.lower())
            for suf in (" bold", " italic", " bold italic", " light", " semibold", " semilight", " medium", " regular", " black", " heavy", " condensed", " demi bold", " demi"):
                if p.lower().endswith(suf):
                    out.add(p[: -len(suf)].strip().lower())
    return out


def installed_fonts() -> set:
    names = set()
    if os.name == "nt":
        try:
            import winreg
            for hive in (winreg.HKEY_LOCAL_MACHINE, winreg.HKEY_CURRENT_USER):
                try:
                    key = winreg.OpenKey(hive, r"SOFTWARE\Microsoft\Windows NT\CurrentVersion\Fonts")
                except OSError:
                    continue
                i = 0
                while True:
                    try:
                        name, _val, _typ = winreg.EnumValue(key, i)
                    except OSError:
                        break
                    names.add(name)
                    i += 1
        except Exception:
            pass
        # 文件名的兜底（有些字体只登记了文件名）
        for d in (Path(os.environ.get("WINDIR", r"C:\Windows")) / "Fonts",
                  Path(os.environ.get("LOCALAPPDATA", "")) / "Microsoft" / "Windows" / "Fonts"):
            if d.is_dir():
                for f in d.iterdir():
                    if f.suffix.lower() in (".ttf", ".ttc", ".otf"):
                        names.add(f.stem)
        return _norm_names(names)
    # macOS / Linux
    try:
        import subprocess
        raw = subprocess.run(["fc-list", ":", "family"], capture_output=True, text=True, timeout=15).stdout
        for line in raw.splitlines():
            for part in line.split(","):
                names.add(part)
    except Exception:
        for d in ("/System/Library/Fonts", "/Library/Fonts", str(Path.home() / "Library/Fonts"),
                  "/usr/share/fonts", "/usr/local/share/fonts", str(Path.home() / ".fonts")):
            p = Path(d)
            if p.is_dir():
                for root, _dirs, files in os.walk(p):
                    for f in files:
                        if f.lower().endswith((".ttf", ".ttc", ".otf")):
                            names.add(Path(f).stem)
    return _norm_names(names)


def is_installed(font: str, installed: set) -> bool:
    cands = {font.lower()}
    if font in CN2EN:
        cands.add(CN2EN[font].lower())
    if font.lower() in EN2CN:
        cands.add(EN2CN[font.lower()].lower())
    # 去掉常见的字重后缀再试一次
    base = re.sub(r"\s+(Semibold|Semilight|Light|Bold|Regular|Black|Medium)$", "", font, flags=re.I)
    cands.add(base.lower())
    if base in CN2EN:
        cands.add(CN2EN[base].lower())
    return any(c in installed for c in cands)


def deck_fonts(pptx: Path):
    """读 slideN.xml 里每个「有字的 run」的 latin / ea / cs 字体（忽略纯空白占位 run 与主题引用 +xx）。"""
    import xml.etree.ElementTree as ET
    A = "{http://schemas.openxmlformats.org/drawingml/2006/main}"
    per_slide = {}
    total = {}
    with zipfile.ZipFile(pptx) as z:
        slides = sorted([n for n in z.namelist() if re.match(r"ppt/slides/slide\d+\.xml$", n)],
                        key=lambda n: int(re.search(r"slide(\d+)", n).group(1)))
        for n in slides:
            xml = z.read(n).decode("utf-8", "ignore")
            faces = set()
            try:
                root = ET.fromstring(xml)
            except ET.ParseError:
                root = None
            if root is not None:
                for p in root.iter(A + "p"):
                    for r in p.findall(A + "r"):
                        t_el = r.find(A + "t")
                        text = (t_el.text or "") if t_el is not None else ""
                        if not text.strip():
                            continue
                        rPr = r.find(A + "rPr")
                        if rPr is None:
                            continue
                        for tag in ("latin", "ea", "cs"):
                            el = rPr.find(A + tag)
                            if el is not None:
                                tf = (el.get("typeface") or "").strip()
                                if tf and not tf.startswith("+"):
                                    faces.add(tf)
            per_slide[n] = sorted(faces)
            for f in faces:
                total[f] = total.get(f, 0) + 1
    return per_slide, total


def cmd_list(args):
    cat = load_catalog()
    print("%-16s %-10s %-28s %-30s %s" % ("id", "名称", "标题字（中文 / 西文）", "正文字（中文 / 西文）", "气质"))
    print("-" * 120)
    for p in cat["pairings"]:
        print("%-16s %-10s %-28s %-30s %s" % (
            p["id"], p["name"], "%s / %s" % (p["display_cn"], p["display_latin"]),
            "%s / %s" % (p["body_cn"], p["body_latin"]), p["mood"]))


def cmd_sources(args):
    cat = load_catalog()
    print("可安装的开源 / 免费商用字体：")
    for f in cat["installable_open_fonts"]:
        print("- %s ｜ %s ｜ %s\n  %s" % (f["name"], f["role"], f["license"], f["url"]))


def cmd_plan(args):
    cat = load_catalog()
    hit = [p for p in cat["pairings"] if p["id"] == args.id]
    if not hit:
        sys.exit("没有这个 pairing: %s（用 list 查看）" % args.id)
    p = hit[0]
    print("## 字体配对 · %s（%s）" % (p["name"], p["id"]))
    print("- 风格系统：%s ｜ 气质：%s" % (" / ".join(p["styles"]), p["mood"]))
    print("- 标题字 display：中文 %s ＋ 西文 %s" % (p["display_cn"], p["display_latin"]))
    print("- 正文字 body：中文 %s ＋ 西文 %s" % (p["body_cn"], p["body_latin"]))
    print("- 等宽 mono：%s（只给代码 / 命令 / 目录树 / 数据标签）" % p["mono"])
    print("- 字号阶梯（5 档，全 deck 不超 6）：96 / 40 / 26 / 16 / 12")
    print("- 许可提示：%s ｜ 可移植性：%s" % (p["license"], p["portable"]))
    print()
    print("写进 design-system.md 的字体 token：")
    print("  display_cn=%s; display_latin=%s; body_cn=%s; body_latin=%s; mono=%s" % (
        p["display_cn"], p["display_latin"], p["body_cn"], p["body_latin"], p["mono"]))


def cmd_check(args):
    pptx = Path(args.pptx)
    if not pptx.exists():
        sys.exit("找不到文件: %s" % pptx)
    per_slide, total = deck_fonts(pptx)
    inst = installed_fonts()
    rows = []
    for f, n in sorted(total.items(), key=lambda kv: -kv[1]):
        rows.append({"font": f, "uses": n, "installed": is_installed(f, inst)})
    missing = [r["font"] for r in rows if not r["installed"]]
    report = {"file": str(pptx), "families": len(rows), "fonts": rows, "missing": missing}
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
        return
    print("文件：%s" % pptx.name)
    print("字体家族：%d 个（≤3 最佳，>3 会触发 audit L02）" % len(rows))
    for r in rows:
        print("  %s %-24s 出现 %d 次" % ("✓" if r["installed"] else "✗", r["font"], r["uses"]))
    if missing:
        print("\n本机缺字体：%s" % "、".join(missing))
        print("→ 换成本机有的同气质字体，或在交付说明里附带安装指引（见 references/typography.md）。")
    else:
        print("\n所有字体本机都已安装。")
    print("\n每页用字：")
    for n, faces in per_slide.items():
        idx = re.search(r"slide(\d+)", n).group(1)
        print("  p%s: %s" % (idx, "、".join(faces) or "（继承母版）"))


def main():
    ap = argparse.ArgumentParser(description="ppt-deai 字体配对与体检")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("list").set_defaults(func=cmd_list)
    sub.add_parser("sources").set_defaults(func=cmd_sources)
    p = sub.add_parser("plan"); p.add_argument("id"); p.set_defaults(func=cmd_plan)
    p = sub.add_parser("check"); p.add_argument("pptx"); p.add_argument("--json", action="store_true"); p.set_defaults(func=cmd_check)
    args = ap.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
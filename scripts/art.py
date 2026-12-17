#!/usr/bin/env python3
"""ppt-deai · 配图落位工具（需要 python-pptx：pip install python-pptx）

给原生 .pptx 的指定页放一张图，按图位自动「铺满裁切」(cover) 或「完整放入」(contain)，
不拉伸变形；可选垫一层压暗蒙版，方便在图上压字。

用法:
  python scripts/art.py add deck.pptx --slide 1 --image cover.jpg --box 0,0,13.333,7.5
  python scripts/art.py add deck.pptx --slide 4 --image p4.png --box 8.2,1.9,4.4,3.6 --fit contain --back
  python scripts/art.py add deck.pptx --slide 1 --image cover.jpg --box 0,0,13.333,7.5 --scrim 000000:55
  python scripts/art.py add deck.pptx --slide all --image assets/bg-paper.png --box 0,0,13.333,7.5 --back
  python scripts/art.py info deck.pptx

--slide 支持 1 / 1,3,5 / 1-5 / all（铺全套背景底纹用 all）。
坐标单位是英寸（幻灯片 16:9 = 13.333 x 7.5）。--out 不传则原地改（先自动备份 .bak.pptx）。
"""
from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path

try:
    from pptx import Presentation
    from pptx.dml.color import RGBColor
    from pptx.oxml.ns import qn
    from pptx.util import Inches, Pt
    from lxml import etree
except ImportError:  # pragma: no cover
    sys.exit("art.py 需要 python-pptx 和 lxml：pip install python-pptx")


def _parse_box(text: str):
    parts = [float(x) for x in text.replace("，", ",").split(",")]
    if len(parts) != 4:
        sys.exit("--box 要 4 个数：左,上,宽,高（英寸）")
    return parts


def _float_box(v):
    return [round(float(x) / 914400.0, 3) for x in v]


def _add_scrim(slide, left, top, width, height, hexcolor: str, transparency: int):
    from pptx.enum.shapes import MSO_SHAPE
    shp = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, top, width, height)
    shp.line.fill.background()
    shp.shadow.inherit = False
    shp.fill.solid()
    shp.fill.fore_color.rgb = RGBColor.from_string(hexcolor.upper())
    solid = shp.fill._xPr.find(qn("a:solidFill"))
    srgb = solid.find(qn("a:srgbClr"))
    alpha = etree.SubElement(srgb, qn("a:alpha"))
    alpha.set("val", str(int(round((100 - transparency) * 1000))))
    if shp.has_text_frame:
        shp.text_frame.text = ""
    return shp


def _parse_slides(text: str, total: int):
    """--slide 1 / 3 / '1,3,5' / '1-4' / all"""
    t = str(text).strip().lower()
    if t == "all":
        return list(range(1, total + 1))
    out = []
    for part in t.replace("，", ",").split(","):
        part = part.strip()
        if not part:
            continue
        if "-" in part:
            a, _, b = part.partition("-")
            try:
                out.extend(range(int(a), int(b) + 1))
            except ValueError:
                sys.exit("--slide 解析失败：%s（支持 1 / 1,3,5 / 1-5 / all）" % text)
        else:
            try:
                out.append(int(part))
            except ValueError:
                sys.exit("--slide 解析失败：%s（支持 1 / 1,3,5 / 1-5 / all）" % text)
    out = sorted(set(out))
    if not out or out[0] < 1 or out[-1] > total:
        sys.exit("--slide 超范围：这份 deck 只有 %d 页" % total)
    return out


def _place(slide, img, args, l_in, t_in, w_in, h_in):
    left, top, width, height = Inches(l_in), Inches(t_in), Inches(w_in), Inches(h_in)

    # 先无尺寸加入，读原始宽高比
    pic = slide.shapes.add_picture(str(img), left, top, width, height)
    nat_w, nat_h = pic.image.size  # px
    box_ar = w_in / h_in
    img_ar = nat_w / nat_h

    if args.fit == "cover":
        if img_ar > box_ar:
            # 图更宽：裁左右
            keep = box_ar / img_ar
            c = 1.0 - keep
            if args.anchor in ("left", "top"):
                pic.crop_left, pic.crop_right = 0.0, c
            elif args.anchor in ("right", "bottom"):
                pic.crop_left, pic.crop_right = c, 0.0
            else:
                pic.crop_left = pic.crop_right = c / 2
        else:
            # 图更高：裁上下
            keep = img_ar / box_ar
            c = 1.0 - keep
            if args.anchor in ("top", "left"):
                pic.crop_top, pic.crop_bottom = 0.0, c
            elif args.anchor in ("bottom", "right"):
                pic.crop_top, pic.crop_bottom = c, 0.0
            else:
                pic.crop_top = pic.crop_bottom = c / 2
        pic.left, pic.top, pic.width, pic.height = left, top, width, height
    else:  # contain
        if img_ar > box_ar:
            nw = width
            nh = int(width / img_ar)
        else:
            nh = height
            nw = int(height * img_ar)
        if args.anchor in ("top", "left"):
            nl, nt = left, top
        elif args.anchor in ("bottom", "right"):
            nl, nt = left + (width - nw), top + (height - nh)
        else:
            nl, nt = left + (width - nw) // 2, top + (height - nh) // 2
        pic.left, pic.top, pic.width, pic.height = int(nl), int(nt), int(nw), int(nh)

    pic.name = args.name or ("图位 · " + img.stem)
    if args.alt:
        pic._element.nvPicPr.cNvPr.set("descr", args.alt)

    if args.back:
        spTree = slide.shapes._spTree
        spTree.remove(pic._element)
        spTree.insert(2, pic._element)

    if args.scrim:
        color, _, trans = args.scrim.partition(":")
        trans = int(trans) if trans else 45
        _add_scrim(slide, left, top, width, height, color, trans)

    return pic


def cmd_add(args):
    src = Path(args.deck)
    if not src.exists():
        sys.exit("找不到 deck: %s" % src)
    img = Path(args.image)
    if not img.exists():
        sys.exit("找不到图片: %s" % img)
    out = Path(args.out) if args.out else src
    if out == src and not args.no_backup:
        bak = src.with_suffix(src.suffix + ".bak.pptx")
        shutil.copyfile(src, bak)

    prs = Presentation(str(src))
    targets = _parse_slides(args.slide, len(prs.slides))
    l_in, t_in, w_in, h_in = _parse_box(args.box)

    for num in targets:
        slide = prs.slides[num - 1]
        pic = _place(slide, img, args, l_in, t_in, w_in, h_in)
        print("OK  slide=%d  %s  fit=%s  box=%s  -> %s" % (num, img.name, args.fit, args.box, out))
        print("    落位：left=%.2f top=%.2f w=%.2f h=%.2f in  crop(l,r,t,b)=(%.2f, %.2f, %.2f, %.2f)" % (
            pic.left / 914400, pic.top / 914400, pic.width / 914400, pic.height / 914400,
            pic.crop_left, pic.crop_right, pic.crop_top, pic.crop_bottom))

    prs.save(str(out))


def cmd_info(args):
    prs = Presentation(str(args.deck))
    print("deck: %s  页数: %d  尺寸: %.2f x %.2f in" % (
        args.deck, len(prs.slides), prs.slide_width / 914400, prs.slide_height / 914400))
    for i, slide in enumerate(prs.slides, 1):
        pics = [s for s in slide.shapes if s.shape_type == 13]  # MSO_SHAPE_TYPE.PICTURE
        if not pics:
            print("  p%s 没有图片" % str(i).ljust(2))
            continue
        for s in pics:
            print("  p%-3s %-24s pos=(%.2f, %.2f) size=%.2f x %.2f" % (
                str(i), (s.name or "")[:24], s.left / 914400, s.top / 914400,
                s.width / 914400, s.height / 914400))


def main():
    ap = argparse.ArgumentParser(description="ppt-deai 配图落位（cover/contain，不拉伸）")
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("add")
    a.add_argument("deck")
    a.add_argument("--slide", required=True, help="页码：1 / 1,3,5 / 1-5 / all")
    a.add_argument("--image", required=True)
    a.add_argument("--box", required=True, help="左,上,宽,高（英寸）")
    a.add_argument("--fit", choices=["cover", "contain"], default="cover")
    a.add_argument("--anchor", choices=["center", "top", "bottom", "left", "right"], default="center")
    a.add_argument("--back", action="store_true", help="放到最底层（当底图）")
    a.add_argument("--scrim", default="", help="压暗蒙版 颜色:透明度，如 000000:55")
    a.add_argument("--name", default="")
    a.add_argument("--alt", default="")
    a.add_argument("--out", default="")
    a.add_argument("--no-backup", action="store_true")
    a.set_defaults(func=cmd_add)
    b = sub.add_parser("info")
    b.add_argument("deck")
    b.set_defaults(func=cmd_info)
    args = ap.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
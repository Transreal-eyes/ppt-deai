#!/usr/bin/env python3
"""ppt-deai · 背景纹理生成器（纯 Python 标准库，零依赖）

解决「每一页都是单一的纯白纸」：生成低对比、同色系的背景底纹，再用
`python scripts/art.py add deck.pptx --slide all --image bg.png --box 0,0,13.333,7.5 --back`
铺到整份 deck 的最底层。

样式：
  paper     纸纹：暖纸底 + 低频云斑 + 细颗粒 + 稀疏纸纤维 + 轻暗角（默认，最稳）
  halftone  网点：纸纹底 + 一角渐隐的印刷网点（riso / 编辑风 hero 页）
  grid      栅格：纸纹底 + 12 列细网格线（瑞士 / 工程风）
  wash      淡彩：纸纹底 + 一角极淡的 accent（或 ink）斜向晕染

用法：
  python scripts/bg.py list
  python scripts/bg.py make paper    --paper F7F5F0 --out assets/bg-paper.png
  python scripts/bg.py make halftone --paper F7F5F0 --ink 1A1A1A --accent C4342A --out assets/bg-halftone.png
  python scripts/bg.py make grid     --paper F7F5F0 --ink 1A1A1A --out assets/bg-grid.png
  python scripts/bg.py make wash     --paper F7F5F0 --accent C4342A --out assets/bg-wash.png

纪律：对比度极低（默认整幅明度 ±3–5%，网点 / 网格 alpha ≤10%），不抢字；
正文对比仍要 ≥4.5:1；纹理只做底，不要把整页做成花背景。
"""
from __future__ import annotations

import argparse
import math
import random
import struct
import sys
import zlib
from pathlib import Path

STYLES = ("paper", "halftone", "grid", "wash")


# --------------------------------------------------------------------------- #
# PNG writer (stdlib)
# --------------------------------------------------------------------------- #
def _chunk(tag: bytes, data: bytes) -> bytes:
    return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)


def write_png(path, width, height, rows):
    raw = b"".join(b"\x00" + bytes(r) for r in rows)
    ihdr = struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0)
    data = b"\x89PNG\r\n\x1a\n" + _chunk(b"IHDR", ihdr) + _chunk(b"IDAT", zlib.compress(raw, 9)) + _chunk(b"IEND", b"")
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    Path(path).write_bytes(data)


def hex_rgb(text: str):
    s = text.strip().lstrip("#")
    if len(s) == 3:
        s = "".join(c * 2 for c in s)
    if len(s) != 6:
        sys.exit("颜色要 6 位 hex（如 F7F5F0）：%s" % text)
    return tuple(int(s[i:i + 2], 16) for i in (0, 2, 4))


def clamp(v):
    return 0 if v < 0 else (255 if v > 255 else int(v + 0.5))


# --------------------------------------------------------------------------- #
# canvas helpers
# --------------------------------------------------------------------------- #
class Canvas:
    """float RGB 画布：每像素 [r, g, b]。"""

    def __init__(self, width, height, rgb):
        self.w, self.h = width, height
        self.rgb = rgb
        base_r, base_g, base_b = rgb
        self.px = [bytearray(bytes((base_r, base_g, base_b)) * width) for _ in range(height)]

    def add_luma(self, x, y, d):
        if 0 <= x < self.w and 0 <= y < self.h:
            row = self.px[y]
            i = x * 3
            row[i] = clamp(row[i] + d)
            row[i + 1] = clamp(row[i + 1] + d)
            row[i + 2] = clamp(row[i + 2] + d)

    def blend(self, x, y, color, alpha):
        if 0 <= x < self.w and 0 <= y < self.h and alpha > 0:
            row = self.px[y]
            i = x * 3
            inv = 1.0 - alpha
            row[i] = clamp(row[i] * inv + color[0] * alpha)
            row[i + 1] = clamp(row[i + 1] * inv + color[1] * alpha)
            row[i + 2] = clamp(row[i + 2] * inv + color[2] * alpha)

    def rows(self):
        return self.px


def paper_field(cv: Canvas, strength: float, seed: int, grain=1.0):
    """在 cv 上叠纸纹：低频云斑 + 细颗粒 + 稀疏纤维 + 轻暗角。"""
    w, h = cv.w, cv.h
    rng = random.Random(seed)
    gw, gh = 26, 16
    grid = [[rng.uniform(-1.0, 1.0) for _ in range(gw + 1)] for _ in range(gh + 1)]

    # 低频云斑：双线性插值，幅度 ±3*strength
    mottle = 3.0 * strength
    for y in range(h):
        gy = y / (h - 1) * gh
        y0 = min(int(gy), gh - 1)
        ty = gy - y0
        g0, g1 = grid[y0], grid[y0 + 1]
        row = cv.px[y]
        for x in range(w):
            gx = x / (w - 1) * gw
            x0 = min(int(gx), gw - 1)
            tx = gx - x0
            v = (g0[x0] * (1 - tx) + g0[x0 + 1] * tx) * (1 - ty) + (g1[x0] * (1 - tx) + g1[x0 + 1] * tx) * ty
            d = int(round(v * mottle))
            if d:
                i = x * 3
                row[i] = clamp(row[i] + d)
                row[i + 1] = clamp(row[i + 1] + d)
                row[i + 2] = clamp(row[i + 2] + d)

    # 细颗粒：±1–3 级，幅度随 strength 走
    sigma = 1.6 * strength * grain
    for y in range(h):
        row = cv.px[y]
        for x in range(w):
            if rng.random() < 0.5:
                continue
            d = int(round(rng.gauss(0.0, sigma)))
            if d:
                i = x * 3
                row[i] = clamp(row[i] + d)
                row[i + 1] = clamp(row[i + 1] + d)
                row[i + 2] = clamp(row[i + 2] + d)

    # 稀疏纸纤维：短线段，略深或略浅
    n_fiber = int(w * h / 4200 * strength)
    for _ in range(n_fiber):
        x = rng.uniform(0, w - 1)
        y = rng.uniform(0, h - 1)
        ang = rng.uniform(-0.35, 0.35) + (0 if rng.random() < 0.7 else math.pi / 2)
        ln = rng.randint(6, 26)
        amp = rng.choice((-1, 1)) * rng.uniform(1.2, 2.8) * strength
        dx, dy = math.cos(ang), math.sin(ang)
        for k in range(ln):
            cv.add_luma(int(x + dx * k), int(y + dy * k), amp)

    # 轻暗角：四边最多 -4*strength
    vig = 4.0 * strength
    cx, cy = (w - 1) / 2.0, (h - 1) / 2.0
    for y in range(h):
        ny = (y - cy) / cy
        row = cv.px[y]
        for x in range(w):
            nx = (x - cx) / cx
            r = math.sqrt((nx * nx + ny * ny) * 0.5)
            d = -vig * max(0.0, r - 0.55) / 0.45
            if d < -0.4:
                di = int(round(d))
                i = x * 3
                row[i] = clamp(row[i] + di)
                row[i + 1] = clamp(row[i + 1] + di)
                row[i + 2] = clamp(row[i + 2] + di)


def add_halftone(cv: Canvas, ink, strength: float, corner: str = "br"):
    """一角渐隐的印刷网点：网格间距按短边 / 72，点径随到焦点的距离铺开。"""
    w, h = cv.w, cv.h
    spacing = max(8, int(round(min(w, h) / 72.0)))
    fx = w * (1.02 if corner[1] == "r" else -0.02)
    fy = h * (1.05 if corner[0] == "b" else -0.05)
    max_r = spacing * 0.44 * strength
    max_alpha = 0.16 * min(1.2, strength)
    y = spacing // 2
    while y < h + spacing:
        x = spacing // 2
        while x < w + spacing:
            dist = math.hypot((x - fx) / w, (y - fy) / h)
            t = max(0.0, 1.0 - dist / 0.72) ** 1.7
            r = max_r * t
            if r > 0.35:
                alpha = max_alpha * t
                for yy in range(int(y - r) - 1, int(y + r) + 2):
                    for xx in range(int(x - r) - 1, int(x + r) + 2):
                        if (xx - x) ** 2 + (yy - y) ** 2 <= r * r:
                            cv.blend(xx, yy, ink, alpha)
            x += spacing
        y += spacing


def add_grid(cv: Canvas, ink, strength: float):
    """12 列瑞士栅格细线（2px，alpha ≤10%）。"""
    w, h = cv.w, cv.h
    alpha = 0.10 * min(1.2, strength)
    cols = 12
    for i in range(cols + 1):
        x = int(round(i * (w - 1) / cols))
        for dx in (0, 1):
            for y in range(h):
                cv.blend(x + dx, y, ink, alpha)


def add_wash(cv: Canvas, tint, strength: float, corner: str = "tr"):
    """一角极淡的斜向晕染（alpha ≤8%，向中心渐隐）。"""
    w, h = cv.w, cv.h
    max_alpha = 0.085 * min(1.2, strength)
    cx = w * (0.92 if corner[1] == "r" else 0.08)
    cy = h * (0.10 if corner[0] == "t" else 0.90)
    rad = max(w, h) * 0.85
    for y in range(h):
        for x in range(w):
            d = math.hypot(x - cx, y - cy) / rad
            if d < 1.0:
                t = (1.0 - d) ** 1.8
                cv.blend(x, y, tint, max_alpha * t)


# --------------------------------------------------------------------------- #
# styles
# --------------------------------------------------------------------------- #
def make_style(style, opts):
    paper = hex_rgb(opts.paper)
    ink = hex_rgb(opts.ink)
    accent = hex_rgb(opts.accent)
    w, h, s, seed = opts.width, opts.height, opts.strength, opts.seed
    corner = opts.corner or ("tr" if style == "wash" else "br")

    cv = Canvas(w, h, paper)
    if style == "paper":
        paper_field(cv, s, seed)
    elif style == "halftone":
        paper_field(cv, s * 0.8, seed)
        add_halftone(cv, ink, s, corner)
    elif style == "grid":
        paper_field(cv, s * 0.8, seed)
        add_grid(cv, ink, s)
    elif style == "wash":
        paper_field(cv, s * 0.8, seed)
        add_wash(cv, accent, s, corner)
    else:
        sys.exit("未知样式 %s（可用：%s）" % (style, " / ".join(STYLES)))
    return cv


def cmd_list(_args):
    print("背景纹理样式（低对比，铺在 deck 最底层）：")
    print("  paper     纸纹：暖纸底 + 云斑 + 细颗粒 + 纸纤维 + 轻暗角（默认推荐）")
    print("  halftone  纸纹 + 一角渐隐的印刷网点（编辑风 / riso 风 hero 页）")
    print("  grid      纸纹 + 12 列细网格线（瑞士 / 工程风）")
    print("  wash      纸纹 + 一角极淡的 accent 晕染")
    print("铺到整份 deck：python scripts/art.py add deck.pptx --slide all --image assets/bg.png --box 0,0,13.333,7.5 --back")


def cmd_make(args):
    cv = make_style(args.style, args)
    write_png(args.out, cv.w, cv.h, cv.rows())
    size = Path(args.out).stat().st_size
    print("OK  style=%s  %dx%d  strength=%.2f  -> %s (%.0f KB)" % (args.style, cv.w, cv.h, args.strength, args.out, size / 1024.0))


def main():
    ap = argparse.ArgumentParser(description="ppt-deai 背景纹理生成（纯标准库，零依赖）")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("list", help="列出可用背景样式")
    m = sub.add_parser("make", help="生成一张背景底纹 PNG")
    m.add_argument("style", choices=STYLES)
    m.add_argument("--out", required=True)
    m.add_argument("--paper", default="F7F5F0", help="底纸色（默认 F7F5F0）")
    m.add_argument("--ink", default="1A1A1A", help="网点 / 网格的颜色（默认 1A1A1A）")
    m.add_argument("--accent", default="C4342A", help="wash 用的强调色（默认 C4342A）")
    m.add_argument("--width", type=int, default=1920)
    m.add_argument("--height", type=int, default=1080)
    m.add_argument("--strength", type=float, default=1.0, help="纹理强度，0.5 很淡 / 1.0 标准 / 1.4 明显")
    m.add_argument("--corner", choices=["tl", "tr", "bl", "br"], default=None, help="halftone / wash 的着重点（默认 halftone=br，wash=tr）")
    m.add_argument("--seed", type=int, default=7)
    args = ap.parse_args()
    if args.cmd == "list":
        cmd_list(args)
    else:
        cmd_make(args)


if __name__ == "__main__":
    main()
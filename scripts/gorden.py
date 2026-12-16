#!/usr/bin/env python3
"""ppt-deai · GordenPPTSkill 模板底座桥接（仅标准库）

把 GordenSun/GordenPPTSkill 的 20+ 套中文 PPT 模板当成可选「底层版式库」：
按需从原仓库拉取到自己机器上（不随 ppt-deai 分发），列出模板，读模板简介和版面结构，
再调用它自己的 build_pptx.py 按 edits.json 选页换字。

用法:
  python scripts/gorden.py fetch [--only slug1,slug2] [--dir PATH] [--mirror auto]
  python scripts/gorden.py status [--dir PATH]
  python scripts/gorden.py list
  python scripts/gorden.py show minimal-business-summary
  python scripts/gorden.py build minimal-business-summary edits.json out.pptx

许可提醒：GordenPPTSkill 的脚本与元数据是 MIT；templates/ 下的 template.pptx 与预览图
来自第三方模板作者，仅限个人学习研究、非商业使用，且不随本仓库再分发。
"""
from __future__ import annotations

import argparse
import io
import json
import os
import re
import shutil
import subprocess
import sys
import urllib.request
import zipfile
from pathlib import Path

REPO = "https://github.com/GordenSun/GordenPPTSkill"
ZIP_MIRRORS = {
    "github": "https://codeload.github.com/GordenSun/GordenPPTSkill/zip/refs/heads/main",
    "ghproxy": "https://ghproxy.net/https://github.com/GordenSun/GordenPPTSkill/archive/refs/heads/main.zip",
    "gh-proxy": "https://gh-proxy.com/https://github.com/GordenSun/GordenPPTSkill/archive/refs/heads/main.zip",
}
DEFAULT_DIR = Path.home() / ".ppt-deai" / "packs" / "GordenPPTSkill"
LICENSE_NOTE = "许可提醒：模板仅限个人学习研究、非商业使用；由你本机从原仓库拉取，ppt-deai 不再分发。"


def _headers():
    return {"User-Agent": "ppt-deai/1.1 (+https://github.com/Transreal-eyes/ppt-deai)"}


def resolve_pack(d: str | None) -> Path:
    p = Path(d).expanduser() if d else DEFAULT_DIR
    return p


def _download(url: str, dst: Path, timeout=60):
    req = urllib.request.Request(url, headers=_headers())
    with urllib.request.urlopen(req, timeout=timeout) as r, open(dst, "wb") as f:
        total = r.headers.get("Content-Length")
        done = 0
        while True:
            chunk = r.read(1 << 20)
            if not chunk:
                break
            f.write(chunk)
            done += len(chunk)
            if sys.stdout.isatty():
                if total:
                    sys.stdout.write("\r  下载 %.1f / %.1f MB" % (done / 1e6, int(total) / 1e6))
                else:
                    sys.stdout.write("\r  下载 %.1f MB" % (done / 1e6))
                sys.stdout.flush()
    if sys.stdout.isatty():
        sys.stdout.write("\n")


def _extract(zpath: Path, dest: Path, only: list[str] | None):
    kept = 0
    with zipfile.ZipFile(zpath) as z:
        for info in z.infolist():
            if info.is_dir():
                continue
            parts = info.filename.split("/", 1)
            if len(parts) < 2:
                continue
            rel = parts[1]
            # 防目录穿越
            if ".." in Path(rel).parts:
                continue
            if only:
                top_ok = "/" not in rel
                idx_ok = rel == "templates/INDEX.md"
                slug_ok = any(rel.startswith("templates/%s/" % s) for s in only)
                if not (top_ok or idx_ok or slug_ok):
                    continue
            target = dest / rel
            target.parent.mkdir(parents=True, exist_ok=True)
            with z.open(info) as src, open(target, "wb") as out:
                shutil.copyfileobj(src, out)
            kept += 1
    return kept


def cmd_fetch(args):
    dest = resolve_pack(args.dir)
    only = [s.strip() for s in args.only.split(",") if s.strip()] if args.only else None
    order = ["github", "ghproxy", "gh-proxy"] if args.mirror == "auto" else [args.mirror]
    dest.parent.mkdir(parents=True, exist_ok=True)
    tmp = dest.parent / "gorden-pack.zip.part"
    ok = False
    for name in order:
        url = ZIP_MIRRORS.get(name)
        if not url:
            continue
        print("→ 从 %s 拉取 GordenPPTSkill（约 90 MB，一次即可）…" % name)
        try:
            _download(url, tmp)
            ok = True
            break
        except Exception as e:  # noqa: BLE001
            print("  失败：%s" % e)
    if not ok:
        sys.exit("所有通道都失败。可手动 git clone %s 后放到 %s" % (REPO, dest))
    if dest.exists():
        shutil.rmtree(dest, ignore_errors=True)
    dest.mkdir(parents=True, exist_ok=True)
    n = _extract(tmp, dest, only)
    try:
        tmp.unlink()
    except OSError:
        pass
    ver = (dest / "VERSION").read_text(encoding="utf-8").strip() if (dest / "VERSION").exists() else "?"
    print("OK  解压 %d 个文件 → %s（GordenPPTSkill v%s）" % (n, dest, ver))
    print("    " + LICENSE_NOTE)


def cmd_status(args):
    dest = resolve_pack(args.dir)
    if not dest.exists():
        print("未安装模板底座。先跑：python scripts/gorden.py fetch")
        return
    ver = (dest / "VERSION").read_text(encoding="utf-8").strip() if (dest / "VERSION").exists() else "?"
    tdir = dest / "templates"
    slugs = sorted([d.name for d in tdir.iterdir() if d.is_dir()]) if tdir.is_dir() else []
    have_pptx = [s for s in slugs if (tdir / s / "template.pptx").exists()]
    print("位置：%s" % dest)
    print("版本：v%s ｜ 模板目录：%d 个 ｜ 带 template.pptx：%d 个" % (ver, len(slugs), len(have_pptx)))
    if len(have_pptx) < len(slugs):
        print("（当初用 --only 只拉了部分模板；需要别的再 fetch 一次不带 --only）")


def cmd_list(args):
    dest = resolve_pack(args.dir)
    idx = dest / "templates" / "INDEX.md"
    if not idx.exists():
        sys.exit("还没拉模板底座：python scripts/gorden.py fetch")
    rows = []
    for line in idx.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^\|\s*`([a-z0-9\-]+)`\s*\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|", line)
        if m:
            rows.append(m.groups())
    if args.json:
        print(json.dumps([dict(zip(["slug", "name", "pages", "color", "style"], r)) for r in rows], ensure_ascii=False, indent=2))
        return
    print("%-26s %-22s %-4s %-24s %s" % ("slug", "名称", "页数", "主色", "风格"))
    print("-" * 110)
    for slug, name, pages, color, style in rows:
        print("%-26s %-22s %-4s %-24s %s" % (slug, name, pages, color, style))


def cmd_show(args):
    dest = resolve_pack(args.dir)
    tdir = dest / "templates" / args.slug
    if not tdir.is_dir():
        sys.exit("没有这个模板：%s（先 fetch，或跑 list 看全名）" % args.slug)
    intro = tdir / "intro.md"
    if intro.exists():
        print(intro.read_text(encoding="utf-8"))
    detail = tdir / "detail.json"
    if detail.exists():
        d = json.loads(detail.read_text(encoding="utf-8"))
        print("\n=== 页面结构（共 %d 页）===" % len(d.get("pages", [])))
        for p in d.get("pages", []):
            print("p%-2d %-16s %s" % (p.get("slide_number", 0), p.get("role", ""), (p.get("use_for") or p.get("layout") or "")[:64]))
        print("\ntype_scale:", " / ".join("%spt×%d" % (t.get("size_pt"), t.get("slot_count", 0)) for t in d.get("type_scale", [])[:8]))
    print("\n文件：")
    for f in ("template.pptx", "detail.json", "preview.png", "intro.md"):
        print("  %s%s" % (tdir / f, "" if (tdir / f).exists() else "  （缺）"))


def cmd_build(args):
    dest = resolve_pack(args.dir)
    tdir = dest / "templates" / args.slug
    tpl = tdir / "template.pptx"
    det = tdir / "detail.json"
    script = dest / "scripts" / "build_pptx.py"
    for f in (tpl, script):
        if not f.exists():
            sys.exit("缺文件：%s（先 fetch，且不要用 --only 跳过该模板）" % f)
    cmd = [sys.executable, str(script), str(tpl), args.edits, args.out, "--detail", str(det)]
    if args.strict:
        cmd.append("--strict")
    print("→ " + " ".join(cmd))
    rc = subprocess.call(cmd)
    if rc == 0:
        print("OK  产出：%s（下一步：python scripts/audit.py %s）" % (args.out, args.out))
    sys.exit(rc)


def cmd_render(args):
    dest = resolve_pack(args.dir)
    script = dest / "scripts" / "render_slides.py"
    if not script.exists():
        sys.exit("缺 render_slides.py：先 fetch")
    rc = subprocess.call([sys.executable, str(script), args.pptx, args.outdir])
    if rc != 0:
        print("渲染失败（常见原因：Windows 上没有 LibreOffice / pdftoppm）。")
        print("Windows 可以直接用 PowerPoint COM 导出 PNG，或按 references/pptx-delivery.md 的渲染方法。")
    sys.exit(rc)


def main():
    ap = argparse.ArgumentParser(description="GordenPPTSkill 模板底座桥接")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("fetch"); p.add_argument("--dir"); p.add_argument("--only", default="")
    p.add_argument("--mirror", choices=["auto", "github", "ghproxy", "gh-proxy"], default="auto")
    p.set_defaults(func=cmd_fetch)

    p = sub.add_parser("status"); p.add_argument("--dir"); p.set_defaults(func=cmd_status)

    p = sub.add_parser("list"); p.add_argument("--dir"); p.add_argument("--json", action="store_true")
    p.set_defaults(func=cmd_list)

    p = sub.add_parser("show"); p.add_argument("slug"); p.add_argument("--dir"); p.set_defaults(func=cmd_show)

    p = sub.add_parser("build"); p.add_argument("slug"); p.add_argument("edits"); p.add_argument("out")
    p.add_argument("--dir"); p.add_argument("--strict", action="store_true"); p.set_defaults(func=cmd_build)

    p = sub.add_parser("render"); p.add_argument("pptx"); p.add_argument("outdir"); p.add_argument("--dir")
    p.set_defaults(func=cmd_render)

    args = ap.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
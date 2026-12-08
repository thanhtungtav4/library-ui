#!/usr/bin/env python3
"""QA/QC tự động cho kho giao diện — chấm điểm 1 mẫu từ thư mục dist/ của nó.

Dùng: python3 qa/qa_check.py <slug> | --all
Phiếu điểm: qa/reports/<slug>.md + qa/reports/<slug>.json
Chuẩn: qa/QA-CHECKLIST.md
"""
import gzip, json, re, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPORTS = ROOT / "qa" / "reports"

def gz_size(p: Path) -> int:
    return len(gzip.compress(p.read_bytes()))

def check_template(slug: str) -> dict:
    tpl = ROOT / slug
    dist = tpl / "dist"
    result = {"slug": slug, "groups": [], "notes": []}
    if not dist.is_dir():
        result["error"] = "Chưa có thư mục dist/ — mẫu chưa build."
        result["total"] = 0
        result["verdict"] = "Chưa build"
        return result

    pages = sorted(dist.glob("*.html"))
    if not pages:
        result["error"] = "dist/ chưa có trang HTML nào — mẫu chưa build."
        result["total"] = 0
        result["verdict"] = "Chưa build"
        return result
    htmls = {p.name: p.read_text(encoding="utf-8") for p in pages}

    def group(name, max_pts):
        g = {"name": name, "max": max_pts, "score": 0, "items": []}
        result["groups"].append(g)
        return g

    def item(g, label, pts, ok, detail=""):
        g["items"].append({"label": label, "pts": pts, "ok": bool(ok), "detail": detail})
        if ok:
            g["score"] += pts

    # --- HTML & ngữ nghĩa (20)
    g = group("HTML & ngữ nghĩa", 20)
    item(g, "Mỗi trang đúng 1 thẻ <h1>", 5, all(h.count("<h1") == 1 for h in htmls.values()),
         "; ".join(f"{n}:{h.count('<h1')}" for n, h in htmls.items() if h.count("<h1") != 1))
    dup = {}
    for n, h in htmls.items():
        ids = re.findall(r'id="([^"]+)"', h)
        d = [i for i in set(ids) if ids.count(i) > 1]
        if d: dup[n] = d
    item(g, "Không trùng id", 5, not dup, str(dup) if dup else "")
    item(g, "Không style/handler inline", 5,
         all(' style="' not in h and not re.search(r'\son(click|load|submit|change)=', h) for h in htmls.values()))
    item(g, "Có lang + viewport mọi trang", 5,
         all('lang="vi"' in h and 'name="viewport"' in h for h in htmls.values()))

    # --- Ngân sách hiệu năng (30)
    g = group("Ngân sách hiệu năng", 30)
    css = dist / "assets/style.css"
    css_gz = gz_size(css) if css.exists() else 10**9
    item(g, "CSS gzip ≤ 40 KB", 8, css_gz <= 40 * 1024,
         f"{css_gz/1024:.1f} KB gzip" if css.exists() else "thiếu assets/style.css")
    js_files = list((dist / "js").rglob("*.js")) if (dist / "js").is_dir() else []
    js_gz = sum(gz_size(f) for f in js_files)
    item(g, "JS gzip ≤ 15 KB", 8, js_gz <= 15 * 1024, f"{js_gz/1024:.1f} KB gzip")
    worst_html = max((gz_size(p) for p in pages), default=10**9)
    item(g, "Mỗi trang HTML gzip ≤ 50 KB", 4, worst_html <= 50 * 1024, f"trang nặng nhất {worst_html/1024:.1f} KB gzip")
    # Ảnh LCP: ảnh lớn nhất được tham chiếu trong trang chủ
    home = htmls.get("index.html", "")
    home_imgs = re.findall(r'src="assets/images/([^"]+)"', home)
    img_sizes = {n: (dist / "assets/images" / n).stat().st_size for n in home_imgs
                 if (dist / "assets/images" / n).exists()}
    lcp = max(img_sizes.values()) if img_sizes else 0
    lcp_name = max(img_sizes, key=img_sizes.get) if img_sizes else "—"
    item(g, "Ảnh lớn nhất trang chủ ≤ 150 KB", 10, 0 < lcp <= 150 * 1024,
         f"{lcp_name} {lcp/1024:.0f} KB")

    # --- Ảnh & media (15)
    g = group("Ảnh & media", 15)
    all_imgs = [m for h in htmls.values() for m in re.findall(r"<img\b[^>]*>", h)]
    item(g, "Mọi <img> có alt", 5, all('alt="' in t for t in all_imgs), f"{len(all_imgs)} ảnh")
    item(g, "Mọi <img> có width + height", 5,
         all('width="' in t and 'height="' in t for t in all_imgs))
    lazy_ok = True
    for n, h in htmls.items():
        tags = re.findall(r"<img\b[^>]*>", h)
        for t in tags[3:]:  # 3 ảnh đầu trang được miễn (màn hình đầu: hero + lưới kề)
            if 'loading="lazy"' not in t:
                lazy_ok = False
    item(g, "Ảnh dưới màn hình đầu có loading=lazy", 5, lazy_ok)

    # --- Liên kết & điều hướng (15)
    g = group("Liên kết & điều hướng", 15)
    broken = []
    for n, h in htmls.items():
        for href in re.findall(r'href="([^"#]+)"', h):
            if href.startswith(("http", "mailto:", "tel:", "data:")):
                continue
            target = (dist / href.split("#")[0]).resolve()
            if not target.exists():
                broken.append(f"{n} → {href}")
    item(g, "Mọi link nội bộ trỏ tới file có thật", 10, not broken, "; ".join(broken[:5]))
    def links_of(html):
        return set(re.findall(r'href="([^"#]+\.html)"', html))
    level1 = links_of(home)
    reachable = set(level1)
    for name in level1:  # click thứ 2: link từ các trang kề trang chủ
        if name in htmls:
            reachable |= links_of(htmls[name])
    item(g, "Mọi trang con tới được từ trang chủ (≤2 click)", 5,
         all(p.name in reachable or p.name == "index.html" for p in pages),
         "trang chưa tới được trong 2 click: " + ", ".join(
             p.name for p in pages if p.name not in reachable and p.name != "index.html"))

    # --- SEO cơ bản (10)
    g = group("SEO cơ bản", 10)
    titles = [re.search(r"<title>([^<]+)</title>", h).group(1) if re.search(r"<title>([^<]+)</title>", h) else "" for h in htmls.values()]
    item(g, "Mỗi trang có <title> riêng", 5, all(titles) and len(set(titles)) == len(titles))
    item(g, "Mọi trang có meta description", 5,
         all('name="description"' in h for h in htmls.values()))

    # --- JS (10)
    g = group("JS", 10)
    js_ok, js_err = True, ""
    for f in js_files:
        r = subprocess.run(["node", "--check", str(f)], capture_output=True, text=True)
        if r.returncode != 0:
            js_ok, js_err = False, f"{f.name}: {r.stderr.splitlines()[0] if r.stderr else 'lỗi'}"
            break
    item(g, "node --check qua mọi file JS", 10, js_ok, js_err)

    result["total"] = sum(gr["score"] for gr in result["groups"])
    t = result["total"]
    result["verdict"] = "Đạt" if t >= 90 else ("Đạt có lưu ý" if t >= 75 else "Chưa đạt")
    return result

def render_md(r: dict) -> str:
    lines = [f"# Phiếu QA — {r['slug']}", "", f"**Tổng điểm: {r['total']}/100 — {r['verdict']}**", ""]
    if "error" in r:
        lines.append(r["error"])
        return "\n".join(lines)
    for g in r["groups"]:
        lines.append(f"## {g['name']} — {g['score']}/{g['max']}")
        for it in g["items"]:
            mark = "✅" if it["ok"] else "❌"
            detail = f" — {it['detail']}" if it["detail"] else ""
            lines.append(f"- {mark} ({it['pts']}đ) {it['label']}{detail}")
        lines.append("")
    lines.append("_Lớp thủ công (preview bằng mắt, tương tác trình duyệt thật, W3C, Lighthouse) xem QA-CHECKLIST.md — ghi kết quả vào TEMPLATE.md của mẫu._")
    return "\n".join(lines)

def main():
    args = sys.argv[1:]
    if not args:
        print(__doc__)
        return
    if args[0] == "--all":
        slugs = [d.name for d in sorted(ROOT.iterdir())
                 if d.is_dir() and (d / "dist").is_dir() and not d.name.startswith(("_", "."))]
    else:
        slugs = args
    REPORTS.mkdir(parents=True, exist_ok=True)
    failed = not slugs
    for slug in slugs:
        r = check_template(slug)
        failed |= r["total"] < 90
        (REPORTS / f"{slug}.md").write_text(render_md(r), encoding="utf-8")
        (REPORTS / f"{slug}.json").write_text(json.dumps(r, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"{slug}: {r['total']}/100 — {r['verdict']}  (phiếu: qa/reports/{slug}.md)")
        for g in r["groups"]:
            for it in g["items"]:
                if not it["ok"]:
                    print(f"   ❌ {it['label']} — {it['detail']}")
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())

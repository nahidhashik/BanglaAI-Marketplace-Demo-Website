"""বাংলা/English toggle-এর জন্য page-এর সব বাংলা লেখা বের করে: demos/<demo>/src/i18n.en.json (আগের অনুবাদ রেখে, নতুনগুলো "" দিয়ে)।
ব্যবহার: python3 tools/i18n_extract.py sarathi-consulting
Browser-এ render করে নেয় — JS দিয়ে বানানো লেখাও আসে। তারপর json-এ English লিখে build চালান।"""
import json, pathlib, re, sys
from playwright.sync_api import sync_playwright
ROOT = pathlib.Path(__file__).resolve().parent.parent
d = ROOT / "demos" / sys.argv[1]
out = d / "src" / "i18n.en.json"; out.parent.mkdir(exist_ok=True)
old = json.loads(out.read_text(encoding="utf-8")) if out.exists() else {}
JS = r"""() => { const S = new Set(), bn = /[ঀ-৿]/;
  const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT, { acceptNode: n => n.parentElement && !n.parentElement.closest("script,style,[data-i18n-skip]") ? 1 : 2 });
  let n; while ((n = w.nextNode())) { const t = n.nodeValue.trim(); if (t && bn.test(t)) S.add(t); }
  document.querySelectorAll("[placeholder],[aria-label],[alt],[title]").forEach(e => ["placeholder","aria-label","alt","title"].forEach(a => { const v = e.getAttribute(a); if (v && bn.test(v)) S.add(v.trim()); }));
  const m = document.querySelector('meta[name="description"]'); if (m && bn.test(m.content)) S.add(m.content.trim());
  if (bn.test(document.title)) S.add(document.title.trim());
  return [...S]; }"""
found = set()
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page()
    for f in sorted(d.glob("*.html")):
        if f.name == "admin.html": continue
        pg.goto(f.as_uri()); pg.wait_for_timeout(250)
        found.update(pg.evaluate(JS))
    b.close()
# সংখ্যা-নির্ভর (৳, %, সময়) লেখা বাদ — সেগুলো kit-এর অঙ্ক রূপান্তর + rx নিয়ম সামলায়
keep = {s for s in found if not re.fullmatch(r"[৳০-৯,.%\s/+\-–×()]+", s)}
merged = {k: old.get(k, "") for k in sorted(keep)}
for k, v in old.items():
    if k not in merged and v: merged[k] = v   # dynamic (JS) লেখা যা হাতে যোগ করা
out.write_text(json.dumps(merged, ensure_ascii=False, indent=1), encoding="utf-8")
print(f"{len(merged)} strings, {sum(1 for v in merged.values() if not v)} বাকি → {out}")

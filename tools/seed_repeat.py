#!/usr/bin/env python3
"""Admin config-এর demo seed-এ কিছু ফিরে আসা গ্রাহক বানায় (গ্রাহক page-এ "ফিরে এসেছেন"/VIP দেখানোর জন্য)।
প্রথম section-এর seed-এর ৪র্থ আর ৬ষ্ঠ সারির নাম+ফোন = ১ম আর ২য় সারির নাম+ফোন। বারবার চালালেও একই ফল।
ব্যবহার: python3 tools/seed_repeat.py <demo> [<demo> ...]"""
import re, sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
for n in sys.argv[1:]:
    p = ROOT / "demos" / n / "admin.config.js"; s = p.read_text(encoding="utf-8")
    i = s.find("seed: ["); j = s.find("] }", i)
    block = s[i:j]; lines = block.split("\n")
    rows = [k for k, l in enumerate(lines) if l.strip().startswith("{ ago:")]
    def get(l, f): m = re.search(f + r': "([^"]*)"', l); return m and m.group(1)
    for dst, src in ((3, 0), (5, 1)):
        if len(rows) <= dst: continue
        a, b = lines[rows[src]], lines[rows[dst]]
        for f in ("name", "phone"):
            v = get(a, f)
            if v and get(b, f) is not None: b = re.sub(f + r': "[^"]*"', f'{f}: "{v}"', b, count=1)
        lines[rows[dst]] = b
    s = s[:i] + "\n".join(lines) + s[j:]; p.write_text(s, encoding="utf-8"); print("repeat ok:", n)

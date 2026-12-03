"""Stock v4: e-commerce shop-এর admin.config.js-এর `stock:` অংশ নতুন করে লেখে (ব্যবসা অনুযায়ী)।
python3 tools/shop_clone/stock_v4_config.py   → kaaru-leather, mrinmoy-crockery, auren-leather

প্রতিটা ব্যবসার আলাদা দরকার (বিশ্লেষণ: LEARNINGS.md → 0.15):
- Kaaru (নিজের workshop-এ চামড়ার ব্যাগ): কাঁচামাল + বানানো (রেসিপি/BOM), ল্যাপটপ ব্যাগ আর বেল্টের মাপ-ভিত্তিক স্টক, প্রতি অর্ডারে dust bag + বাক্স।
- Mrinmoy (কারিগরের কাছ থেকে কেনা crockery): ভাঙা/নষ্টের হিসাব আর হার, সেট বিক্রিতে পিস হিসেবে স্টক (৬টার সেট = ৬ পিস),
  packaging উপকরণ (bubble wrap, carton) প্রতি অর্ডারে নিজে থেকে বাদ।
- AUREN (ব্যাগ + জুতা + bespoke): জুতার সাইজ-ভিত্তিক স্টক, সাইজ বদল, কাঁচামাল + বানানো, bespoke "বানানো চলছে" হলে চামড়া বাদ।
"""
import json, re, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[2]

def products(demo):
    s = (ROOT / "demos" / demo / "src" / "build.py").read_text(encoding="utf-8")
    shoe = re.search(r'SHOE = (\[.*?\])', s)
    out = []
    for m in re.finditer(r'dict\(id="(\w+)", img="\w+", cat="(\w+)", n="([^"]+)", p=(\d+), .*?set=(\[[^\]]*\]|SHOE|None)', s):
        st = m.group(5)
        sets = json.loads(shoe.group(1)) if st == "SHOE" else (json.loads(st) if st != "None" else None)
        out.append(dict(id=m.group(1), cat=m.group(2), name=m.group(3), price=int(m.group(4)), sets=sets))
    cats = re.search(r'^CATS = (\[.*?\])\n', s, re.S | re.M).group(1)
    cats = [(a, b) for a, b, _ in re.findall(r'\("(\w+)", "([^"]+)", "(\w+)"\)', cats)]
    return out, cats

def js(v): return json.dumps(v, ensure_ascii=False)

def write(demo, items, extra):
    p = ROOT / "demos" / demo / "admin.config.js"; s = p.read_text(encoding="utf-8")
    a = s.index("  stock: {"); b = s.index("\n  finance:", a)
    body = "  stock: {\n" + "".join(f"    {k}: {js(v)},\n" for k, v in extra.items()) + "    items: [\n" + ",\n".join("      " + js(i) for i in items) + "\n    ] },"
    s = s[:a] + body + s[b:]
    p.write_text(s, encoding="utf-8"); print("stock v4:", demo, len(items), "items")

COMMON = dict(section="orders", field="itemsArr", catalog=True, live=True)

# ---------------- Kaaru ----------------
P, cats = products("kaaru-leather")
start = {"tote": 26, "shoulder": 19, "cross": 33, "bucket": 13, "clutch": 20, "backpack": 12, "laptop": 14, "wallet": 42, "card": 60, "belt": 36, "duffel": 8, "hobo": 0}
mins = {"tote": 6, "shoulder": 5, "cross": 8, "bucket": 5, "clutch": 5, "backpack": 4, "laptop": 5, "wallet": 10, "card": 15, "belt": 10, "duffel": 4, "hobo": 4}
varst = {"laptop": [8, 6], "belt": [8, 12, 10, 6]}
items = []
for x in P:
    it = dict(id=x["id"], name=x["name"], cat=x["cat"], price=x["price"], cost=round(x["price"] * 0.42 / 10) * 10, min=mins[x["id"]], unit="পিস")
    if x["id"] in varst: it["vars"] = [[v, n] for v, n in zip(x["sets"], varst[x["id"]])]
    else: it["start"] = start[x["id"]]
    items.append(it)
BOM_K = {"Everyday চামড়ার Tote": [["Full-grain চামড়া", 7], ["Cotton twill lining", 1.2], ["Brass hardware সেট", 1], ["মোমের সুতা", 0.2]],
  "Crescent কাঁধের ব্যাগ": [["Full-grain চামড়া", 5], ["Cotton twill lining", 0.8], ["Brass hardware সেট", 1], ["Zipper", 1], ["মোমের সুতা", 0.15]],
  "Mini Crossbody ব্যাগ": [["Full-grain চামড়া", 3], ["Cotton twill lining", 0.5], ["Brass hardware সেট", 1], ["Zipper", 1], ["মোমের সুতা", 0.1]],
  "Drawstring Bucket ব্যাগ": [["Full-grain চামড়া", 5], ["Cotton twill lining", 0.8], ["Brass hardware সেট", 1], ["মোমের সুতা", 0.15]],
  "Evening Clutch": [["Full-grain চামড়া", 2], ["Cotton twill lining", 0.4], ["Brass hardware সেট", 1], ["মোমের সুতা", 0.1]],
  "City চামড়ার Backpack": [["Full-grain চামড়া", 9], ["Cotton twill lining", 1.5], ["Brass hardware সেট", 1], ["Zipper", 2], ["মোমের সুতা", 0.25]],
  "Work ল্যাপটপ ব্যাগ": [["Full-grain চামড়া", 9], ["Cotton twill lining", 1.5], ["Brass hardware সেট", 1], ["Zipper", 2], ["মোমের সুতা", 0.25]],
  "Long Zip ওয়ালেট": [["Full-grain চামড়া", 1.2], ["Zipper", 1], ["মোমের সুতা", 0.05]],
  "Slim কার্ড হোল্ডার": [["Full-grain চামড়া", 0.5], ["মোমের সুতা", 0.03]],
  "Classic চামড়ার বেল্ট": [["Full-grain চামড়া", 1.5], ["Brass hardware সেট", 1], ["মোমের সুতা", 0.05]],
  "Weekender Duffel": [["Full-grain চামড়া", 14], ["Cotton twill lining", 2], ["Brass hardware সেট", 2], ["Zipper", 1], ["মোমের সুতা", 0.4]],
  "Soft Hobo ব্যাগ": [["Full-grain চামড়া", 6], ["Cotton twill lining", 1], ["Brass hardware সেট", 1], ["Zipper", 1], ["মোমের সুতা", 0.15]]}
write("kaaru-leather", items, dict(COMMON,
  hint="Atelier-এর স্টক — শুরুর স্টক + বানানো/কেনা মাল − website বিক্রি (বাতিল বাদে)। কম হলে \"⋯ → বানানো হয়েছে\" দিয়ে নতুন ব্যাচ তুলুন, চামড়া নিজে থেকে বাদ যাবে।",
  cats=cats, exchange=True, expCat="leather", matLabel="কাঁচামাল ও packaging", newHint="যেমন Saddle ব্যাগ",
  suppliers=["হাজারীবাগ ট্যানারি (demo)", "সাভার চামড়া শিল্পনগরী (demo)", "চকবাজার hardware (demo)"],
  dmgReasons=["সেলাইয়ে ত্রুটি", "রঙে দাগ", "গুদামে নষ্ট"], retReasons=["রং পছন্দ হয়নি", "মাপ মেলেনি", "অর্ডার বাতিল"],
  materials=[["Full-grain চামড়া", 520, 150, "বর্গফুট", 420, "leather"], ["Cotton twill lining", 140, 40, "গজ", 180, "leather"], ["Brass hardware সেট", 260, 70, "সেট", 90, "leather"],
    ["Zipper", 160, 40, "পিস", 60, "leather"], ["মোমের সুতা", 24, 8, "রোল", 350, "leather"], ["Dust bag", 210, 60, "পিস", 45, "packaging"], ["উপহারের বাক্স", 90, 50, "পিস", 70, "packaging"]],
  bom=BOM_K, perOrder=[["Dust bag", 1], ["উপহারের বাক্স", 1]],
  seedMv=[dict(ago=13000, k="m", name="Full-grain চামড়া", type="buy", q=200, sup="হাজারীবাগ ট্যানারি (demo)", cost=84000, note="Invoice HT-2207"),
    dict(ago=11500, name="Everyday চামড়ার Tote", type="make", q=6, note="ব্যাচ #৪১"), dict(ago=9800, name="Classic চামড়ার বেল্ট", v="৩৪", type="make", q=6, note="ব্যাচ #৪২"),
    dict(ago=7200, k="m", name="Brass hardware সেট", type="buy", q=100, sup="চকবাজার hardware (demo)", cost=9000),
    dict(ago=5100, name="Evening Clutch", type="dmg", q=-1, note="রঙে দাগ"), dict(ago=3100, name="Mini Crossbody ব্যাগ", type="ret", q=1, note="রং পছন্দ হয়নি · KR-04812"),
    dict(ago=1500, name="Classic চামড়ার বেল্ট", v="৩৬", type="xch", q=1, note="ফেরত এল"), dict(ago=1500, name="Classic চামড়ার বেল্ট", v="৩৪", type="xch", q=-1, note="বদলে দেওয়া হলো")]))

# ---------------- Mrinmoy ----------------
P, cats = products("mrinmoy-crockery")
start = {"mug": 36, "plates": 84, "bamboo": 42, "pot": 16, "terracotta": 27, "tea": 76, "bowl": 0, "glass": 30, "cutlery": 24, "platter": 32, "dinner": 18, "vase": 38}
mins = {"mug": 8, "plates": 24, "bamboo": 8, "pot": 4, "terracotta": 6, "tea": 24, "bowl": 6, "glass": 6, "cutlery": 6, "platter": 6, "dinner": 4, "vase": 8}
unit = {"plates": "প্লেট", "tea": "কাপ (সেটে)"}
per = {"plates": {"৪টা": 4, "৬টা": 6}, "tea": {"৪ কাপ": 4, "৬ কাপ": 6}}
varst = {"pot": [9, 7], "glass": [18, 12], "platter": [20, 12], "vase": [22, 16]}
items = []
for x in P:
    it = dict(id=x["id"], name=x["name"], cat=x["cat"], price=x["price"], cost=round(x["price"] * 0.55 / 10) * 10, min=mins[x["id"]], unit=unit.get(x["id"], "পিস"))
    if x["id"] in per: it["start"] = start[x["id"]]; it["per"] = per[x["id"]]; it["cost"] = round(x["price"] * 0.55 / 4 / 10) * 10
    elif x["id"] in varst: it["vars"] = [[v, n] for v, n in zip(x["sets"], varst[x["id"]])]
    else: it["start"] = start[x["id"]]
    items.append(it)
write("mrinmoy-crockery", items, dict(COMMON,
  hint="গুদামের স্টক — শুরুর স্টক + কারিগরের কাছ থেকে আসা মাল − website বিক্রি − ভাঙা। সেট বিক্রি হলে পিস হিসেবে বাদ যায় (৬টার সেট = ৬ পিস)। ভাঙার হার ৩%-এর নিচে রাখাই লক্ষ্য।",
  cats=cats, breakage=True, soldBefore=420, expCat="goods", dmgLabel="ভাঙা / নষ্ট", matLabel="Packaging উপকরণ", newHint="যেমন হাতে আঁকা চায়ের কাপ",
  suppliers=["বিজয়পুর মৃৎশিল্প, নেত্রকোনা (demo)", "কুমারপাড়া, সাভার (demo)", "চট্টগ্রাম enamel কারখানা (demo)", "আমকাঠ কারিগর, রাজশাহী (demo)"],
  dmgReasons=["পরিবহনে ভেঙেছে", "গুদামে ভেঙেছে", "ফাটা / ত্রুটি (কারিগরের)"], retReasons=["ভাঙা অবস্থায় পৌঁছেছে", "রং ছবির মতো না", "অর্ডার বাতিল"],
  materials=[["Bubble wrap", 380, 100, "মিটার", 12, "packaging"], ["Carton বাক্স", 260, 80, "পিস", 25, "packaging"], ["Foam কর্নার", 70, 60, "সেট", 8, "packaging"], ["\"ভঙ্গুর\" sticker", 450, 100, "পিস", 1, "packaging"]],
  perOrder=[["Bubble wrap", 2], ["Carton বাক্স", 1], ["Foam কর্নার", 1], ["\"ভঙ্গুর\" sticker", 1]],
  seedMv=[dict(ago=14000, name="Sage মাটির মগ", type="buy", q=24, sup="বিজয়পুর মৃৎশিল্প, নেত্রকোনা (demo)", cost=5760, note="চালান #১১৮"),
    dict(ago=12000, name="Forest stoneware প্লেট সেট", type="buy", q=36, sup="কুমারপাড়া, সাভার (demo)", cost=13680),
    dict(ago=9000, name="Sage মাটির মগ", type="dmg", q=-2, note="পরিবহনে ভেঙেছে"), dict(ago=6500, name="টেরাকোটা জগ ও ২টা কাপ", type="dmg", q=-1, note="ফাটা / ত্রুটি (কারিগরের)"),
    dict(ago=4300, k="m", name="Bubble wrap", type="buy", q=200, sup="মিরপুর packaging (demo)", cost=2400),
    dict(ago=2800, name="Forest stoneware প্লেট সেট", type="dmg", q=-2, note="গুদামে ভেঙেছে"), dict(ago=1200, name="সোনালি রিমের চা সেট", type="ret", q=4, note="রং ছবির মতো না · MR-03391")]))

# ---------------- AUREN ----------------
P, cats = products("auren-leather")
start = {"luna": 30, "folio": 40, "tote": 26, "holdall": 12, "satchel": 22, "messenger": 18, "wallet": 70, "pouch": 40}
mins = {"briefcase": 6, "luna": 8, "folio": 10, "loafer": 10, "tote": 6, "chelsea": 6, "holdall": 4, "satchel": 6, "messenger": 5, "wallet": 15, "derby": 6, "pouch": 10}
varst = {"briefcase": [14, 10], "loafer": [5, 8, 10, 8, 5], "chelsea": [2, 4, 5, 4, 3], "derby": [0, 0, 0, 0, 0]}
items = []
for x in P:
    it = dict(id=x["id"], name=x["name"], cat=x["cat"], price=x["price"], cost=round(x["price"] * 0.45 / 10) * 10, min=mins[x["id"]], unit="জোড়া" if x["cat"] == "shoes" else "পিস")
    if x["id"] in varst: it["vars"] = [[v, n] for v, n in zip(x["sets"], varst[x["id"]])]
    else: it["start"] = start[x["id"]]
    items.append(it)
L, W, H, Z, T = "Full-grain চামড়া", "Waxed চামড়া", "Brass hardware সেট", "Zipper", "মোমের সুতা"
BOM_A = {"Classic Briefcase": [[L, 9], ["Cotton twill lining", 1.5], [H, 1], [Z, 2], [T, 0.25]], "Luna Crossbody": [[L, 3], ["Cotton twill lining", 0.5], [H, 1], [T, 0.1]],
  "চামড়ার Folio": [[W, 1.5], [Z, 1], [T, 0.05]], "Signature Loafer": [[L, 2.5], ["চামড়ার sole", 1], [T, 0.1]], "City Tote": [[L, 7], ["Cotton twill lining", 1.2], [H, 1], [T, 0.2]],
  "Chelsea Boot": [[L, 3], ["রাবারের sole", 1], ["Elastic gusset", 1], [T, 0.1]], "Weekender Holdall": [[W, 14], ["Cotton twill lining", 2], [H, 2], [Z, 1], [T, 0.4]],
  "Mini Satchel": [[L, 4], ["Cotton twill lining", 0.6], [H, 1], [T, 0.12]], "Messenger ব্যাগ": [[W, 8], ["Cotton twill lining", 1.2], [H, 1], [T, 0.2]],
  "Bifold ওয়ালেট": [[L, 0.8], [T, 0.04]], "Derby জুতা": [[L, 2.6], ["চামড়ার sole", 1], [T, 0.1]], "Travel Pouch": [[L, 1.5], ["Cotton twill lining", 0.3], [Z, 1], [T, 0.05]]}
write("auren-leather", items, dict(COMMON,
  hint="Workshop-এর স্টক — শুরুর স্টক + বানানো/কেনা মাল − website বিক্রি (বাতিল বাদে)। জুতার স্টক সাইজ ধরে; কোনো সাইজ শেষ হলে website-এ সেই সাইজ বন্ধ হয়ে যায়।",
  cats=cats, exchange=True, expCat="leather", matLabel="কাঁচামাল ও packaging", newHint="যেমন Monk strap জুতা",
  suppliers=["হাজারীবাগ ট্যানারি (demo)", "সাভার চামড়া শিল্পনগরী (demo)", "চকবাজার hardware (demo)", "ভৈরব sole কারখানা (demo)"],
  dmgReasons=["সেলাইয়ে ত্রুটি", "sole খুলে গেছে", "রঙে দাগ", "গুদামে নষ্ট"], retReasons=["মাপ মেলেনি", "রং পছন্দ হয়নি", "অর্ডার বাতিল"],
  materials=[[L, 600, 150, "বর্গফুট", 420, "leather"], [W, 220, 60, "বর্গফুট", 480, "leather"], ["Cotton twill lining", 160, 40, "গজ", 180, "leather"], [H, 300, 80, "সেট", 90, "leather"],
    [Z, 150, 40, "পিস", 60, "leather"], ["চামড়ার sole", 70, 20, "জোড়া", 650, "leather"], ["রাবারের sole", 40, 15, "জোড়া", 420, "leather"], ["Elastic gusset", 18, 12, "জোড়া", 120, "leather"],
    [T, 30, 8, "রোল", 350, "leather"], ["Dust bag", 220, 60, "পিস", 45, "packaging"], ["জুতা/ব্যাগের বাক্স", 180, 50, "পিস", 70, "packaging"]],
  bom=BOM_A, perOrder=[["Dust bag", 1], ["জুতা/ব্যাগের বাক্স", 1]],
  sectionUse=[dict(section="bespoke", status=["making", "done"], use=[[L, 6], ["Cotton twill lining", 1], [H, 1], [T, 0.2]], label="Bespoke request \"বানানো চলছে\" হলে তার চামড়া আলাদা করে বাদ যায়")],
  seedMv=[dict(ago=14000, k="m", name=L, type="buy", q=250, sup="হাজারীবাগ ট্যানারি (demo)", cost=105000, note="Invoice HT-2231"),
    dict(ago=12500, name="Signature Loafer", v="৪২", type="make", q=6, note="ব্যাচ #১৮"), dict(ago=11000, name="Classic Briefcase", v="১৪ ইঞ্চি", type="make", q=4, note="ব্যাচ #১৯"),
    dict(ago=8600, k="m", name="চামড়ার sole", type="buy", q=40, sup="ভৈরব sole কারখানা (demo)", cost=26000),
    dict(ago=6100, name="Chelsea Boot", v="৪৩", type="dmg", q=-1, note="sole খুলে গেছে"), dict(ago=4000, name="City Tote", type="ret", q=1, note="রং পছন্দ হয়নি · AU-04417"),
    dict(ago=1800, name="Signature Loafer", v="৪১", type="xch", q=1, note="ফেরত এল"), dict(ago=1800, name="Signature Loafer", v="৪২", type="xch", q=-1, note="বদলে দেওয়া হলো")]))

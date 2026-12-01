"""Admin panel demo বানায়: demos/<demo>/admin.config.js + templates/admin/admin-engine.html → demos/<demo>/admin.html
ব্যবহার: python3 tools/build_admin.py            # যেসব demo-তে admin.config.js আছে
         python3 tools/build_admin.py bitebari-restaurant
Site-এর form/অর্ডার config-এর key-তে localStorage-এ জমা হয় (site-এর নিজের JS-এ adminSave) → admin panel সেটা দেখায়।"""
import pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
ENGINE = (ROOT / "templates" / "admin" / "admin-engine.html").read_text(encoding="utf-8")
HEAD = """<!doctype html>
<html lang="bn">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Admin Panel (Demo)</title>
<meta name="description" content="Demo admin panel — অর্ডার, পেমেন্ট হিস্টরি, খরচ, লাভ-ক্ষতি আর মাসিক/বাৎসরিক হিসাব এক জায়গায়।">
<meta name="robots" content="noindex">
<link rel="icon" href="data:,">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Hind+Siliguri:wght@400;500;600;700&display=swap" rel="stylesheet">
</head>
<body>
"""
names = sys.argv[1:] or sorted(p.parent.name for p in (ROOT / "demos").glob("*/admin.config.js"))
for n in names:
    d = ROOT / "demos" / n
    cfg = (d / "admin.config.js").read_text(encoding="utf-8")
    (d / "admin.html").write_text(HEAD + "<script>\n" + cfg + "\n</script>\n" + ENGINE + "\n</body>\n</html>\n", encoding="utf-8")
    print("admin ok:", n)

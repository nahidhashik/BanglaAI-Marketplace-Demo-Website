"""কর্মী HR: src থেকে একটা index.html (CSS + JS inline)।"""
import pathlib
S = pathlib.Path(__file__).resolve().parent; D = S.parent
css = (S / "style.css").read_text(encoding="utf-8")
js = (S / "data.js").read_text(encoding="utf-8") + "\n" + "\n".join(p.read_text(encoding="utf-8") for p in sorted((S / "js").glob("*.js")))
html = f'''<!doctype html>
<html lang="bn">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>কর্মী HR — HR Management Software (Demo)</title>
<meta name="description" content="কর্মী HR — বাংলাদেশের অফিসের জন্য HR software: কর্মীর তথ্য, হাজিরা, ছুটি, বেতন ও payslip, PF-আয়কর, নিয়োগ, পারফরম্যান্স আর রিপোর্ট (demo)।">
<meta property="og:title" content="কর্মী HR — HR Management Software (Demo)"><meta property="og:description" content="হাজিরা, ছুটি, বেতন, নিয়োগ, পারফরম্যান্স — পুরো HR এক software-এ, বাংলা/English।"><meta property="og:image" content="og.jpg"><meta property="og:type" content="website">
<meta name="theme-color" content="#0B1530">
<link rel="icon" href="logo-mark.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+Bengali:wght@400;600;700;800&family=Plus+Jakarta+Sans:wght@400;600;700;800&display=swap" rel="stylesheet">
<style>{css}</style>
</head>
<body>
<div id="app"></div>
<noscript>এই software চালাতে JavaScript চালু করুন।</noscript>
<script>{js}</script>
</body>
</html>
'''
(D / "index.html").write_text(html, encoding="utf-8")
print("built index.html", len(html) // 1024, "KB")

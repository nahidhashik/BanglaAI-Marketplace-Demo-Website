"""উদ্যোগ — Business OS: src থেকে একটা index.html (CSS + JS inline)।"""
import pathlib
S = pathlib.Path(__file__).resolve().parent; D = S.parent
css = (S / "style.css").read_text(encoding="utf-8")
js = (S / "data.js").read_text(encoding="utf-8") + "\n" + "\n".join(p.read_text(encoding="utf-8") for p in sorted((S / "js").glob("*.js")))
html = f'''<!doctype html>
<html lang="bn">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>উদ্যোগ — Business OS (Demo)</title>
<meta name="description" content="উদ্যোগ — ছোট ব্যবসার সব-এক software: POS billing, WhatsApp অর্ডার, স্টক, digital invoice, বাকির হিসাব, খরচ আর আসল লাভ (demo)।">
<meta property="og:title" content="উদ্যোগ — Business OS (Demo)"><meta property="og:description" content="POS, WhatsApp অর্ডার, স্টক, invoice ও বাকি, খরচ আর লাভ — এক software-এ, বাংলা/English।"><meta property="og:image" content="og.jpg"><meta property="og:type" content="website">
<meta name="theme-color" content="#0B2A23">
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

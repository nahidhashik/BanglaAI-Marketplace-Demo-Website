import sys
sys.path.insert(0, "/home/claude/banglaai-marketplace-demo-website/tools")
from fontshim import use_local_fonts
from playwright.sync_api import sync_playwright
FONT = '<link href="https://fonts.googleapis.com/css2?family=Hind+Siliguri:wght@500;600;700&display=swap" rel="stylesheet">'
BASE = "<style>*{margin:0;box-sizing:border-box}html,body{width:1080px;height:1920px;background:transparent;font-family:'Hind Siliguri',sans-serif;overflow:hidden}</style>"
BG = """<div style="position:absolute;inset:0;background:radial-gradient(circle at 80% 18%,rgba(255,138,31,.38),transparent 40%),radial-gradient(circle at 10% 70%,rgba(59,110,255,.35),transparent 45%),radial-gradient(circle at 70% 95%,rgba(255,138,31,.22),transparent 40%),linear-gradient(180deg,#0B1533,#070D22)"></div>
""" + "".join(f'<div style="position:absolute;left:{x}px;top:{y}px;width:{r}px;height:{r}px;border-radius:50%;background:rgba({c},.{a});filter:blur({bl}px)"></div>' for x,y,r,c,a,bl in [(80,260,90,'120,160,255',18,6),(900,520,60,'255,170,90',20,4),(140,1300,70,'255,170,90',15,5),(860,1450,110,'120,160,255',14,8),(500,120,40,'255,255,255',12,3),(980,1050,46,'120,160,255',16,4)])
PHONE = """<div style="position:absolute;left:262px;top:380px;width:556px;height:1161px;border-radius:64px;box-shadow:0 0 0 18px #12141B,0 0 0 20px #2A2E3A,0 50px 120px rgba(0,0,0,.6)"></div>
<div style="position:absolute;left:262px;top:380px;width:556px;height:1161px;border-radius:64px;box-shadow:0 0 0 400px #12141B00"></div>"""
def BAI(sz): return f'<span style="font-weight:700;font-size:{sz}px;color:#fff">Bangla<span style="background:linear-gradient(90deg,#FFB067,#FF7A1A);-webkit-background-clip:text;color:transparent">AI</span></span>'
def cap(l1, l2):
    return f"""<div style="position:absolute;left:60px;right:60px;top:110px;text-align:center">
<div style="display:inline-block;padding:18px 38px;border-radius:34px;background:rgba(255,255,255,.08);border:2px solid rgba(255,255,255,.16);backdrop-filter:blur(8px)">
<div style="font-size:52px;font-weight:700;color:#fff;line-height:1.25">{l1}</div>
<div style="font-size:46px;font-weight:700;line-height:1.3;background:linear-gradient(90deg,#FFD08A,#FF8A1F);-webkit-background-clip:text;color:transparent">{l2}</div></div></div>"""
HOOK = BG + f"""<div style="position:absolute;left:70px;right:70px;top:620px;text-align:center">
<div style="display:inline-block;padding:10px 28px;border-radius:999px;border:2px solid rgba(255,138,31,.6);background:rgba(255,138,31,.14);color:#FFB067;font-size:34px;font-weight:600">Website by {BAI(34)}</div>
<div style="margin-top:46px;font-size:84px;font-weight:700;color:#fff;line-height:1.2">আপনার ব্যবসার<br>জন্য সুন্দর একটা</div>
<div style="font-size:110px;font-weight:700;line-height:1.25;background:linear-gradient(90deg,#FFD08A,#FF7A1A);-webkit-background-clip:text;color:transparent">website?</div>
<div style="margin-top:30px;font-size:44px;color:#C8D0EA;font-weight:600">দেখুন একটা demo 👇</div></div>"""
ICON = {"fb":("#1877F2",'<path fill="#fff" d="M13.5 21v-7.5h2.5l.4-3h-2.9V8.6c0-.9.3-1.5 1.5-1.5h1.5V4.4c-.3 0-1.2-.1-2.3-.1-2.3 0-3.8 1.4-3.8 3.9v2.3H7.9v3h2.5V21z"/>'),
 "ig":("radial-gradient(circle at 30% 107%,#FDF497 0%,#FD5949 45%,#D6249F 60%,#285AEB 90%)",'<rect x="4" y="4" width="16" height="16" rx="4.5" fill="none" stroke="#fff" stroke-width="2"/><circle cx="12" cy="12" r="3.6" fill="none" stroke="#fff" stroke-width="2"/><circle cx="16.8" cy="7.2" r="1.1" fill="#fff"/>'),
 "in":("#0A66C2",'<path fill="#fff" d="M6.5 9h2.6v8.5H6.5zM7.8 5.2a1.5 1.5 0 1 1 0 3 1.5 1.5 0 0 1 0-3zM10.8 9h2.5v1.2c.4-.7 1.3-1.4 2.7-1.4 2.8 0 3.3 1.8 3.3 4.2v4.5h-2.6v-4c0-1 0-2.2-1.4-2.2s-1.6 1-1.6 2.1v4.1h-2.6z"/>'),
 "yt":("#FF0000",'<path fill="#fff" d="M9.5 7.8v8.4L16.8 12z"/>'),
 "wa":("#25D366",'<path d="M3.5 20.5l1.3-4.3A8.3 8.3 0 1 1 8 19.3z" fill="none" stroke="#fff" stroke-width="2" stroke-linejoin="round"/>'),
 "tg":("#229ED9",'<path fill="#fff" d="M4 11.5l15-5.8c.7-.3 1.3.2 1.1 1.2l-2.6 12c-.2.8-.7 1-1.4.6l-3.9-2.9-1.9 1.8c-.2.2-.4.4-.8.4l.3-4 7.2-6.5c.3-.3-.1-.4-.5-.2l-8.9 5.6-3.8-1.2c-.8-.3-.8-.8.2-1z"/>')}
icons = "".join(f'<span style="width:84px;height:84px;border-radius:50%;background:{bg};display:inline-flex;align-items:center;justify-content:center"><svg width="44" height="44" viewBox="0 0 24 24">{g}</svg></span>' for bg,g in ICON.values())
END = BG + f"""<div style="position:absolute;left:60px;right:60px;top:300px;text-align:center">
<div style="font-size:96px;font-weight:700;color:#fff;line-height:1.2">এরকম website<br><span style="background:linear-gradient(90deg,#FFD08A,#FF7A1A);-webkit-background-clip:text;color:transparent">আপনার ব্যবসার জন্য</span></div>
<div style="margin-top:20px;font-size:46px;color:#C8D0EA;font-weight:600">রঙ, নাম, logo — সব আপনার মতো</div>
<div style="margin:56px auto 0;width:860px;padding:36px 30px;border-radius:40px;background:rgba(255,255,255,.08);border:2px solid rgba(255,255,255,.18)">
<div style="font-size:46px;color:#fff;font-weight:600">অর্ডার করতে কল করুন</div>
<div style="font-size:92px;font-weight:700;letter-spacing:2px;background:linear-gradient(90deg,#FFD08A,#FF7A1A);-webkit-background-clip:text;color:transparent;line-height:1.25">01400-857305</div>
<div style="display:inline-flex;align-items:center;gap:14px;margin-top:14px;padding:14px 38px;border-radius:999px;background:#25D366;color:#06260F;font-size:42px;font-weight:700"><svg width="40" height="40" viewBox="0 0 24 24"><path d="M3.5 20.5l1.3-4.3A8.3 8.3 0 1 1 8 19.3z" fill="none" stroke="#06260F" stroke-width="2.2" stroke-linejoin="round"/></svg>WhatsApp করুন</div></div>
<div style="margin-top:50px;display:inline-block;padding:18px 54px;border-radius:999px;background:linear-gradient(90deg,#FF9A3D,#FF6A00);color:#1A0E00;font-size:52px;font-weight:700">www.banglaai.io</div>
<div style="margin-top:44px;display:flex;justify-content:center;gap:22px">{icons}</div>
<div style="margin-top:40px">{BAI(64)}</div></div>"""
CAPS = [("Facebook seller-দের জন্য","অর্ডার পেজ demo"),("Package বাছাই, দাম নিজে হিসাব","ক্যাশ অন ডেলিভারি form"),("পছন্দের রঙ?","এক ক্লিকে বদলে দেখুন"),("আপনার দোকানের নাম","আর logo দিয়েও দেখুন")]
with sync_playwright() as p:
    b = p.chromium.launch(); ctx = use_local_fonts(b.new_context(viewport={"width":1080,"height":1920}))
    def shot(html, out, transparent=True):
        pg = ctx.new_page(); pg.set_content("<html><head>"+FONT+BASE+"</head><body>"+html+"</body></html>"); pg.wait_for_timeout(900)
        pg.screenshot(path=out, omit_background=transparent); pg.close()
    shot(BG, "bg.png", False); shot(PHONE, "frame.png"); shot(HOOK, "hook.png", False); shot(END, "end.png", False)
    for i,(a,c) in enumerate(CAPS): shot(cap(a,c), f"cap{i}.png")
    b.close()
print("stage ok")

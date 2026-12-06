"""ক্লাসঘর demo media: প্রতিটা lesson-এর জন্য ছোট demo ভিডিও (slide + হালকা শব্দ), ৪ পাতার ebook PDF আর learning guideline PDF।
ব্যবহার: python3 src/make_media.py  [FONTDIR=/tmp/fnt/.../files]
Playwright দিয়ে slide PNG ও PDF, ffmpeg দিয়ে MP4 (960×540, ~৯ সেকেন্ড)।"""
import os, sys, subprocess, pathlib, shutil, html
from playwright.sync_api import sync_playwright
SRC = pathlib.Path(__file__).resolve().parent
OUT = SRC.parent / "media"
sys.path.insert(0, str(SRC))
from data import COURSES, INSTRUCTORS

FD = os.environ.get("FONTDIR", "/tmp/fnt/fontsource-noto-sans-bengali-5.3.0/package/files")
FONT = "".join(f'''@font-face{{font-family:NSB;font-weight:{w};src:url(file://{FD}/noto-sans-bengali-{sub}-{w}-normal.woff2) format("woff2");unicode-range:{rng}}}'''
               for w in (400, 700) for sub, rng in (("bengali", "U+0951-0952,U+0964-0965,U+0980-09FE,U+1CD0,U+1CD5-1CD6,U+1CD8,U+1CE1,U+1CEA,U+1CED,U+1CF2,U+1CF5-1CF7,U+200C-200D,U+20B9,U+25CC,U+A8F1"), ("latin", "U+0000-00FF,U+2000-206F,U+20AC,U+2122"), ("latin-ext", "U+0100-02BA,U+1E00-1EFF")))
E = html.escape
BN = str.maketrans("0123456789", "০১২৩৪৫৬৭৮৯")
INS = INSTRUCTORS if isinstance(INSTRUCTORS, dict) else {i["id"]: i for i in INSTRUCTORS}

SLIDE_CSS = FONT + """*{box-sizing:border-box;margin:0}body{width:960px;height:540px;overflow:hidden;font-family:NSB,sans-serif;color:#fff;background:#15162F}
.s{position:relative;width:960px;height:540px;padding:56px 64px;display:flex;flex-direction:column;justify-content:center;gap:18px;
background:radial-gradient(700px 420px at 85% 15%,color-mix(in srgb,var(--c) 70%,transparent),transparent 70%),linear-gradient(135deg,#15162F,#232551)}
.tag{display:inline-flex;align-self:flex-start;gap:8px;background:var(--c);padding:6px 14px;border-radius:999px;font-weight:700;font-size:18px}
h1{font-size:46px;line-height:1.3;font-weight:700;max-width:820px}h2{font-size:34px;line-height:1.3}
p{font-size:22px;color:#D6D7EE;line-height:1.6;max-width:820px}
.brand{position:absolute;left:64px;bottom:30px;font-weight:700;font-size:18px;color:#FDBA74}.brand small{color:#A9AAD0;font-weight:400;margin-left:8px}
.n{position:absolute;right:64px;bottom:28px;color:#A9AAD0;font-size:18px}
ol{display:grid;gap:14px;padding:0;list-style:none;counter-reset:k}ol li{counter-increment:k;display:flex;gap:16px;font-size:26px;line-height:1.45;align-items:flex-start}
ol li::before{content:counter(k,bengali);flex:none;width:44px;height:44px;border-radius:12px;background:var(--c);display:grid;place-items:center;font-weight:700}
.box{background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.18);border-radius:18px;padding:22px 26px}
.row{display:flex;gap:18px}.card{flex:1;background:rgba(255,255,255,.08);border-radius:18px;padding:22px;font-size:22px;font-weight:700}.card span{display:block;font-size:40px}
"""

def slides(c, i, l):
    ins = INS[c["ins"]]["n"][0]
    head = lambda: f'<span class="brand">ক্লাসঘর<small>demo ভিডিও</small></span><span class="n">{E(c["t"][0])} · পর্ব {str(i).translate(BN)}</span>'
    pts = l["pts"]
    return [
        f'<div class="s"><span class="tag">পর্ব {str(i).translate(BN)} · {E(l["dur"].translate(BN) if isinstance(l["dur"], str) else "")}</span><h1>{E(l["t"][0])}</h1><p>{E(ins)} · {E(c["t"][0])}</p>{head()}</div>',
        f'<div class="s"><h2>আজ যা শিখবেন</h2><p>{E(l["sum"][0])}</p>{head()}</div>',
        f'<div class="s"><h2>মূল কথা</h2><ol>{"".join(f"<li>{E(x[0])}</li>" for x in pts[:2])}</ol>{head()}</div>',
        f'<div class="s"><h2>মূল কথা</h2><ol start="3" style="counter-reset:k 2">{"".join(f"<li>{E(x[0])}</li>" for x in pts[2:4])}</ol>{head()}</div>',
        f'<div class="s"><h2>উদাহরণ</h2><div class="box"><p>{E(l["ex"][0])}</p></div>{head()}</div>',
        f'<div class="s"><h2>ভিডিওর সাথে পাচ্ছেন</h2><div class="row"><div class="card"><span>📘</span>Ebook PDF</div><div class="card"><span>✅</span>Learning guideline</div><div class="card"><span>🧠</span>Quiz আর task</div></div><p>এটা demo ভিডিও — আসল ক্লাস admin panel থেকে upload করুন।</p>{head()}</div>',
    ]

DOC_CSS = FONT + """@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;font-family:NSB,sans-serif;color:#17182F;font-size:13pt;line-height:1.7}
.pg{width:210mm;height:297mm;padding:20mm 20mm 18mm;position:relative;page-break-after:always;overflow:hidden}.pg:last-child{page-break-after:auto}
.cover{background:linear-gradient(160deg,var(--c),#15162F 75%);color:#fff;display:flex;flex-direction:column;justify-content:flex-end;gap:6mm}
.cover small{font-size:11pt;letter-spacing:.06em;opacity:.9}.cover h1{font-size:30pt;line-height:1.3;margin:0}.cover p{font-size:13pt;opacity:.92;margin:0}
.cover .logo{position:absolute;top:20mm;left:20mm;font-weight:700;font-size:16pt;color:#FDBA74}
h2{font-size:17pt;margin:0 0 4mm;color:#17182F;border-bottom:3px solid var(--c);padding-bottom:2mm}h3{font-size:13pt;margin:6mm 0 2mm}
p{margin:0 0 3mm}ul,ol{margin:0 0 4mm;padding-left:7mm}li{margin-bottom:2mm}
.ex{background:#FFF8F3;border-left:4px solid #EA5B24;padding:4mm 5mm;border-radius:3mm;margin:4mm 0}
table{width:100%;border-collapse:collapse;font-size:11pt}td,th{border:1px solid #E5E0D5;padding:2.5mm 3mm;text-align:left;vertical-align:top}th{background:#F5F3EE}
.ft{position:absolute;left:20mm;right:20mm;bottom:10mm;display:flex;justify-content:space-between;font-size:9pt;color:#7A7C8E;border-top:1px solid #E5E0D5;padding-top:2mm}
.chk li{list-style:none;margin-left:-7mm}.chk li::before{content:"☐ ";font-size:13pt}
.task{background:#F6F2FF;border:1px solid #E4D8FD;border-radius:3mm;padding:4mm 5mm}
.q{border:1px solid #E5E0D5;border-radius:3mm;padding:4mm 5mm;margin-bottom:3mm}
"""

def foot(c, l, n, kind):
    return f'<div class="ft"><span>ক্লাসঘর (demo) · {E(kind)}</span><span>{E(c["t"][0])} — {E(l["t"][0])}</span><span>{str(n).translate(BN)}</span></div>'

def ebook(c, i, l):
    ins = INS[c["ins"]]["n"][0]
    p1 = f'<div class="pg cover"><span class="logo">ক্লাসঘর</span><small>EBOOK · পর্ব {str(i).translate(BN)}</small><h1>{E(l["t"][0])}</h1><p>{E(c["t"][0])}</p><p>লেখক ও instructor: {E(ins)}</p><p style="font-size:10pt;opacity:.7">Demo ebook — শুধু দেখানোর জন্য</p></div>'
    p2 = f'''<div class="pg"><h2>১. ভূমিকা</h2><p>{E(l["sum"][0])}</p><p>{E(c["d"][0])}</p>
<h2 style="margin-top:8mm">২. মূল ধারণা</h2><ol>{"".join(f"<li><b>{E(x[0])}</b><br><span style='color:#575A6E'>{E(x[1])}</span></li>" for x in l["pts"])}</ol>{foot(c, l, 2, "Ebook")}</div>'''
    p3 = f'''<div class="pg"><h2>৩. ধাপে ধাপে কাজ</h2><ol>{"".join(f"<li>{E(s[0])}</li>" for s in l["steps"])}</ol>
<h2 style="margin-top:8mm">৪. উদাহরণ</h2><div class="ex">{E(l["ex"][0])}</div><p>ভিডিওতে এই উদাহরণটা হাতে-কলমে দেখানো হয়েছে — ভিডিও pause করে নিজে একবার করে দেখুন।</p>{foot(c, l, 3, "Ebook")}</div>'''
    p4 = f'''<div class="pg"><h2>৫. অনুশীলন</h2><div class="task">{E(l["task"][0])}</div>
<h3>ছোট quiz</h3><div class="q"><b>{E(l["quiz"]["q"][0])}</b><ol type="ক">{"".join(f"<li>{E(o[0])}</li>" for o in l["quiz"]["o"])}</ol><small>উত্তর মিলিয়ে নিন website-এর “গাইডলাইন” tab-এর quiz-এ।</small></div>
<h2 style="margin-top:8mm">৬. শব্দকোষ</h2><table><tr><th>শব্দ</th><th>মানে</th></tr>{"".join(f"<tr><td><b>{E(g[0])}</b></td><td>{E(g[2])}</td></tr>" for g in l["gl"])}</table>{foot(c, l, 4, "Ebook")}</div>'''
    return f'<!doctype html><html lang="bn"><meta charset="utf-8"><style>{DOC_CSS}</style><body style="--c:{c["color"]}">{p1}{p2}{p3}{p4}</body></html>'

def guide(c, i, l):
    return f'''<!doctype html><html lang="bn"><meta charset="utf-8"><style>{DOC_CSS}.pg h2{{margin-bottom:2mm;font-size:14pt}}.pg ul{{margin-bottom:2mm}}.pg li{{margin-bottom:1mm}}</style><body style="--c:{c["color"]};font-size:11pt;line-height:1.55"><div class="pg" style="padding:16mm 18mm 16mm">
<p style="color:{c["color"]};font-weight:700;margin:0">LEARNING GUIDELINE · পর্ব {str(i).translate(BN)}</p><h1 style="font-size:22pt;margin:1mm 0 6mm">{E(l["t"][0])}</h1>
<table><tr><th>কোর্স</th><td>{E(c["t"][0])}</td><th>ভিডিও</th><td>{E(str(l["dur"]).translate(BN))} মিনিট</td></tr><tr><th>Level</th><td>{E(c["lvl"][0])}</td><th>সময় লাগবে</th><td>ভিডিও + অনুশীলন মিলে প্রায় ৪০ মিনিট</td></tr></table>
<h2 style="margin-top:5mm">শেখার লক্ষ্য</h2><ul>{"".join(f"<li>{E(x[0])}</li>" for x in l["pts"])}</ul>
<h2>ধাপের checklist</h2><ul class="chk">{"".join(f"<li>{E(s[0])}</li>" for s in l["steps"])}</ul>
<h2>Practice task</h2><div class="task">{E(l["task"][0])}</div>
<h2 style="margin-top:6mm">নিজেকে যাচাই</h2><div class="q"><b>{E(l["quiz"]["q"][0])}</b><ol type="ক">{"".join(f"<li>{E(o[0])}</li>" for o in l["quiz"]["o"])}</ol></div>
<p style="color:#575A6E;font-size:10.5pt">টিপস: ভিডিও ১.২৫× গতিতে একবার দেখুন, তারপর checklist ধরে নিজে করুন। আটকে গেলে website-এর “আমার নোট” tab-এ সময়সহ নোট রাখুন।</p>
{foot(c, l, 1, "Learning guideline")}</div></body></html>'''

def main():
    OUT.mkdir(exist_ok=True)
    tmp = pathlib.Path("/tmp/cg_media"); shutil.rmtree(tmp, ignore_errors=True); tmp.mkdir()
    only = sys.argv[1:]
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width": 960, "height": 540})
        for c in COURSES:
            for i, l in enumerate(c["lessons"], 1):
                lid = f'{c["id"]}-{i}'
                if only and lid not in only: continue
                # slides
                sl = slides(c, i, l); pngs = []
                for k, s in enumerate(sl):
                    pg.set_content(f'<!doctype html><html lang="bn"><meta charset="utf-8"><style>{SLIDE_CSS}</style><body style="--c:{c["color"]}">{s}</body></html>')
                    pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(60)
                    f = tmp / f"{lid}-{k}.png"; pg.screenshot(path=str(f)); pngs.append(f)
                # video: প্রতিটা slide 1.6s, হালকা zoom; নিচে নরম chord
                D = 1.6; n = len(pngs); T = D * n
                args = ["ffmpeg", "-y", "-loglevel", "error"]
                for f in pngs: args += ["-i", str(f)]
                args += ["-f", "lavfi", "-t", str(T), "-i", f"aevalsrc=0.05*sin(2*PI*220*t)*(0.6+0.4*sin(2*PI*0.25*t))+0.035*sin(2*PI*277.2*t)+0.03*sin(2*PI*329.6*t):s=44100"]
                fc = "".join(f"[{k}:v]scale=1056:594,zoompan=z='1+0.0025*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={int(D*25)}:s=960x540:fps=25,format=yuv420p[v{k}];" for k in range(n))
                fc += "".join(f"[v{k}]" for k in range(n)) + f"concat=n={n}:v=1:a=0[v];[{n}:a]afade=t=in:d=0.6,afade=t=out:st={T-0.8}:d=0.8[a]"
                args += ["-filter_complex", fc, "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "30", "-c:a", "aac", "-b:a", "64k", "-movflags", "+faststart", str(OUT / f"v-{lid}.mp4")]
                subprocess.run(args, check=True)
                # PDFs
                for name, fn in (("ebook", ebook), ("guide", guide)):
                    pg.set_content(fn(c, i, l)); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(80)
                    pg.pdf(path=str(OUT / f"{name}-{lid}.pdf"), format="A4", print_background=True)
                print("ok", lid)
        b.close()

if __name__ == "__main__":
    main()

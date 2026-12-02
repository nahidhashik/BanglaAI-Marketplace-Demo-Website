import json, random, sys, pathlib
sys.path.insert(0, 'tools'); import brand_assets as BA
ROOT = pathlib.Path('.')
NAMES = ["রাফিয়া সুলতানা","তানভীর আহমেদ","নুসরাত জাহান","মাহমুদুল হাসান","সাদিয়া ইসলাম","আরিফ হোসেন","ফারজানা আক্তার","শাকিল খান","তাহমিনা রহমান","রাকিব হাসান","মৌমিতা দাস","ইমতিয়াজ করিম","লাবিবা চৌধুরী","সোহেল রানা","জান্নাতুল ফেরদৌস","নাঈম ইসলাম"]
def J(o): return json.dumps(o, ensure_ascii=False)
def mark(n): return '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + BA.BRANDS[n]["mark"] + '</svg>'
def lum(h):
    c=[int(h[i:i+2],16)/255 for i in (1,3,5)]; c=[x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in c]; return .2126*c[0]+.7152*c[1]+.0722*c[2]
def lighten(h,f=.18):
    c=[int(h[i:i+2],16) for i in (1,3,5)]; return "#"+"".join(f"{round(v+(255-v)*f):02X}" for v in c)
def seeds(n, rnd, fn, statuses, phone0, repeat=True):
    out=[]; ago=[8,35,95,210,480,900,1500,2600,4100,6200][:n]
    for i in range(n):
        st = statuses[0] if i==0 else statuses[min(len(statuses)-1, (i*7+1)%len(statuses))]
        r = {"ago": ago[i], "status": st, "name": NAMES[(i+phone0)%len(NAMES)], "phone": "017%08d" % (phone0*100+i+1)}
        r.update(fn(i, rnd)); out.append(r)
    if repeat and n>=6:
        for d,s in ((3,0),(5,1)): out[d]["name"]=out[s]["name"]; out[d]["phone"]=out[s]["phone"]
    return out
def section(id, label, emoji, prefix, key, kpi, hint, statuses, cols, detail, seed, **kw):
    o = dict(id=id, key=key, prefix=prefix, emoji=emoji, label=label, kpiLabel=kpi, title="name", hint=hint, statuses=statuses, cols=cols, detail=detail); o.update(kw)
    if not any(c[0]=="name" for c in cols): o["title"]="email"
    o["seed"]=seed; return o
def write(demo, comment, brand, prefix, sw, sections, finance, chart=None, stock=None):
    p, a = sw; cfg = dict(brand=brand, prefix=prefix, site="index.html", colors=dict(line="#0F766E", p=p, p2=lighten(p), a=a, onA="#FFFFFF" if 1.05/(lum(a)+.05) >= (lum(a)+.05)/(lum("#1A1A1A")+.05) else "#1A1A1A"), mark=mark(demo))
    if chart: cfg["chart"]=chart
    if stock: cfg["stock"]=stock
    cfg["finance"]=finance; cfg["sections"]=sections
    txt = "// " + comment + "\nwindow.ADMIN = " + json.dumps(cfg, ensure_ascii=False, indent=1) + ";\n"
    (ROOT/"demos"/demo/"admin.config.js").write_text(txt, encoding="utf-8"); print("cfg", demo)
ST_NEW=["new","নতুন","#1D4ED8"]; ST_CAN=["cancel","বাতিল","#B91C1C"]
R = random.Random(7)
def fin(mode, base, avg, revName, cogsName, unit, dayLabel, payHint, expHint, methods, cats, fixed, variable, season, week=None, oneOff=None, source=None, growth=0.014, target=None, refund=0.04, why=None, **kw):
    f = dict(mode=mode, months=24, base=base, growth=growth, inflation=0.004, target=target or round(base*1.15/10000)*10000, avgOrder=avg, season=season, week=week or [1,1,1,1,1.05,1.15,1.1],
             dayLabel=dayLabel, revName=revName, cogsName=cogsName, unit=unit, payHint=payHint, expHint=expHint, methods=methods, refundRate=refund, refundWhy=why or ["বাতিল", "ভুল বুকিং"], cats=cats, fixed=fixed, variable=variable, oneOff=oneOff or [])
    if source: f["source"]=source
    f.update(kw); return f

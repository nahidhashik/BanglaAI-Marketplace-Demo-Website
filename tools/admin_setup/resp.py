import pathlib
from playwright.sync_api import sync_playwright
JS="()=>{const W=document.documentElement.clientWidth,r=[];if(document.documentElement.scrollWidth>W+1)r.push('page '+document.documentElement.scrollWidth);document.querySelectorAll('body *').forEach(e=>{if(e.closest('.tbl-wrap,.side,dialog,.toast,#prt,.chips,[data-themekit],#tkPanel'))return;const b=e.getBoundingClientRect();if(b.width&&b.right>W+1&&getComputedStyle(e).position!=='fixed')r.push((e.className||e.tagName)+' '+Math.round(b.right))});return r.slice(0,3)}"
bad=[]; n=0
with sync_playwright() as p:
    b=p.chromium.launch()
    for w in [320,390,768,1366]:
        ctx=b.new_context(viewport={"width":w,"height":900}); pg=ctx.new_page(); errs=[]; pg.on("pageerror",lambda e:errs.append(str(e)))
        for d in sorted(pathlib.Path("demos").glob("*/admin.html")):
            pg.goto(d.resolve().as_uri()+"#demo"); pg.wait_for_timeout(250)
            views=pg.evaluate("()=>[...document.querySelectorAll('#nav [data-v]')].map(b=>b.dataset.v)")
            for v in views:
                pg.click(f'#nav [data-v="{v}"]'); pg.wait_for_timeout(120); n+=1
                o=pg.evaluate(JS)
                if o: bad.append((w,d.parent.name,v,o))
            if errs: bad.append((w,d.parent.name,"ERR",errs[:2])); errs.clear()
        ctx.close()
    b.close()
for x in bad: print(x)
print(n,"views checked,",len(bad),"issues")

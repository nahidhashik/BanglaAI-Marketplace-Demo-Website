import pathlib, json
from playwright.sync_api import sync_playwright
T = {
 "arogya-clinic": [("OPEN:[data-book]",None,None),({"b-name":"টেস্ট রোগী","b-phone":"01799000001"}, "b-submit", "arogya-admin:appts")],
 "labonno-beauty": [({"b-name":"টেস্ট গ্রাহক","b-phone":"01799000002"}, "b-submit", "labonno-admin:appts")],
 "brightnest-cleaning": [({"b-name":"Test Booking","b-phone":"01799000003","b-date":"2026-12-10","b-addr":"Gulshan"}, "b-submit", "brightnest-admin:bookings"), ({"q-name":"Test Quote","q-phone":"01799000003"}, "q-submit", "brightnest-admin:quotes")],
 "claude-masterclass": [({"f-name":"টেস্ট শিক্ষার্থী","f-phone":"01799000004","f-email":"t@demo.com"}, "f-submit", "masterclass-admin:enroll")],
 "fixflow-plumbing": [({"b-name":"Test Fix","b-phone":"01799000005","b-date":"2026-12-10"}, "b-submit", "fixflow-admin:requests")],
 "haventa-real-estate": [({"b-name":"Test Visit","b-phone":"01799000006","b-date":"2026-12-12"}, "b-submit", "haventa-admin:visits"), ({"n-mail":"news@demo.com"}, "n-go", "haventa-admin:subs")],
 "modhubon-fcommerce": [({"o-name":"টেস্ট অর্ডার","o-phone":"01799000007","o-addr":"ঢাকা"}, "o-submit", "modhubon-admin:orders")],
 "nexora-agency": [({"b-name":"Test Lead","b-phone":"01799000008","b-biz":"Test Biz"}, "b-submit", "nexora-admin:leads")],
 "reelora-streaming": [({"s-name":"Test Viewer","s-phone":"01799000009"}, "s-submit", "reelora-admin:signups")],
 "rydora-car-rental": [({"b-name":"Test Ride","b-phone":"01799000010","b-from":"2026-12-15"}, "b-submit", "rydora-admin:bookings")],
 "tripnest-travel": [({"b-name":"Test Trip","b-phone":"01799000011","b-date":"2026-12-20"}, "b-submit", "tripnest-admin:trips"), ({"s-mail":"trip@demo.com"}, "subBtn", "tripnest-admin:subs")],
}
with sync_playwright() as p:
    b = p.chromium.launch()
    for demo, forms in T.items():
        d = pathlib.Path("demos")/demo; ctx = b.new_context(viewport={"width":1366,"height":900}); pg = ctx.new_page(); errs=[]
        pg.on("pageerror", lambda e: errs.append(str(e)))
        pg.goto((d/"index.html").resolve().as_uri()); pg.wait_for_timeout(300)
        res=[]
        for vals, btn, key in forms:
            if vals.startswith('OPEN:') if isinstance(vals,str) else False:
                pg.locator(vals[5:]).first.click(); pg.wait_for_timeout(300); continue
            pg.evaluate("v=>{for(const[k,x] of Object.entries(v)){const e=document.getElementById(k); if(e) e.value=x;}}", vals)
            pg.evaluate("id=>document.getElementById(id).click()", btn); pg.wait_for_timeout(900)
            rec = pg.evaluate("k=>JSON.parse(localStorage.getItem(k)||'[]')[0]", key)
            res.append((key.split(":")[1], rec and {k:v for k,v in rec.items() if k not in ("t",)}))
        link = pg.locator(".adm-go").count(), pg.locator('footer a[href="admin.html"], a[href="admin.html"]').count()
        pg.goto((d/"admin.html").resolve().as_uri()+"#demo"); pg.wait_for_timeout(500)
        mine = pg.locator(".mine").count(); nav = pg.inner_text("#nav").replace("\n"," ")
        pg.click('[data-v="cus"]'); pg.wait_for_timeout(200); cus = pg.inner_text(".sum").replace("\n"," ")
        print("=====", demo, "| links(ok,footer):", link, "| errors:", errs)
        for k, r in res: print("  ", k, json.dumps(r, ensure_ascii=False)[:260])
        print("   admin mine badges:", mine, "| cus:", cus)
        ctx.close()
    b.close()

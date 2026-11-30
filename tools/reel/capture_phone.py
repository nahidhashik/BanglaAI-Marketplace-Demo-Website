# Deterministic phone-screen capture: one screenshot per frame (15 fps), scripted scroll/theme/brand by time.
import sys, math, subprocess
sys.path.insert(0, "/home/claude/banglaai-marketplace-demo-website/tools")
from fontshim import use_local_fonts
from playwright.sync_api import sync_playwright
DEMO, OUT = sys.argv[1], sys.argv[2]
FPS, DUR = 15, 20.0
URL = f"file:///home/claude/banglaai-marketplace-demo-website/demos/{DEMO}/index.html"
ease = lambda k: 2*k*k if k < .5 else 1-((-2*k+2)**2)/2
with sync_playwright() as p:
    b = p.chromium.launch()
    ctx = use_local_fonts(b.new_context(viewport={"width":390,"height":844}, device_scale_factor=2))
    pg = ctx.new_page(); pg.goto(URL); pg.wait_for_timeout(1500)
    pg.add_style_tag(content=".tk-btn,.tk-panel{display:none!important}*{scroll-behavior:auto!important;transition:none!important;animation:none!important}.reveal{opacity:1!important;transform:none!important}")
    Y = lambda sel, off=0: pg.evaluate(f"(()=>{{const e=document.querySelector('{sel}');return e?Math.max(0,e.getBoundingClientRect().top+scrollY-70+{off}):0}})()")
    yP, yO = Y('#packages'), Y('#order', 330)
    # scroll keyframes (t, y)
    K = [(0,0),(1,0),(5,yP),(6,yP),(8.5,yO),(9.2,yO),(10,0),(16.6,0),(18.4,yP),(20,yP)]
    def sy(t):
        for (a,ya),(c,yc) in zip(K,K[1:]):
            if a <= t <= c: return ya + (yc-ya)*ease((t-a)/(c-a) if c>a else 1)
        return K[-1][1]
    theme_at = [(10.4,1),(11.3,2),(12.2,3),(13.1,4),(14.0,5),(14.9,0)]
    ff = subprocess.Popen(["ffmpeg","-v","error","-y","-f","image2pipe","-framerate",str(FPS),"-c:v","png","-i","-",
                           "-c:v","libx264","-preset","veryfast","-crf","16","-pix_fmt","yuv420p",OUT], stdin=subprocess.PIPE)
    cur_theme, brand = 0, False
    for n in range(int(DUR*FPS)):
        t = n / FPS
        th = 0
        for tt, i in theme_at:
            if t >= tt: th = i
        if th != cur_theme: pg.evaluate(f"ThemeKit.apply({th})"); cur_theme = th
        if t >= 15.6 and not brand: pg.evaluate("ThemeKitBrand.apply('আপনার দোকান', null)"); brand = True
        pg.evaluate(f"scrollTo(0,{sy(t):.1f})")
        ff.stdin.write(pg.screenshot(type="png"))
    ff.stdin.close(); ff.wait()
    pg.evaluate("ThemeKitBrand.reset(); ThemeKit.apply(0); localStorage.clear()")
    b.close()
print("ok")

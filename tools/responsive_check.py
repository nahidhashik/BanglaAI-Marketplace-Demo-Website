from playwright.sync_api import sync_playwright
import json
import sys, os
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","demos")+"/"
demos=sorted(d for d in os.listdir(R) if os.path.isfile(R+d+"/index.html") and (len(sys.argv)<2 or d in sys.argv[1:]))
W=[320,360,390,414,768,834,1024,1280,1920]
JS="""(vw)=>{
 document.querySelectorAll('.reveal').forEach(e=>e.classList.add('in'));
 const sw=document.documentElement.scrollWidth;
 const bad=[];
 document.querySelectorAll('body *').forEach(el=>{
   const cs=getComputedStyle(el); if(cs.display==='none'||cs.visibility==='hidden'||cs.position==='fixed')return;
   if(el.closest('dialog,.track,.rail,.cars,[aria-hidden=true],.glow,.orb,.hero::after'))return;
   const r=el.getBoundingClientRect(); if(!r.width)return;
   // clipped by an overflow-hidden ancestor? skip decorative
   if(r.right>vw+1||r.left<-1){
     let p=el.parentElement,clip=false; while(p){const s=getComputedStyle(p); if(s.overflowX!=='visible'&&p!==document.body&&p!==document.documentElement){const pr=p.getBoundingClientRect(); if(pr.right<=vw+1&&pr.left>=-1){clip=true;break}} p=p.parentElement}
     if(!clip && (el.innerText||'').trim().length) bad.push((el.className||el.tagName)+' ['+Math.round(r.left)+','+Math.round(r.right)+'] '+(el.innerText||'').trim().slice(0,30));
   }
   // text overflowing its own box
   if(el.children.length===0 && el.scrollWidth>el.clientWidth+2 && cs.overflowX==='visible' && el.clientWidth>0 && ['BUTTON','A','SPAN','H1','H2','H3','P','B','SMALL','LABEL'].includes(el.tagName)) bad.push('TEXT>BOX '+(el.className||el.tagName)+': '+el.innerText.trim().slice(0,30));
 });
 return {sw, bad:[...new Set(bad)].slice(0,8)};
}"""
with sync_playwright() as p:
    b=p.chromium.launch()
    for d in demos:
        for w in W:
            pg=b.new_page(viewport={"width":w,"height":900}); pg.goto("file://"+R+d+"/index.html"); pg.wait_for_timeout(350)
            r=pg.evaluate(JS,w)
            if r["sw"]>w or r["bad"]: print(f"{d} @{w}: scrollW={r['sw']} {r['bad']}")
            pg.close()
    b.close()
print("done")

"""Stock v4 — website অংশ: admin panel-এর স্টক website-এ দেখায় (shop build.py-তে একবার patch করে)।
python3 tools/shop_clone/live_stock_patch.py kaaru-leather mrinmoy-crockery auren-leather

Admin `<prefix>-admin:live` snapshot লেখে: { items: { id: { left, vleft, price, hidden } }, added: [নতুন পণ্য] }।
Website পড়ে:
- স্টক শেষ হলে card-এ "স্টক শেষ" + "শীঘ্রই আসছে", product page-এ বোতাম বন্ধ; আবার মাল এলে চালু
- সাইজ/সেট শেষ হলে সেই বোতাম বন্ধ ("শেষ"), বাকি সাইজ বেছে নেয়
- দাম বদলালে সব জায়গায় নতুন দাম; "লুকানো" পণ্য shop/home থেকে সরে যায়
- Admin-এ যোগ করা নতুন পণ্য Shop-এ "নতুন" card হয়ে আসে, cart/checkout-এ কেনা যায়
- অর্ডার দিলে itemsArr-এ সাইজ যায় ([নাম, পরিমাণ, সাইজ]) আর snapshot থেকে বিক্রি বাদ যায়
"""
import sys, pathlib, json
ROOT = pathlib.Path(__file__).resolve().parents[2]

HEAD = r'''
const LIVE = (function(){ try { return JSON.parse(localStorage.getItem("PFX-admin:live")) || null; } catch (e) { return null; } })();
if (LIVE) { (LIVE.added || []).forEach(a => { if (!P[a.id]) P[a.id] = { n: a.n, p: a.p, o: null, img: "new", cat: a.cat, stock: a.stock, colors: null, set: null, sa: 0, x: 1, hidden: !!a.hidden }; });
  Object.keys(LIVE.items || {}).forEach(id => { const p = P[id], o = LIVE.items[id]; if (!p) return; p.stock = o.left; if (o.price) p.p = o.price; p.hidden = !!o.hidden; p.vleft = o.vleft || null; }); }'''

LIVE_JS = r'''
  // ---- stock v4: admin-এর স্টক website-এ ----
  const vOK = (id, s) => { const p = P[id]; return !(p.vleft && s && p.vleft[s] != null && p.vleft[s] <= 0); };
  function liveSold(a){ try { const L = JSON.parse(localStorage.getItem("PFX-admin:live")); if (!L) return;
    a.forEach(it => { const o = L.items && L.items[it.id], n = (L.added || []).find(x => x.id === it.id);
      if (o) { o.left = Math.max(0, o.left - it.q); if (o.vleft && it.s && o.vleft[it.s] != null) o.vleft[it.s] = Math.max(0, o.vleft[it.s] - it.q); }
      if (n) n.stock = Math.max(0, n.stock - it.q); });
    localStorage.setItem("PFX-admin:live", JSON.stringify(L)); } catch (e) {} }
  function stockMsg(id, s){ const p = P[id], el = document.querySelector(".pinfo .stock, p.stock"); if (!el) return;
    let n = p.stock; if (p.vleft && s && p.vleft[s] != null) n = p.vleft[s];
    if (p.hidden) { el.className = "stock"; el.style.color = "var(--bad)"; el.textContent = "এই পণ্যটা এখন বিক্রি বন্ধ আছে।"; }
    else if (n <= 0) { el.className = "stock"; el.style.color = "var(--bad)"; el.textContent = p.vleft && s && p.stock > 0 ? "এই মাপ/সাইজ এখন শেষ — অন্যটা বেছে নিন।" : "স্টক শেষ — শীঘ্রই আসছে। কল করে আগাম বুক করতে পারেন।"; }
    else if (n < 10) { el.className = "stock low"; el.style.color = ""; el.textContent = "মাত্র " + bn(n) + "টা বাকি — তাড়াতাড়ি করুন"; }
    else { el.className = "stock ok"; el.style.color = ""; el.textContent = "✓ স্টকে আছে"; }
    const off = p.hidden || n <= 0; ["padd", "pbuy"].forEach(k => { const b = document.getElementById(k); if (b) b.disabled = off; }); }
  function liveCards(){
    if (!LIVE) return;
    const tplAdd = document.querySelector(".pc button[data-add]"), full = tplAdd && tplAdd.classList.contains("add-full") ? " add-full" : "";
    const g = document.getElementById("pgrid"), proto = g && g.querySelector(".pc");
    if (g && proto) (LIVE.added || []).filter(a => !a.hidden && !g.querySelector(`.pc[data-id="${a.id}"]`)).forEach(a => {
      const c = proto.cloneNode(true); c.dataset.id = a.id; c.dataset.cat = a.cat; c.dataset.price = a.p; c.dataset.pop = "-1"; c.dataset.new = "-1"; c.dataset.name = a.n.toLowerCase(); c.hidden = false;
      c.querySelectorAll(".badge,.wish").forEach(x => x.remove()); const bd = document.createElement("span"); bd.className = "badge"; bd.textContent = "নতুন"; c.prepend(bd);
      c.querySelectorAll("a").forEach(x => { x.removeAttribute("href"); x.removeAttribute("tabindex"); });
      const im = c.querySelector(".ph img"); if (im) { im.src = "img/new.webp"; im.alt = a.n; im.removeAttribute("loading"); }
      const h = c.querySelector("h3 a") || c.querySelector("h3"); h.textContent = a.n; const r = c.querySelector(".rate"); if (r) r.textContent = "নতুন এসেছে";
      const cl = c.querySelector(".cat-l"); if (cl) { const ch = document.querySelector(`#chips [data-c="${a.cat}"]`); cl.textContent = ch ? ch.textContent.replace(/\s*\(.*\)$/, "") : ""; }
      const ob = c.querySelector("[data-add], .oos"); if (ob && tplAdd) { const nb = tplAdd.cloneNode(true); ob.replaceWith(nb); }
      c.querySelectorAll("[data-add]").forEach(x => { x.dataset.add = a.id; x.setAttribute("aria-label", "Cart-এ যোগ করুন: " + a.n); });
      g.prepend(c); });
    document.querySelectorAll(".pc[data-id]").forEach(c => { const p = P[c.dataset.id]; if (!p) return;
      if (p.hidden) { c.remove(); return; }
      c.dataset.price = p.p; const pr = c.querySelector(".price"); if (pr) { const s = pr.querySelector("s"); pr.textContent = tk(p.p); if (s && !p.x && p.o && p.o > p.p) pr.appendChild(s); }
      const cur = c.querySelector("[data-add], .oos"), gray = [...c.querySelectorAll(".badge")].find(b => b.textContent.trim() === "স্টক শেষ");
      if (p.stock <= 0) { if (cur && cur.matches("[data-add]")) { const o = document.createElement("span"); o.className = "oos" + full; o.textContent = "শীঘ্রই আসছে"; cur.replaceWith(o); }
        if (!gray) { c.querySelectorAll(".badge").forEach(b => b.remove()); const b = document.createElement("span"); b.className = "badge"; b.style.background = "#6B6B6B"; b.textContent = "স্টক শেষ"; c.prepend(b); } }
      else { if (cur && cur.matches(".oos") && tplAdd) { const nb = tplAdd.cloneNode(true); nb.dataset.add = c.dataset.id; nb.setAttribute("aria-label", "Cart-এ যোগ করুন: " + p.n); cur.replaceWith(nb); } if (gray) gray.remove(); } });
  }
  function liveProduct(){
    const id = document.body.dataset.pid, p = id && P[id]; if (!LIVE || !p) return;
    const pp = document.getElementById("pprice"); if (pp && pp.firstChild) pp.firstChild.textContent = tk(p.p);
    let sel = null;
    document.querySelectorAll("[data-set]").forEach(b => { const ok = vOK(id, b.dataset.set); b.disabled = !ok; b.classList.toggle("vout", !ok); b.title = ok ? "" : "শেষ";
      if (!ok && !b.querySelector(".vx")) { const x = document.createElement("small"); x.className = "vx"; x.textContent = " (শেষ)"; b.appendChild(x); } });
    const on = document.querySelector('[data-set][aria-pressed="true"]');
    if (on && on.disabled) { const f = [...document.querySelectorAll("[data-set]")].find(b => !b.disabled); if (f) f.click(); }
    sel = (document.querySelector('[data-set][aria-pressed="true"]') || {}).dataset; stockMsg(id, sel ? sel.set : "");
    document.addEventListener("click", e => { const b = e.target.closest("[data-set]"); if (b) setTimeout(() => stockMsg(id, b.dataset.set), 0); });
  }'''

def patch(demo):
    p = ROOT / "demos" / demo / "src" / "build.py"; s = p.read_text(encoding="utf-8")
    if "stock v4" in s: print("already:", demo); return
    pfx = demo.split("-")[0]
    def R(a, b, n=1):
        nonlocal s; assert s.count(a) == n, (demo, a[:60], s.count(a)); s = s.replace(a, b)
    R("""BASE_JS = "const P=" + json.dumps(PJS, ensure_ascii=False) + ";" + r'''""", """BASE_JS = "const P=" + json.dumps(PJS, ensure_ascii=False) + ";" + r'''""" + HEAD.replace("PFX", pfx))
    # add(): স্টক/লুকানো/সাইজ যাচাই
    R("""  function add(id, q, c, s){ const a = cart(); c = c || (P[id].colors || [])[0] || ""; s = s || (P[id].set || [])[0] || "";""",
      """  function add(id, q, c, s){ const a = cart(); c = c || (P[id].colors || [])[0] || ""; s = s || (P[id].set || []).find(v => vOK(id, v)) || (P[id].set || [])[0] || "";
    if (P[id].hidden || P[id].stock <= 0 || !vOK(id, s)) { toast("দুঃখিত, এটা এখন স্টকে নেই"); return; }""")
    # cart-এ নতুন পণ্যের link
    R('<a href="product-${it.id}.html" style="color:inherit;text-decoration:none"></a>', '<a href="${P[it.id].x ? "shop.html" : "product-" + it.id + ".html"}" style="color:inherit;text-decoration:none"></a>')
    R("  window.MR = { P, bn, tk, get, put, adminSave, toast, cart, wish, add, setQ, price, subtotal, item, fillNames, vlabel, badges, FREE };",
      LIVE_JS.replace("PFX", pfx) + "\n  window.MR = { P, bn, tk, get, put, adminSave, toast, cart, wish, add, setQ, price, subtotal, item, fillNames, vlabel, badges, FREE, liveSold, vOK };\n  liveCards(); setTimeout(liveProduct, 0);")
    # checkout: সাইজসহ itemsArr + snapshot থেকে বাদ
    R("itemsArr: a.map(it => [MR.P[it.id].n, it.q])", "itemsArr: a.map(it => [MR.P[it.id].n, it.q, it.s || \"\"])")
    i = s.index(f'MR.adminSave("{pfx}-admin:orders"'); j = s.index(");", i) + 2
    s = s[:j] + " MR.liveSold(a);" + s[j:]
    p.write_text(s, encoding="utf-8"); print("live patch:", demo)

for d in sys.argv[1:]: patch(d)

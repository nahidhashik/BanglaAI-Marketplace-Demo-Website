/* BanglaAI i18n kit — বাংলা/English toggle (reusable)
   ব্যবহার: page-এর শেষে  window.I18N = { key:"site-lang", dict:{ "বাংলা": "English", ... }, rx:[["regex","replacement"], ...] }
   তারপর এই script। Header-এ <button data-i18n-toggle> রাখলে সেটাই toggle হয়।
   - text node + placeholder/aria-label/alt/title + <title> + meta description বদলায়
   - MutationObserver: JS দিয়ে পরে আসা লেখাও অনুবাদ হয়
   - dict-এ না পেলে rx নিয়ম (সংখ্যা-সহ dynamic লেখা), তারপর বাংলা অঙ্ক → 0-9
   - blocks: { "<heading-এর বাংলা innerHTML>": "<English HTML>" } — যেখানে টুকরো টুকরো অনুবাদে শব্দের ক্রম ভুল হয় (h1/h2/h3)
   - মূল বাংলা WeakMap-এ রাখা থাকে, তাই আবার বাংলায় ফেরা যায়; ভাষা localStorage-এ, ?lang=en দিয়েও খোলা যায় */
(function () {
  const C = window.I18N || {}, D = C.dict || {}, KEY = C.key || "site-lang";
  const RX = (C.rx || []).map(([p, r]) => [new RegExp(p), r]);
  const BN = /[ঀ-৿]/, DIG = /[০-৯]/g;
  const asc = s => s.replace(DIG, d => "০১২৩৪৫৬৭৮৯".indexOf(d));
  const tr = s => {
    const t = s.trim(); if (!t) return s;
    let o = D[t];
    if (o === undefined) for (const [re, r] of RX) if (re.test(t)) { o = t.replace(re, (...m) => r.replace(/\$(\d)/g, (_, i) => tr(m[+i] || ""))); break; }
    if (o === undefined) { if (!/[০-৯]/.test(t)) return s; o = asc(t); }
    return s.replace(t, asc(o));
  };
  const B = C.blocks || {}, borig = new WeakMap(), norm = h => h.replace(/\s+/g, " ").trim();
  function doBlocks(root) {
    if (root.nodeType !== 1) return;
    const els = [...(root.matches("h1,h2,h3") ? [root] : []), ...root.querySelectorAll("h1,h2,h3")];
    els.forEach(el => {
      if (lang === "en") { if (borig.has(el)) return; const k = norm(el.innerHTML); if (B[k] !== undefined) { borig.set(el, el.innerHTML); el.innerHTML = B[k]; } }
      else if (borig.has(el)) { el.innerHTML = borig.get(el); borig.delete(el); }
    });
  }
  const orig = new WeakMap(), oattr = new WeakMap(), ATTR = ["placeholder", "aria-label", "alt", "title"];
  let lang = "bn", busy = false;
  const skip = el => !el || el.closest("script,style,[data-i18n-skip]");
  function doText(n) {
    if (skip(n.parentElement)) return;
    if (lang === "en") {
      const cur = n.nodeValue; if (!BN.test(cur) && !/[০-৯]/.test(cur)) return;
      const out = tr(cur); if (out !== cur) { orig.set(n, cur); n.nodeValue = out; }
    } else if (orig.has(n)) { n.nodeValue = orig.get(n); orig.delete(n); }
  }
  function doAttrs(el) {
    if (skip(el)) return;
    let saved = oattr.get(el);
    ATTR.forEach(a => {
      if (!el.hasAttribute(a)) return;
      if (lang === "en") { const v = el.getAttribute(a); if (!BN.test(v)) return; const o = tr(v); if (o !== v) { (saved = saved || {})[a] = v; oattr.set(el, saved); el.setAttribute(a, o); } }
      else if (saved && a in saved) el.setAttribute(a, saved[a]);
    });
    if (lang === "bn") oattr.delete(el);
  }
  function walk(root) {
    if (root.nodeType === 3) return doText(root);
    doBlocks(root);
    if (root.nodeType !== 1) return;
    doAttrs(root);
    const w = document.createTreeWalker(root, NodeFilter.SHOW_TEXT | NodeFilter.SHOW_ELEMENT);
    let n; while ((n = w.nextNode())) n.nodeType === 3 ? doText(n) : doAttrs(n);
  }
  const meta = document.querySelector('meta[name="description"]'), T0 = document.title, M0 = meta && meta.content;
  function apply(l) {
    lang = l; busy = true;
    document.documentElement.lang = l === "en" ? "en" : "bn";
    document.title = l === "en" ? tr(T0) : T0; if (meta) meta.content = l === "en" ? tr(M0) : M0;
    walk(document.body);
    document.querySelectorAll("[data-i18n-toggle]").forEach(b => { b.textContent = l === "en" ? "বাং" : "EN"; b.setAttribute("aria-label", l === "en" ? "বাংলায় দেখুন" : "View in English"); b.setAttribute("lang", l === "en" ? "bn" : "en"); });
    busy = false;
    try { localStorage.setItem(KEY, l); } catch (e) {}
  }
  new MutationObserver(ms => {
    if (busy || lang !== "en") return; busy = true;
    ms.forEach(m => m.type === "characterData" ? doText(m.target) : m.type === "attributes" ? doAttrs(m.target) : m.addedNodes.forEach(walk));
    busy = false;
  }).observe(document.body, { childList: true, subtree: true, characterData: true, attributes: true, attributeFilter: ATTR });
  document.addEventListener("click", e => { if (e.target.closest("[data-i18n-toggle]")) apply(lang === "en" ? "bn" : "en"); });
  let start = "bn"; try { start = localStorage.getItem(KEY) || "bn"; } catch (e) {}
  const q = new URLSearchParams(location.search).get("lang"); if (q === "en" || q === "bn") start = q;
  window.I18N.set = apply;
  apply(start);
})();

(function(){
  const D = window.CG_DATA, PFX = D.PFX, $ = id => document.getElementById(id), qa = (s, r) => [...(r || document).querySelectorAll(s)];
  const BND = "০১২৩৪৫৬৭৮৯", bn = x => String(x).replace(/[0-9]/g, d => BND[d]);
  const get = (k, d) => { try { const v = JSON.parse(localStorage.getItem(PFX + "-" + k)); return v == null ? d : v; } catch (e) { return d; } };
  const put = (k, v) => { try { localStorage.setItem(PFX + "-" + k, JSON.stringify(v)); } catch (e) {} };
  const aget = (k, d) => { try { const v = JSON.parse(localStorage.getItem(k)); return v == null ? d : v; } catch (e) { return d; } };
  const adminSave = (key, rec) => { const a = aget(key, []); a.unshift(Object.assign({ t: Date.now(), status: "new", mine: true }, rec)); try { localStorage.setItem(key, JSON.stringify(a.slice(0, 200))); } catch (e) {} };
  const mmss = s => { s = Math.max(0, Math.round(s || 0)); return bn(String(Math.floor(s / 60)).padStart(2, "0") + ":" + String(s % 60).padStart(2, "0")); };
  const esc = s => String(s == null ? "" : s).replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  const toast = m => { const t = $("toast"); if (!t) return; t.textContent = m; t.classList.add("on"); clearTimeout(t._h); t._h = setTimeout(() => t.classList.remove("on"), 3200); };

  // ---- admin থেকে আসা live তথ্য (upload করা ভিডিও, লুকানো, ফ্রি/Pro বদল) ----
  const live = () => aget(PFX + "-admin:lib-live", { items: [], hidden: [], free: {} });
  const isFree = id => { const L = live(), f = (L.free || {})[id]; if (typeof f === "boolean") return f; if (D.L[id]) return !!D.L[id].f; const u = (L.items || []).find(x => x.id === id); return !!(u && u.free); };
  const isHidden = id => (live().hidden || []).includes(id);
  const pro = () => !!get("pro", false);
  const setPro = v => { put("pro", !!v); applyPro(); };
  const user = () => get("user", null);
  const prog = () => get("prog", {});
  const setProg = (id, o) => { const p = prog(); p[id] = Object.assign(p[id] || {}, o, { at: Date.now() }); put("prog", p); };
  const lessonTitle = id => D.L[id] ? D.L[id].t : ((live().items || []).find(x => x.id === id) || {}).title || id;
  const lessonHref = id => D.L[id] ? "watch-" + id + ".html" : "watch.html#" + id;
  const durS = d => { const m = String(d || "").match(/(\d+):(\d+)/); return m ? +m[1] * 60 + +m[2] : 0; };

  // ---- search: বাংলা + Banglish + English ----
  const FOLD = s => { s = String(s || "").toLowerCase().replace(/[০-৯]/g, d => BND.indexOf(d)).replace(/ী/g, "ি").replace(/ূ/g, "ু").replace(/ৎ/g, "ত").replace(/য়/g, "য");
    [["sh", "s"], ["ph", "f"], ["bh", "b"], ["dh", "d"], ["th", "t"], ["kh", "k"], ["gh", "g"], ["ch", "c"], ["jh", "j"], ["ck", "k"], ["ee", "i"], ["oo", "u"], ["aa", "a"], ["ou", "o"], ["z", "j"], ["w", "o"], ["y", "i"], ["v", "b"], ["q", "k"], ["x", "ks"]].forEach(([a, b]) => { s = s.split(a).join(b); });
    return s.replace(/([a-z])\1+/g, "$1").replace(/[^a-z0-9ঀ-৿]+/g, ""); };
  const QTOK = q => String(q || "").split(/[\s,]+/).map(FOLD).filter(Boolean);

  // ---- upload করা ভিডিওর card ----
  const ICP = '<svg width="22" height="22" viewBox="0 0 24 24" aria-hidden="true"><path d="M7 4.5v15l12.5-7.5z" fill="currentColor"/></svg>';
  function upCard(x){
    const c = D.C[x.group] || { t: x.group, color: "#EA5B24", img: "hero" };
    return `<article class="vc up" data-l="${esc(x.id)}" data-c="${esc(x.group)}" data-s="${esc((x.title + " " + c.t + " " + (x.sum || "")).toLowerCase())}" data-new="-1">
  <a class="vthumb" href="watch.html#${esc(x.id)}" aria-label="ভিডিও দেখুন: ${esc(x.title)}"><div class="ph" style="--pc:${c.color}"><img src="img/${c.img}.webp" alt="" width="640" height="360" loading="lazy" onerror="this.remove()"></div><span class="ep nw">নতুন</span><span class="dur">${esc(bn(x.dur || "—"))}</span><span class="pl">${ICP}</span>${x.free ? '<span class="fr" data-free-tag>ফ্রি</span>' : '<span class="pro" data-pro-tag>Pro</span>'}<span class="pbar" aria-hidden="true"><i></i></span></a>
  <div class="vb"><a class="vcat" href="course-${esc(x.group)}.html" style="--cc:${c.color}">${esc(c.t)}</a><h3><a href="watch.html#${esc(x.id)}">${esc(x.title)}</a></h3><div class="vmeta"><span>${x.hasEbook ? "Ebook" : "ভিডিও"}</span><span>গাইডলাইন</span><span data-vdone hidden>দেখা শেষ</span></div></div></article>`;
  }

  // ---- card-এ progress আর ফ্রি/Pro ----
  function paintCards(root){
    const p = prog();
    qa(".vc[data-l]", root).forEach(v => {
      const id = v.dataset.l, r = p[id] || {}, d = r.d || durS((D.L[id] || {}).d), pc = r.done ? 100 : d ? Math.min(100, Math.round((r.t || 0) / d * 100)) : 0;
      const b = v.querySelector(".pbar i"); if (b) b.style.width = pc + "%"; v.classList.toggle("seen", pc > 0);
      const dn = v.querySelector("[data-vdone]"); if (dn) dn.hidden = !r.done;
      if (D.L[id]) { const f = isFree(id), fr = v.querySelector("[data-free-tag]"), pr = v.querySelector("[data-pro-tag]");
        if (f && pr) pr.outerHTML = '<span class="fr" data-free-tag>ফ্রি</span>'; if (!f && fr) fr.outerHTML = '<span class="pro" data-pro-tag>Pro</span>'; }
      if (isHidden(id)) v.hidden = true;
    });
    qa(".cc[data-c]", root).forEach(cc => { const ids = (D.C[cc.dataset.c] || { n: [] }).n, dn = ids.filter(i => (p[i] || {}).done).length, b = cc.querySelector("[data-cprog] i"); if (b) b.style.width = (ids.length ? dn / ids.length * 100 : 0) + "%"; });
  }
  function applyPro(){ const on = pro(); qa("[data-pro-hide]").forEach(e => e.hidden = on); qa("[data-pro-show]").forEach(e => e.hidden = !on); document.documentElement.classList.toggle("is-pro", on); }

  // ---- shell ----
  function shell(){
    const side = $("side"), scrim = $("scrim"), bur = $("burger");
    const open = v => { document.body.classList.toggle("drawer", v); scrim.hidden = !v; bur.setAttribute("aria-expanded", String(v)); if (v) { const f = side.querySelector("a"); f && f.focus(); } };
    bur.addEventListener("click", () => open(!document.body.classList.contains("drawer")));
    scrim.addEventListener("click", () => open(false));
    const tm = $("tabmenu"); if (tm) tm.addEventListener("click", () => open(true));
    document.addEventListener("keydown", e => { if (e.key === "Escape") { if (document.body.classList.contains("drawer")) { open(false); bur.focus(); } closeN(); } });
    const sc = $("scol"), setMini = v => { document.body.classList.toggle("mini", v); sc.setAttribute("aria-pressed", String(v)); sc.setAttribute("aria-label", v ? "সাইডবার বড় করুন" : "সাইডবার ছোট করুন"); };
    setMini(!!get("mini", false)); sc.addEventListener("click", () => { const v = !document.body.classList.contains("mini"); put("mini", v); setMini(v); });
    const ms = $("msearch"); if (ms) ms.addEventListener("click", () => { document.body.classList.toggle("sopen"); if (document.body.classList.contains("sopen")) $("q-top").focus(); });
    // notifications
    const bell = $("bell"), np = $("npanel");
    window.closeN = () => { if (!np.hidden) { np.hidden = true; bell.setAttribute("aria-expanded", "false"); } };
    const closeN = window.closeN;
    const ups = (live().items || []).slice().sort((a, b) => b.t - a.t), seen = get("seenN", 0), NT = (aget(PFX + "-admin:notices-live", null) || (D.NT0 || []).map(x => Object.assign({}, x, { t: Date.now() - x.ago * 6e4 }))).slice().sort((a, b) => b.t - a.t), news = ups.filter(x => x.t > seen).length + NT.filter(x => x.t > seen).length;
    $("bdot").hidden = !(news || !seen);
    // admin-এর নোটিশ: banner (বন্ধ করলে আর দেখায় না)
    const shut = get("shutN", []), bn1 = NT.find(x => x.banner && !shut.includes(x.id)), mn = $("main");
    if (bn1 && mn) { mn.insertAdjacentHTML("afterbegin", `<div class="wrap"><div class="nban" role="status"><span aria-hidden="true">📢</span><p><b>${esc(bn1.title)}</b> ${esc(bn1.msg)}</p>${bn1.link ? `<a class="btn btn-acc btn-sm" href="${esc(bn1.link)}">দেখুন</a>` : ""}<button class="nbx" type="button" aria-label="নোটিশ বন্ধ করুন">✕</button></div></div>`);
      mn.querySelector(".nbx").addEventListener("click", e => { put("shutN", shut.concat([bn1.id])); e.target.closest(".wrap").remove(); }); }
    const rows = NT.slice(0, 2).map(x => `<a class="nrow" href="${esc(x.link || "#")}"><span class="nb" style="background:#6D28D9">নোটিশ</span><span><b>${esc(x.title)}</b><small>${esc(x.msg)}</small></span></a>`).concat(ups.slice(0, 3).map(x => `<a class="nrow" href="watch.html#${esc(x.id)}"><span class="nb">নতুন</span><span><b>${esc(x.title)}</b><small>${esc((D.C[x.group] || {}).t || "")}</small></span></a>`))
      .concat(D.NEW.filter(i => !isHidden(i)).slice(0, Math.max(1, 4 - Math.min(3, ups.length) - Math.min(2, NT.length))).map(i => `<a class="nrow" href="watch-${i}.html"><span class="nb old">ভিডিও</span><span><b>${esc(D.L[i].t)}</b><small>${esc(D.C[D.L[i].c].t)}</small></span></a>`));
    $("nlist").innerHTML = rows.join("");
    bell.addEventListener("click", e => { e.stopPropagation(); const v = np.hidden; np.hidden = !v; bell.setAttribute("aria-expanded", String(v)); if (v) { put("seenN", Date.now()); $("bdot").hidden = true; } });
    document.addEventListener("click", e => { if (!e.target.closest(".notif")) closeN(); });
    // user
    const u = user(); qa("[data-uname]").forEach(e => e.textContent = u ? u.name : "Login করুন"); qa("[data-uhi]").forEach(e => e.textContent = u ? "হাই," : "স্বাগতম");
    // search + voice
    qa("[data-search]").forEach(f => f.addEventListener("submit", e => { e.preventDefault(); const v = f.querySelector("input").value.trim(); const u2 = "courses.html" + (v ? "#q=" + encodeURIComponent(v) : ""); if (/courses\.html$/.test(location.pathname) && v) location.hash = "q=" + encodeURIComponent(v); else location.href = u2; }));
    const SR = window.SpeechRecognition || window.webkitSpeechRecognition;
    qa("[data-mic]").forEach(m => { if (!SR) return; m.hidden = false; m.addEventListener("click", () => {
      const r = new SR(); r.lang = document.documentElement.lang === "en" ? "en-US" : "bn-BD"; r.interimResults = false; m.classList.add("on"); toast("বলুন… (যেমন: excel, ইংরেজি)");
      r.onresult = ev => { const t = ev.results[0][0].transcript, f = m.closest("form"); f.querySelector("input").value = t; f.requestSubmit ? f.requestSubmit() : f.dispatchEvent(new Event("submit")); };
      r.onend = () => m.classList.remove("on"); r.onerror = () => { m.classList.remove("on"); toast("শোনা যায়নি — আবার চেষ্টা করুন বা লিখে খুঁজুন"); }; try { r.start(); } catch (e) {} }); });
    // row scroll
    qa("[data-scroll]").forEach(b => b.addEventListener("click", () => { const r = $(b.dataset.for); r.scrollBy({ left: +b.dataset.scroll * r.clientWidth * 0.85, behavior: "smooth" }); }));
    // demo Pro
    document.addEventListener("click", e => {
      const dp = e.target.closest("[data-demo-pro]"); if (dp) { setPro(true); toast("Demo-তে Pro চালু হলো — সব ভিডিও খোলা ✓"); if (window.CG_onPro) window.CG_onPro(); }
      const dl = e.target.closest("[data-dl]"); if (dl && !isFree(dl.dataset.dl) && !pro()) { e.preventDefault(); toast("এটা Pro সদস্যদের জন্য — Plan দেখুন বা demo-তে Pro চালু করুন"); }
      const dc = e.target.closest("[data-dclose]"); if (dc) { const d = dc.closest("dialog"); d && d.close(); }
    });
    // reveal
    const io = "IntersectionObserver" in window ? new IntersectionObserver(es => es.forEach(x => { if (x.isIntersecting) { x.target.classList.add("in"); io.unobserve(x.target); } }), { rootMargin: "0px 0px -40px 0px" }) : null;
    qa(".reveal").forEach(el => io ? io.observe(el) : el.classList.add("in"));
    applyPro(); paintCards();
  }

  // ---- IndexedDB (admin-এর upload করা file) ----
  const idb = () => new Promise((ok, no) => { if (!window.indexedDB) return no(); const r = indexedDB.open(PFX + "-media", 1); r.onupgradeneeded = () => r.result.createObjectStore("files"); r.onsuccess = () => ok(r.result); r.onerror = () => no(r.error); });
  const blob = k => idb().then(d => new Promise(ok => { const t = d.transaction("files", "readonly").objectStore("files").get(k); t.onsuccess = () => ok(t.result || null); t.onerror = () => ok(null); })).catch(() => null);

  window.CG = { D, $, qa, bn, get, put, aget, adminSave, mmss, esc, toast, live, isFree, isHidden, pro, setPro, user, prog, setProg, lessonTitle, lessonHref, durS, FOLD, QTOK, upCard, paintCards, applyPro, blob };
  document.addEventListener("DOMContentLoaded", shell);
  if (document.readyState !== "loading") shell();
})();

(function(){
  const C = window.CG, { D, $, qa, bn, get, put, esc, toast, mmss } = C;

  // ---------- সব কোর্স: filter + search (#q=, #new, #c-excel) ----------
  C.coursesPage = function(){
    const g = $("vgrid"); (C.live().items || []).forEach(x => g.insertAdjacentHTML("beforeend", C.upCard(x)));
    const cards = qa(".vc", g), IX = new Map(cards.map(c => [c, C.FOLD(c.dataset.s + " " + c.textContent)]));
    let cf = "all", q = "", ty = "all", so = "course";
    const read = () => { const h = decodeURIComponent(location.hash.slice(1)); if (h.startsWith("q=")) { q = h.slice(2); cf = "all"; } else if (h === "new") so = "new"; else if (h.startsWith("c-")) cf = h.slice(2); $("q").value = q; $("fso").value = so; };
    function run(){
      const qt = C.QTOK(q); let n = 0;
      cards.forEach(c => { const id = c.dataset.l, ok = !C.isHidden(id) && (cf === "all" || c.dataset.c === cf) && (ty === "all" || (ty === "free") === C.isFree(id)) && (!qt.length || qt.every(t => IX.get(c).includes(t))); c.hidden = !ok; if (ok) n++; });
      const key = { course: c => cards.indexOf(c), new: c => +c.dataset.new, short: c => C.durS((c.querySelector(".dur") || {}).textContent ? (c.querySelector(".dur").textContent.replace(/[০-৯]/g, d => "০১২৩৪৫৬৭৮৯".indexOf(d))) : "") }[so];
      cards.slice().sort((a, b) => key(a) - key(b)).forEach(c => g.appendChild(c));
      const vis = new Set(cards.filter(c => !c.hidden).map(c => c.dataset.c)), filt = qt.length || cf !== "all" || ty !== "all";
      qa(".cc[data-c]").forEach(c => c.hidden = filt && !vis.has(c.dataset.c));
      $("vcount").textContent = bn(n) + "টা ভিডিও পাওয়া গেছে"; $("vempty").hidden = n > 0;
      qa("[data-cf]").forEach(b => b.setAttribute("aria-pressed", String(b.dataset.cf === cf)));
    }
    read(); run();
    qa("[data-cf]").forEach(b => b.addEventListener("click", () => { cf = b.dataset.cf; run(); }));
    $("q").addEventListener("input", e => { q = e.target.value.trim(); run(); });
    $("fty").addEventListener("change", e => { ty = e.target.value; run(); });
    $("fso").addEventListener("change", e => { so = e.target.value; run(); });
    $("freset").addEventListener("click", () => { cf = "all"; q = ""; ty = "all"; $("q").value = ""; $("fty").value = "all"; run(); });
    window.addEventListener("hashchange", () => { read(); run(); document.getElementById("all-h").scrollIntoView({ behavior: "smooth" }); });
    if (location.hash) setTimeout(() => document.getElementById("all-h").scrollIntoView(), 50);
  };

  // ---------- কোর্স page ----------
  C.coursePage = function(cid){
    const ol = $("lessons"), ups = (C.live().items || []).filter(x => x.group === cid);
    ups.forEach((x, k) => ol.insertAdjacentHTML("beforeend", `<li class="lrow" data-l="${esc(x.id)}"><a href="watch.html#${esc(x.id)}"><span class="ln">${bn(D.C[cid].n.length + k + 1)}</span><span class="lt2"><b>${esc(x.title)} <em class="nw">নতুন</em></b><small>${esc(bn(x.dur || "—"))}${x.hasEbook ? " · Ebook" : ""} · গাইডলাইন</small></span>${x.free ? '<span class="fr">ফ্রি</span>' : '<span class="pro">Pro</span>'}<span class="lst" data-lst aria-hidden="true"></span></a></li>`));
    $("upnote").hidden = !ups.length;
    const p = C.prog(), ids = D.C[cid].n.concat(ups.map(x => x.id));
    qa(".lrow", ol).forEach(r => { const id = r.dataset.l, x = p[id] || {}; if (C.isHidden(id)) r.hidden = true; r.classList.toggle("done", !!x.done); r.classList.toggle("lockd", !C.isFree(id) && !C.pro());
      const fr = r.querySelector(".fr,.pro"); if (fr && D.L[id]) fr.outerHTML = C.isFree(id) ? '<span class="fr">ফ্রি</span>' : '<span class="pro">Pro</span>'; });
    const done = ids.filter(i => (p[i] || {}).done).length, next = ids.find(i => !(p[i] || {}).done && !C.isHidden(i));
    if (done) { const a = qa("[data-cstart]")[0]; a.href = C.lessonHref(next || ids[0]); a.querySelector("[data-cstart-t]").textContent = next ? "চালিয়ে যান" : "আবার দেখুন"; $("cprog-big") ; qa("[data-cprog-big]")[0].textContent = bn(done) + "/" + bn(ids.length) + " শেষ"; }
  };

  // ---------- watch (দুই ধরনের page-এর সাধারণ অংশ) ----------
  function common(id, durHint){
    const v = $("vid");
    // tabs
    const tabs = qa('[role="tab"]', document.querySelector(".tabs"));
    const sel = t => { tabs.forEach(x => { const on = x === t; x.setAttribute("aria-selected", String(on)); x.tabIndex = on ? 0 : -1; $(x.getAttribute("aria-controls")).hidden = !on; }); };
    tabs.forEach((t, i) => { t.addEventListener("click", () => sel(t)); t.addEventListener("keydown", e => { const k = e.key === "ArrowRight" ? 1 : e.key === "ArrowLeft" ? -1 : 0; if (!k) return; const n = tabs[(i + k + tabs.length) % tabs.length]; sel(n); n.focus(); e.preventDefault(); }); });
    // speed
    $("spd").addEventListener("change", e => { v.playbackRate = +e.target.value; });
    // progress
    let last = 0;
    v.addEventListener("loadedmetadata", () => { if (v.duration && isFinite(v.duration)) C.setProg(id, { d: v.duration }); });
    v.addEventListener("timeupdate", () => { $("ntime").textContent = mmss(v.currentTime); if (Math.abs(v.currentTime - last) < 2) return; last = v.currentTime; const d = v.duration || durHint || 0; C.setProg(id, { t: v.currentTime, d }); if (d && v.currentTime / d > 0.92) markDone(true, true); });
    v.addEventListener("ended", () => { markDone(true); const n = document.querySelector("[data-next]"); if (n) toast("ভিডিও শেষ ✓ — এবার \"পরের\" বোতামে পরের ভিডিও দেখুন"); });
    const db = $("done");
    function markDone(on, quiet){ const was = !!(C.prog()[id] || {}).done; if (was === on && quiet) return; C.setProg(id, { done: on }); db.setAttribute("aria-pressed", String(on)); db.querySelector("span").textContent = on ? "শেষ হয়েছে ✓" : "শেষ করেছি"; paintList(); if (!quiet || !was) toast(on ? "দারুণ! ভিডিওটা শেষ হিসেবে রাখা হলো ✓" : "শেষ-চিহ্ন তুলে দেওয়া হলো"); }
    db.addEventListener("click", () => markDone(db.getAttribute("aria-pressed") !== "true"));
    if ((C.prog()[id] || {}).done) { db.setAttribute("aria-pressed", "true"); db.querySelector("span").textContent = "শেষ হয়েছে ✓"; }
    // resume
    const r = C.prog()[id] || {};
    if (r.t > 5 && !r.done && $("resume")) { $("resume").hidden = false; $("rtime").textContent = mmss(r.t); $("rgo").addEventListener("click", () => { v.currentTime = r.t; v.play().catch(() => {}); $("resume").hidden = true; }); $("rno").addEventListener("click", () => { $("resume").hidden = true; v.play().catch(() => {}); }); }
    // notes
    const NK = "notes";
    function paintNotes(){ const all = get(NK, {}), a = (all[id] || []).slice().sort((x, y) => x.t - y.t);
      $("nlist").innerHTML = a.map((n, k) => `<li><button class="ntb" type="button" data-seek="${n.t}" aria-label="ভিডিওর ${mmss(n.t)}-এ যান">${mmss(n.t)}</button><span>${esc(n.txt)}</span><button class="ndel" type="button" data-ndel="${n.at}" aria-label="নোট মুছুন">✕</button></li>`).join("");
      $("nempty").hidden = a.length > 0; $("ncount").textContent = a.length ? bn(a.length) : ""; }
    $("nsave").addEventListener("click", () => { const txt = $("ntext").value.trim(); if (!txt) { $("ntext").focus(); return; } const all = get(NK, {}); (all[id] = all[id] || []).push({ t: Math.round(v.currentTime || 0), txt, at: Date.now() }); put(NK, all); $("ntext").value = ""; paintNotes(); toast("নোট সেভ হয়েছে 📝"); });
    $("nlist").addEventListener("click", e => { const s = e.target.closest("[data-seek]"); if (s) { v.currentTime = +s.dataset.seek; v.play().catch(() => {}); window.scrollTo({ top: 0, behavior: "smooth" }); } const d = e.target.closest("[data-ndel]"); if (d) { const all = get(NK, {}); all[id] = (all[id] || []).filter(n => String(n.at) !== d.dataset.ndel); put(NK, all); paintNotes(); } });
    paintNotes();
    // guideline steps
    const st = get("steps", {}), cb = qa("[data-step]");
    const cnt = () => { const n = cb.filter(c => c.checked).length; qa("[data-gcount]").forEach(e => e.textContent = cb.length ? bn(n) + "/" + bn(cb.length) : ""); };
    cb.forEach((c, k) => { c.checked = !!(st[id] || [])[k]; c.addEventListener("change", () => { const s2 = get("steps", {}); (s2[id] = s2[id] || [])[k] = c.checked; put("steps", s2); cnt(); if (cb.every(x => x.checked)) toast("সব ধাপ শেষ — চমৎকার! 🎉"); }); }); cnt();
    qa("[data-task]").forEach(t => { const tk2 = get("tasks", {}); t.checked = !!tk2[id]; t.addEventListener("change", () => { const a = get("tasks", {}); a[id] = t.checked; put("tasks", a); }); });
    qa("[data-quiz]").forEach(f => { const qz = get("quiz", {}), res = f.querySelector("[data-qres]");
      if (id in qz) res.textContent = qz[id] ? "আগে ঠিক উত্তর দিয়েছিলেন ✓" : "আগের চেষ্টা ভুল ছিল — আবার দিন";
      f.querySelector("[data-qcheck]").addEventListener("click", () => { const c = f.querySelector("input:checked"); if (!c) { res.textContent = "একটা উত্তর বাছুন"; return; } const ok = c.value === f.dataset.a; const a = get("quiz", {}); a[id] = ok; put("quiz", a); res.textContent = ok ? "ঠিক উত্তর! ✓" : "হয়নি — ভিডিওর ওই অংশটা আবার দেখুন"; res.className = "qres " + (ok ? "good" : "bad"); }); });
    // playlist
    function paintList(){ const p = C.prog(); let dn = 0, tot = 0;
      qa("#plist [data-l]").forEach(a => { const x = p[a.dataset.l] || {}, s = a.querySelector("[data-ps]"); tot++; if (x.done) dn++; a.classList.toggle("done", !!x.done); a.classList.toggle("lockd", !C.isFree(a.dataset.l) && !C.pro()); if (C.isHidden(a.dataset.l) && a.getAttribute("aria-current") !== "page") a.closest("li").hidden = true; if (s) s.textContent = x.done ? "✓" : a.getAttribute("aria-current") ? "▶" : !C.isFree(a.dataset.l) && !C.pro() ? "🔒" : ""; });
      if ($("cprog")) $("cprog").textContent = bn(dn) + "/" + bn(tot) + " শেষ"; if ($("cbar")) $("cbar").style.width = (tot ? dn / tot * 100 : 0) + "%"; }
    paintList();
    return { v, paintList };
  }
  function lockCheck(id, v){
    const locked = !C.isFree(id) && !C.pro(); $("lock").hidden = !locked; v.hidden = locked; if (locked) v.pause();
    window.CG_onPro = () => { $("lock").hidden = true; v.hidden = false; qa(".lockd").forEach(e => e.classList.remove("lockd")); qa("[data-ps]").forEach(s => { if (s.textContent === "🔒") s.textContent = ""; }); };
    return locked;
  }

  C.watchPage = function(id, nxt){
    if (C.isHidden(id)) toast("এই ভিডিওটা এখন লুকানো আছে (admin)");
    const { v } = common(id, C.durS(D.L[id].d)); lockCheck(id, v);
    $("share").addEventListener("click", () => { const u = location.href.split("#")[0]; (navigator.clipboard ? navigator.clipboard.writeText(u) : Promise.reject()).then(() => toast("Link copy হয়েছে ✓"), () => toast(u)); });
    // upload করা ভিডিও এই কোর্সের playlist-এ
    const c = D.L[id].c; (C.live().items || []).filter(x => x.group === c).forEach((x, k) => $("plist").insertAdjacentHTML("beforeend", `<li><a href="watch.html#${esc(x.id)}" data-l="${esc(x.id)}"><span class="pn">${bn(D.C[c].n.length + k + 1)}</span><span class="pt"><b>${esc(x.title)}</b><small>${esc(bn(x.dur || ""))} · নতুন</small></span><span class="ps" data-ps aria-hidden="true"></span></a></li>`));
    C.paintCards();
  };

  // ---------- admin থেকে upload করা ভিডিও ----------
  C.uploadPage = function(){
    const id = decodeURIComponent(location.hash.slice(1)), x = (C.live().items || []).find(i => i.id === id), v = $("vid");
    if (!x) { $("nofound").hidden = false; v.hidden = true; qa(".tabs,.tpanel,.wbar").forEach(e => e.hidden = true); return; }
    const c = D.C[x.group] || { t: x.group, color: "#EA5B24", n: [] };
    document.title = x.title + " | ক্লাসঘর (Demo)";
    $("utitle").textContent = x.title; $("ucourse").textContent = c.t; $("ucourse").href = "course-" + x.group + ".html"; $("ucname").textContent = c.t;
    $("umeta").innerHTML = `<a class="vcat" href="course-${esc(x.group)}.html" style="--cc:${c.color}">${esc(c.t)}</a><span>${esc(bn(x.dur || ""))}</span><span class="nw">নতুন</span>${x.free ? '<span class="fr">ফ্রি</span>' : '<span class="pro">Pro</span>'}`;
    $("usum").textContent = x.sum || "এই ভিডিওর সারাংশ শিগগিরই যোগ হবে।";
    $("uobj").innerHTML = (x.obj || []).map(o => `<li>${esc(o)}</li>`).join("") || "<li>ভিডিওটা পুরো দেখে নিজে চেষ্টা করুন</li>";
    $("usteps").innerHTML = (x.steps.length ? x.steps : ["ভিডিওটা একবার পুরো দেখুন", "নোট নিন", "নিজে চেষ্টা করুন"]).map((s, k) => `<li><label><input type="checkbox" data-step="${k}"><span>${esc(s)}</span></label></li>`).join("");
    $("utask").textContent = x.task || "ভিডিওতে যা দেখলেন, নিজের file-এ একবার করে দেখুন।";
    $("ucover").style.setProperty("--cc", c.color); $("ucovt").textContent = x.title; $("ucovc").textContent = c.t;
    $("plist").innerHTML = (c.n || []).map(i => `<li><a href="watch-${i}.html" data-l="${i}"><span class="pn">${bn(D.L[i].n)}</span><span class="pt"><b>${esc(D.L[i].t)}</b><small>${bn(D.L[i].d)}</small></span><span class="ps" data-ps aria-hidden="true"></span></a></li>`).join("")
      + (C.live().items || []).filter(i => i.group === x.group).map(i => `<li><a href="watch.html#${esc(i.id)}" data-l="${esc(i.id)}"${i.id === id ? ' aria-current="page"' : ""}><span class="pn">★</span><span class="pt"><b>${esc(i.title)}</b><small>${esc(bn(i.dur || ""))} · নতুন</small></span><span class="ps" data-ps aria-hidden="true"></span></a></li>`).join("");
    const yt = (x.url || "").match(/(?:youtu\.be\/|v=|embed\/)([\w-]{11})/);
    if (x.hasVideo) C.blob(id + ":video").then(b => { if (b) { v.src = URL.createObjectURL(b); } else if (x.url) v.src = x.url; else { $("nofound").hidden = false; v.hidden = true; } });
    else if (yt) { v.hidden = true; $("ystage").hidden = false; $("ystage").innerHTML = `<iframe src="https://www.youtube-nocookie.com/embed/${yt[1]}" title="${esc(x.title)}" allow="accelerometer; encrypted-media; picture-in-picture" allowfullscreen></iframe>`; }
    else if (x.url) v.src = x.url;
    $("uebn").textContent = x.hasEbook ? x.ebook + " · PDF" : "এই ভিডিওর ebook শিগগিরই যোগ হবে।";
    const ebk = () => C.blob(id + ":ebook");
    $("uebo").disabled = $("uebd").disabled = !x.hasEbook;
    $("uebo").addEventListener("click", () => { if (!C.isFree(id) && !C.pro()) return toast("এটা Pro সদস্যদের জন্য"); ebk().then(b => b ? window.open(URL.createObjectURL(b), "_blank") : toast("Ebook পাওয়া যায়নি")); });
    $("uebd").addEventListener("click", () => { if (!C.isFree(id) && !C.pro()) return toast("এটা Pro সদস্যদের জন্য"); ebk().then(b => { if (!b) return toast("Ebook পাওয়া যায়নি"); const a = document.createElement("a"); a.href = URL.createObjectURL(b); a.download = x.ebook || "ebook.pdf"; a.click(); }); });
    common(id, C.durS(x.dur)); if (!yt) lockCheck(id, v); else if (!C.isFree(id) && !C.pro()) { $("lock").hidden = false; $("ystage").hidden = true; window.CG_onPro = () => { $("lock").hidden = true; $("ystage").hidden = false; }; }
  };

  // ---------- Ebook লাইব্রেরি ----------
  C.ebooksPage = function(){
    const g = $("ebgrid");
    (C.live().items || []).filter(x => x.hasEbook).forEach(x => { const c = D.C[x.group] || { t: "", color: "#EA5B24" };
      g.insertAdjacentHTML("afterbegin", `<article class="ebc" data-c="${esc(x.group)}" data-l="${esc(x.id)}"><div class="ebcover sm" style="--cc:${c.color}" aria-hidden="true"><small>নতুন</small><b>${esc(x.title)}</b><span>${esc(c.t)}</span></div><div class="ebb"><h3>${esc(x.title)}</h3><small>${esc(c.t)} · ${x.free ? "ফ্রি" : "Pro"}</small><div class="ebbtn"><a class="btn btn-acc btn-sm" href="watch.html#${esc(x.id)}">Ebook ও ভিডিও</a></div></div></article>`); });
    let f = "all"; const run = () => { qa(".ebc", g).forEach(e => e.hidden = (f !== "all" && e.dataset.c !== f) || C.isHidden(e.dataset.l)); qa("[data-ef]").forEach(b => b.setAttribute("aria-pressed", String(b.dataset.ef === f))); };
    qa("[data-ef]").forEach(b => b.addEventListener("click", () => { f = b.dataset.ef; run(); })); run();
    qa(".ebc", g).forEach(e => { if (!C.isFree(e.dataset.l) && !C.pro()) e.classList.add("lockd"); });
  };

  // ---------- আমার শেখা ----------
  C.learningPage = function(){
    const p = C.prog(), notes = get("notes", {}), quiz = get("quiz", {}), ids = Object.keys(p).filter(i => p[i].t > 0 || p[i].done);
    const doneN = ids.filter(i => p[i].done).length, secs = ids.reduce((a, i) => a + Math.min(p[i].t || 0, p[i].d || 1e9) + (p[i].done && !(p[i].t) ? C.durS((D.L[i] || {}).d) : 0), 0), nN = Object.values(notes).reduce((a, x) => a + x.length, 0), qOk = Object.values(quiz).filter(Boolean).length;
    $("stats").innerHTML = [["▶", "দেখা ভিডিও", bn(ids.length)], ["✓", "শেষ করা", bn(doneN)], ["⏱", "মোট সময়", bn(Math.round(secs / 60)) + " মিনিট"], ["📝", "নোট", bn(nN)], ["🎯", "Quiz-এ ঠিক", bn(qOk)]].map(([i, l, v]) => `<div class="stat"><i aria-hidden="true">${i}</i><b>${v}</b><span>${l}</span></div>`).join("");
    const cont = ids.filter(i => !p[i].done).sort((a, b) => p[b].at - p[a].at).slice(0, 6), row = $("lcont");
    row.innerHTML = cont.map(i => { const src = document.querySelector(`template#tpl-${i}`); return `<a class="ccard" href="${C.lessonHref(i)}"><span class="cct">${esc(C.lessonTitle(i))}</span><span class="ccm">${D.L[i] ? esc(D.C[D.L[i].c].t) : ""}</span><span class="cbar"><i style="width:${p[i].d ? Math.round(p[i].t / p[i].d * 100) : 5}%"></i></span><span class="ccr">${mmss(p[i].t)} থেকে চালান →</span></a>`; }).join("");
    $("lempty").hidden = ids.length > 0; row.hidden = !cont.length;
    const u = C.user();
    $("cplist").innerHTML = Object.entries(D.C).map(([cid, c]) => { const dn = c.n.filter(i => (p[i] || {}).done).length, st = c.n.filter(i => p[i]).length; return `<a class="cp" href="course-${cid}.html" style="--cc:${c.color}"><span class="cpt"><b>${esc(c.t)}</b><small>${bn(dn)}/${bn(c.n.length)} শেষ${st && dn < c.n.length ? " · চলছে" : ""}</small></span><span class="cbar"><i style="width:${dn / c.n.length * 100}%"></i></span></a>`; }).join("");
    const done = Object.entries(D.C).filter(([cid, c]) => c.n.every(i => (p[i] || {}).done));
    $("certs").innerHTML = done.length ? done.map(([cid, c]) => `<div class="certc" style="--cc:${c.color}"><span aria-hidden="true">🏅</span><b>${esc(c.t)}</b><button class="btn btn-acc btn-sm" type="button" data-cert="${cid}">Certificate দেখুন</button></div>`).join("") : `<p class="note">এখনও কোনো কোর্স পুরো শেষ হয়নি। একটা কোর্সের ৩টা ভিডিও শেষ করলে এখানে certificate আসবে।</p>`;
    document.addEventListener("click", e => { const b = e.target.closest("[data-cert]"); if (!b) return; const c = D.C[b.dataset.cert];
      const sent = get("certSent", []); if (!sent.includes(b.dataset.cert)) { C.adminSave(D.PFX + "-admin:certs", { id: "CT-" + String(Date.now()).slice(-5), name: u ? u.name : "শিক্ষার্থী", phone: u ? u.phone : "", course: c.t }); put("certSent", sent.concat([b.dataset.cert])); }
      $("certbox").innerHTML = `<small>ক্লাসঘর · Certificate of completion (demo)</small><h2 id="cd-t">${esc(u ? u.name : "শিক্ষার্থী")}</h2><p>সফলভাবে শেষ করেছেন</p><b>${esc(c.t)}</b><p class="cdate">${new Date().toLocaleDateString("bn-BD", { day: "numeric", month: "long", year: "numeric" })}</p>`;
      $("cdlg").showModal(); });
    $("cprint").addEventListener("click", () => window.print());
    const nl = []; Object.entries(notes).forEach(([i, a]) => a.forEach(n => nl.push([i, n]))); nl.sort((a, b) => b[1].at - a[1].at);
    $("allnotes").innerHTML = nl.length ? nl.slice(0, 30).map(([i, n]) => `<li><a href="${C.lessonHref(i)}">${esc(C.lessonTitle(i))}</a><span class="ntb">${mmss(n.t)}</span><p>${esc(n.txt)}</p></li>`).join("") : `<li class="note">ভিডিও দেখার সময় "আমার নোট" tab-এ লিখলে এখানে সব এক জায়গায় দেখাবে।</li>`;
  };

  // ---------- Plan ----------
  C.plansPage = function(){
    const d = $("sdlg"), PL = { pro: ["Pro মাসিক", 299], year: ["Pro বার্ষিক", 2490] }; let cur = "pro";
    // coupon: admin-এর তালিকা থেকে যাচাই
    let cpn = null; const tkf = v => "৳" + bn(Math.round(v).toLocaleString("en-US"));
    const price = () => { const b = PL[cur][1]; if (!cpn) return b; return Math.max(0, Math.round(cpn.type === "pct" ? b * (1 - cpn.val / 100) : b - cpn.val)); };
    const showP = () => { $("sd-p").innerHTML = PL[cur][0] + " — " + (cpn ? `<s>${tkf(PL[cur][1])}</s> <b>${tkf(price())}</b>` : tkf(PL[cur][1])); };
    $("cp-go").addEventListener("click", () => { const code = $("cp-in").value.trim().toUpperCase(), r = $("cp-r"), L = C.aget(D.PFX + "-admin:coupons-live", null) || (D.CP0 || []).map(z => Object.assign({}, z, { until: z.until === "dec16" ? new Date(new Date().getFullYear(), 11, 16, 23, 59).getTime() : z.until })), x = L.find(z => z.code === code);
      cpn = null; r.className = "cpr";
      if (!code) r.textContent = "";
      else if (!x || !x.on) { r.textContent = "এই code চালু নেই"; r.classList.add("bad"); }
      else if (x.until && x.until < Date.now()) { r.textContent = "এই code-এর মেয়াদ শেষ"; r.classList.add("bad"); }
      else if (x.limit && x.used >= x.limit) { r.textContent = "এই code-এর সীমা শেষ"; r.classList.add("bad"); }
      else if (x.plan !== "all" && x.plan !== cur) { r.textContent = "এই code শুধু " + (x.plan === "pro" ? "Pro মাসিক" : "Pro বার্ষিক") + "-এ চলে"; r.classList.add("bad"); }
      else { cpn = x; r.textContent = "✓ " + (x.type === "pct" ? bn(x.val) + "% ছাড়" : tkf(x.val) + " ছাড়") + " — এখন দিতে হবে " + tkf(price()); r.classList.add("good"); }
      showP(); });
    qa("[data-sub]").forEach(b => b.addEventListener("click", () => { cur = b.dataset.sub; cpn = null; $("cp-in").value = ""; $("cp-r").textContent = ""; $("sd-t").textContent = PL[cur][0] + " নিন"; showP(); $("sform").hidden = false; $("s-ok").hidden = true; const u = C.user(); if (u) { $("s-name").value = u.name; $("s-phone").value = /^\d/.test(u.phone) ? u.phone : ""; } d.showModal(); $("s-name").focus(); }));
    $("sform").addEventListener("submit", e => { e.preventDefault(); const nm = $("s-name").value.trim(), ph = $("s-phone").value.replace(/\D/g, ""), trx = $("s-trx").value.trim();
      if (!nm || !/^01\d{9}$/.test(ph) || trx.length < 6) { $("s-err").hidden = false; return; } $("s-err").hidden = true;
      const id = "CG-" + String(Date.now()).slice(-5), m = (document.querySelector('[name="pm"]:checked') || {}).value || "bKash";
      C.adminSave(D.PFX + "-admin:subs", { id, name: nm, phone: ph, plan: PL[cur][0], list: PL[cur][1], amount: price(), coupon: cpn ? cpn.code : "—", method: m, trx });
      C.setPro(true); if (!C.user()) put("user", { name: nm, phone: ph });
      $("s-id").textContent = id; $("sform").hidden = true; $("s-ok").hidden = false; });
  };

  // ---------- সমস্যা জানান ----------
  C.reportPage = function(){
    const h = location.hash.slice(1); if (h && $("r-l").querySelector(`option[value="${CSS.escape(h)}"]`)) $("r-l").value = h;
    $("rform").addEventListener("submit", e => { e.preventDefault(); const l = $("r-l").value, msg = $("r-msg").value.trim();
      if (!l || !msg) { $("r-err").hidden = false; return; } $("r-err").hidden = true;
      const id = "RP-" + String(Date.now()).slice(-5), u = C.user();
      C.adminSave(D.PFX + "-admin:reports", { id, name: $("r-name").value.trim() || (u ? u.name : "নাম দেননি"), phone: $("r-phone").value.trim() || (u ? u.phone : ""), lesson: l === "other" ? "অন্য কিছু / পুরো website" : C.lessonTitle(l), kind: (document.querySelector('[name="rt"]:checked') || {}).value, msg });
      $("r-id").textContent = id; $("r-ok").hidden = false; $("rform").querySelector('button[type="submit"]').disabled = true; });
  };
  C.helpPage = function(){
    $("hform").addEventListener("submit", e => { e.preventDefault(); const nm = $("h-name").value.trim(), ph = $("h-phone").value.trim(), msg = $("h-msg").value.trim();
      if (!nm || !ph || !msg) { $("h-err").hidden = false; return; } $("h-err").hidden = true;
      C.adminSave(D.PFX + "-admin:msgs", { id: "MS-" + String(Date.now()).slice(-5), name: nm, phone: ph, topic: $("h-topic").value, msg }); $("h-ok").hidden = false; e.target.reset(); });
  };
  C.loginPage = function(){
    let mode = "in"; const ti = $("a-in"), tu = $("a-up");
    const set = m => { mode = m; ti.setAttribute("aria-selected", String(m === "in")); tu.setAttribute("aria-selected", String(m === "up")); ti.tabIndex = m === "in" ? 0 : -1; tu.tabIndex = m === "up" ? 0 : -1; $("ap").setAttribute("aria-labelledby", m === "in" ? "a-in" : "a-up");
      $("a-h").textContent = m === "in" ? "আবার স্বাগতম 👋" : "নতুন account খুলুন"; $("a-btn").textContent = m === "in" ? "Login" : "Account খুলুন"; };
    ti.addEventListener("click", () => set("in")); tu.addEventListener("click", () => set("up"));
    [ti, tu].forEach(t => t.addEventListener("keydown", e => { if (e.key === "ArrowRight" || e.key === "ArrowLeft") { const n = t === ti ? tu : ti; set(n === ti ? "in" : "up"); n.focus(); } }));
    if (location.hash === "#register") set("up");
    const show = () => { const u = C.user(); $("ap").hidden = !!u; qa(".atabs")[0].hidden = !!u; $("a-out").hidden = !u; qa("[data-uname]").forEach(e => e.textContent = u ? u.name : "Login করুন"); qa("[data-uhi]").forEach(e => e.textContent = u ? "হাই," : "স্বাগতম"); };
    $("ap").addEventListener("submit", e => { e.preventDefault(); const nm = $("a-name").value.trim(), ph = $("a-phone").value.trim();
      if (!nm || !ph) { $("a-err").hidden = false; return; } put("user", { name: nm, phone: ph });
      if (mode === "up") C.adminSave(D.PFX + "-admin:students", { id: "ST-" + String(Date.now()).slice(-5), name: nm, phone: ph.replace(/[^\d]/g, "").length >= 10 ? ph.replace(/[^\d]/g, "") : "", email: ph.includes("@") ? ph : "", plan: C.pro() ? "Pro" : "ফ্রি" });
      toast(mode === "up" ? "Account খোলা হলো — স্বাগতম " + nm + "!" : "Login হয়েছে ✓"); show(); });
    $("a-logout").addEventListener("click", () => { localStorage.removeItem(D.PFX + "-user"); show(); toast("Logout হয়েছে"); });
    setTimeout(show, 0);
  };
})();

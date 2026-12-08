// ---------- UI helpers ----------
const ROLES = { admin: ["HR ম্যানেজার", "HR Manager"], hr: ["HR এক্সিকিউটিভ", "HR Executive"], mgr: ["বিভাগীয় ম্যানেজার", "Department manager"], emp: ["কর্মী", "Employee"] };
const CAN = { admin: "*", hr: ["emps", "att", "leave", "approve", "pay", "perf", "rec", "reports", "assets", "notices", "settings", "letters"], mgr: ["emps", "att", "leave", "approve", "perf", "teamonly"], emp: [] };
const can = k => { const r = S.user ? S.user.role : "emp"; if (CAN[r] === "*") return k !== "teamonly"; return CAN[r].includes(k); };
const me = () => S.user ? E(S.user.emp) : null;
const scope = () => { if (!S.user) return []; if (can("teamonly")) return DB.emps.filter(e => e.dept === me().dept || e.mgr === me().id); return can("emps") ? DB.emps : [me()]; };
const uname = u => u ? (S.lang === "en" ? u.nameEn : u.name) : "";
function toast(m) { const e = $("#toast"); if (!e) return; e.textContent = m; e.classList.add("on"); clearTimeout(toast.t); toast.t = setTimeout(() => e.classList.remove("on"), 2800); }
function openDlg(title, sub, body, wide) { const d = $("#dlg"); d.className = "dlg" + (wide ? " wide" : "");
  d.innerHTML = `<form method="dialog" class="dh"><div><h2>${title}</h2>${sub ? `<p>${sub}</p>` : ""}</div><button class="ib" value="x" aria-label="${t("বন্ধ করুন", "Close")}">✕</button></form><div class="db">${body}</div>`;
  iconize(d); if (!d.open) d.showModal(); const f = d.querySelector(".db input:not([type=checkbox]):not([type=radio]), .db select, .db textarea"); if (f) f.focus(); return d; }
const closeDlg = () => $("#dlg").close();
const sel = (id, opts, v, extra) => `<select id="${id}" ${extra || ""}>${opts.map(o => `<option value="${esc(o[0])}"${String(o[0]) === String(v) ? " selected" : ""}>${esc(o[1])}</option>`).join("")}</select>`;
const deptOpts = all => (all ? [["", t("সব বিভাগ", "All departments")]] : []).concat(DB.depts.map(d => [d.id, L(d)]));
const empOpts = list => (list || actives()).map(e => [e.id, en(e) + " · " + e.id]);
function csv(name, rows) { const s = "﻿" + rows.map(r => r.map(x => { x = String(x == null ? "" : x); return /[",\n]/.test(x) ? '"' + x.replace(/"/g, '""') + '"' : x; }).join(",")).join("\n"); const a = document.createElement("a"); a.href = URL.createObjectURL(new Blob([s], { type: "text/csv;charset=utf-8" })); a.download = name + "-" + iso(now()) + ".csv"; document.body.appendChild(a); a.click(); a.remove(); toast(t("CSV download হচ্ছে", "CSV downloading")); }
const head = (h, p, acts) => `${subnav()}<div class="ph"><div><h1>${h}</h1>${p ? `<p>${p}</p>` : ""}</div>${acts ? `<div class="pa">${acts}</div>` : ""}</div>`;
const kpi = (ic, lab, val, sub, tone, link) => `<div class="kpi ${tone || ""}">${ic ? `<span class="ki">${EMAP[ic] ? I(EMAP[ic], 22) : ic}</span>` : ""}<div><span>${lab}</span><b>${val}</b>${sub ? `<small>${sub}</small>` : ""}${link ? `<a href="#${link[0]}">${link[1]} →</a>` : ""}</div></div>`;
const empty = m => `<div class="empty">${m}</div>`;
const wa = (phone, text) => `https://wa.me/88${String(phone || "").replace(/\D/g, "")}?text=${encodeURIComponent(text || "")}`;
const spark = (vals, c) => { const w = 110, h = 36, mx = Math.max(1, ...vals), mn = Math.min(...vals); const pts = vals.map((v, i) => `${(i * w / (vals.length - 1)).toFixed(1)},${(h - 4 - (v - mn) / ((mx - mn) || 1) * (h - 8)).toFixed(1)}`).join(" "); return `<svg class="spark" viewBox="0 0 ${w} ${h}" aria-hidden="true"><polyline points="${pts}" fill="none" stroke="${c}" stroke-width="2" stroke-linejoin="round"/></svg>`; };
const hbars = (rows, money) => { const mx = Math.max(1, ...rows.map(r => r[1])); return `<ul class="hb">${rows.map(r => `<li><span>${esc(r[0])}</span><span class="hbt"><i style="width:${(r[1] / mx * 100).toFixed(1)}%;background:${r[2] || "var(--acc)"}"></i></span><b>${money ? TK(r[1]) : N(r[1])}</b></li>`).join("")}</ul>`; };
const docList = (rows, cols, none) => `<div class="tw"><table class="tbl hov"><thead><tr>${cols.map(c => `<th class="${c[2] || ""}">${c[0]}</th>`).join("")}</tr></thead><tbody>${rows.map(r => `<tr${r.emp ? ` data-emp="${r.emp}" tabindex="0"` : ""}>${r.c.map((v, i) => `<td class="${(cols[i] || [])[2] || ""}">${v}</td>`).join("")}</tr>`).join("") || `<tr><td colspan="${cols.length}">${empty(none)}</td></tr>`}</tbody></table></div>`;
const eCell = e => `<span class="pl">${av(e)}<span><b>${esc(en(e))}</b><small class="muted db2">${esc(dg(e))}</small></span></span>`;

// ---------- সতর্কবার্তা ----------
const pendingLeaves = () => DB.leaves.filter(l => l.status === "pending" && scope().some(e => e.id === l.emp));
function alerts() { const a = [], T = day0(now()), sc = scope(); if (!S.user) return a;
  if (can("approve")) { const p = pendingLeaves(); if (p.length) a.push(["amber", "📅", t(`${bnd(p.length)}টা ছুটির আবেদন অনুমোদনের অপেক্ষায়`, `${p.length} leave requests awaiting approval`), "leave"]); }
  if (can("emps") && !can("teamonly")) {
    DB.emps.filter(e => e.status === "probation" && e.join + DB.settings.probation * 30.44 * DAY - now() < 20 * DAY).forEach(e => a.push(["blue", "✅", t(`${en(e)} — প্রবেশন শেষ ${dstr(e.join + DB.settings.probation * 30.44 * DAY)}, confirm করুন`, `${en(e)} — probation ends ${dstr(e.join + DB.settings.probation * 30.44 * DAY)}, confirm`), "emps/" + e.id]));
    DB.exits.filter(x => x.status === "notice" && x.lastDay - now() < 14 * DAY).forEach(x => a.push(["red", "🚪", t(`${en(E(x.emp))}-এর শেষ দিন ${dstr(x.lastDay)} — clearance শেষ করুন`, `${en(E(x.emp))} leaves on ${dstr(x.lastDay)} — finish clearance`), "onboard"]));
    const miss = DB.emps.filter(e => active(e) && (!e.docs.nid || !e.docs.contract)).length; if (miss) a.push(["amber", "📄", t(`${bnd(miss)} জন কর্মীর NID বা চুক্তিপত্র নেই`, `${miss} employees missing NID or contract`), "letters"]); }
  sc.filter(e => active(e) && new Date(e.dob).getMonth() === new Date().getMonth() && new Date(e.dob).getDate() === new Date().getDate()).forEach(e => a.push(["green", "🎂", t(`আজ ${en(e)}-এর জন্মদিন`, `It's ${en(e)}'s birthday today`), "emps/" + e.id]));
  if (can("rec")) { const iv = DB.cands.filter(c => c.stage === "interview" && day0(c.iv) === T).length; if (iv) a.push(["blue", "🎤", t(`আজ ${bnd(iv)}টা ইন্টারভিউ`, `${iv} interviews today`), "rec"]); }
  if (can("pay")) { const mon = iso(mon0(now(), -1)).slice(0, 7); if (new Date().getDate() >= 25 && !DB.runs.some(r => r.mon === iso(mon0(now())).slice(0, 7))) a.push(["amber", "💰", t("এই মাসের বেতন তৈরি করার সময় হয়েছে", "Time to run this month's payroll"), "pay"]); }
  return a; }

// ---------- shell ----------
const NAV = [["dash", "🏠", "ড্যাশবোর্ড", "Dashboard", ""], ["me", "🙋", "আমার পোর্টাল", "My portal", ""], ["emps", "👥", "কর্মী", "Employees", "emps"], ["att", "⏰", "হাজিরা", "Attendance", "att"], ["leave", "📅", "ছুটি", "Leave management", "leave"], ["pay", "💰", "বেতন", "Payroll", "pay"], ["perf", "📈", "পারফরম্যান্স", "Performance", "perf"], ["rec", "🎯", "নিয়োগ", "Recruitment", "rec"], ["reports", "📊", "Report", "Reports", "reports"], ["notices", "📢", "নোটিশ", "Notices", ""]];
const NAV2 = [["settings", "⚙️", "Settings", "Settings", "settings"]];
const SUB = {
  emps: [["emps", "কর্মী তালিকা", "Employees"], ["org", "Org chart", "Org chart"], ["depts", "বিভাগ ও পদ", "Departments"], ["onboard", "যোগদান ও বিদায়", "Joining & exits"], ["assets", "অফিসের জিনিস", "Assets"], ["letters", "চিঠি ও কাগজপত্র", "Letters & documents"]],
  att: [["att", "আজকের হাজিরা", "Today"], ["register", "মাসিক রেজিস্টার", "Monthly register"], ["remote", "বাসা থেকে কাজ", "Remote work"]],
  leave: [["leave", "ছুটির আবেদন", "Leave requests"], ["balance", "ছুটির ব্যালান্স", "Balances"], ["holidays", "ছুটির ক্যালেন্ডার", "Holiday calendar"]],
  pay: [["pay", "বেতন", "Payroll runs"], ["structure", "বেতন কাঠামো", "Salary structure"], ["loans", "ঋণ ও অগ্রিম", "Loans & advances"], ["claims", "খরচ ফেরত", "Expense claims"]],
  settings: [["settings", "Settings", "Settings"], ["activity", "Activity log", "Activity log"]]
};
const PARENT = {}; Object.keys(SUB).forEach(k => SUB[k].forEach(s => PARENT[s[0]] = k));
const PERM = { emps: "emps", org: "emps", depts: "emps", onboard: "emps", assets: "assets", letters: "letters", att: "att", register: "att", remote: "att", claims: "pay", leave: "leave", balance: "leave", pay: "pay", structure: "pay", loans: "pay", perf: "perf", rec: "rec", reports: "reports", settings: "settings", activity: "settings" };
const allowed = v => !PERM[v] || can(PERM[v]);
function subnav() { const g = PARENT[S.view]; if (!g) return ""; const it = SUB[g].filter(i => allowed(i[0])); if (it.length < 2) return ""; return `<nav class="subnav" aria-label="${t("এই অংশের পাতা", "Section pages")}">${it.map(i => `<a href="#${i[0]}"${S.view === i[0] ? ' aria-current="page"' : ""}>${t(i[1], i[2])}</a>`).join("")}</nav>`; }
function navLink(i) { const k = i[0], b = k === "leave" && can("approve") ? pendingLeaves().length : k === "rec" ? DB.cands.filter(c => c.stage === "applied").length : 0;
  return `<a href="#${k}" data-nav="${k}"${(PARENT[S.view] || S.view) === k ? ' aria-current="page"' : ""}><span class="nic">${I(EMAP[i[1]] || "box", 20)}</span><em>${t(i[2], i[3])}</em>${b ? `<i class="nb">${N(b)}</i>` : ""}</a>`; }
function shell() { const al = alerts(), dark = THEME() === "dark", m = me();
  $("#app").innerHTML = `<a class="skip" href="#main">${t("মূল অংশে যান", "Skip to content")}</a>
  <aside class="side" id="side" aria-label="${t("মেনু", "Menu")}"><a class="brand" href="#dash"><span class="mk" aria-hidden="true">${LOGO}</span><span><b>${t("কর্মী", "Kormi")}</b><small>HR Management</small></span></a>
  <nav>${NAV.filter(i => i[0] !== "dash" || S.user.role !== "emp").filter(i => allowed(i[0])).map(navLink).join("")}<hr>${NAV2.filter(i => allowed(i[0])).map(navLink).join("")}</nav>
  <div class="promo"><span class="pg" aria-hidden="true">${I("spark", 26)}</span><b>${t("ভালো কর্মস্থল, একসাথে", "Build a better workplace together")}</b></div>
  <div class="ucard"><button class="uc2" id="ubtn" type="button" aria-haspopup="true" aria-expanded="false">${av(m, "md")}<span><b>${esc(en(m))}</b><small>${t(...ROLES[S.user.role])}</small></span><svg class="i" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg></button>
   <div class="npan up" id="upan" hidden><b>${t("User বদলান (demo)", "Switch user (demo)")}</b>${DB.users.map(u => `<button type="button" class="nr" data-su="${u.id}">${av(E(u.emp), "sm")}<span>${esc(uname(u))}<small> — ${t(...ROLES[u.role])}</small></span></button>`).join("")}</div>
   <button type="button" class="nr lo" id="logout">${I("logout", 18)} <span>${t("Logout", "Log out")}</span></button></div>
  <div class="sfoot"><p>${t("অর্ডার করতে কল করুন", "To order, call")}: <b>01XXX-XXXXXX</b></p><p>Designed &amp; developed by <a href="https://www.banglaai.io" target="_blank" rel="noopener">www.banglaai.io</a></p></div></aside>
  <div class="scrim" id="scrim" hidden></div>
  <div class="mainw"><header class="top"><button class="ib burger" id="burger" aria-label="${t("মেনু খুলুন", "Open menu")}" aria-controls="side" aria-expanded="false">${I("rows", 20)}</button>
    <button class="sbox" id="sopen" type="button">${I("search", 19)}<span>${t("কর্মী, বিভাগ বা যেকোনো কিছু খুঁজুন…", "Search employees, departments…")}</span><kbd>Ctrl + K</kbd></button>
    <div class="tr"><div class="nwrap"><button class="ib" id="bell" type="button" aria-haspopup="true" aria-expanded="false" aria-label="${t("সতর্কবার্তা", "Alerts")}">${I("bell", 20)}${al.length ? `<i class="bd">${N(al.length)}</i>` : ""}</button>
    <div class="npan" id="npan" hidden><b>${t("সতর্কবার্তা", "Alerts")} <small>${N(al.length)}</small></b>${al.map(x => `<a class="nr ${x[0]}" href="#${x[3]}"><span class="nri" aria-hidden="true">${I(EMAP[x[1]] || "alert", 16)}</span><span>${esc(x[2])}</span></a>`).join("") || `<p class="muted">${t("সব ঠিক আছে ✓", "All good ✓")}</p>`}</div></div>
    <button class="ib tgl" id="theme" type="button" aria-label="${dark ? t("হালকা রঙে দেখুন", "Light mode") : t("গাঢ় রঙে দেখুন", "Dark mode")}">${I(dark ? "sun" : "moon", 18)}</button><button class="ib lg" id="lang" type="button" aria-label="${t("English-এ দেখুন", "View in Bangla")}">${S.lang === "en" ? "বাং" : "EN"}</button>
    <span class="coc">${esc(S.lang === "en" ? DB.settings.coEn : DB.settings.co)}</span></div></header>
    <main id="main" tabindex="-1"></main></div>
  <dialog class="dlg" id="dlg"></dialog><dialog class="pal" id="pal" aria-label="${t("খুঁজুন", "Search")}"></dialog><div class="toast" id="toast" role="status" aria-live="polite"></div>`;
  document.documentElement.lang = S.lang === "en" ? "en" : "bn"; }
function route() { const h = (location.hash || "#").slice(1).split("/"), PG = window.PAGES; let v = h[0] || (S.user.role === "emp" ? "me" : "dash");
  if (v === "dash" && S.user.role === "emp") v = "me"; S.view = PG[v] ? v : "dash"; if (!allowed(S.view)) { S.view = S.user.role === "emp" ? "me" : "dash"; toast(t("এই অংশ আপনার role-এ বন্ধ", "Your role can't open this")); }
  const par = PARENT[S.view] || S.view; $$("[data-nav]").forEach(a => a.dataset.nav === par ? a.setAttribute("aria-current", "page") : a.removeAttribute("aria-current"));
  const m = $("#main"); m.innerHTML = PG[S.view](h[1]) + `<footer class="ft"><span>© 2026 ${t("কর্মী HR (demo)", "Kormi HR (demo)")} · ${t("অর্ডার করতে কল করুন", "To order, call")}: 01XXX-XXXXXX</span><span>Designed &amp; developed by <a href="https://www.banglaai.io" target="_blank" rel="noopener">www.banglaai.io</a></span></footer>`;
  document.title = (($("h1", m) || {}).textContent || "") + " — " + t("কর্মী HR", "Kormi HR");
  document.body.classList.remove("drawer"); $("#scrim").hidden = true;
  if (PG[S.view].after) PG[S.view].after(h[1]); iconize(m);
  if (h[1] && S.view === "emps") setTimeout(() => empCard(h[1]), 0); }
function rerender() { const sy = scrollY; shell(); route(); scrollTo(0, sy); }

// ---------- login ----------
function login() { const T = day0(now()), rows = attDay(T), pres = rows.filter(r => r[3] !== 2 && r[3] !== 3).length;
  $("#app").innerHTML = `<main class="lg2"><section class="lgl"><div class="lgt"><h1>${t("কর্মী, হাজিরা, ছুটি আর বেতন — এক জায়গায়", "People, attendance, leave and payroll — in one place")}</h1><p>${t("বাংলাদেশের অফিসের জন্য বানানো HR software: বাংলাদেশি বেতন কাঠামো, ঈদ বোনাস, PF, ছুটির নিয়ম আর কর্মীর নিজের portal।", "HR software made for Bangladeshi offices: local salary structure, festival bonus, PF, leave rules and an employee self-service portal.")}</p></div>
    <div class="lgp"><img src="img/login.webp" alt="" onerror="this.remove()"><div class="lgs"><div><span><small>${t("মোট কর্মী", "Employees")}</small><b>${N(actives().length)}</b></span>${I("users", 26)}</div><div><span><small>${t("আজ উপস্থিত", "Present today")}</small><b>${N(pres)}</b></span>${I("clock", 26)}</div><div><span><small>${t("বেতন", "Payroll")}</small><b>${t("১ click", "1 click")}</b></span>${I("cash", 26)}</div></div>
    <ul class="lgc"><li>${t("হাজিরা", "Attendance")}</li><li>${t("ছুটি", "Leave")}</li><li>${t("বেতন ও payslip", "Payroll & payslips")}</li><li>${t("নিয়োগ", "Recruitment")}</li><li>${t("পারফরম্যান্স", "Performance")}</li></ul></div></section>
    <section class="lgr"><div class="lgw"><form id="lform" class="lgcard"><div class="lgb"><span aria-hidden="true">${LOGO}</span><b>${t("কর্মী", "Kormi")}</b></div><h2>${t("আবার স্বাগতম 👋", "Welcome back 👋")}</h2><p class="muted sm">${t("Demo — যেকোনো role বেছে ঢুকুন", "Demo — pick any role to enter")}</p>
    <label for="lu" class="sr-only">${t("কে ঢুকছেন", "Who is logging in")}</label>${sel("lu", DB.users.map(u => [u.id, uname(u) + " — " + t(...ROLES[u.role])]), "u1")}
    <label for="lp" class="sr-only">Password</label><div class="pwd"><input id="lp" type="password" value="demo1234" autocomplete="current-password" placeholder="Password"><button type="button" id="pshow">${t("দেখুন", "Show")}</button></div>
    <button class="btn acc big" type="submit">${t("Demo-তে ঢুকুন", "Enter the demo")} →</button><button class="btn line big" type="button" id="lang2">${S.lang === "en" ? "বাংলায় দেখুন" : "View in English"}</button></form></div>
    <footer class="lgf"><p>${t("অর্ডার করতে কল করুন", "To order, call")}: <b>01XXX-XXXXXX</b> · Designed &amp; developed by <a href="https://www.banglaai.io" target="_blank" rel="noopener">www.banglaai.io</a></p><div class="soc">${SOC}</div></footer></section></main><div class="toast" id="toast" role="status"></div>`;
  $("#lform").addEventListener("submit", e => { e.preventDefault(); S.user = DB.users.find(u => u.id === $("#lu").value); localStorage.setItem(SKEY, S.user.id); act(t("Login করেছেন", "Logged in")); save(); location.hash = ""; start(); });
  $("#lang2").addEventListener("click", () => { S.lang = S.lang === "en" ? "bn" : "en"; localStorage.setItem(LKEY, S.lang); login(); });
  $("#pshow").addEventListener("click", () => { const p = $("#lp"); p.type = p.type === "password" ? "text" : "password"; }); }
const SOC = [["Facebook", "M14 9h3V5h-3c-2.8 0-4 1.8-4 4v2H8v4h2v8h4v-8h3l1-4h-4V9.5c0-.3.2-.5.5-.5z"], ["YouTube", "M22 8.2a3 3 0 0 0-2-2C18.2 5.7 12 5.7 12 5.7s-6.2 0-8 .5a3 3 0 0 0-2 2A31 31 0 0 0 1.7 12 31 31 0 0 0 2 15.8a3 3 0 0 0 2 2c1.8.5 8 .5 8 .5s6.2 0 8-.5a3 3 0 0 0 2-2c.3-1.2.3-3.8.3-3.8s0-2.6-.3-3.8zM10 15V9l5 3z"], ["LinkedIn", "M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5zM3 9h4v12H3zM9 9h3.8v1.7h.1c.5-1 1.8-2 3.7-2 4 0 4.7 2.6 4.7 6V21h-4v-5.6c0-1.3 0-3-1.9-3s-2.1 1.4-2.1 2.9V21H9z"], ["WhatsApp", "M12 2a10 10 0 0 0-8.6 15l-1.3 4.8 4.9-1.3A10 10 0 1 0 12 2zm5.3 14.2c-.2.6-1.3 1.2-1.8 1.3-.5 0-1 .3-3.3-.7a11.4 11.4 0 0 1-4.5-4c-.3-.5-1.1-1.6-1.1-3s.7-2.1 1-2.4c.3-.3.6-.3.8-.3h.6c.2 0 .5 0 .7.6l1 2.3c.1.2.1.4 0 .6l-.4.6-.5.5c-.2.2-.3.4-.1.7.2.3.9 1.4 1.9 2.3 1.3 1.1 2.4 1.5 2.7 1.6.3.2.5.1.7-.1l1-1.2c.2-.3.4-.2.7-.1l2.2 1c.3.2.5.3.6.4 0 .2 0 .8-.2 1.5z"]].map(([n, d]) => `<a href="#" aria-label="${n}" onclick="return false"><svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="${d}"/></svg></a>`).join("");

// ---------- search (Ctrl+K) ----------
function palette() { const d = $("#pal");
  d.innerHTML = `<div class="pin">${I("search", 19)}<input id="pq" placeholder="${t("যেমন: আরিফ, EMP-1012, engineering, ছুটি, payslip…", "e.g. Arif, EMP-1012, engineering, leave, payslip…")}" autocomplete="off" aria-label="${t("খুঁজুন", "Search")}"><kbd>Esc</kbd></div><div class="pres" id="pres" role="listbox"></div>`;
  d.showModal(); const q = $("#pq"), pages = NAV.concat(NAV2, Object.values(SUB).flat().map(s => [s[0], "📄", s[1], s[2]])).filter(i => allowed(i[0]));
  const draw = () => { const v = q.value.trim(); let r = [];
    r = r.concat(scope().filter(e => !v || match([e.bn, e.en, e.id, e.phone, e.email, D(e.dept).bn, D(e.dept).en, dg(e)].join(" "), v)).slice(0, v ? 7 : 4).map(e => `<a role="option" href="#emps/${e.id}">${av(e, "sm")}<span><b>${esc(en(e))}</b><small>${e.id} · ${esc(dg(e))} · ${esc(L(D(e.dept)))}</small></span>${esTag(e)}</a>`));
    r = r.concat(pages.filter(i => v && match(i[2] + " " + i[3] + " " + i[0], v)).slice(0, 5).map(i => `<a role="option" href="#${i[0]}"><span class="pic" aria-hidden="true">${I(EMAP[i[1]] || "list", 17)}</span><span><b>${t(i[2], i[3])}</b><small>Page</small></span></a>`));
    $("#pres").innerHTML = r.join("") || `<p class="muted pad">${t("কিছু পাওয়া যায়নি", "Nothing found")}</p>`; };
  q.addEventListener("input", draw); draw(); q.focus();
  q.addEventListener("keydown", e => { const it = $$("#pres a"); if (e.key === "Enter" && it[0]) { e.preventDefault(); it[0].click(); } if (e.key === "ArrowDown" && it[0]) { e.preventDefault(); it[0].focus(); } });
  $("#pres").addEventListener("keydown", e => { const it = $$("#pres a"), i = it.indexOf(document.activeElement); if (e.key === "ArrowDown" && it[i + 1]) { e.preventDefault(); it[i + 1].focus(); } if (e.key === "ArrowUp") { e.preventDefault(); (it[i - 1] || q).focus(); } });
  $("#pres").addEventListener("click", e => { if (e.target.closest("a")) d.close(); }); }

// ---------- UI helpers ----------
const ROLES = { admin: ["Admin", "Admin"], manager: ["ম্যানেজার", "Manager"], staff: ["স্টাফ", "Staff"] };
const can = k => { const r = S.user ? S.user.role : "staff"; if (r === "admin") return true; if (r === "manager") return k !== "users" && k !== "reset"; return !["cost", "reports", "settings", "users", "reset", "activity", "po", "count", "adjust"].includes(k); };
const uname = u => u ? (S.lang === "en" ? u.nameEn : u.name) : "";
function toast(m) { const e = $("#toast"); e.textContent = m; e.classList.add("on"); clearTimeout(toast.t); toast.t = setTimeout(() => e.classList.remove("on"), 2800); }
function img(p, sz) { sz = sz || 40; const c = C(p.cat).c; return `<span class="pimg" style="--s:${sz}px;--c:${c}">${p.img ? `<img src="img/${p.img}.webp" alt="" loading="lazy" onerror="this.remove()">` : ""}<i aria-hidden="true">${p.emo || "📦"}</i></span>`; }
function openDlg(title, sub, body, wide) {
  const d = $("#dlg"); d.className = "dlg" + (wide ? " wide" : "");
  d.innerHTML = `<form method="dialog" class="dh"><div><h2>${title}</h2>${sub ? `<p>${sub}</p>` : ""}</div><button class="ib" value="x" aria-label="${t("বন্ধ করুন", "Close")}">✕</button></form><div class="db">${body}</div>`;
  iconize(d); if (!d.open) d.showModal(); const f = d.querySelector(".db input, .db select, .db textarea"); if (f) f.focus(); return d;
}
const closeDlg = () => $("#dlg").close();
const sel = (id, opts, v, extra) => `<select id="${id}" ${extra || ""}>${opts.map(o => `<option value="${esc(o[0])}"${String(o[0]) === String(v) ? " selected" : ""}>${esc(o[1])}</option>`).join("")}</select>`;
const whOpts = all => (all ? [["", t("সব গুদাম", "All warehouses")]] : []).concat(DB.warehouses.map(w => [w.id, L(w)]));
const supOpts = () => DB.suppliers.map(s => [s.id, L(s)]);
const cusOpts = () => DB.customers.map(c => [c.id, L(c) + (c.walk ? "" : c.phone ? " · " + c.phone : "")]);
const catOpts = all => (all ? [["", t("সব category", "All categories")]] : []).concat(DB.cats.map(c => [c.id, L(c)]));
const unitOpts = () => DB.units.map(u => [u.id, L(u)]);
const prodOpts = () => DB.cats.map(c => `<optgroup label="${esc(L(c))}">${DB.products.filter(p => p.cat === c.id && p.active).map(p => `<option value="${p.id}">${esc(pn(p))} · ${p.sku}</option>`).join("")}</optgroup>`).join("");
const qtyU = (q, p) => `${N(q)} <small>${esc(L(U(p.unit)))}</small>`;
function csv(name, rows) { const s = "﻿" + rows.map(r => r.map(x => { x = String(x == null ? "" : x); return /[",\n]/.test(x) ? '"' + x.replace(/"/g, '""') + '"' : x; }).join(",")).join("\n"); const a = document.createElement("a"); a.href = URL.createObjectURL(new Blob([s], { type: "text/csv;charset=utf-8" })); a.download = name + "-" + iso(now()) + ".csv"; document.body.appendChild(a); a.click(); a.remove(); toast(t("CSV download হচ্ছে", "CSV downloading")); }
const head = (h, p, acts) => `<div class="ph"><div><h1>${h}</h1>${p ? `<p>${p}</p>` : ""}</div>${acts ? `<div class="pa">${acts}</div>` : ""}</div>`;
const kpi = (ic, lab, val, sub, tone, link) => `<div class="kpi ${tone || ""}">${ic ? `<span class="ki">${EMAP[ic] ? I(EMAP[ic], 22) : ic}</span>` : ""}<div><span>${lab}</span><b>${val}</b>${sub ? `<small>${sub}</small>` : ""}${link ? `<a href="#${link[0]}">${link[1]} →</a>` : ""}</div></div>`;
const empty = m => `<div class="empty">${m}</div>`;
// SVG area chart
function area(pts, opts) {
  opts = opts || {}; const w = opts.w || 640, h = opts.h || 220, pl = 46, pb = 26, pt = 14, pr = 12, max = Math.max(1, ...pts.map(p => p.v)) * 1.12, n = pts.length;
  const X = i => pl + (n < 2 ? 0 : i * (w - pl - pr) / (n - 1)), Y = v => pt + (h - pt - pb) * (1 - v / max);
  const line = pts.map((p, i) => (i ? "L" : "M") + X(i).toFixed(1) + " " + Y(p.v).toFixed(1)).join(" ");
  let g = ""; for (let k = 0; k <= 4; k++) { const v = max * k / 4; g += `<line x1="${pl}" x2="${w - pr}" y1="${Y(v)}" y2="${Y(v)}" class="gl"/><text x="${pl - 8}" y="${Y(v) + 4}" text-anchor="end" class="ax">${v >= 1000 ? N(Math.round(v / 1000)) + t("হা", "k") : N(Math.round(v))}</text>`; }
  const step = Math.max(1, Math.round(n / 6)); pts.forEach((p, i) => { if (i % step === 0 || i === n - 1) g += `<text x="${X(i)}" y="${h - 6}" text-anchor="middle" class="ax">${esc(p.l)}</text>`; });
  const last = pts[n - 1];
  return `<svg viewBox="0 0 ${w} ${h}" class="chart" role="img" aria-label="${esc(opts.label || "")}"><defs><linearGradient id="ga" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="var(--acc)" stop-opacity=".35"/><stop offset="1" stop-color="var(--acc)" stop-opacity="0"/></linearGradient></defs>${g}<path d="${line} L${X(n - 1)} ${Y(0)} L${X(0)} ${Y(0)}Z" fill="url(#ga)"/><path d="${line}" fill="none" stroke="var(--acc)" stroke-width="2.6" stroke-linejoin="round"/>${pts.map((p, i) => `<circle cx="${X(i)}" cy="${Y(p.v)}" r="${n > 40 ? 0 : 3.2}" fill="#fff" stroke="var(--acc)" stroke-width="2"><title>${esc(p.l)}: ${TK(p.v)}</title></circle>`).join("")}${last ? `<g transform="translate(${Math.min(X(n - 1) - 4, w - 96)},${Math.max(Y(last.v) - 34, 2)})"><rect width="92" height="26" rx="7" fill="var(--side)"/><text x="46" y="17" text-anchor="middle" fill="#fff" font-size="12" font-weight="700">${TK(last.v)}</text></g>` : ""}</svg>`;
}
const spark = (vals, c) => { const w = 110, h = 36, mx = Math.max(1, ...vals), mn = Math.min(...vals); const pts = vals.map((v, i) => `${(i * w / (vals.length - 1)).toFixed(1)},${(h - 4 - (v - mn) / ((mx - mn) || 1) * (h - 8)).toFixed(1)}`).join(" "); return `<svg class="spark" viewBox="0 0 ${w} ${h}" aria-hidden="true"><polyline points="${pts}" fill="none" stroke="${c}" stroke-width="2" stroke-linejoin="round"/></svg>`; };
const hbars = (rows, money) => { const mx = Math.max(1, ...rows.map(r => r[1])); return `<ul class="hb">${rows.map(r => `<li><span>${esc(r[0])}</span><span class="hbt"><i style="width:${(r[1] / mx * 100).toFixed(1)}%;background:${r[2] || "var(--acc)"}"></i></span><b>${money ? TK(r[1]) : N(r[1])}</b></li>`).join("")}</ul>`; };

// ---------- data shortcuts ----------
const salesIn = (from, to) => DB.sales.filter(s => s.t >= from && s.t < (to || 9e15));
const soldQty = (pid, days) => { const f = now() - days * DAY; return DB.moves.reduce((a, m) => a + (m.pid === pid && m.type === "out" && m.t >= f ? -m.qty : 0), 0); };
const lowList = () => DB.products.filter(p => p.active && stock(p.id) <= p.reorder).sort((a, b) => stock(a.id) / a.reorder - stock(b.id) / b.reorder);
const expList = days => DB.batches.filter(b => b.exp && b.exp - now() < days * DAY).sort((a, b) => a.exp - b.exp);
const totalVal = wh => DB.products.reduce((a, p) => a + stockVal(p.id, wh), 0);
function alerts() {
  const a = [], low = lowList(), ex = expList(0), soon = expList(DB.settings.expDays).filter(b => b.exp >= now()), late = DB.pos.filter(o => (o.status === "ordered" || o.status === "partial") && o.eta < now());
  low.filter(p => stock(p.id) <= 0).forEach(p => a.push(["red", "⛔", t(`${pn(p)} — স্টক শেষ`, `${pn(p)} — out of stock`), "products/" + p.id]));
  low.filter(p => stock(p.id) > 0).slice(0, 6).forEach(p => a.push(["amber", "⚠️", t(`${pn(p)} — মাত্র ${bnd(stock(p.id))} ${U(p.unit).bn} বাকি`, `${pn(p)} — only ${stock(p.id)} ${U(p.unit).en} left`), "products/" + p.id]));
  if (ex.length) a.push(["red", "🗓️", t(`${bnd(ex.length)}টা batch-এর মেয়াদ শেষ — সরিয়ে ফেলুন`, `${ex.length} batch(es) expired — remove them`), "expiry"]);
  if (soon.length) a.push(["amber", "⏳", t(`${bnd(soon.length)}টা batch ${bnd(DB.settings.expDays)} দিনের মধ্যে মেয়াদ শেষ হবে`, `${soon.length} batch(es) expire within ${DB.settings.expDays} days`), "expiry"]);
  late.forEach(o => a.push(["blue", "🚚", t(`${o.id} — ${L(SUP(o.sup))} এখনো মাল দেয়নি`, `${o.id} — ${L(SUP(o.sup))} is late`), "po"]));
  return a;
}

// ---------- shell ----------
const NAV = [
  ["", [["dash", "🏠", "ড্যাশবোর্ড", "Dashboard"], ["products", "📦", "পণ্য ও স্টক", "Products & stock"]]],
  ["স্টক|Stock", [["in", "📥", "Stock In (মাল গ্রহণ)", "Stock in (receive)"], ["sale", "🛒", "বিক্রি / Stock Out", "Sales / stock out"], ["adjust", "⚖️", "Adjustment", "Adjustments"], ["transfer", "🔁", "Transfer", "Transfers"], ["count", "📋", "Physical count", "Stock count"], ["returns", "↩️", "ফেরত", "Returns"]]],
  ["কেনা-বেচা|Buy & sell", [["po", "🧾", "Purchase order", "Purchase orders"], ["suppliers", "🚚", "Supplier", "Suppliers"], ["customers", "👥", "Customer", "Customers"]]],
  ["নজরদারি|Monitor", [["expiry", "🗓️", "Batch ও মেয়াদ", "Batches & expiry"], ["moves", "📜", "Movement খাতা", "Movement ledger"], ["barcode", "🏷️", "Barcode label", "Barcode labels"], ["reports", "📊", "Report", "Reports"]]],
  ["সেটআপ|Setup", [["setup", "🏬", "গুদাম ও category", "Warehouses & categories"], ["settings", "⚙️", "Settings", "Settings"], ["activity", "🕘", "Activity log", "Activity log"]]]
];
const PERM = { adjust: "adjust", count: "count", po: "po", reports: "reports", settings: "settings", activity: "activity" };
const NAVC = ["#C7D2E5", "#C7D2E5", "#C7D2E5", "#C7D2E5", "#C7D2E5"];
function shell() {
  const al = alerts(), lowN = lowList().length, dark = THEME() === "dark";
  $("#app").innerHTML = `<a class="skip" href="#main">${t("মূল অংশে যান", "Skip to content")}</a>
  <aside class="side" id="side" aria-label="${t("মেনু", "Menu")}"><div class="brand"><span class="mk" aria-hidden="true">${I("box", 24)}</span><span><b>${t("মজুদ", "Mojud")}</b><small>Stock Manager</small></span></div>
  <div class="bizc"><span class="bav" aria-hidden="true">${esc((S.lang === "en" ? DB.settings.bizEn : DB.settings.biz).slice(0, 1))}</span><span><small>${t("ব্যবসা", "Business")}</small><b>${esc(S.lang === "en" ? DB.settings.bizEn : DB.settings.biz)}</b></span></div>
  <nav>${NAV.map(([g, items], gi) => `${g ? `<p class="ng">${t(...g.split("|"))}</p>` : ""}${items.filter(i => !PERM[i[0]] || can(PERM[i[0]])).map(i => `<a href="#${i[0]}" data-nav="${i[0]}" style="--nc:${NAVC[gi]}"${S.view === i[0] ? ' aria-current="page"' : ""}><span class="nic">${I(EMAP[i[1]] || "box", 18)}</span><em>${t(i[2], i[3])}</em>${i[0] === "products" && lowN ? `<i class="nb">${N(lowN)}</i>` : ""}${i[0] === "expiry" && expList(0).length ? `<i class="nb">${N(expList(0).length)}</i>` : ""}</a>`).join("")}`).join("")}</nav>
  <div class="promo"><span class="pg" aria-hidden="true">${I("spark", 20)}</span><b>${t("স্টক কখনো শেষ হবে না", "Never run out again")}</b><p>${t("কম স্টক থেকে এক click-এ PO", "Turn low stock into a PO in one click")}</p>${can("po") ? `<a class="btn glow sm" href="#po">${t("PO দেখুন", "Open POs")} →</a>` : ""}</div>
  <div class="sfoot"><p>${t("অর্ডার করতে কল করুন", "To order, call")}: <b>01XXX-XXXXXX</b></p><p>Designed &amp; developed by <a href="https://www.banglaai.io" target="_blank" rel="noopener">www.banglaai.io</a></p></div></aside>
  <div class="scrim" id="scrim" hidden></div>
  <div class="mainw"><header class="top"><button class="ib burger" id="burger" aria-label="${t("মেনু খুলুন", "Open menu")}" aria-controls="side" aria-expanded="false">${I("rows", 20)}</button>
    <button class="sbox" id="sopen" type="button">${I("search", 18)}<span>${t("পণ্য, SKU বা page খুঁজুন — বাংলা/Banglish/English", "Search products, SKU or pages")}</span><kbd>Ctrl K</kbd></button>
    <div class="tr"><button class="ib" id="theme" type="button" aria-label="${dark ? t("হালকা রঙে দেখুন", "Light mode") : t("গাঢ় রঙে দেখুন", "Dark mode")}">${I(dark ? "sun" : "moon", 19)}</button><button class="ib lg" id="lang" type="button" aria-label="${t("English-এ দেখুন", "View in Bangla")}">${S.lang === "en" ? "বাং" : "EN"}</button>
    <div class="nwrap"><button class="ib" id="bell" type="button" aria-haspopup="true" aria-expanded="false" aria-label="${t("সতর্কবার্তা", "Alerts")}">${I("bell", 19)}${al.length ? `<i class="bd">${N(al.length)}</i>` : ""}</button>
    <div class="npan" id="npan" hidden><b>${t("সতর্কবার্তা", "Alerts")} <small>${N(al.length)}</small></b>${al.map(x => `<a class="nr ${x[0]}" href="#${x[3]}"><span class="nri" aria-hidden="true">${I(x[0] === "blue" ? "truck" : x[1] === "🗓️" || x[1] === "⏳" ? "calendar" : "alert", 16)}</span><span>${esc(x[2])}</span></a>`).join("") || `<p class="muted">${t("সব ঠিক আছে ✓", "All good ✓")}</p>`}</div></div>
    <div class="nwrap"><button class="uc" id="ubtn" type="button" aria-haspopup="true" aria-expanded="false"><span class="av" aria-hidden="true">${esc(uname(S.user).slice(0, 1))}</span><span class="ut"><b>${esc(uname(S.user))}</b><small>${t(...ROLES[S.user.role])}</small></span><svg class="i" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg></button>
    <div class="npan up" id="upan" hidden><b>${t("User বদলান (demo)", "Switch user (demo)")}</b>${DB.users.map(u => `<button type="button" class="nr" data-su="${u.id}"><span class="av sm" aria-hidden="true">${esc(uname(u).slice(0, 1))}</span><span>${esc(uname(u))}<small> — ${t(...ROLES[u.role])}</small></span></button>`).join("")}<button type="button" class="nr" id="logout"><span class="nri" aria-hidden="true">${I("logout", 16)}</span><span>${t("Logout", "Log out")}</span></button></div></div></div></header>
    <main id="main" tabindex="-1"></main></div>
  <dialog class="dlg" id="dlg"></dialog><dialog class="pal" id="pal" aria-label="${t("খুঁজুন", "Search")}"></dialog><div class="toast" id="toast" role="status" aria-live="polite"></div>`;
  document.documentElement.lang = S.lang === "en" ? "en" : "bn";
}
function route() {
  const h = (location.hash || "#dash").slice(1).split("/"), v = h[0] || "dash", PG = window.PAGES;
  S.view = PG[v] ? v : "dash"; if (PERM[S.view] && !can(PERM[S.view])) { S.view = "dash"; toast(t("এই অংশ আপনার role-এ বন্ধ", "Your role can't open this")); }
  $$("[data-nav]").forEach(a => a.toggleAttribute("aria-current", a.dataset.nav === S.view)); $$("[data-nav][aria-current]").forEach(a => a.setAttribute("aria-current", "page"));
  const m = $("#main"); m.innerHTML = PG[S.view](h[1]) + `<footer class="ft"><span>© 2026 ${t("মজুদ (demo)", "Mojud (demo)")} · ${t("অর্ডার করতে কল করুন", "To order, call")}: 01XXX-XXXXXX</span><span>Designed &amp; developed by <a href="https://www.banglaai.io" target="_blank" rel="noopener">www.banglaai.io</a></span></footer>`;
  document.title = (($("h1", m) || {}).textContent || "") + " — " + t("মজুদ Stock Manager", "Mojud Stock Manager");
  document.body.classList.remove("drawer"); $("#scrim").hidden = true;
  if (PG[S.view].after) PG[S.view].after(h[1]);
  iconize(m);
  if (h[1] && S.view === "products") setTimeout(() => productCard(h[1]), 0);
}
function rerender() { const sy = scrollY; shell(); route(); scrollTo(0, sy); }

// ---------- login ----------
function login() {
  const v = Math.round(totalVal()), low = lowList().length;
  $("#app").innerHTML = `<main class="login"><section class="lh"><img src="img/login.webp" alt="" onerror="this.remove()"><div class="blob b1"></div><div class="blob b2"></div>
    <div class="lht"><span class="chip">${I("spark", 14)} ${t("বাংলায় Stock & Inventory software", "Stock & inventory software in Bangla")}</span><h1>${t("স্টকের হিসাব,", "Your stock,")} <span class="grad">${t("এখন হাতের মুঠোয়", "fully under control")}</span></h1><p>${t("পণ্য, গুদাম, batch-মেয়াদ, ক্রয়-বিক্রি, ফেরত আর report — এক জায়গায়। স্টক শেষ হওয়ার বা মেয়াদ পেরোনোর আগেই সতর্ক করে।", "Products, warehouses, batches and expiry, buying, selling, returns and reports — with alerts before you run out.")}</p>
    <div class="floats"><div class="fl f1"><span class="fi" style="--c:#2563EB">${I("coins", 18)}</span><span><small>${t("স্টকের মূল্য", "Stock value")}</small><b>${TK(v)}</b></span></div><div class="fl f2"><span class="fi" style="--c:#E11D48">${I("alert", 18)}</span><span><small>${t("কম স্টক", "Low stock")}</small><b>${N(low)} ${t("টা পণ্য", "items")}</b></span></div><div class="fl f3"><span class="fi" style="--c:#059669">${I("check", 18)}</span><span><small>FEFO</small><b>${t("আগে মেয়াদ, আগে বিক্রি", "Earliest expiry first")}</b></span></div></div>
    <ul class="feat"><li>${I("building", 16)} ${t("একাধিক গুদাম ও শাখা", "Multiple warehouses")}</li><li>${I("barcode", 16)} ${t("Barcode ও POS", "Barcode & POS")}</li><li>${I("chart", 16)} ${t("ABC, dead stock, লাভ", "ABC, dead stock, profit")}</li></ul></div></section>
    <section class="lf"><form id="lform" class="card"><div class="brand dark"><span class="mk" aria-hidden="true">${I("box", 24)}</span><span><b>${t("মজুদ", "Mojud")}</b><small>Stock Manager</small></span></div><h2>${t("আবার স্বাগতম 👋", "Welcome back 👋")}</h2><p class="muted">${t("Demo — যেকোনো user বেছে ঢুকুন, password লাগবে না।", "Demo — pick any user, no password needed.")}</p>
    <label for="lu">${t("কে ঢুকছেন", "Who is logging in")}</label>${sel("lu", DB.users.map(u => [u.id, uname(u) + " — " + t(...ROLES[u.role])]), "u1")}
    <label for="lp">Password</label><input id="lp" type="password" value="demo1234" autocomplete="current-password">
    <button class="btn acc big" type="submit">${t("Demo-তে ঢুকুন", "Enter the demo")} →</button>
    <button class="btn line big lgb" type="button" id="lang2">${I("globe", 17)} ${S.lang === "en" ? "বাংলায় দেখুন" : "View in English"}</button>
    <p class="cr">${t("অর্ডার করতে কল করুন", "To order, call")}: <b>01XXX-XXXXXX</b><br>Designed &amp; developed by <a href="https://www.banglaai.io" target="_blank" rel="noopener">www.banglaai.io</a></p>
    <div class="soc">${SOC}</div></form></section></main><div class="toast" id="toast" role="status"></div>`;
  $("#lform").addEventListener("submit", e => { e.preventDefault(); S.user = DB.users.find(u => u.id === $("#lu").value); localStorage.setItem(SKEY, S.user.id); act(t("Login করেছেন", "Logged in")); save(); start(); });
  $("#lang2").addEventListener("click", () => { S.lang = S.lang === "en" ? "bn" : "en"; localStorage.setItem(LKEY, S.lang); login(); });
}
const SOC = [["Facebook", "M14 9h3V5h-3c-2.8 0-4 1.8-4 4v2H8v4h2v8h4v-8h3l1-4h-4V9.5c0-.3.2-.5.5-.5z"], ["YouTube", "M22 8.2a3 3 0 0 0-2-2C18.2 5.7 12 5.7 12 5.7s-6.2 0-8 .5a3 3 0 0 0-2 2A31 31 0 0 0 1.7 12 31 31 0 0 0 2 15.8a3 3 0 0 0 2 2c1.8.5 8 .5 8 .5s6.2 0 8-.5a3 3 0 0 0 2-2c.3-1.2.3-3.8.3-3.8s0-2.6-.3-3.8zM10 15V9l5 3z"], ["LinkedIn", "M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5zM3 9h4v12H3zM9 9h3.8v1.7h.1c.5-1 1.8-2 3.7-2 4 0 4.7 2.6 4.7 6V21h-4v-5.6c0-1.3 0-3-1.9-3s-2.1 1.4-2.1 2.9V21H9z"], ["WhatsApp", "M12 2a10 10 0 0 0-8.6 15l-1.3 4.8 4.9-1.3A10 10 0 1 0 12 2zm5.3 14.2c-.2.6-1.3 1.2-1.8 1.3-.5 0-1 .3-3.3-.7a11.4 11.4 0 0 1-4.5-4c-.3-.5-1.1-1.6-1.1-3s.7-2.1 1-2.4c.3-.3.6-.3.8-.3h.6c.2 0 .5 0 .7.6l1 2.3c.1.2.1.4 0 .6l-.4.6-.5.5c-.2.2-.3.4-.1.7.2.3.9 1.4 1.9 2.3 1.3 1.1 2.4 1.5 2.7 1.6.3.2.5.1.7-.1l1-1.2c.2-.3.4-.2.7-.1l2.2 1c.3.2.5.3.6.4 0 .2 0 .8-.2 1.5z"]].map(([n, d]) => `<a href="#" aria-label="${n}" onclick="return false"><svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="${d}"/></svg></a>`).join("");

// ---------- search palette (Ctrl+K) ----------
function palette() {
  const d = $("#pal");
  d.innerHTML = `<div class="pin">${I("search", 19)}<input id="pq" placeholder="${t("যেমন: চাল, chal, rice, OIL-1L, transfer…", "e.g. rice, chal, OIL-1L, transfer…")}" autocomplete="off" aria-label="${t("খুঁজুন", "Search")}"><kbd>Esc</kbd></div><div class="pres" id="pres" role="listbox"></div>`;
  d.showModal(); const q = $("#pq"), pages = NAV.flatMap(g => g[1]).filter(i => !PERM[i[0]] || can(PERM[i[0]]));
  const acts = [["in", "➕", "নতুন মাল গ্রহণ (GRN)", "New goods receipt", "kena grn receive purchase stock in"], ["sale", "🧾", "নতুন বিক্রি / invoice", "New sale / invoice", "bikri sale invoice pos"], ["po", "📝", "নতুন purchase order", "New purchase order", "po order kena"], ["products", "📦", "নতুন পণ্য যোগ", "Add new product", "notun ponno add product"]];
  const draw = () => { const v = q.value.trim(); let r = [];
    const ps = DB.products.filter(p => !v || match([p.bn, p.en, p.sku, p.kw, p.barcode, C(p.cat).bn, C(p.cat).en].join(" "), v)).slice(0, v ? 8 : 5);
    r = r.concat(ps.map(p => `<a role="option" href="#products/${p.id}">${img(p, 34)}<span><b>${esc(pn(p))}</b><small>${p.sku} · ${t("স্টক", "Stock")} ${N(stock(p.id))} ${esc(L(U(p.unit)))}</small></span><em class="st ${status(p)}">${status(p) === "ok" ? t("আছে", "In stock") : status(p) === "low" ? t("কম", "Low") : t("শেষ", "Out")}</em></a>`));
    r = r.concat(pages.filter(i => v && match(i[2] + " " + i[3] + " " + i[0], v)).map(i => `<a role="option" href="#${i[0]}"><span class="pic" aria-hidden="true">${I(EMAP[i[1]] || "box", 17)}</span><span><b>${t(i[2], i[3])}</b><small>Page</small></span></a>`));
    r = r.concat(acts.filter(a => !v || match(a.join(" "), v)).slice(0, v ? 4 : 2).map(a => `<a role="option" href="#${a[0]}" data-act="${a[0]}"><span class="pic" aria-hidden="true">${I(EMAP[a[1]] || "plus", 17)}</span><span><b>${t(a[2], a[3])}</b><small>${t("কাজ", "Action")}</small></span></a>`));
    $("#pres").innerHTML = r.join("") || `<p class="muted pad">${t("কিছু পাওয়া যায়নি — অন্য বানানে চেষ্টা করুন (chal / চাল / rice)", "Nothing found — try another spelling (chal / rice)")}</p>`; };
  q.addEventListener("input", draw); draw(); q.focus();
  q.addEventListener("keydown", e => { const it = $$("#pres a"); if (e.key === "Enter" && it[0]) { e.preventDefault(); it[0].click(); } if (e.key === "ArrowDown" && it[0]) { e.preventDefault(); it[0].focus(); } });
  $("#pres").addEventListener("keydown", e => { const it = $$("#pres a"), i = it.indexOf(document.activeElement); if (e.key === "ArrowDown" && it[i + 1]) { e.preventDefault(); it[i + 1].focus(); } if (e.key === "ArrowUp") { e.preventDefault(); (it[i - 1] || q).focus(); } });
  $("#pres").addEventListener("click", e => { const a = e.target.closest("a"); if (!a) return; d.close(); if (a.dataset.act) setTimeout(() => FORMS[a.dataset.act] && FORMS[a.dataset.act](), 60); });
}

// ---------- UI helpers ----------
const ROLES = { admin: ["মালিক", "Owner"], manager: ["ম্যানেজার", "Manager"], staff: ["ক্যাশিয়ার", "Cashier"] };
const can = k => { const r = S.user ? S.user.role : "staff"; if (r === "admin") return true; if (r === "manager") return !["users", "reset", "billing"].includes(k); return !["cost", "reports", "settings", "users", "reset", "activity", "po", "count", "adjust", "exp", "billing", "suppliers"].includes(k); };
const uname = u => u ? (S.lang === "en" ? u.nameEn : u.name) : "";
function toast(m) { const e = $("#toast"); if (!e) return; e.textContent = m; e.classList.add("on"); clearTimeout(toast.t); toast.t = setTimeout(() => e.classList.remove("on"), 2800); }
function img(p, sz) { sz = sz || 40; const c = C(p.cat).c; return `<span class="pimg" style="--s:${sz}px;--c:${c}">${p.img ? `<img src="img/${p.img}.webp" alt="" loading="lazy" onerror="this.remove()">` : ""}<i aria-hidden="true">${p.emo || "📦"}</i></span>`; }
function openDlg(title, sub, body, wide) {
  const d = $("#dlg"); d.className = "dlg" + (wide ? " wide" : "");
  d.innerHTML = `<form method="dialog" class="dh"><div><h2>${title}</h2>${sub ? `<p>${sub}</p>` : ""}</div><button class="ib" value="x" aria-label="${t("বন্ধ করুন", "Close")}">✕</button></form><div class="db">${body}</div>`;
  iconize(d); if (!d.open) d.showModal(); const f = d.querySelector(".db input:not([type=checkbox]), .db select, .db textarea"); if (f) f.focus(); return d;
}
const closeDlg = () => $("#dlg").close();
const sel = (id, opts, v, extra) => `<select id="${id}" ${extra || ""}>${opts.map(o => `<option value="${esc(o[0])}"${String(o[0]) === String(v) ? " selected" : ""}>${esc(o[1])}</option>`).join("")}</select>`;
const whOpts = all => (all ? [["", t("সব জায়গা", "All locations")]] : []).concat(DB.warehouses.map(w => [w.id, L(w)]));
const supOpts = () => DB.suppliers.map(s => [s.id, L(s)]);
const cusOpts = () => DB.customers.map(c => [c.id, L(c) + (c.walk ? "" : c.phone ? " · " + c.phone : "")]);
const catOpts = all => (all ? [["", t("সব category", "All categories")]] : []).concat(DB.cats.map(c => [c.id, L(c)]));
const unitOpts = () => DB.units.map(u => [u.id, L(u)]);
const pmOpts = keys => keys.map(k => [k, t(...PM[k])]);
const prodOpts = () => DB.cats.map(c => `<optgroup label="${esc(L(c))}">${DB.products.filter(p => p.cat === c.id && p.active).map(p => `<option value="${p.id}">${esc(pn(p))} · ${p.sku}</option>`).join("")}</optgroup>`).join("");
const qtyU = (q, p) => `${N(q)} <small>${esc(L(U(p.unit)))}</small>`;
function csv(name, rows) { const s = "﻿" + rows.map(r => r.map(x => { x = String(x == null ? "" : x); return /[",\n]/.test(x) ? '"' + x.replace(/"/g, '""') + '"' : x; }).join(",")).join("\n"); const a = document.createElement("a"); a.href = URL.createObjectURL(new Blob([s], { type: "text/csv;charset=utf-8" })); a.download = name + "-" + iso(now()) + ".csv"; document.body.appendChild(a); a.click(); a.remove(); toast(t("CSV download হচ্ছে", "CSV downloading")); }
const head = (h, p, acts) => `${subnav()}<div class="ph"><div><h1>${h}</h1>${p ? `<p>${p}</p>` : ""}</div>${acts ? `<div class="pa">${acts}</div>` : ""}</div>`;
const kpi = (ic, lab, val, sub, tone, link) => `<div class="kpi ${tone || ""}">${ic ? `<span class="ki">${EMAP[ic] ? I(EMAP[ic], 22) : ic}</span>` : ""}<div><span>${lab}</span><b>${val}</b>${sub ? `<small>${sub}</small>` : ""}${link ? `<a href="#${link[0]}">${link[1]} →</a>` : ""}</div></div>`;
const empty = m => `<div class="empty">${m}</div>`;
const wa = (phone, text) => `https://wa.me/88${String(phone || "").replace(/\D/g, "")}?text=${encodeURIComponent(text || "")}`;
const fillTpl = (k, o) => (DB.settings.tpl[k] || "").replace(/\{(\w+)\}/g, (m, x) => o[x] != null ? o[x] : m);
const lockTag = () => `<span class="lock">${I("crown", 13)} Pro</span>`;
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
const overdue = () => DB.sales.filter(s => invSt(s) === "overdue");
const waOpen = k => DB.wa.filter(o => o.status === k);
function alerts() {
  const a = [], low = lowList(), od = overdue(), nw = waOpen("new"), late = DB.pos.filter(o => (o.status === "ordered" || o.status === "partial") && o.eta < now());
  if (nw.length) a.push(["green", "💬", t(`${bnd(nw.length)}টা নতুন WhatsApp অর্ডার — কনফার্ম করুন`, `${nw.length} new WhatsApp orders to confirm`), "wa"]);
  low.filter(p => stock(p.id) <= 0).forEach(p => a.push(["red", "⛔", t(`${pn(p)} — স্টক শেষ`, `${pn(p)} — out of stock`), "products/" + p.id]));
  low.filter(p => stock(p.id) > 0).slice(0, 5).forEach(p => a.push(["amber", "⚠️", t(`${pn(p)} — মাত্র ${bnd(stock(p.id))}টা বাকি`, `${pn(p)} — only ${stock(p.id)} left`), "products/" + p.id]));
  if (od.length) a.push(["red", "🧾", t(`${bnd(od.length)}টা invoice-এর মেয়াদ পার — ${TK(od.reduce((x, s) => x + s.total - s.paid, 0))} আদায় বাকি`, `${od.length} overdue invoices — ${TK(od.reduce((x, s) => x + s.total - s.paid, 0))} to collect`), "invoices"]);
  late.forEach(o => a.push(["blue", "🚚", t(`${o.id} — ${L(SUP(o.sup))} এখনো মাল দেয়নি`, `${o.id} — ${L(SUP(o.sup))} is late`), "po"]));
  if (PLAN().id === "starter") { const u = usage(); Object.keys(u).forEach(k => { if (u[k] >= PLAN().lim[k] * 0.8) a.push(["amber", "👑", t(`${ULAB[k][0]}: ${bnd(u[k])}/${bnd(PLAN().lim[k])} — সীমার কাছে`, `${ULAB[k][1]}: ${u[k]}/${PLAN().lim[k]} — near the limit`), "plans"]); }); }
  return a;
}

// ---------- shell ----------
const NAV = [["dash", "🏠", "ড্যাশবোর্ড", "Dashboard"], ["sale", "🛒", "বিক্রি", "Sales"], ["in", "🛍️", "কেনাকাটা", "Purchases"], ["products", "📦", "ইনভেন্টরি", "Inventory"], ["customers", "👥", "ক্রেতা", "Customers"], ["invoices", "🧾", "Invoice ও বাকি", "Invoices & dues"], ["expenses", "💸", "খরচ", "Expenses"], ["reports", "📊", "Report ও লাভ", "Reports & profit"], ["pos", "🖥️", "POS", "POS"], ["wa", "💬", "WhatsApp অর্ডার", "WhatsApp orders"]];
const NAV2 = [["settings", "⚙️", "Settings", "Settings"], ["help", "❓", "সাহায্য ও Support", "Help & support"]];
const SUB = {
  sale: [["sale", "বিক্রির তালিকা", "All sales"], ["returns", "ফেরত", "Returns"]],
  in: [["in", "মাল কেনা", "Purchases"], ["suppliers", "Supplier", "Suppliers"], ["po", "Purchase order", "Purchase orders"]],
  products: [["products", "পণ্য ও স্টক", "Products & stock"], ["adjust", "Adjustment", "Adjustments"], ["transfer", "Transfer", "Transfers"], ["count", "Stock count", "Stock count"], ["moves", "Movement খাতা", "Movement ledger"], ["barcode", "Barcode", "Barcode labels"], ["setup", "Category", "Categories"]],
  settings: [["settings", "Settings", "Settings"], ["plans", "Subscription", "Subscription"], ["activity", "Activity log", "Activity log"]]
};
const PARENT = {}; Object.keys(SUB).forEach(k => SUB[k].forEach(s => PARENT[s[0]] = k));
const PERM = { adjust: "adjust", count: "count", po: "po", reports: "reports", settings: "settings", activity: "activity", expenses: "exp", plans: "settings", suppliers: "suppliers" };
function subnav() { const g = PARENT[S.view]; if (!g) return ""; const it = SUB[g].filter(i => !PERM[i[0]] || can(PERM[i[0]])); if (it.length < 2) return ""; return `<nav class="subnav" aria-label="${t("এই অংশের পাতা", "Section pages")}">${it.map(i => `<a href="#${i[0]}"${S.view === i[0] ? ' aria-current="page"' : ""}>${t(i[1], i[2])}</a>`).join("")}</nav>`; }
function navLink(i) { const k = i[0], b = k === "products" ? lowList().length : k === "wa" ? waOpen("new").length : k === "invoices" ? overdue().length : 0;
  return `<a href="#${k}" data-nav="${k}"${(PARENT[S.view] || S.view) === k ? ' aria-current="page"' : ""}><span class="nic">${I(EMAP[i[1]] || "box", 20)}</span><em>${t(i[2], i[3])}</em>${b ? `<i class="nb${k === "wa" ? " g" : ""}">${N(b)}</i>` : ""}</a>`; }
function shell() {
  const al = alerts(), dark = THEME() === "dark", pl = PLAN();
  $("#app").innerHTML = `<a class="skip" href="#main">${t("মূল অংশে যান", "Skip to content")}</a>
  <aside class="side" id="side" aria-label="${t("মেনু", "Menu")}"><a class="brand" href="#dash"><span class="mk" aria-hidden="true">${LOGO}</span><span><b>${t("উদ্যোগ", "Udyog")}</b><small>${t("ব্যবসা বাড়ান", "Grow your business")}</small></span></a>
  <nav>${NAV.filter(i => !PERM[i[0]] || can(PERM[i[0]])).map(navLink).join("")}<hr>${NAV2.filter(i => !PERM[i[0]] || can(PERM[i[0]])).map(navLink).join("")}</nav>
  ${pl.id === "starter" ? `<div class="promo"><span class="pg" aria-hidden="true">${I("crown", 26)}</span><b>${t("Pro-তে Upgrade করুন", "Upgrade to Pro")}</b><p>${t("সীমাহীন invoice, advanced লাভের হিসাব আর WhatsApp reminder", "Unlimited invoices, advanced profit analytics & WhatsApp reminders")}</p><a class="btn gold sm" href="#plans">${t("Plan দেখুন", "View plans")} →</a></div>` : `<div class="promo on"><span class="pg" aria-hidden="true">${I("crown", 22)}</span><b>${esc(pl.en)} ${t("চালু আছে", "is active")} ✓</b><p>${t("পরের renew", "Renews")} ${dstr(DB.sub.renew)}</p><a class="btn gold sm" href="#plans">${t("Billing", "Billing")} →</a></div>`}
  <div class="sfoot"><p>${t("অর্ডার করতে কল করুন", "To order, call")}: <b>01XXX-XXXXXX</b></p><p>Designed &amp; developed by <a href="https://www.banglaai.io" target="_blank" rel="noopener">www.banglaai.io</a></p></div></aside>
  <div class="scrim" id="scrim" hidden></div>
  <div class="mainw"><header class="top"><button class="ib burger" id="burger" aria-label="${t("মেনু খুলুন", "Open menu")}" aria-controls="side" aria-expanded="false">${I("rows", 20)}</button>
    <button class="sbox" id="sopen" type="button">${I("search", 19)}<span>${t("পণ্য, ক্রেতা, invoice বা যেকোনো কিছু খুঁজুন…", "Search products, customers, or anything…")}</span><kbd>Ctrl + K</kbd></button>
    <div class="tr"><a class="ib posb" href="#pos" aria-label="POS">${I("monitor", 19)}<span>POS</span></a><button class="ib" id="theme" type="button" aria-label="${dark ? t("হালকা রঙে দেখুন", "Light mode") : t("গাঢ় রঙে দেখুন", "Dark mode")}">${I(dark ? "sun" : "moon", 19)}</button><button class="ib lg" id="lang" type="button" aria-label="${t("English-এ দেখুন", "View in Bangla")}">${S.lang === "en" ? "বাং" : "EN"}</button>
    <div class="nwrap"><button class="ib" id="bell" type="button" aria-haspopup="true" aria-expanded="false" aria-label="${t("সতর্কবার্তা", "Alerts")}">${I("bell", 20)}${al.length ? `<i class="bd">${N(al.length)}</i>` : ""}</button>
    <div class="npan" id="npan" hidden><b>${t("সতর্কবার্তা", "Alerts")} <small>${N(al.length)}</small></b>${al.map(x => `<a class="nr ${x[0]}" href="#${x[3]}"><span class="nri" aria-hidden="true">${I(EMAP[x[1]] || "alert", 16)}</span><span>${esc(x[2])}</span></a>`).join("") || `<p class="muted">${t("সব ঠিক আছে ✓", "All good ✓")}</p>`}</div></div>
    <div class="nwrap"><button class="uc" id="ubtn" type="button" aria-haspopup="true" aria-expanded="false"><span class="av" aria-hidden="true">${esc(uname(S.user).slice(0, 1))}</span><span class="ut"><b>${esc(uname(S.user))}</b><small>${t(...ROLES[S.user.role])}</small></span><svg class="i" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg></button>
    <div class="npan up" id="upan" hidden><b>${t("User বদলান (demo)", "Switch user (demo)")}</b>${DB.users.map(u => `<button type="button" class="nr" data-su="${u.id}"><span class="av sm" aria-hidden="true">${esc(uname(u).slice(0, 1))}</span><span>${esc(uname(u))}<small> — ${t(...ROLES[u.role])}</small></span></button>`).join("")}<button type="button" class="nr" id="logout"><span class="nri" aria-hidden="true">${I("logout", 16)}</span><span>${t("Logout", "Log out")}</span></button></div></div></div></header>
    <main id="main" tabindex="-1"></main></div>
  <dialog class="dlg" id="dlg"></dialog><dialog class="pal" id="pal" aria-label="${t("খুঁজুন", "Search")}"></dialog><div class="toast" id="toast" role="status" aria-live="polite"></div>`;
  document.documentElement.lang = S.lang === "en" ? "en" : "bn";
}
function route() {
  const h = (location.hash || "#dash").slice(1).split("/"), v = h[0] || "dash", PG = window.PAGES;
  S.view = PG[v] ? v : "dash"; if (PERM[S.view] && !can(PERM[S.view])) { S.view = "dash"; toast(t("এই অংশ আপনার role-এ বন্ধ", "Your role can't open this")); }
  const par = PARENT[S.view] || S.view; $$("[data-nav]").forEach(a => a.dataset.nav === par ? a.setAttribute("aria-current", "page") : a.removeAttribute("aria-current"));
  document.body.classList.toggle("posmode", S.view === "pos");
  const m = $("#main"); m.innerHTML = PG[S.view](h[1]) + (S.view === "pos" ? "" : `<footer class="ft"><span>© 2026 ${t("উদ্যোগ — Business OS (demo)", "Udyog — Business OS (demo)")} · ${t("অর্ডার করতে কল করুন", "To order, call")}: 01XXX-XXXXXX</span><span>Designed &amp; developed by <a href="https://www.banglaai.io" target="_blank" rel="noopener">www.banglaai.io</a></span></footer>`);
  document.title = (($("h1", m) || {}).textContent || "POS") + " — " + t("উদ্যোগ Business OS", "Udyog Business OS");
  document.body.classList.remove("drawer"); $("#scrim").hidden = true;
  if (PG[S.view].after) PG[S.view].after(h[1]);
  iconize(m);
  if (h[1] && S.view === "products" && h[1][0] !== "?") setTimeout(() => productCard(h[1]), 0);
}
function rerender() { const sy = scrollY; shell(); route(); scrollTo(0, sy); }

// ---------- login ----------
function login() {
  const m0 = mon0(now()), ms = salesIn(m0), mt = ms.reduce((a, s) => a + s.total, 0), wa = DB.wa.filter(o => o.t >= m0).length;
  $("#app").innerHTML = `<main class="login"><section class="lh"><img src="img/login.webp" alt="" onerror="this.remove()"><div class="blob b1"></div><div class="blob b2"></div>
    <div class="lht"><span class="chip">${I("spark", 14)} ${t("ছোট ও মাঝারি ব্যবসার জন্য সব-এক software", "All-in-one software for small businesses")}</span><h1>${t("দোকান, অনলাইন আর হিসাব —", "Shop, online orders & accounts —")} <span class="grad">${t("এক জায়গায়", "in one place")}</span></h1><p>${t("POS-এ বিক্রি, WhatsApp অর্ডার, স্টক, digital invoice, বাকির হিসাব, খরচ আর আসল লাভ — মোবাইল থেকেও চালানো যায়।", "POS billing, WhatsApp orders, stock, digital invoices, dues, expenses and real profit — works on your phone too.")}</p>
    <div class="floats"><div class="fl f1"><span class="fi" style="--c:#8E1B2C">${I("cart", 18)}</span><span><small>${t("এই মাসের বিক্রি", "Sales this month")}</small><b>${TK(mt)}</b></span></div><div class="fl f2"><span class="fi" style="--c:#15803D">${I("whatsapp", 18)}</span><span><small>${t("WhatsApp অর্ডার", "WhatsApp orders")}</small><b>${N(wa)} ${t("টা", "")}</b></span></div><div class="fl f3"><span class="fi" style="--c:#D97706">${I("trend", 18)}</span><span><small>${t("লাভ", "Profit")}</small><b>${t("প্রতিদিন হিসাব", "Tracked daily")}</b></span></div></div>
    <ul class="feat"><li>${I("monitor", 16)} POS billing</li><li>${I("whatsapp", 16)} ${t("WhatsApp অর্ডার", "WhatsApp orders")}</li><li>${I("receipt", 16)} ${t("Invoice ও বাকি", "Invoices & dues")}</li><li>${I("chart", 16)} ${t("লাভ-ক্ষতি", "Profit & loss")}</li></ul></div></section>
    <section class="lf"><form id="lform" class="card"><div class="brand dark"><span class="mk" aria-hidden="true">${LOGO}</span><span><b>${t("উদ্যোগ", "Udyog")}</b><small>${t("ব্যবসা বাড়ান", "Grow your business")}</small></span></div><h2>${t("আবার স্বাগতম 👋", "Welcome back 👋")}</h2><p class="muted">${t("Demo — যেকোনো user বেছে ঢুকুন, password লাগবে না।", "Demo — pick any user, no password needed.")}</p>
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
  d.innerHTML = `<div class="pin">${I("search", 19)}<input id="pq" placeholder="${t("যেমন: earbuds, চার্জার, রাকিব, INV-0012, খরচ…", "e.g. earbuds, charger, Rakib, INV-0012, expense…")}" autocomplete="off" aria-label="${t("খুঁজুন", "Search")}"><kbd>Esc</kbd></div><div class="pres" id="pres" role="listbox"></div>`;
  d.showModal(); const q = $("#pq"), pages = NAV.concat(NAV2, Object.values(SUB).flat().map(s => [s[0], "📄", s[1], s[2]])).filter(i => !PERM[i[0]] || can(PERM[i[0]]));
  const acts = [["pos", "🖥️", "নতুন বিক্রি (POS)", "New sale (POS)", "pos bikri sale new"], ["invoices", "🧾", "নতুন invoice", "Create invoice", "invoice baki credit"], ["products", "📦", "নতুন পণ্য যোগ", "Add product", "notun ponno add product"], ["customers", "👥", "নতুন ক্রেতা", "Add customer", "kreta customer add"], ["expenses", "💸", "খরচ লিখুন", "Record expense", "khoroch expense"], ["wa", "💬", "নতুন WhatsApp অর্ডার", "New WhatsApp order", "whatsapp order"]];
  const AF = { invoices: "sale", products: "product", customers: "party", expenses: "exp", wa: "wa" };
  const draw = () => { const v = q.value.trim(); let r = [];
    r = r.concat(DB.products.filter(p => !v || match([p.bn, p.en, p.sku, p.kw, p.barcode, C(p.cat).bn, C(p.cat).en].join(" "), v)).slice(0, v ? 6 : 3).map(p => `<a role="option" href="#products/${p.id}">${img(p, 34)}<span><b>${esc(pn(p))}</b><small>${p.sku} · ${TK(p.price)} · ${t("স্টক", "Stock")} ${N(stock(p.id))}</small></span><em class="st ${status(p)}">${status(p) === "ok" ? t("আছে", "In stock") : status(p) === "low" ? t("কম", "Low") : t("শেষ", "Out")}</em></a>`));
    if (v) r = r.concat(DB.customers.filter(c => !c.walk && match([c.bn, c.en, c.phone].join(" "), v)).slice(0, 4).map(c => `<a role="option" href="#customers/${c.id}"><span class="pic" aria-hidden="true">${I("users", 17)}</span><span><b>${esc(L(c))}</b><small>${esc(c.phone)}${c.due ? " · " + t("বাকি", "due") + " " + TK(c.due) : ""}</small></span></a>`));
    if (v) r = r.concat(DB.sales.filter(s => match(s.id + " " + (s.wa || ""), v)).slice(-3).reverse().map(s => `<a role="option" href="#invoices" data-docx="inv:${s.id}"><span class="pic" aria-hidden="true">${I("receipt", 17)}</span><span><b>${s.id} · ${TK(s.total)}</b><small>${esc(L(custOf(s)))} · ${dstr(s.t)}</small></span>${ist(s)}</a>`));
    r = r.concat(pages.filter(i => v && match(i[2] + " " + i[3] + " " + i[0], v)).slice(0, 4).map(i => `<a role="option" href="#${i[0]}"><span class="pic" aria-hidden="true">${I(EMAP[i[1]] || "list", 17)}</span><span><b>${t(i[2], i[3])}</b><small>Page</small></span></a>`));
    r = r.concat(acts.filter(a => !v || match(a.join(" "), v)).slice(0, v ? 3 : 3).map(a => `<a role="option" href="#${a[0]}" data-act="${AF[a[0]] || ""}"><span class="pic" aria-hidden="true">${I(EMAP[a[1]] || "plus", 17)}</span><span><b>${t(a[2], a[3])}</b><small>${t("কাজ", "Action")}</small></span></a>`));
    $("#pres").innerHTML = r.join("") || `<p class="muted pad">${t("কিছু পাওয়া যায়নি — অন্য বানানে চেষ্টা করুন (charger / চার্জার)", "Nothing found — try another spelling")}</p>`; };
  q.addEventListener("input", draw); draw(); q.focus();
  q.addEventListener("keydown", e => { const it = $$("#pres a"); if (e.key === "Enter" && it[0]) { e.preventDefault(); it[0].click(); } if (e.key === "ArrowDown" && it[0]) { e.preventDefault(); it[0].focus(); } });
  $("#pres").addEventListener("keydown", e => { const it = $$("#pres a"), i = it.indexOf(document.activeElement); if (e.key === "ArrowDown" && it[i + 1]) { e.preventDefault(); it[i + 1].focus(); } if (e.key === "ArrowUp") { e.preventDefault(); (it[i - 1] || q).focus(); } });
  $("#pres").addEventListener("click", e => { const a = e.target.closest("a"); if (!a) return; d.close(); if (a.dataset.act) setTimeout(() => FORMS[a.dataset.act] && FORMS[a.dataset.act](a.dataset.act === "party" ? "c" : undefined), 60); if (a.dataset.docx) setTimeout(() => viewDoc(a.dataset.docx), 80); });
}

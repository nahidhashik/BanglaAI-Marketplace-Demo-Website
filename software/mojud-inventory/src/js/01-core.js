/* মজুদ — Stock & Inventory Manager (demo). সব data এই browser-এর localStorage-এ। */
"use strict";
const CAT = window.MOJUD_CATALOG;
const $ = (s, r) => (r || document).querySelector(s), $$ = (s, r) => [...(r || document).querySelectorAll(s)];
const KEY = "mojud-db", SKEY = "mojud-session", LKEY = "mojud-lang", DAY = 864e5;
const S = { lang: localStorage.getItem(LKEY) || "bn", user: null, view: "dash", q: {}, range: 30, pv: localStorage.getItem("mojud-pv") || "grid" };
const t = (b, e) => S.lang === "en" ? e : b;
const BND = "০১২৩৪৫৬৭৮৯", bnd = s => String(s).replace(/[0-9]/g, d => BND[d]);
const N = (n, dec) => { const s = Number(n || 0).toLocaleString("en-IN", { maximumFractionDigits: dec || 0 }); return S.lang === "en" ? s : bnd(s); };
const TK = n => (n < 0 ? "−" : "") + "৳" + N(Math.abs(Math.round(n || 0)));
const esc = s => String(s == null ? "" : s).replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]);
const L = o => o ? (S.lang === "en" ? o.en : o.bn) : "";
const now = () => Date.now();
const day0 = ts => { const d = new Date(ts); d.setHours(0, 0, 0, 0); return d.getTime(); };
const dstr = (ts, o) => ts ? new Date(ts).toLocaleDateString(S.lang === "en" ? "en-GB" : "bn-BD", o || { day: "numeric", month: "short", year: "numeric" }) : "—";
const tstr = ts => dstr(ts) + ", " + new Date(ts).toLocaleTimeString(S.lang === "en" ? "en-US" : "bn-BD", { hour: "numeric", minute: "2-digit" });
const ago = ts => { const m = Math.round((now() - ts) / 6e4); if (m < 1) return t("এইমাত্র", "just now"); if (m < 60) return t(bnd(m) + " মিনিট আগে", m + " min ago"); const h = Math.round(m / 60); if (h < 24) return t(bnd(h) + " ঘণ্টা আগে", h + " h ago"); const d = Math.round(h / 24); return t(bnd(d) + " দিন আগে", d + " d ago"); };
const iso = ts => { const d = new Date(ts); return d.getFullYear() + "-" + String(d.getMonth() + 1).padStart(2, "0") + "-" + String(d.getDate()).padStart(2, "0"); };
const fromIso = s => s ? new Date(s + "T12:00:00").getTime() : 0;
// বাংলা / Banglish / English search
const FOLD = s => String(s || "").toLowerCase().replace(/[০-৯]/g, d => BND.indexOf(d)).replace(/ী/g, "ি").replace(/ূ/g, "ু").replace(/ৎ/g, "ত").replace(/য়/g, "য").replace(/ড়/g, "র").replace(/ঢ়/g, "র").replace(/[ঁ‌‍]/g, "").replace(/(aa|oo|ee)/g, m => m[0]).replace(/sh/g, "s").replace(/ph/g, "f").replace(/z/g, "j").replace(/w/g, "o").replace(/[^\p{L}\p{N}\s.-]/gu, " ");
const match = (hay, q) => { const H = FOLD(hay); return FOLD(q).split(/\s+/).filter(Boolean).every(w => H.includes(w)); };

// ---------- database ----------
let DB;
const save = () => { try { localStorage.setItem(KEY, JSON.stringify(DB)); } catch (e) { toast(t("Browser-এ জায়গা শেষ — পুরনো data export করে reset দিন", "Browser storage is full — export and reset")); } };
const uid = p => p + "-" + String(++DB.seq).padStart(4, "0");
const P = id => DB.products.find(p => p.id === id);
const W = id => DB.warehouses.find(w => w.id === id);
const C = id => DB.cats.find(c => c.id === id) || { bn: "—", en: "—", c: "#999" };
const U = id => DB.units.find(u => u.id === id) || { bn: id, en: id };
const SUP = id => DB.suppliers.find(s => s.id === id);
const CUS = id => DB.customers.find(c => c.id === id);
const pn = p => p ? (S.lang === "en" ? p.en : p.bn) : "—";
const wn = w => w ? (S.lang === "en" ? w.short.en : w.short.bn) : "—";
const stock = (pid, wh) => DB.batches.reduce((a, b) => a + (b.pid === pid && (!wh || b.wh === wh) ? b.qty : 0), 0);
const avgCost = pid => { let q = 0, v = 0; DB.batches.forEach(b => { if (b.pid === pid) { q += b.qty; v += b.qty * b.cost; } }); return q ? v / q : (P(pid) || {}).cost || 0; };
const stockVal = (pid, wh) => DB.settings.costing === "avg" ? stock(pid, wh) * avgCost(pid) : DB.batches.reduce((a, b) => a + (b.pid === pid && (!wh || b.wh === wh) ? b.qty * b.cost : 0), 0);
const onOrder = pid => DB.pos.filter(o => o.status === "ordered" || o.status === "partial").reduce((a, o) => a + o.lines.filter(l => l.pid === pid).reduce((x, l) => x + Math.max(0, l.qty - (l.recv || 0)), 0), 0);
const status = p => { const s = stock(p.id); return s <= 0 ? "out" : s <= p.reorder ? "low" : "ok"; };
function addBatch(pid, wh, qty, cost, exp, ref, ts) { if (qty > 0) DB.batches.push({ id: uid("B"), pid, wh, qty, cost: +cost || 0, exp: exp || 0, recv: ts || now(), ref: ref || "" }); }
// FEFO (আগে মেয়াদ শেষ যেটার) তারপর FIFO — অংশগুলো ফেরত দেয় (cost আর মেয়াদসহ)
function take(pid, wh, qty) {
  if (stock(pid, wh) < qty - 1e-9) throw new Error("stock");
  const bs = DB.batches.filter(b => b.pid === pid && b.wh === wh && b.qty > 0).sort((a, b) => (a.exp || 9e15) - (b.exp || 9e15) || a.recv - b.recv);
  let need = qty; const parts = [];
  for (const b of bs) { if (need <= 0) break; const q = Math.min(b.qty, need); b.qty -= q; need -= q; parts.push({ qty: q, cost: b.cost, exp: b.exp, recv: b.recv }); }
  DB.batches = DB.batches.filter(b => b.qty > 0);
  return parts;
}
const partsCost = parts => DB.settings.costing === "avg" ? null : parts.reduce((a, x) => a + x.qty * x.cost, 0);
function mv(o) { DB.moves.push(Object.assign({ id: uid("M"), t: now(), user: S.user ? S.user.name : "System" }, o)); }
function act(msg, ts) { DB.activity.unshift({ t: ts || now(), user: S.user ? S.user.name : "System", msg }); if (DB.activity.length > 400) DB.activity.length = 400; }
const MT = { in: ["Stock In", "Stock in", "#15803D"], out: ["বিক্রি", "Sale", "#B91C1C"], adj: ["Adjustment", "Adjustment", "#B45309"], tin: ["Transfer আসা", "Transfer in", "#1D4ED8"], tout: ["Transfer যাওয়া", "Transfer out", "#1D4ED8"], rin: ["বিক্রি ফেরত", "Sales return", "#0E7490"], rout: ["ক্রয় ফেরত", "Purchase return", "#9D174D"], count: ["Count ঠিক করা", "Count fix", "#4B5563"], open: ["শুরুর স্টক", "Opening", "#374151"] };
const mtl = k => { const x = MT[k] || [k, k, "#666"]; return `<span class="pill" style="--c:${x[2]}">${t(x[0], x[1])}</span>`; };

// ---------- 90 দিনের demo ইতিহাস ----------
function rng(seed) { return () => { seed |= 0; seed = seed + 0x6D2B79F5 | 0; let x = Math.imul(seed ^ seed >>> 15, 1 | seed); x = x + Math.imul(x ^ x >>> 7, 61 | x) ^ x; return ((x ^ x >>> 14) >>> 0) / 4294967296; }; }
function seed() {
  DB = { v: 1, seq: 0, products: [], batches: [], moves: [], sales: [], grns: [], pos: [], adjs: [], trfs: [], counts: [], rets: [], pays: [], activity: [], priceLog: [],
    warehouses: CAT.warehouses.map(w => Object.assign({}, w)), cats: CAT.cats.map(c => Object.assign({}, c)), units: CAT.units.map(u => Object.assign({}, u)),
    suppliers: CAT.suppliers.map(s => ({ id: s.id, bn: s.bn, en: s.en, phone: s.phone, lead: s.lead, due: 0 })), customers: CAT.customers.map(c => ({ id: c.id, bn: c.bn, en: c.en, phone: c.phone, walk: !!c.walk, due: 0, limit: c.walk ? 0 : 50000 })),
    users: [{ id: "u1", name: "রফিক আহমেদ", nameEn: "Rafiq Ahmed", role: "admin", phone: "01700000001" }, { id: "u2", name: "নাসরিন সুলতানা", nameEn: "Nasrin Sultana", role: "manager", phone: "01700000002" }, { id: "u3", name: "জুয়েল মিয়া", nameEn: "Jewel Mia", role: "staff", phone: "01700000003" }],
    settings: { biz: CAT.biz.bn, bizEn: CAT.biz.en, phone: CAT.biz.phone, addr: CAT.biz.addr.bn, costing: "fifo", lowDays: 7, expDays: 15, vat: 0, invNote: "ধন্যবাদ, আবার আসবেন!" } };
  CAT.products.forEach((r, i) => DB.products.push({ id: "P" + String(i + 1).padStart(3, "0"), sku: r[0], bn: r[1], en: r[2], kw: r[3], cat: r[4], unit: r[5], cost: r[6], price: r[7], reorder: r[8], emo: r[9], shelf: r[10], sup: r[11], img: r[12], pop: r[13], barcode: ean("200" + String(1000 + i).padStart(9, "0")), active: true }));
  const R = rng(20261206), T0 = day0(now()) - 90 * DAY, hr = (d, h) => T0 + d * DAY + h * 36e5 + Math.floor(R() * 36e5);
  const cnt = { GRN: 0, INV: 0, ADJ: 0, TRF: 0, PO: 0, CNT: 1, RET: 0, PAY: 0 }, no = k => k + "-" + String(++cnt[k]).padStart(4, "0");
  const exp = (p, ts) => p.shelf ? ts + p.shelf * DAY : 0;
  // শুরুর স্টক
  DB.products.forEach(p => { [["W1", 3.2], ["W2", 1.3], ["W3", 0.8]].forEach(([w, f]) => { const q = Math.round(p.reorder * f * (0.8 + R() * 0.6)); addBatch(p.id, w, q, p.cost * 0.97, exp(p, T0 - 20 * DAY), "OPEN", T0); mv({ t: T0, type: "open", pid: p.id, wh: w, qty: q, cost: p.cost * 0.97, ref: "OPEN", user: "System" }); }); });
  const starve = ["RIC-5K", "OIL-1L", "DAL-MUG", "SUG-1K", "EGG-30"].map(s => DB.products.find(p => p.sku === s).id);
  const lastBuy = {};
  for (let d = 0; d <= 90; d++) {
    const wk = new Date(T0 + d * DAY).getDay(), busy = (wk === 5 ? 1.35 : wk === 6 ? 1.15 : 1) * (1 + d / 260);
    // বিক্রি
    const ns = Math.round((5 + R() * 5) * busy);
    for (let k = 0; k < ns; k++) {
      const ts = hr(d, 9 + Math.floor(R() * 11)); if (ts > now()) continue; const wh = R() < 0.62 ? "W2" : R() < 0.6 ? "W3" : "W1", cus = R() < 0.45 ? "C0" : "C" + (1 + Math.floor(R() * 6));
      const lines = [], nl = 1 + Math.floor(R() * (cus === "C0" ? 3 : 6));
      for (let j = 0; j < nl; j++) { const p = pickPop(R); if (lines.some(l => l.pid === p.id)) continue; const q = Math.max(1, Math.round((cus === "C0" ? 1 + R() * 2 : 2 + R() * 8) * (p.unit === "bag" ? 0.6 : 1))); if (stock(p.id, wh) >= q) lines.push({ pid: p.id, qty: q, price: p.price }); }
      if (!lines.length) continue;
      const id = no("INV"); let tot = 0, cogs = 0;
      lines.forEach(l => { const parts = take(l.pid, wh, l.qty), c = parts.reduce((a, x) => a + x.qty * x.cost, 0); l.cost = c; cogs += c; tot += l.qty * l.price; mv({ t: ts, type: "out", pid: l.pid, wh, qty: -l.qty, cost: c / l.qty, ref: id, user: R() < 0.5 ? "জুয়েল মিয়া" : "নাসরিন সুলতানা" }); });
      const disc = cus !== "C0" && tot > 3000 ? Math.round(tot * 0.02) : 0, net = tot - disc, paid = cus === "C0" ? net : R() < 0.55 ? net : Math.round(net * (R() * 0.7) / 10) * 10;
      DB.sales.push({ id, t: ts, cus, wh, lines, disc, total: net, paid, cogs, method: R() < 0.55 ? "cash" : R() < 0.7 ? "bkash" : "nagad", user: "জুয়েল মিয়া" });
      if (net - paid > 0) CUS(cus).due += net - paid;
    }
    // গুদাম থেকে শোরুম/শাখায় transfer (সপ্তাহে ২ বার)
    if ((wk === 0 || wk === 3) && T0 + d * DAY + 8 * 36e5 < now()) { ["W2", "W3"].forEach(to => { const lines = []; DB.products.forEach(p => { const need = Math.round(p.reorder * (to === "W2" ? 1.3 : 0.8)) - stock(p.id, to); if (need > 0 && stock(p.id, "W1") > need && !(starve.includes(p.id) && d > 70)) lines.push({ pid: p.id, qty: need }); });
      if (!lines.length) return; const ts = hr(d, 8), id = no("TRF"); lines.forEach(l => { take(l.pid, "W1", l.qty).forEach(x => addBatch(l.pid, to, x.qty, x.cost, x.exp, id, ts)); mv({ t: ts, type: "tout", pid: l.pid, wh: "W1", qty: -l.qty, ref: id, user: "নাসরিন সুলতানা" }); mv({ t: ts, type: "tin", pid: l.pid, wh: to, qty: l.qty, ref: id, user: "নাসরিন সুলতানা" }); });
      DB.trfs.push({ id, t: ts, from: "W1", to, lines, note: "", user: "নাসরিন সুলতানা", status: "done" }); }); }
    // সপ্তাহে একবার মেয়াদ শেষ মাল সরানো
    if (wk === 6) { const cur = T0 + d * DAY; DB.batches.filter(b => b.exp && b.exp < cur).forEach(b => { const id = no("ADJ"), q = b.qty; DB.batches = DB.batches.filter(x => x !== b); mv({ t: cur + 18 * 36e5, type: "adj", pid: b.pid, wh: b.wh, qty: -q, cost: b.cost, ref: id, note: "expired", user: "নাসরিন সুলতানা" }); DB.adjs.push({ id, t: cur + 18 * 36e5, wh: b.wh, pid: b.pid, qty: -q, why: "expired", value: q * b.cost, note: "মেয়াদ শেষ batch সরানো", user: "নাসরিন সুলতানা" }); }); }
    // কেনাকাটা (কম হলে)
    const bySup = {};
    DB.products.forEach(p => { const tot = stock(p.id), sk = starve.includes(p.id) && d > 68; if (!sk && tot < p.reorder * 3.2 && (!lastBuy[p.id] || d - lastBuy[p.id] > 4)) { const alt = DB.suppliers.filter(x => x.id !== p.sup), sid = R() < 0.3 && alt.length ? alt[Math.floor(R() * alt.length)].id : p.sup; (bySup[sid] = bySup[sid] || []).push({ pid: p.id, qty: Math.round(p.reorder * (3 + R() * 2)), cost: Math.round(p.cost * (sid === p.sup ? 0.96 + R() * 0.08 : 0.92 + R() * 0.16)) }); lastBuy[p.id] = d; } });
    Object.keys(bySup).forEach(s => { const ts = Math.min(hr(d, 7), now() - 36e5), id = no("GRN"), lines = bySup[s]; let tot = 0;
      lines.forEach(l => { const p = P(l.pid); let e = exp(p, ts); if (["MLK-1L", "EGG-30", "BTR-200"].includes(p.sku) && d > 80) e = now() + (4 + Math.floor(R() * 10)) * DAY; addBatch(l.pid, "W1", l.qty, l.cost, e, id, ts); l.exp = e; tot += l.qty * l.cost; mv({ t: ts, type: "in", pid: l.pid, wh: "W1", qty: l.qty, cost: l.cost, ref: id, user: "রফিক আহমেদ" }); });
      const paid = R() < 0.6 ? tot : Math.round(tot * 0.5 / 100) * 100; DB.grns.push({ id, t: ts, sup: s, wh: "W1", lines, total: tot, paid, inv: "SI-" + (4000 + cnt.GRN), user: "রফিক আহমেদ" }); SUP(s).due += tot - paid; });
    // মাঝেমধ্যে নষ্ট/ভাঙা
    if (R() < 0.12) { const p = pickPop(R), wh = "W2"; if (stock(p.id, wh) > 2) { const ts = hr(d, 18), id = no("ADJ"), q = 1 + Math.floor(R() * 2), parts = take(p.id, wh, q), c = parts.reduce((a, x) => a + x.qty * x.cost, 0); const why = R() < 0.6 ? "damage" : "lost"; mv({ t: ts, type: "adj", pid: p.id, wh, qty: -q, cost: c / q, ref: id, note: why, user: "নাসরিন সুলতানা" }); DB.adjs.push({ id, t: ts, wh, pid: p.id, qty: -q, why, value: c, note: why === "damage" ? "বস্তা ছিঁড়ে গেছে" : "গণনায় কম", user: "নাসরিন সুলতানা" }); } }
  }
  // কয়েকটা জনপ্রিয় পণ্য প্রায় শেষ — বড় পাইকারি অর্ডারে (demo-র "কম স্টক")
  [8, 5, 0, 12, 3].forEach((left, i) => { const pid = starve[i], p = P(pid); let need = stock(pid) - left; ["W1", "W3", "W2"].forEach((wh, k) => { if (need <= 0) return; const q = Math.min(need, stock(pid, wh)); if (q <= 0) return; const ts = day0(now()) - (2 + i + k * 3) * DAY + 15 * 36e5, id = no("INV"), parts = take(pid, wh, q), c = parts.reduce((a, x) => a + x.qty * x.cost, 0); mv({ t: ts, type: "out", pid, wh, qty: -q, cost: c / q, ref: id, user: "রফিক আহমেদ" }); const cus = ["C3", "C6", "C2"][k], tot = q * p.price; DB.sales.push({ id, t: ts, cus, wh, lines: [{ pid, qty: q, price: p.price, cost: c }], disc: 0, total: tot, paid: Math.round(tot * 0.6), cogs: c, method: "bank", user: "রফিক আহমেদ" }); CUS(cus).due += tot - Math.round(tot * 0.6); need -= q; }); });
  DB.products.forEach(p => { if (!starve.includes(p.id) && stock(p.id) <= p.reorder) { const q = p.reorder * 3; addBatch(p.id, "W1", q, p.cost, p.shelf ? now() + p.shelf * DAY : 0, "GRN-TOPUP", now() - 3 * DAY); mv({ t: now() - 3 * DAY, type: "in", pid: p.id, wh: "W1", qty: q, cost: p.cost, ref: "GRN-TOPUP", user: "রফিক আহমেদ" }); } });
  // মেয়াদ শেষ / শেষের পথে কিছু batch (demo)
  const mk = (sku, wh, q, days) => { const p = DB.products.find(x => x.sku === sku); addBatch(p.id, wh, q, p.cost, now() + days * DAY, "GRN-OLD", now() - 60 * DAY); };
  mk("JUC-1L", "W2", 6, -3); mk("BIS-CRM", "W3", 12, 9); mk("CHN-250", "W2", 8, 17); mk("ATA-2K", "W1", 10, 24);
  // খোলা Purchase order
  DB.pos.push({ id: no("PO"), t: now() - 2 * DAY, sup: "S1", wh: "W1", eta: now() + 1 * DAY, status: "ordered", lines: [{ pid: starve[0], qty: 80, cost: 362, recv: 0 }], note: "জরুরি — শোরুমে চাল শেষের পথে", user: "রফিক আহমেদ" });
  DB.pos.push({ id: no("PO"), t: now() - 6 * DAY, sup: "S5", wh: "W1", eta: now() - 1 * DAY, status: "partial", lines: [{ pid: DB.products.find(p => p.sku === "BIS-PLN").id, qty: 200, cost: 22, recv: 120 }, { pid: DB.products.find(p => p.sku === "NDL-1").id, qty: 100, cost: 70, recv: 0 }], note: "", user: "রফিক আহমেদ" });
  DB.counts.push({ id: "CNT-0001", t: now() - 9 * DAY, wh: "W2", cat: "", status: "done", lines: [], diffVal: -1840, items: 40, diffN: 3, user: "নাসরিন সুলতানা" });
  DB.seqDoc = cnt; DB.moves.sort((a, b) => a.t - b.t); DB.sales.sort((a, b) => a.t - b.t); DB.adjs.sort((a, b) => a.t - b.t);
  [["নাসরিন সুলতানা", "W1 → শোরুম transfer করেছেন", 0.3], ["জুয়েল মিয়া", "বিক্রি করেছেন — Invoice", 0.1], ["রফিক আহমেদ", "PO তৈরি করেছেন (আলম রাইস মিল)", 2]].forEach(([u, m, dd]) => DB.activity.push({ t: now() - dd * DAY, user: u, msg: m }));
  [["OIL-1L", 0.94, 40, "সয়াবিন তেলের দাম বেড়েছে"], ["OIL-5L", 0.95, 40, "সয়াবিন তেলের দাম বেড়েছে"], ["SUG-1K", 1.05, 22, "চিনির পাইকারি দাম কমেছে"], ["DAL-MUG", 0.96, 9, "Supplier দাম বাড়িয়েছে"]].forEach(([sku, f, dd, why]) => { const p = DB.products.find(x => x.sku === sku); if (p) DB.priceLog.push({ t: now() - dd * DAY, pid: p.id, old: Math.round(p.price * f / 5) * 5, nw: p.price, why, user: "রফিক আহমেদ" }); });
  DB.activity.sort((a, b) => b.t - a.t);
  return DB;
}
function pickPop(R) { const tot = DB.products.reduce((a, p) => a + p.pop, 0); let x = R() * tot; for (const p of DB.products) { x -= p.pop; if (x <= 0) return p; } return DB.products[0]; }
const docNo = k => { DB.seqDoc = DB.seqDoc || {}; DB.seqDoc[k] = (DB.seqDoc[k] || 0) + 1; return k + "-" + String(DB.seqDoc[k]).padStart(4, "0"); };
// EAN-13 (দোকানের নিজস্ব 200 prefix)
function ean(d12) { d12 = String(d12).replace(/\D/g, "").slice(0, 12).padStart(12, "0"); let s = 0; for (let i = 0; i < 12; i++) s += +d12[i] * (i % 2 ? 3 : 1); return d12 + ((10 - s % 10) % 10); }
function eanSvg(code, w, h) {
  const Lc = ["0001101", "0011001", "0010011", "0111101", "0100011", "0110001", "0101111", "0111011", "0110111", "0001011"], Gc = ["0100111", "0110011", "0011011", "0100001", "0011101", "0111001", "0000101", "0010001", "0001001", "0010111"], Rc = ["1110010", "1100110", "1101100", "1000010", "1011100", "1001110", "1010000", "1000100", "1001000", "1110100"], par = ["LLLLLL", "LLGLGG", "LLGGLG", "LLGGGL", "LGLLGG", "LGGLLG", "LGGGLL", "LGLGLG", "LGLGGL", "LGGLGL"];
  code = String(code); if (!/^\d{13}$/.test(code)) return "";
  let bits = "101"; const f = +code[0];
  for (let i = 1; i <= 6; i++) bits += (par[f][i - 1] === "L" ? Lc : Gc)[+code[i]];
  bits += "01010"; for (let i = 7; i <= 12; i++) bits += Rc[+code[i]]; bits += "101";
  w = w || 190; h = h || 60; const m = w / (bits.length + 14); let r = "";
  for (let i = 0; i < bits.length; i++) if (bits[i] === "1") { const g = i < 3 || (i >= 45 && i < 50) || i >= 92; r += `<rect x="${((i + 7) * m).toFixed(2)}" y="0" width="${m.toFixed(2)}" height="${g ? h : h - 10}"/>`; }
  return `<svg class="ean" viewBox="0 0 ${w} ${h + 2}" width="${w}" height="${h + 2}" role="img" aria-label="Barcode ${code}"><g fill="#000">${r}</g><text x="${(1 * m).toFixed(1)}" y="${h + 1}" font-size="10" font-family="monospace">${code[0]}</text><text x="${(10 * m + 21 * m).toFixed(1)}" y="${h + 1}" font-size="10" font-family="monospace" text-anchor="middle">${code.slice(1, 7)}</text><text x="${(57 * m + 21 * m).toFixed(1)}" y="${h + 1}" font-size="10" font-family="monospace" text-anchor="middle">${code.slice(7)}</text></svg>`;
}

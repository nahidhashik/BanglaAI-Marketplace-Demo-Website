/* উদ্যোগ — Business OS (demo). সব data এই browser-এর localStorage-এ। */
"use strict";
const CAT = window.UDYOG_CATALOG;
const $ = (s, r) => (r || document).querySelector(s), $$ = (s, r) => [...(r || document).querySelectorAll(s)];
const KEY = "udyog-db", SKEY = "udyog-session", LKEY = "udyog-lang", DAY = 864e5;
const S = { lang: localStorage.getItem(LKEY) || "bn", user: null, view: "dash", q: {}, range: 30, pv: localStorage.getItem("udyog-pv") || "grid", cart: null };
const t = (b, e) => S.lang === "en" ? e : b;
const BND = "০১২৩৪৫৬৭৮৯", bnd = s => String(s).replace(/[0-9]/g, d => BND[d]);
const N = (n, dec) => { const s = Number(n || 0).toLocaleString("en-IN", { maximumFractionDigits: dec || 0 }); return S.lang === "en" ? s : bnd(s); };
const TK = n => (n < 0 ? "−" : "") + "৳" + N(Math.abs(Math.round(n || 0)));
const TKs = n => Math.abs(n) >= 1e5 ? "৳" + N(n / 1e5, 1) + t(" লাখ", "L") : Math.abs(n) >= 1e4 ? "৳" + N(n / 1e3, 1) + t(" হা.", "k") : TK(n);
const esc = s => String(s == null ? "" : s).replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]);
const L = o => o ? (S.lang === "en" ? o.en : o.bn) : "";
const now = () => Date.now();
const day0 = ts => { const d = new Date(ts); d.setHours(0, 0, 0, 0); return d.getTime(); };
const mon0 = (ts, k) => { const d = new Date(ts); d.setDate(1); d.setHours(0, 0, 0, 0); if (k) d.setMonth(d.getMonth() + k); return d.getTime(); };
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
const XC = id => DB.expCats.find(c => c.id === id) || { bn: id, en: id, c: "#6B7280" };
const pn = p => p ? (S.lang === "en" ? p.en : p.bn) : "—";
const wn = w => w ? (S.lang === "en" ? w.short.en : w.short.bn) : "—";
const stock = (pid, wh) => DB.batches.reduce((a, b) => a + (b.pid === pid && (!wh || b.wh === wh) ? b.qty : 0), 0);
const avgCost = pid => { let q = 0, v = 0; DB.batches.forEach(b => { if (b.pid === pid) { q += b.qty; v += b.qty * b.cost; } }); return q ? v / q : (P(pid) || {}).cost || 0; };
const stockVal = (pid, wh) => DB.settings.costing === "avg" ? stock(pid, wh) * avgCost(pid) : DB.batches.reduce((a, b) => a + (b.pid === pid && (!wh || b.wh === wh) ? b.qty * b.cost : 0), 0);
const onOrder = pid => DB.pos.filter(o => o.status === "ordered" || o.status === "partial").reduce((a, o) => a + o.lines.filter(l => l.pid === pid).reduce((x, l) => x + Math.max(0, l.qty - (l.recv || 0)), 0), 0);
const status = p => { const s = stock(p.id); return s <= 0 ? "out" : s <= p.reorder ? "low" : "ok"; };
function addBatch(pid, wh, qty, cost, exp, ref, ts) { if (qty > 0) DB.batches.push({ id: uid("B"), pid, wh, qty, cost: +cost || 0, exp: exp || 0, recv: ts || now(), ref: ref || "" }); }
// FIFO — আগে আসা মাল আগে বের হয়; অংশগুলো ফেরত দেয় (cost সহ)
function take(pid, wh, qty) {
  if (stock(pid, wh) < qty - 1e-9) throw new Error("stock");
  const bs = DB.batches.filter(b => b.pid === pid && b.wh === wh && b.qty > 0).sort((a, b) => (a.exp || 9e15) - (b.exp || 9e15) || a.recv - b.recv);
  let need = qty; const parts = [];
  for (const b of bs) { if (need <= 0) break; const q = Math.min(b.qty, need); b.qty -= q; need -= q; parts.push({ qty: q, cost: b.cost, exp: b.exp, recv: b.recv }); }
  DB.batches = DB.batches.filter(b => b.qty > 0);
  return parts;
}
function mv(o) { DB.moves.push(Object.assign({ id: uid("M"), t: now(), user: S.user ? S.user.name : "System" }, o)); }
function act(msg, ts) { DB.activity.unshift({ t: ts || now(), user: S.user ? S.user.name : "System", msg }); if (DB.activity.length > 400) DB.activity.length = 400; }
const MT = { in: ["মাল কেনা", "Purchase", "#15803D"], out: ["বিক্রি", "Sale", "#B91C1C"], adj: ["Adjustment", "Adjustment", "#B45309"], tin: ["Transfer আসা", "Transfer in", "#1D4ED8"], tout: ["Transfer যাওয়া", "Transfer out", "#6D28D9"], rin: ["বিক্রি ফেরত", "Sales return", "#0E7490"], rout: ["ক্রয় ফেরত", "Purchase return", "#9D174D"], count: ["Count ঠিক করা", "Count fix", "#4B5563"], open: ["শুরুর স্টক", "Opening", "#374151"] };
const mtl = k => { const x = MT[k] || [k, k, "#666"]; return `<span class="pill" style="--c:${x[2]}">${t(x[0], x[1])}</span>`; };

// ---------- বিক্রি, invoice, পেমেন্ট ----------
const CH = { pos: ["দোকান / POS", "Shop / POS", "#059669"], wa: ["WhatsApp", "WhatsApp", "#15803D"], inv: ["Invoice (বাকিতে)", "Credit invoice", "#1D4ED8"] };
const PM = { cash: ["নগদ", "Cash"], bkash: ["bKash", "bKash"], nagad: ["Nagad", "Nagad"], card: ["Card", "Card"], bank: ["Bank", "Bank"], cod: ["Cash on delivery", "Cash on delivery"], due: ["বাকি", "Credit"] };
const invSt = s => s.paid >= s.total - 0.5 ? "paid" : s.dueAt && s.dueAt < now() ? "overdue" : s.paid > 0 ? "partial" : "due";
const IST = { paid: ["পরিশোধিত", "Paid", "#15803D"], partial: ["আংশিক", "Partial", "#B45309"], due: ["বাকি", "Due", "#1D4ED8"], overdue: ["মেয়াদ পার", "Overdue", "#BE123C"] };
const ist = s => { const k = invSt(s); return `<span class="pill" style="--c:${IST[k][2]}">${t(IST[k][0], IST[k][1])}</span>`; };
// বিক্রি তৈরি — স্টক FIFO-তে কমে, ক্রেতার বাকি বাড়ে, ledger-এ যায়
function makeSale(o, ts) {
  ts = ts || now(); const wh = o.wh || "W1", c = CUS(o.cus);
  const short = o.lines.filter(l => stock(l.pid, wh) < l.qty); if (short.length) { const e = new Error("stock"); e.short = short; throw e; }
  const id = o.id || docNo("INV"); let cogs = 0, sub = 0;
  o.lines.forEach(l => { const parts = take(l.pid, wh, l.qty), cc = DB.settings.costing === "avg" ? avgCost(l.pid) * l.qty : parts.reduce((a, x) => a + x.qty * x.cost, 0); l.cost = cc; cogs += cc; sub += l.qty * l.price; mv({ t: ts, type: "out", pid: l.pid, wh, qty: -l.qty, cost: cc / l.qty, ref: id, user: o.user || (S.user ? S.user.name : "System") }); });
  const disc = Math.min(sub, o.disc || 0), vat = o.vat != null ? o.vat : DB.settings.vat ? Math.round((sub - disc) * DB.settings.vat / 100) : 0, total = Math.round(sub - disc + vat + (o.del || 0));
  const paid = Math.min(total, o.paid == null ? total : o.paid);
  const s = { id, t: ts, cus: o.cus, wh, lines: o.lines, sub, disc, vat, del: o.del || 0, total, paid, cogs, method: o.method || "cash", ch: o.ch || "pos", dueAt: o.dueAt || (paid < total ? ts + (DB.settings.dueDays || 15) * DAY : 0), sent: o.sent || 0, wa: o.wa || "", note: o.note || "", user: o.user || (S.user ? S.user.name : "System") };
  DB.sales.push(s); if (c) { c.due += total - paid; if (!c.walk) c.pts = (c.pts || 0) + Math.floor(total / 100); if (!c.since) c.since = ts; c.last = ts; }
  return s;
}
// ক্রেতার টাকা — আগে নির্দিষ্ট invoice, তারপর সবচেয়ে পুরনো বাকি invoice-এ বসে
function receivePay(cid, amount, method, invId, ts) {
  const c = CUS(cid); let left = amount; const used = [];
  const list = DB.sales.filter(s => s.cus === cid && s.paid < s.total).sort((a, b) => (a.id === invId ? -1 : b.id === invId ? 1 : a.t - b.t));
  for (const s of list) { if (left <= 0) break; const a = Math.min(left, s.total - s.paid); s.paid += a; left -= a; used.push(s.id); }
  c.due = Math.max(0, c.due - amount);
  const p = { id: docNo("PAY"), t: ts || now(), kind: "c", party: cid, amount, method, inv: used, user: S.user ? S.user.name : "System" }; DB.pays.push(p); return p;
}
const custOf = s => CUS(s.cus) || { bn: "—", en: "—" };

// ---------- খরচ ----------
const expIn = (from, to) => DB.exps.filter(e => e.t >= from && e.t < (to || 9e15));
const sumE = a => a.reduce((x, e) => x + e.amount, 0);

// ---------- subscription ----------
const PLAN = () => CAT.plans.find(p => p.id === (DB.sub || {}).plan) || CAT.plans[0];
const isPro = () => PLAN().id !== "starter";
const usage = () => { const m0 = mon0(now()); return { products: DB.products.length, invoices: DB.sales.filter(s => s.t >= m0).length, users: DB.users.length, wa: DB.wa.filter(o => o.t >= m0).length }; };
const ULAB = { products: ["পণ্য", "Products"], invoices: ["এই মাসের invoice", "Invoices this month"], users: ["User", "Users"], wa: ["এই মাসের WhatsApp অর্ডার", "WhatsApp orders this month"] };
const overLimit = k => usage()[k] >= PLAN().lim[k];

// ---------- 90 দিনের demo ইতিহাস ----------
function rng(seed) { return () => { seed |= 0; seed = seed + 0x6D2B79F5 | 0; let x = Math.imul(seed ^ seed >>> 15, 1 | seed); x = x + Math.imul(x ^ x >>> 7, 61 | x) ^ x; return ((x ^ x >>> 14) >>> 0) / 4294967296; }; }
const WA_ST = ["new", "confirmed", "packed", "shipped", "delivered", "cancelled"];
function seed() {
  DB = { v: 1, seq: 0, products: [], batches: [], moves: [], sales: [], grns: [], pos: [], adjs: [], trfs: [], counts: [], rets: [], pays: [], activity: [], exps: [], wa: [], holds: [], tickets: [], closes: [], claims: [], campaigns: [],
    warehouses: CAT.warehouses.map(w => Object.assign({}, w)), cats: CAT.cats.map(c => Object.assign({}, c)), units: CAT.units.map(u => Object.assign({}, u)), expCats: CAT.expCats.map(c => Object.assign({}, c)),
    suppliers: CAT.suppliers.map(s => ({ id: s.id, bn: s.bn, en: s.en, phone: s.phone, lead: s.lead, due: 0 })),
    customers: CAT.customers.map(([id, bn, en, phone, type]) => ({ id, bn, en, phone, type, walk: type === "walk", due: 0, pts: 0, limit: type === "reseller" ? 80000 : type === "walk" ? 0 : 5000, addr: type === "reseller" ? t("ঢাকা (demo)", "Dhaka (demo)") : "", since: 0, last: 0 })),
    users: [{ id: "u1", name: "রফিক আহমেদ", nameEn: "Rafiq Ahmed", role: "admin", phone: "01700000001" }, { id: "u2", name: "সুমাইয়া আক্তার", nameEn: "Sumaiya Akter", role: "manager", phone: "01700000002" }, { id: "u3", name: "তানভীর হাসান", nameEn: "Tanvir Hasan", role: "staff", phone: "01700000003" }],
    settings: { biz: CAT.biz.bn, bizEn: CAT.biz.en, phone: CAT.biz.phone, wa: CAT.biz.wa, addr: CAT.biz.addr.bn, costing: "fifo", lowDays: 7, expDays: 15, vat: 0, dueDays: 15, inside: 70, outside: 130, invNote: "ধন্যবাদ! পণ্যে ৭ দিনের replacement warranty।",
      tpl: { confirm: "আসসালামু আলাইকুম {name}, আপনার অর্ডার {order} কনফার্ম হয়েছে। মোট {total}। আজই প্যাক করে পাঠানো হবে — {shop}", shipped: "{name}, আপনার অর্ডার {order} কুরিয়ারে পাঠানো হয়েছে। Tracking: {track}। ডেলিভারির সময় {due} দিন। — {shop}", delivered: "{name}, আপনার পণ্য পেয়েছেন তো? কেনার জন্য ধন্যবাদ ❤️ ৭ দিনের মধ্যে সমস্যা হলে জানাবেন। — {shop}", due: "আসসালামু আলাইকুম {name}, {shop}-এ আপনার বাকি {due}। সুবিধামতো পরিশোধ করবেন — ধন্যবাদ।" } },
    sub: { plan: "starter", cycle: "monthly", since: 0, renew: 0, bills: [] } };
  CAT.products.forEach((r, i) => DB.products.push({ id: "P" + String(i + 1).padStart(3, "0"), sku: r[0], bn: r[1], en: r[2], kw: r[3], cat: r[4], unit: r[5], cost: r[6], price: r[7], reorder: r[8], emo: r[9], shelf: r[10], sup: r[11], img: r[12], pop: r[13], barcode: ean("200" + String(2000 + i).padStart(9, "0")), active: true }));
  const R = rng(20261206), T0 = day0(now()) - 90 * DAY, hr = (d, h) => T0 + d * DAY + h * 36e5 + Math.floor(R() * 36e5), pick = a => a[Math.floor(R() * a.length)];
  DB.sub.since = T0 - 140 * DAY;
  const cnt = { GRN: 0, INV: 0, ADJ: 0, TRF: 0, PO: 0, CNT: 1, RET: 0, PAY: 0, EXP: 0, WA: 0 }, no = k => k + "-" + String(++cnt[k]).padStart(4, "0");
  DB.seqDoc = cnt; // docNo() এখন থেকে এটাই ব্যবহার করে
  const USERS = ["তানভীর হাসান", "সুমাইয়া আক্তার", "রফিক আহমেদ"];
  const exp = (ts, cat, amount, note, method, by) => { if (ts > now()) return; DB.exps.push({ id: no("EXP"), t: ts, cat, amount: Math.round(amount), method: method || "cash", note: note || "", user: by || "রফিক আহমেদ" }); };
  // শুরুর স্টক: দোকানে ১.৫×, স্টক রুমে ৩× reorder
  DB.products.forEach(p => [["W1", 1.6], ["W2", 3.2]].forEach(([w, f]) => { const q = Math.round(p.reorder * f * (0.9 + R() * 0.5)); addBatch(p.id, w, q, p.cost * 0.98, 0, "OPEN", T0); mv({ t: T0, type: "open", pid: p.id, wh: w, qty: q, cost: p.cost * 0.98, ref: "OPEN", user: "System" }); }));
  const starveSku = ["CHG-20W", "AUD-TWS", "CVR-GLS", "PWR-10K", "CBL-C"], starve = starveSku.map(s => DB.products.find(p => p.sku === s).id);
  const retail = ["C1", "C2", "C5", "C6", "C8", "C9"], resell = ["C3", "C4", "C7"], waPool = [];
  const newWaCus = () => { const f = pick(CAT.waFirst), l = pick(CAT.waLast), id = "C" + (DB.customers.length); const c = { id, bn: f[0] + " " + l[0], en: f[1] + " " + l[1], phone: "0171" + String(1100400 + DB.customers.length).slice(-7), type: "retail", walk: false, due: 0, pts: 0, limit: 5000, addr: "", since: 0, last: 0, src: "wa" }; DB.customers.push(c); waPool.push(id); return c; };
  const lastBuy = {};
  const lineFor = (n, qmax, priceF) => { const ls = []; for (let j = 0; j < n; j++) { const p = pickPop(R); if (ls.some(l => l.pid === p.id)) continue; ls.push({ pid: p.id, qty: 1 + Math.floor(R() * qmax), price: Math.round(p.price * (priceF || 1) / 10) * 10 }); } return ls; };
  const okLines = (ls, wh) => ls.filter(l => stock(l.pid, wh) >= l.qty);
  for (let d = 0; d <= 90; d++) {
    const date = new Date(T0 + d * DAY), wk = date.getDay(), dom = date.getDate(), busy = (wk === 5 ? 1.3 : wk === 6 ? 1.15 : 1) * (1 + d / 300);
    // মাসিক খরচ
    if (dom === 1) exp(hr(d, 10), "rent", 22000, t("দোকান ভাড়া — ", "Shop rent — ") + dstr(T0 + d * DAY, { month: "long" }), "bank");
    if (dom === 5) { exp(hr(d, 11), "salary", 18000, t("সুমাইয়া আক্তার — বেতন", "Sumaiya Akter — salary"), "bank"); exp(hr(d, 11), "salary", 14000, t("তানভীর হাসান — বেতন", "Tanvir Hasan — salary"), "bkash"); }
    if (dom === 10) { exp(hr(d, 12), "bill", 3200 + R() * 900, t("বিদ্যুৎ বিল", "Electricity bill"), "bkash"); exp(hr(d, 12), "bill", 1600, t("ইন্টারনেট + মোবাইল", "Internet + mobile"), "bkash"); }
    if (wk === 6) exp(hr(d, 21), "ads", 1500 + Math.round(R() * 15) * 100, t("Facebook boost — নতুন ইয়ারবাড post", "Facebook boost — earbuds post"), "card");
    if (wk === 2) exp(hr(d, 13), "pack", 400 + R() * 450, t("পলি, বাবল র‍্যাপ, টেপ", "Poly bags, bubble wrap, tape"));
    if (R() < 0.55) exp(hr(d, 16), "snacks", 80 + R() * 170, t("কর্মীদের চা-নাস্তা", "Staff tea"), "cash", "সুমাইয়া আক্তার");
    if (R() < 0.25) exp(hr(d, 15), "transport", 150 + R() * 350, t("মাল আনা — রিকশা/CNG", "Goods pickup — CNG"), "cash", "তানভীর হাসান");
    if (R() < 0.03) exp(hr(d, 14), "repair", 600 + R() * 1400, t("দোকানের লাইট / শোকেস মেরামত", "Shop light / showcase repair"));
    // দোকানের বিক্রি (POS)
    const ns = Math.round((9 + R() * 7) * busy);
    for (let k = 0; k < ns; k++) { const ts = hr(d, 10 + Math.floor(R() * 11)); if (ts > now()) continue;
      const cus = R() < 0.62 ? "C0" : R() < 0.55 && waPool.length ? pick(waPool) : pick(retail), ls = okLines(lineFor(1 + Math.floor(R() * 3), 2), "W1"); if (!ls.length) continue;
      const m = R(), method = m < 0.52 ? "cash" : m < 0.78 ? "bkash" : m < 0.88 ? "nagad" : "card", tot = ls.reduce((a, l) => a + l.qty * l.price, 0), disc = tot > 2500 && R() < 0.4 ? Math.round(tot * 0.03 / 10) * 10 : 0;
      const paid = cus !== "C0" && R() < 0.06 ? Math.round((tot - disc) * 0.5 / 10) * 10 : null;
      makeSale({ id: no("INV"), cus, wh: "W1", lines: ls, disc, method, paid, ch: "pos", user: pick(USERS.slice(0, 2)) }, ts); }
    // রিসেলারকে পাইকারি invoice (রবি ও বুধ)
    if ((wk === 0 || wk === 3) && R() < 0.85) { const ts = hr(d, 12); if (ts < now()) { const cus = pick(resell), ls = okLines(lineFor(4 + Math.floor(R() * 4), 1, 0.86).map(l => Object.assign(l, { qty: 4 + Math.floor(R() * 12) })), "W2");
      if (ls.length) { const s = makeSale({ id: no("INV"), cus, wh: "W2", lines: ls, method: "due", paid: R() < 0.4 ? Math.round(ls.reduce((a, l) => a + l.qty * l.price, 0) * 0.3 / 100) * 100 : 0, ch: "inv", dueAt: ts + 15 * DAY, sent: ts + 6e5, user: "রফিক আহমেদ" }, ts);
        const payAt = ts + (6 + Math.floor(R() * 16)) * DAY; if (payAt < now() && R() < 0.86) { const st = S.user; DB.pays.push({ id: no("PAY"), t: payAt, kind: "c", party: cus, amount: s.total - s.paid, method: R() < 0.6 ? "bank" : "bkash", inv: [s.id], user: "রফিক আহমেদ" }); CUS(cus).due -= s.total - s.paid; s.paid = s.total; S.user = st; } } } }
    // WhatsApp অর্ডার
    const nw = Math.round((2 + R() * 3) * busy);
    for (let k = 0; k < nw; k++) { const ts = hr(d, 9 + Math.floor(R() * 13)); if (ts > now() - 8 * 36e5) continue;
      const c = R() < 0.62 || !waPool.length ? newWaCus() : CUS(pick(waPool)), ar = pick(CAT.areas), del = ar[2] ? 70 : 130, ls = lineFor(1 + Math.floor(R() * 2), 2);
      if (!c.addr) c.addr = ar[0]; const o = { id: no("WA"), t: ts, cus: c.id, name: c.bn, phone: c.phone, area: ar[0], areaEn: ar[1], inside: !!ar[2], addr: ar[0] + t(", বাসা " + bnd(10 + Math.floor(R() * 80)), ", House " + (10 + Math.floor(R() * 80))), lines: ls.map(l => ({ pid: l.pid, qty: l.qty, price: l.price })), del, pay: R() < 0.75 ? "cod" : "bkash", status: "delivered", hist: [[ts, "new"]], inv: "", track: "", msg: waMsg(ls, ar[0]), courier: "" };
      if (R() < 0.08) { o.status = "cancelled"; o.why = pick([t("ক্রেতা ফোন ধরেনি", "Customer didn't answer"), t("দাম বেশি মনে হয়েছে", "Found it too expensive"), t("ভুল ঠিকানা", "Wrong address")]); o.hist.push([ts + 2 * 36e5, "cancelled"]); DB.wa.push(o); continue; }
      const ok = okLines(o.lines, "W1"); if (ok.length !== o.lines.length) continue;
      const adv = o.pay === "bkash" ? del : 0, s = makeSale({ id: no("INV"), cus: c.id, wh: "W1", lines: o.lines.map(l => Object.assign({}, l)), del, method: "cod", paid: adv, ch: "wa", wa: o.id, sent: ts + 36e5, user: "সুমাইয়া আক্তার" }, ts + 36e5);
      s.dueAt = 0; o.inv = s.id; o.courier = o.inside ? t("ঢাকা লোকাল কুরিয়ার", "Dhaka local courier") : t("দেশজুড়ে কুরিয়ার", "Nationwide courier"); o.track = "TRK" + (802000 + cnt.WA * 7);
      const dl = ts + (o.inside ? 1 : 2 + Math.floor(R() * 2)) * DAY + 5 * 36e5; o.hist.push([ts + 36e5, "confirmed"], [ts + 3 * 36e5, "packed"], [ts + 20 * 36e5, "shipped"]);
      if (dl < now()) { o.hist.push([dl, "delivered"]); s.paid = s.total; c.due -= s.total - adv; exp(dl, "courier", o.inside ? 60 : 110, t(`কুরিয়ার চার্জ — ${o.id}`, `Courier — ${o.id}`), "cash", "সুমাইয়া আক্তার"); } else { o.status = "shipped"; }
      DB.wa.push(o); }
    // স্টক রুম → দোকান transfer (শনি ও মঙ্গল)
    if ((wk === 6 || wk === 2) && T0 + d * DAY + 9 * 36e5 < now()) { const lines = []; DB.products.forEach(p => { const need = Math.round(p.reorder * 1.6) - stock(p.id, "W1"); if (need > 0 && stock(p.id, "W2") > 0 && !(starve.includes(p.id) && d > 74)) lines.push({ pid: p.id, qty: Math.min(need, stock(p.id, "W2")) }); });
      if (lines.length) { const ts = hr(d, 9), id = no("TRF"); lines.forEach(l => { take(l.pid, "W2", l.qty).forEach(x => addBatch(l.pid, "W1", x.qty, x.cost, 0, id, ts)); mv({ t: ts, type: "tout", pid: l.pid, wh: "W2", qty: -l.qty, ref: id, user: "তানভীর হাসান" }); mv({ t: ts, type: "tin", pid: l.pid, wh: "W1", qty: l.qty, ref: id, user: "তানভীর হাসান" }); }); DB.trfs.push({ id, t: ts, from: "W2", to: "W1", lines, note: "", user: "তানভীর হাসান", status: "done" }); } }
    // মাল কেনা (স্টক কম হলে)
    const bySup = {};
    DB.products.forEach(p => { const tot = stock(p.id), sk = starve.includes(p.id) && d > 72; if (!sk && tot < p.reorder * 3 && (!lastBuy[p.id] || d - lastBuy[p.id] > 3)) { (bySup[p.sup] = bySup[p.sup] || []).push({ pid: p.id, qty: Math.round(p.reorder * (3 + R() * 2)), cost: Math.round(p.cost * (0.96 + R() * 0.08)) }); lastBuy[p.id] = d; } });
    Object.keys(bySup).forEach(sid => { const ts = Math.min(hr(d, 8), now() - 36e5), id = no("GRN"), lines = bySup[sid]; let tot = 0;
      lines.forEach(l => { addBatch(l.pid, "W2", l.qty, l.cost, 0, id, ts); tot += l.qty * l.cost; mv({ t: ts, type: "in", pid: l.pid, wh: "W2", qty: l.qty, cost: l.cost, ref: id, user: "রফিক আহমেদ" }); });
      const paid = R() < 0.6 ? tot : Math.round(tot * 0.5 / 100) * 100; DB.grns.push({ id, t: ts, sup: sid, wh: "W2", lines, total: tot, paid, inv: "SI-" + (7000 + cnt.GRN), user: "রফিক আহমেদ" }); SUP(sid).due += tot - paid;
      const pa = ts + 7 * DAY; if (paid < tot && pa < now() && R() < 0.7) { DB.pays.push({ id: no("PAY"), t: pa, kind: "s", party: sid, amount: tot - paid, method: "bank", user: "রফিক আহমেদ" }); SUP(sid).due -= tot - paid; } });
    // মাঝেমধ্যে ভাঙা গ্লাস / নষ্ট মাল
    if (R() < 0.1) { const sk = pick(["CVR-GLS", "CVR-CAM", "CBL-C", "AUD-WIRE"]), p = DB.products.find(x => x.sku === sk); if (stock(p.id, "W1") > 2) { const ts = hr(d, 19), id = no("ADJ"), q = 1 + Math.floor(R() * 2), c = take(p.id, "W1", q).reduce((a, x) => a + x.qty * x.cost, 0); mv({ t: ts, type: "adj", pid: p.id, wh: "W1", qty: -q, cost: c / q, ref: id, note: "damage", user: "সুমাইয়া আক্তার" }); DB.adjs.push({ id, t: ts, wh: "W1", pid: p.id, qty: -q, why: "damage", value: c, note: t("লাগাতে গিয়ে ভেঙেছে", "Broke while fitting"), user: "সুমাইয়া আক্তার" }); } }
  }
  // কয়েকটা জনপ্রিয় পণ্য প্রায় শেষ — রিসেলারের বড় অর্ডারে
  [6, 3, 0, 4, 9].forEach((left, i) => { const pid = starve[i], p = P(pid); ["W2", "W1"].forEach((wh, k) => { const need = stock(pid) - left, q = Math.min(need, stock(pid, wh)); if (q <= 0) return; const ts = day0(now()) - (2 + i + k * 2) * DAY + 13 * 36e5, cus = resell[(i + k) % 3];
    const s = makeSale({ id: no("INV"), cus, wh, lines: [{ pid, qty: q, price: Math.round(p.price * 0.86 / 10) * 10 }], method: "due", paid: 0, ch: "inv", dueAt: ts + 15 * DAY, sent: ts + 9e5, user: "রফিক আহমেদ" }, ts); if (R() < 0.5) { s.paid = Math.round(s.total * 0.4 / 100) * 100; CUS(cus).due -= s.paid; } }); });
  DB.products.forEach(p => { if (!starve.includes(p.id) && stock(p.id) <= p.reorder) { const q = p.reorder * 3; addBatch(p.id, "W2", q, p.cost, 0, "GRN-TOPUP", now() - 3 * DAY); mv({ t: now() - 3 * DAY, type: "in", pid: p.id, wh: "W2", qty: q, cost: p.cost, ref: "GRN-TOPUP", user: "রফিক আহমেদ" }); } if (!starve.includes(p.id) && stock(p.id, "W1") < p.reorder * 0.6 && stock(p.id, "W2") > p.reorder) { const q = p.reorder; take(p.id, "W2", q).forEach(x => addBatch(p.id, "W1", x.qty, x.cost, 0, "TRF-TOPUP", now() - 2 * DAY)); } });
  // কম স্টকের পণ্য দোকানের তাকে থাকুক (স্টক রুম খালি)
  starve.forEach(pid => { const q = stock(pid, "W2"); if (q > 0) take(pid, "W2", q).forEach(x => addBatch(pid, "W1", x.qty, x.cost, 0, "TRF-TOPUP", now() - 2 * DAY)); });
  // কয়েকটা পুরনো রিসেলার invoice মেয়াদ পার (বাকি আদায় হয়নি)
  DB.sales.filter(s => s.ch === "inv" && s.paid < s.total && s.dueAt < now()).forEach(s => { s.sent = s.sent || s.t; });
  // আজকের WhatsApp pipeline — নতুন, কনফার্ম, প্যাক
  [["new", 0.6], ["new", 1.4], ["new", 2.2], ["new", 3.5], ["confirmed", 4.6], ["confirmed", 5.5], ["confirmed", 7.1], ["packed", 6.4], ["packed", 9]].forEach(([st, h]) => { const ts = now() - h * 36e5, c = R() < 0.7 ? newWaCus() : CUS(pick(waPool)), ar = pick(CAT.areas), del = ar[2] ? 70 : 130, ls = okLines(lineFor(1 + Math.floor(R() * 2), 2), "W1"); if (!ls.length) return; if (!c.addr) c.addr = ar[0];
    const o = { id: no("WA"), t: ts, cus: c.id, name: c.bn, phone: c.phone, area: ar[0], areaEn: ar[1], inside: !!ar[2], addr: ar[0] + t(", বাসা " + bnd(10 + Math.floor(R() * 80)), ", House " + (10 + Math.floor(R() * 80))), lines: ls.map(l => ({ pid: l.pid, qty: l.qty, price: l.price })), del, pay: R() < 0.7 ? "cod" : "bkash", status: st, hist: [[ts, "new"]], inv: "", track: "", msg: waMsg(ls, ar[0]), courier: "" };
    if (st !== "new") { const s = makeSale({ id: no("INV"), cus: c.id, wh: "W1", lines: o.lines.map(l => Object.assign({}, l)), del, method: "cod", paid: o.pay === "bkash" ? del : 0, ch: "wa", wa: o.id, sent: ts + 18e5, user: "সুমাইয়া আক্তার" }, ts + 18e5); s.dueAt = 0; o.inv = s.id; o.hist.push([ts + 18e5, "confirmed"]); if (st === "packed") o.hist.push([ts + 36e5, "packed"]); }
    DB.wa.push(o); });
  // একটা ক্রেতার ফেরত
  const s0 = DB.sales.filter(s => s.ch === "pos" && s.cus !== "C0" && s.t < now() - 10 * DAY).pop(); if (s0) { const l = s0.lines[0], id = no("RET"); addBatch(l.pid, "W1", 1, l.cost / l.qty, 0, id, now() - 9 * DAY); mv({ t: now() - 9 * DAY, type: "rin", pid: l.pid, wh: "W1", qty: 1, cost: l.cost / l.qty, ref: id, user: "সুমাইয়া আক্তার" }); DB.rets.push({ id, t: now() - 9 * DAY, kind: "rin", party: s0.cus, wh: "W1", lines: [{ pid: l.pid, qty: 1, price: l.price }], total: l.price, note: t("৭ দিনের replacement — বোতাম কাজ করছিল না", "7-day replacement — button faulty"), back: true, user: "সুমাইয়া আক্তার" }); }
  DB.pos.push({ id: no("PO"), t: now() - 1 * DAY, sup: "S3", wh: "W2", eta: now() + 2 * DAY, status: "ordered", lines: [{ pid: starve[1], qty: 40, cost: 840, recv: 0 }], note: t("ইয়ারবাড প্রায় শেষ — জরুরি", "Earbuds nearly out — urgent"), user: "রফিক আহমেদ" });
  DB.moves.sort((a, b) => a.t - b.t); DB.sales.sort((a, b) => a.t - b.t); DB.exps.sort((a, b) => a.t - b.t); DB.wa.sort((a, b) => a.t - b.t); DB.pays.sort((a, b) => a.t - b.t);
  DB.customers.forEach(c => { if (c.due < 0.5) c.due = 0; });
  [["সুমাইয়া আক্তার", "WhatsApp অর্ডার কনফার্ম করেছেন", 0.08], ["তানভীর হাসান", "POS-এ বিক্রি করেছেন", 0.02], ["রফিক আহমেদ", "PO দিয়েছেন — সাউন্ডওয়েভ গ্যাজেট হোলসেল", 1]].forEach(([u, m, dd]) => DB.activity.push({ t: now() - dd * DAY, user: u, msg: m }));
  DB.activity.sort((a, b) => b.t - a.t);
  if (typeof seedExtra === "function") seedExtra(R);
  return DB;
}
function waMsg(ls, area) { const it = ls.map(l => `${bnd(l.qty)}টা ${P(l.pid).bn}`).join(" আর "); return `আসসালামু আলাইকুম ভাই, ${it} লাগবে। ঠিকানা: ${area}। ক্যাশ অন ডেলিভারি দিবেন প্লিজ।`; }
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

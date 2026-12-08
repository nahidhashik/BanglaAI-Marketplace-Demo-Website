/* কর্মী HR — HR management software (demo). সব data এই browser-এর localStorage-এ। */
"use strict";
const CAT = window.KORMI_CATALOG;
const $ = (s, r) => (r || document).querySelector(s), $$ = (s, r) => [...(r || document).querySelectorAll(s)];
const KEY = "kormi-db", SKEY = "kormi-session", LKEY = "kormi-lang", DAY = 864e5;
const S = { lang: localStorage.getItem(LKEY) || "bn", user: null, view: "dash", q: {}, range: 30 };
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
const save = () => { try { localStorage.setItem(KEY, JSON.stringify(DB)); } catch (e) { toast(t("Browser-এ জায়গা শেষ — backup নিয়ে reset দিন", "Browser storage is full — back up and reset")); } };
const docNo = k => { DB.seqDoc = DB.seqDoc || {}; DB.seqDoc[k] = (DB.seqDoc[k] || 0) + 1; return k + "-" + String(DB.seqDoc[k]).padStart(4, "0"); };
function act(msg, ts) { DB.activity.unshift({ t: ts || now(), user: S.user ? S.user.name : "System", msg }); if (DB.activity.length > 400) DB.activity.length = 400; }

// ---------- HR shortcuts ----------
const E = id => DB.emps.find(e => e.id === id);
const D = id => DB.depts.find(d => d.id === id) || { bn: "—", en: "—", c: "#94A3B8", desig: [] };
const en = e => e ? (S.lang === "en" ? e.en : e.bn) : "—";
const dg = e => { const x = D(e.dept).desig[e.dg] || ["—", "—"]; return S.lang === "en" ? x[1] : x[0]; };
const grade = e => (D(e.dept).desig[e.dg] || [])[2] || "—";
const LT = id => DB.leaveTypes.find(l => l.id === id) || { bn: id, en: id, c: "#64748B" };
const active = e => e.status !== "left";
const actives = () => DB.emps.filter(active);
const isWeekend = ts => DB.settings.weekend.includes(new Date(ts).getDay());
const holidayOn = ts => DB.holidays.find(h => h.d === iso(ts));
const workday = ts => !isWeekend(ts) && !holidayOn(ts);
const hm = m => m ? `${String(Math.floor(m / 60) % 24).padStart(2, "0")}:${String(m % 60).padStart(2, "0")}` : "—";
const hmL = m => { if (!m) return "—"; const h = Math.floor(m / 60), mm = m % 60, ap = h >= 12 ? "pm" : "am", h12 = ((h + 11) % 12) + 1; return S.lang === "en" ? `${h12}:${String(mm).padStart(2, "0")} ${ap}` : bnd(`${h12}:${String(mm).padStart(2, "0")}`) + (h >= 12 ? " pm" : " am"); };
const tenure = e => { const m = Math.floor((now() - e.join) / (30.44 * DAY)); return m < 12 ? t(`${bnd(m)} মাস`, `${m} mo`) : t(`${bnd(Math.floor(m / 12))} বছর ${m % 12 ? bnd(m % 12) + " মাস" : ""}`, `${Math.floor(m / 12)} y ${m % 12 ? (m % 12) + " mo" : ""}`); };
const shiftOf = e => e.shift === "E" ? [840, 1320] : [DB.settings.start, DB.settings.end];
// হাজিরা: DB.att[iso] = [[empId, inMin, outMin, code]] — code 0 সময়মতো, 1 দেরি, 2 অনুপস্থিত, 3 ছুটি, 4 remote
const AC = { 0: ["উপস্থিত", "Present", "#059669"], 1: ["দেরি", "Late", "#D97706"], 2: ["অনুপস্থিত", "Absent", "#E11D48"], 3: ["ছুটিতে", "On leave", "#7C3AED"], 4: ["Remote", "Remote", "#0EA5E9"] };
const attDay = ts => DB.att[iso(ts)] || [];
const attOf = (id, ts) => attDay(ts).find(r => r[0] === id);
const acTag = c => `<span class="pill" style="--c:${AC[c][2]}">${t(AC[c][0], AC[c][1])}</span>`;
const otMin = (e, r) => { if (!r || !r[2] || !e.ot) return 0; return Math.max(0, r[2] - shiftOf(e)[1] - 30); };
// বেতনের ভাগ — basic ৫০%, বাড়ি ভাড়া ৩০%, চিকিৎসা ১০%, যাতায়াত ১০% (settings থেকে বদলানো যায়)
const split = g => { const s = DB.settings.sal; return { basic: Math.round(g * s.basic / 100), hra: Math.round(g * s.hra / 100), med: Math.round(g * s.med / 100), conv: g - Math.round(g * s.basic / 100) - Math.round(g * s.hra / 100) - Math.round(g * s.med / 100) }; };
// সহজ করা আয়কর (demo): বছরে ৳৩.৫ লাখ পর্যন্ত ০, তারপর ৫/১০/১৫/২০/২৫% ধাপে
function taxM(g) { let inc = g * 12 * 0.85 - 350000, tax = 0; [[100000, .05], [400000, .10], [500000, .15], [500000, .20], [1e12, .25]].forEach(([w, r]) => { const x = Math.max(0, Math.min(inc, w)); tax += x * r; inc -= x; }); return Math.round(tax / 12 / 10) * 10; }
// ছুটির হিসাব
const yr0 = () => new Date(new Date().getFullYear(), 0, 1).getTime();
const leaveDays = (from, to) => { let n = 0; for (let d = fromIso(from); d <= fromIso(to); d += DAY) if (workday(d)) n++; return n; };
function entitled(e, lt) { const L = LT(lt); if (lt === "ML") return e.g === "f" ? L.days : 0; if (lt === "PL") return e.g === "m" ? L.days : 0; if (lt === "EL") return now() - e.join > 365 * DAY ? L.days : 0; if (e.type === "intern" && lt !== "SL" && lt !== "UL") return lt === "CL" ? 4 : 0; return L.days; }
const usedLeave = (id, lt) => DB.leaves.filter(l => l.emp === id && l.type === lt && l.status === "approved" && fromIso(l.from) >= yr0()).reduce((a, l) => a + l.days, 0);
const balance = (e, lt) => entitled(e, lt) - usedLeave(e.id, lt);
const onLeave = (id, ts) => DB.leaves.find(l => l.emp === id && l.status === "approved" && fromIso(l.from) <= ts && fromIso(l.to) + DAY > ts);
const LST = { pending: ["অপেক্ষায়", "Pending", "#D97706"], approved: ["অনুমোদিত", "Approved", "#059669"], rejected: ["বাতিল", "Rejected", "#E11D48"] };
const lsTag = s => `<span class="pill" style="--c:${LST[s][2]}">${t(LST[s][0], LST[s][1])}</span>`;
// মাসের বেতন হিসাব (attendance থেকে)
function calcPay(e, mon) { const m0 = fromIso(mon + "-01") - 12 * 36e5, m1 = mon0(m0, 1), g = e.gross, sp = split(g); let absent = 0, late = 0, ot = 0;
  for (let d = m0; d < m1; d += DAY) { const r = attOf(e.id, d); if (!r) continue; if (r[3] === 2) absent++; if (r[3] === 1) late++; ot += otMin(e, r); }
  const unpaid = DB.leaves.filter(l => l.emp === e.id && l.type === "UL" && l.status === "approved").reduce((a, l) => { let n = 0; for (let d = fromIso(l.from); d <= fromIso(l.to); d += DAY) if (d >= m0 && d < m1 && workday(d)) n++; return a + n; }, 0);
  const perDay = g / 30, lateDays = Math.floor(late / DB.settings.lateRule), absentDed = Math.round((absent + unpaid) * perDay), lateDed = Math.round(lateDays * perDay), otPay = e.ot ? Math.round(ot / 60 * sp.basic / 208 * DB.settings.otRate) : 0;
  const ln = DB.loans.find(x => x.emp === e.id && x.status === "active"), loan = ln ? Math.min(ln.inst, ln.amount - ln.paid) : 0, pf = e.type === "permanent" ? Math.round(sp.basic * DB.settings.pf / 100) : 0, tax = taxM(g);
  const claims = (DB.claims || []).filter(c => c.emp === e.id && c.status === "approved" && !c.run), claim = claims.reduce((a, c) => a + c.amt, 0);
  const earn = g + otPay + claim, ded = absentDed + lateDed + pf + tax + loan;
  return { emp: e.id, gross: g, basic: sp.basic, hra: sp.hra, med: sp.med, conv: sp.conv, ot: otPay, otH: Math.round(ot / 6) / 10, bonus: 0, claim, claimIds: claims.map(c => c.id), absent: absent + unpaid, late, absentDed, lateDed, pf, tax, loan, net: Math.round(earn - ded), dept: e.dept, bank: e.bank };
}
const runTot = r => r.lines.reduce((a, l) => a + l.net, 0);
const monName = mon => dstr(fromIso(mon + "-01"), { month: "long", year: "numeric" });
const RST = { draft: ["খসড়া", "Draft", "#64748B"], approved: ["অনুমোদিত", "Approved", "#2563EB"], paid: ["পরিশোধিত", "Paid", "#059669"] };
const STAGES = [["applied", "আবেদন", "Applied", "#64748B"], ["screen", "বাছাই", "Screening", "#0EA5E9"], ["interview", "ইন্টারভিউ", "Interview", "#7C3AED"], ["offer", "অফার", "Offer", "#D97706"], ["hired", "নিয়োগ", "Hired", "#059669"], ["rejected", "বাদ", "Rejected", "#E11D48"]];
const ESTAT = { active: ["সক্রিয়", "Active", "#059669"], probation: ["প্রবেশনে", "Probation", "#0EA5E9"], notice: ["নোটিশ পিরিয়ডে", "On notice", "#D97706"], left: ["চলে গেছেন", "Left", "#64748B"] };
const esTag = e => { const k = onLeave(e.id, now()) && e.status !== "left" ? null : e.status; return k ? `<span class="pill" style="--c:${ESTAT[k][2]}">${t(ESTAT[k][0], ESTAT[k][1])}</span>` : `<span class="pill" style="--c:#7C3AED">${t("ছুটিতে", "On leave")}</span>`; };
const AVC = ["#2563EB", "#0EA5E9", "#7C3AED", "#DB2777", "#059669", "#D97706", "#E11D48", "#0891B2"];
const av = (e, cls) => `<span class="av ${cls || "sm2"}" style="background:${AVC[(parseInt(e.id.slice(-3)) || 0) % AVC.length]}" aria-hidden="true">${esc((S.lang === "en" ? e.en : e.bn).split(" ").map(w => w[0]).slice(0, 2).join(""))}</span>`;
function rng(seed) { return () => { seed |= 0; seed = seed + 0x6D2B79F5 | 0; let x = Math.imul(seed ^ seed >>> 15, 1 | seed); x = x + Math.imul(x ^ x >>> 7, 61 | x) ^ x; return ((x ^ x >>> 14) >>> 0) / 4294967296; }; }
// ---------- ৬০ দিনের demo ইতিহাস ----------
function seed() {
  const R = rng(20261208), pick = a => a[Math.floor(R() * a.length)], T = day0(now());
  DB = { v: 2, seq: 0, emps: [], att: {}, leaves: [], runs: [], loans: [], reviews: [], jobs: [], cands: [], onb: [], exits: [], assets: [], notices: [], activity: [], letters: [], seqDoc: {},
    depts: CAT.depts.map(([id, bn, en, c, desig]) => ({ id, bn, en, c, desig, head: "" })),
    leaveTypes: CAT.leaveTypes.map(([id, bn, en, days, c, paid]) => ({ id, bn, en, days, c, paid })),
    holidays: CAT.holidays.map(([d, bn, en]) => ({ d, bn, en })),
    settings: { co: CAT.co.bn, coEn: CAT.co.en, addr: CAT.co.addr.bn, phone: CAT.co.phone, start: 540, end: 1080, grace: 15, weekend: [5, 6], lateRule: 3, pf: 10, otRate: 2, sal: { basic: 50, hra: 30, med: 10, conv: 10 }, notice: 30, probation: 6, payDay: 5 },
    users: [] };
  // কর্মী তৈরি
  let n = 1000; const used = new Set();
  const nameOf = g => { for (let k = 0; k < 50; k++) { const f = pick(g === "f" ? CAT.female : CAT.male), l = pick(CAT.last), key = f[1] + l[1]; if (!used.has(key)) { used.add(key); return [f, l]; } } return [pick(CAT.male), pick(CAT.last)]; };
  DB.depts.forEach(d => { const cnt = CAT.headcount[d.id], top = d.desig.reduce((a, x, i) => x[2] > d.desig[a][2] ? i : a, 0);
    for (let k = 0; k < cnt; k++) { const g = (d.id === "HR" || d.id === "MKT" ? R() < 0.55 : R() < 0.27) ? "f" : "m", [f, l] = nameOf(g), id = "EMP-" + (++n);
      let di = k === 0 ? top : (() => { const opts = d.desig.map((x, i) => i).filter(i => i !== top); return opts[Math.floor(Math.pow(R(), 1.4) * opts.length)]; })();
      const type = k === 0 ? "permanent" : R() < 0.06 && ["ENG", "MKT"].includes(d.id) ? "intern" : R() < 0.08 ? "contract" : "permanent";
      const base = d.desig[di][3], gross = type === "intern" ? 15000 : Math.round(base * (0.9 + R() * 0.35) / 500) * 500;
      const join = k === 0 ? T - (1500 + Math.floor(R() * 900)) * DAY : R() < 0.09 ? T - Math.floor(5 + R() * 55) * DAY : T - Math.floor(70 + Math.pow(R(), 0.8) * 2900) * DAY;
      const ar = pick(CAT.areas), age = 22 + Math.floor(R() * (k === 0 ? 18 : 20)) + (k === 0 ? 10 : 0), dob = new Date(new Date().getFullYear() - age, Math.floor(R() * 12), 1 + Math.floor(R() * 28)).getTime();
      const e = { id, bn: f[0] + " " + l[0], en: f[1] + " " + l[1], g, dept: d.id, dg: di, type, gross, join, dob, phone: "017" + String(11000000 + n * 37).slice(-8), email: (f[1] + "." + l[1]).toLowerCase() + "@" + CAT.co.domain, blood: pick(CAT.blood), addr: S.lang === "en" ? ar[1] : ar[0], area: ar, mgr: "", shift: d.id === "SUP" && k % 3 === 2 ? "E" : "G", ot: ["OPS", "SUP", "ADM"].includes(d.id) || d.desig[di][2] <= "G3", status: now() - join < 182 * DAY ? "probation" : "active", bank: "**** " + String(1000 + Math.floor(R() * 9000)), late: 0.02 + Math.pow(R(), 3) * 0.32,
        docs: { nid: R() > 0.04, cv: true, cert: R() > 0.12, photo: R() > 0.06, appoint: true, contract: R() > 0.08, police: R() > 0.4 }, emer: { name: pick(CAT.male)[0] + " " + l[0], rel: t("ভাই", "Brother"), phone: "018" + String(22000000 + n * 53).slice(-8) } };
      if (k === 0) d.head = id; DB.emps.push(e); } });
  DB.emps.forEach(e => { const h = D(e.dept).head; if (e.id !== h) e.mgr = h; else if (e.dept !== "ENG") e.mgr = D("ENG").head; });
  // যাঁরা চলে গেছেন / নোটিশে আছেন
  const pool = DB.emps.filter(e => e.id !== D(e.dept).head && e.status === "active" && e.type !== "intern");
  [[-38, "left", "উচ্চশিক্ষার জন্য বিদেশ", "Higher studies abroad"], [-15, "left", "অন্য কোম্পানিতে চাকরি", "Joined another company"], [12, "notice", "পারিবারিক কারণে ঢাকার বাইরে", "Moving out of Dhaka"], [21, "notice", "অন্য কোম্পানিতে চাকরি", "Joined another company"], [27, "notice", "নিজের ব্যবসা", "Starting own business"]].forEach(([dd, st, rb, re], i) => { const e = pool[(i * 17 + 5) % pool.length]; e.status = st; const last = T + dd * DAY; if (st === "left") e.leftAt = last;
    DB.exits.push({ id: docNo("EXT"), emp: e.id, resignAt: last - 30 * DAY, lastDay: last, reason: S.lang === "en" ? re : rb, status: st === "left" ? "done" : "notice", list: { handover: st === "left" || R() < 0.5, assets: st === "left", it: st === "left", fin: st === "left", exitInt: st === "left" || R() < 0.3, cert: st === "left" } }); });
  // ছুটি
  const LTp = ["CL", "CL", "CL", "SL", "SL", "EL"], why = { CL: [["পারিবারিক কাজ", "Family matter"], ["বাড়ি যাওয়া", "Going home"], ["ব্যক্তিগত কাজ", "Personal work"]], SL: [["জ্বর", "Fever"], ["ডাক্তার দেখানো", "Doctor's appointment"], ["পেট খারাপ", "Stomach upset"]], EL: [["পরিবারের সাথে ভ্রমণ", "Family trip"], ["বিয়ের অনুষ্ঠান", "Wedding"]] };
  DB.emps.forEach(e => { const k = Math.floor(R() * 4); for (let j = 0; j < k; j++) { const ty = pick(LTp), st0 = T - Math.floor(3 + R() * 150) * DAY; if (st0 < e.join + 30 * DAY || (e.leftAt && st0 > e.leftAt)) continue; let d0 = st0; while (!workday(d0)) d0 += DAY; const len = ty === "EL" ? 2 + Math.floor(R() * 4) : 1 + Math.floor(R() * 2); let d1 = d0, c = 1; while (c < len) { d1 += DAY; if (workday(d1)) c++; }
      if (entitled(e, ty) <= 0) continue; const w = pick(why[ty]), stt = R() < 0.9 ? "approved" : "rejected";
      DB.leaves.push({ id: docNo("LV"), emp: e.id, type: ty, from: iso(d0), to: iso(d1), days: leaveDays(iso(d0), iso(d1)), reason: S.lang === "en" ? w[1] : w[0], status: stt, t: d0 - Math.floor(1 + R() * 5) * DAY, by: D(e.dept).head, at: d0 - DAY }); } });
  const fem = DB.emps.find(e => e.g === "f" && e.status === "active" && now() - e.join > 400 * DAY && e.id !== D(e.dept).head), ml0 = T - 41 * DAY;
  if (fem) DB.leaves.push({ id: docNo("LV"), emp: fem.id, type: "ML", from: iso(ml0), to: iso(ml0 + 111 * DAY), days: leaveDays(iso(ml0), iso(ml0 + 111 * DAY)), reason: t("মাতৃত্বকালীন ছুটি", "Maternity leave"), status: "approved", t: ml0 - 20 * DAY, by: D("HR").head, at: ml0 - 15 * DAY });
  // অপেক্ষায় থাকা আবেদন
  const pend = DB.emps.filter(e => e.status === "active" || e.status === "probation").filter((e, i) => i % 19 === 3).slice(0, 6);
  pend.forEach((e, i) => { const ty = ["CL", "SL", "EL", "CL", "CL", "UL"][i], d0 = (() => { let d = T + (i < 2 ? 0 : 2 + i * 2) * DAY; while (!workday(d)) d += DAY; return d; })(), d1 = (() => { let d = d0, c = 1, len = ty === "EL" ? 4 : ty === "UL" ? 3 : 1 + (i % 2); while (c < len) { d += DAY; if (workday(d)) c++; } return d; })(), w = (why[ty] || [["ব্যক্তিগত কাজ", "Personal work"]])[0];
    DB.leaves.push({ id: docNo("LV"), emp: e.id, type: ty, from: iso(d0), to: iso(d1), days: leaveDays(iso(d0), iso(d1)), reason: S.lang === "en" ? w[1] : w[0], status: "pending", t: now() - (2 + i * 5) * 36e5, by: "", at: 0 }); });
  // হাজিরা — গত ৬০ দিন + আজ
  const nowMin = new Date().getHours() * 60 + new Date().getMinutes();
  for (let d = T - 60 * DAY; d <= T; d += DAY) { if (!workday(d)) continue; const rows = [], isToday = d === T;
    DB.emps.forEach(e => { if (e.join > d || (e.leftAt && e.leftAt < d)) return; const [s0, s1] = shiftOf(e);
      if (onLeave(e.id, d)) { rows.push([e.id, 0, 0, 3]); return; }
      const r = R(); if (r < 0.018) { if (!isToday || nowMin > s0 + 120) rows.push([e.id, 0, 0, 2]); return; }
      const remote = ["ENG", "MKT"].includes(e.dept) && R() < 0.07, lt = R() < e.late, inM = lt ? s0 + DB.settings.grace + 1 + Math.floor(R() * 55) : s0 - 25 + Math.floor(R() * 38), ot = e.ot && R() < 0.3, outM = ot ? s1 + 45 + Math.floor(R() * 140) : s1 - 5 + Math.floor(R() * 50);
      if (isToday && inM > nowMin) return; rows.push([e.id, inM, isToday && outM > nowMin ? 0 : outM, remote ? 4 : lt ? 1 : 0]); });
    DB.att[iso(d)] = rows; }
  // ঋণ / অগ্রিম
  DB.emps.filter(e => e.status !== "left" && e.type === "permanent").filter((e, i) => i % 13 === 4).slice(0, 8).forEach((e, i) => { const amt = [50000, 30000, 100000, 20000, 60000, 40000, 25000, 80000][i], inst = Math.round(amt / [10, 6, 20, 4, 12, 8, 5, 16][i]), m = 1 + (i % 4);
    DB.loans.push({ id: docNo("LN"), emp: e.id, amount: amt, inst, paid: inst * m, t: mon0(now(), -m - 1) + 10 * DAY, reason: [t("বাসা বদল", "House shifting"), t("চিকিৎসা", "Medical"), t("মোটরসাইকেল কেনা", "Motorbike purchase"), t("বাচ্চার স্কুল ভর্তি", "Child's school admission")][i % 4], status: "active", kind: amt <= 30000 ? "adv" : "loan" }); });
  // বেতন — সেপ্টেম্বর, অক্টোবর, নভেম্বর (পরিশোধিত)
  [-3, -2, -1].forEach(k => { const m0 = mon0(now(), k), mon = iso(m0).slice(0, 7), paidAt = mon0(now(), k + 1) + 4 * DAY + 15 * 36e5;
    const lines = DB.emps.filter(e => e.join < mon0(now(), k + 1) && (!e.leftAt || e.leftAt >= m0)).map(e => calcPay(e, mon));
    DB.runs.push({ id: docNo("PAY"), mon, kind: "salary", status: "paid", t: paidAt - 3 * DAY, paidAt, lines, by: "System" }); });
  // পারফরম্যান্স — Q3 সম্পূর্ণ, Q4 চলছে
  const KP = { ENG: [["কোড কোয়ালিটি", "Code quality"], ["সময়মতো delivery", "On-time delivery"], ["টিমওয়ার্ক", "Teamwork"]], SLS: [["টার্গেট অর্জন", "Target achieved"], ["নতুন ক্লায়েন্ট", "New clients"], ["রিপোর্টিং", "Reporting"]], SUP: [["গ্রাহক সন্তুষ্টি", "Customer satisfaction"], ["সমাধানের সময়", "Resolution time"], ["উপস্থিতি", "Attendance"]], X: [["কাজের মান", "Quality of work"], ["সময়মতো কাজ", "Timeliness"], ["টিমওয়ার্ক", "Teamwork"]] };
  DB.emps.filter(e => e.status !== "left" && now() - e.join > 120 * DAY).forEach(e => { const base = 2.6 + R() * 2.2, kp = (KP[e.dept] || KP.X).map(k => ({ bn: k[0], en: k[1], s: Math.max(1, Math.min(5, Math.round((base + (R() - 0.5)) * 2) / 2)) })), rt = Math.round(kp.reduce((a, k) => a + k.s, 0) / kp.length * 10) / 10;
    DB.reviews.push({ id: docNo("RV"), emp: e.id, cycle: "Q3 2026", kpis: kp, rating: rt, note: rt >= 4.3 ? t("চমৎকার কাজ, promotion-এর জন্য বিবেচনা", "Excellent — consider for promotion") : rt < 2.8 ? t("উন্নতি দরকার — PIP প্রস্তাব", "Needs improvement — suggest PIP") : "", by: e.mgr || D("HR").head, t: T - 60 * DAY, status: "done" });
    if (R() < 0.35) { const k2 = kp.map(k => ({ bn: k.bn, en: k.en, s: Math.max(1, Math.min(5, k.s + (R() < 0.5 ? 0.5 : 0))) })); DB.reviews.push({ id: docNo("RV"), emp: e.id, cycle: "Q4 2026", kpis: k2, rating: Math.round(k2.reduce((a, k) => a + k.s, 0) / k2.length * 10) / 10, note: "", by: e.mgr || D("HR").head, t: T - Math.floor(R() * 6) * DAY, status: "done" }); } });
  // নিয়োগ
  CAT.jobs.forEach(([dp, di, title, open, st], j) => { const id = docNo("JOB"); DB.jobs.push({ id, dept: dp, dg: di, title, open, status: st, t: T - (10 + j * 6) * DAY, close: T + (12 + j * 4) * DAY, sal: D(dp).desig[di][3] });
    const nC = 5 + Math.floor(R() * 6); for (let k = 0; k < nC; k++) { const g = R() < 0.35 ? "f" : "m", f = pick(g === "f" ? CAT.female : CAT.male), l = pick(CAT.last), r = R(), stage = r < 0.32 ? "applied" : r < 0.55 ? "screen" : r < 0.72 ? "interview" : r < 0.8 ? "offer" : r < 0.84 && st === "open" ? "hired" : "rejected";
      DB.cands.push({ id: docNo("CND"), job: id, bn: f[0] + " " + l[0], en: f[1] + " " + l[1], phone: "019" + String(30000000 + DB.cands.length * 71).slice(-8), src: pick(["LinkedIn", "Bdjobs (demo)", "Referral", "Facebook", "Website"]), exp: Math.floor(R() * 6), ask: Math.round(D(dp).desig[di][3] * (0.85 + R() * 0.35) / 1000) * 1000, score: stage === "applied" ? 0 : Math.round((2.5 + R() * 2.5) * 10) / 10, stage, t: T - Math.floor(R() * 25) * DAY, iv: stage === "interview" ? T + Math.floor(R() * 6) * DAY + (11 + Math.floor(R() * 5)) * 36e5 : 0 }); } });
  // Onboarding — গত ৬০ দিনে যোগ দিয়েছেন
  DB.emps.filter(e => T - e.join < 60 * DAY).forEach(e => { const d = (T - e.join) / DAY; DB.onb.push({ emp: e.id, list: { docs: d > 3 || R() < 0.5, email: d > 1, laptop: d > 2, idcard: d > 7, orient: d > 5, bank: d > 10, buddy: d > 2 && R() < 0.8, policy: d > 14 } }); });
  // কোম্পানির জিনিস
  const tagN = {}; const tag = k => k + "-" + String(tagN[k] = (tagN[k] || 100) + 1);
  DB.emps.filter(active).forEach(e => { const give = [["IDC"]]; if (["ENG", "MKT", "HR", "FIN", "OPS"].includes(e.dept) || D(e.dept).desig[e.dg][2] >= "G5") give.push(["LAP"]); if (e.dept === "ENG" && R() < 0.5) give.push(["MON"]); if (["SLS"].includes(e.dept) || e.id === D(e.dept).head) give.push(["PHN"], ["SIM"]); if (e.dept === "SUP") give.push(["HDS"]);
    give.forEach(([k]) => DB.assets.push({ id: tag(k), type: k, emp: e.id, t: Math.max(e.join, T - 900 * DAY), cond: R() < 0.9 ? "good" : "repair", serial: "SN" + Math.floor(1e6 + R() * 9e6) })); });
  ["LAP", "LAP", "LAP", "MON", "PHN", "HDS", "HDS", "IDC"].forEach(k => DB.assets.push({ id: tag(k), type: k, emp: "", t: T - 30 * DAY, cond: "good", serial: "SN" + Math.floor(1e6 + R() * 9e6) }));
  // নোটিশ
  [[1, "বিজয় দিবসে অফিস বন্ধ", "Office closed on Victory Day", "১৬ ডিসেম্বর (বুধবার) বিজয় দিবস উপলক্ষে অফিস বন্ধ থাকবে। জরুরি সাপোর্ট টিম রোস্টার অনুযায়ী কাজ করবে।", "The office will be closed on 16 December for Victory Day. The support team will follow the duty roster.", true],
   [3, "Q4 পারফরম্যান্স রিভিউ — ১৫ ডিসেম্বরের মধ্যে", "Q4 performance reviews due by 15 December", "সব ম্যানেজার নিজের টিমের Q4 রিভিউ ১৫ ডিসেম্বরের মধ্যে সফটওয়্যারে জমা দিন।", "All managers please submit Q4 reviews for their team in the software by 15 December.", true],
   [8, "শীতের বার্ষিক পিকনিক", "Annual winter picnic", "২০ ডিসেম্বর গাজীপুরে বার্ষিক পিকনিক। নাম দিতে HR-এ যোগাযোগ করুন। (demo)", "Annual picnic in Gazipur on 20 December. Register with HR. (demo)", false],
   [15, "নতুন ছুটির নীতিমালা", "Updated leave policy", "এখন থেকে অসুস্থতার ছুটি ২ দিনের বেশি হলে ডাক্তারের কাগজ জমা দিতে হবে।", "Sick leave longer than 2 days now needs a doctor's note.", false],
   [26, "অফিস টাইম — শীতকালীন সময়সূচি", "Office hours — winter schedule", "অফিস সময় সকাল ৯টা থেকে সন্ধ্যা ৬টা, ১৫ মিনিট grace।", "Office hours 9am to 6pm with a 15-minute grace period.", false]].forEach(([dd, bn, en, bb, be, pin]) => DB.notices.push({ id: docNo("NT"), t: T - dd * DAY + 11 * 36e5, bn, en, bbn: bb, ben: be, pin, aud: "all", by: D("HR").head }));
  // login user — HR ম্যানেজার, HR এক্সিকিউটিভ, ইঞ্জিনিয়ারিং ম্যানেজার, একজন কর্মী
  const hrm = E(D("HR").head), hre = DB.emps.find(e => e.dept === "HR" && e.id !== hrm.id && e.status !== "left"), engm = E(D("ENG").head), emp = DB.emps.find(e => e.dept === "ENG" && e.mgr === engm.id && e.status === "active" && e.type === "permanent");
  DB.users = [["u1", hrm, "admin"], ["u2", hre, "hr"], ["u3", engm, "mgr"], ["u4", emp, "emp"]].map(([id, e, role]) => ({ id, emp: e.id, name: e.bn, nameEn: e.en, role }));
  [[0.1, hre, "৩টা ছুটির আবেদন অনুমোদন করেছেন"], [0.4, hrm, "নভেম্বরের বেতন পরিশোধ করেছেন"], [1.2, hre, "নতুন কর্মীর onboarding শুরু"]].forEach(([dd, e, m]) => DB.activity.push({ t: now() - dd * DAY, user: e.bn, msg: m }));
  seedRemote();
  return DB;
}

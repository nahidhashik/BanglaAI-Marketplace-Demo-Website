// ---------- icons (line, 24px) ----------
const IC = {
  home: '<path d="M3 10.5 12 3l9 7.5"/><path d="M5 9.5V21h14V9.5"/><path d="M10 21v-6h4v6"/>',
  box: '<path d="M21 8 12 3 3 8v8l9 5 9-5z"/><path d="m3 8 9 5 9-5"/><path d="M12 13v8"/>',
  in: '<path d="M12 3v12"/><path d="m7 10 5 5 5-5"/><path d="M4 17v3h16v-3"/>',
  out: '<path d="M12 15V3"/><path d="m7 8 5-5 5 5"/><path d="M4 17v3h16v-3"/>',
  cart: '<circle cx="9" cy="20" r="1.3"/><circle cx="18" cy="20" r="1.3"/><path d="M2.5 3.5h2.6l2.4 11.5h11l2-8H6.3"/>',
  scale: '<path d="M12 3v18"/><path d="M7 21h10"/><path d="M5 7h14"/><path d="m5 7-3 7a3 3 0 0 0 6 0z"/><path d="m19 7-3 7a3 3 0 0 0 6 0z"/>',
  repeat: '<path d="m17 2 4 4-4 4"/><path d="M3 11V9a3 3 0 0 1 3-3h15"/><path d="m7 22-4-4 4-4"/><path d="M21 13v2a3 3 0 0 1-3 3H3"/>',
  clipboard: '<rect x="6" y="4" width="12" height="17" rx="2"/><path d="M9 4V3h6v1"/><path d="m9 13 2 2 4-4"/>',
  undo: '<path d="M9 14 4 9l5-5"/><path d="M4 9h11a5 5 0 0 1 0 10h-3"/>',
  receipt: '<path d="M5 3h14v18l-3-2-2 2-2-2-2 2-2-2-3 2z"/><path d="M9 8h6M9 12h6"/>',
  truck: '<path d="M3 6h11v10H3z"/><path d="M14 9h4l3 3v4h-7"/><circle cx="7" cy="18" r="2"/><circle cx="17" cy="18" r="2"/>',
  users: '<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20a6.5 6.5 0 0 1 13 0"/><path d="M16 4.5a3.5 3.5 0 0 1 0 7"/><path d="M18 14a6 6 0 0 1 3.5 6"/>',
  calendar: '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>',
  list: '<path d="M9 6h11M9 12h11M9 18h11"/><circle cx="4.5" cy="6" r="1"/><circle cx="4.5" cy="12" r="1"/><circle cx="4.5" cy="18" r="1"/>',
  barcode: '<path d="M4 5v14M7 5v14M10 5v14M14 5v14M16 5v14M20 5v14"/>',
  chart: '<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>',
  building: '<path d="M4 21V5l8-3v19"/><path d="M12 9l8 3v9"/><path d="M8 8h.01M8 12h.01M8 16h.01M16 15h.01M16 18h.01"/>',
  settings: '<circle cx="12" cy="12" r="3"/><path d="M12 2v3M12 19v3M4.9 4.9 7 7M17 17l2.1 2.1M2 12h3M19 12h3M4.9 19.1 7 17M17 7l2.1-2.1"/>',
  history: '<path d="M3 12a9 9 0 1 0 3-6.7L3 8"/><path d="M3 3v5h5"/><path d="M12 7v5l3 2"/>',
  search: '<circle cx="11" cy="11" r="7"/><path d="m20 20-4-4"/>',
  bell: '<path d="M6 8a6 6 0 0 1 12 0c0 7 3 9 3 9H3s3-2 3-9"/><path d="M10.3 21a1.9 1.9 0 0 0 3.4 0"/>',
  plus: '<path d="M12 5v14M5 12h14"/>',
  print: '<path d="M6 9V3h12v6"/><rect x="3" y="9" width="18" height="8" rx="2"/><path d="M6 14h12v7H6z"/>',
  alert: '<path d="M12 3 2 20h20z"/><path d="M12 9v5M12 17h.01"/>',
  trend: '<path d="m3 17 6-6 4 4 8-8"/><path d="M15 7h6v6"/>',
  fall: '<path d="m3 7 6 6 4-4 8 8"/><path d="M15 17h6v-6"/>',
  wallet: '<path d="M3 7a2 2 0 0 1 2-2h13v4"/><path d="M3 7v11a2 2 0 0 0 2 2h15V9H5a2 2 0 0 1-2-2z"/><circle cx="16" cy="14.5" r="1.2"/>',
  tag: '<path d="M3 12V4h8l10 10-8 8z"/><circle cx="7.5" cy="8.5" r="1.5"/>',
  clock: '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
  flame: '<path d="M12 3s5 4.5 5 10a5 5 0 0 1-10 0c0-3 2-4.5 2-4.5s0 2.5 2 3c0-4 1-6.5 1-8.5z"/>',
  archive: '<rect x="3" y="4" width="18" height="5" rx="1"/><path d="M5 9v11h14V9"/><path d="M10 13h4"/>',
  award: '<circle cx="12" cy="9" r="6"/><path d="m8.5 14-1.5 7 5-3 5 3-1.5-7"/>',
  ban: '<circle cx="12" cy="12" r="9"/><path d="m5.6 5.6 12.8 12.8"/>',
  moon: '<path d="M21 13A9 9 0 1 1 11 3a7 7 0 0 0 10 10z"/>',
  sun: '<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>',
  grid: '<rect x="3" y="3" width="7" height="7" rx="1.5"/><rect x="14" y="3" width="7" height="7" rx="1.5"/><rect x="3" y="14" width="7" height="7" rx="1.5"/><rect x="14" y="14" width="7" height="7" rx="1.5"/>',
  rows: '<path d="M3 6h18M3 12h18M3 18h18"/>',
  cash: '<rect x="2" y="6" width="20" height="12" rx="2"/><circle cx="12" cy="12" r="2.5"/><path d="M6 12h.01M18 12h.01"/>',
  book: '<path d="M4 4h11a3 3 0 0 1 3 3v13H7a3 3 0 0 1-3-3z"/><path d="M4 17a3 3 0 0 1 3-3h11"/>',
  star: '<path d="m12 3 2.8 5.7 6.2.9-4.5 4.4 1 6.2L12 17.3 6.5 20.2l1-6.2L3 9.6l6.2-.9z"/>',
  logout: '<path d="M9 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h4"/><path d="m16 17 5-5-5-5"/><path d="M21 12H9"/>',
  chat: '<path d="M21 12a8 8 0 0 1-11.6 7.1L4 20.5l1.4-5A8 8 0 1 1 21 12z"/>',
  eye: '<path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
  edit: '<path d="M4 20h4L20 8l-4-4L4 16z"/>',
  bot: '<rect x="4" y="8" width="16" height="12" rx="3"/><path d="M12 8V4M9 13v1M15 13v1"/>',
  save: '<path d="M5 3h11l3 3v15H5z"/><path d="M8 3v5h8"/><path d="M8 21v-7h8v7"/>',
  spark: '<path d="M12 3l1.8 5.2L19 10l-5.2 1.8L12 17l-1.8-5.2L5 10l5.2-1.8z"/>',
  check: '<path d="m5 12 5 5 9-10"/>',
  globe: '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/>',
  hourglass: '<path d="M6 3h12M6 21h12M7 3c0 5 10 5 10 9s-10 4-10 9M17 3c0 5-10 5-10 9"/>',
  pie: '<path d="M21 12A9 9 0 1 1 12 3v9z"/><path d="M15 3.5A9 9 0 0 1 20.5 9H15z"/>',
  target: '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.5"/>',
  megaphone: '<path d="M3 11v2a1 1 0 0 0 1 1h3l6 4V6L7 10H4a1 1 0 0 0-1 1z"/><path d="M16 9a4 4 0 0 1 0 6M19 6a8 8 0 0 1 0 12"/>',
  org: '<rect x="9" y="3" width="6" height="5" rx="1"/><rect x="3" y="16" width="6" height="5" rx="1"/><rect x="15" y="16" width="6" height="5" rx="1"/><path d="M12 8v4M6 16v-2h12v2"/>',
  briefcase: '<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M9 7V5a2 2 0 0 1 2-2h2a2 2 0 0 1 2 2v2M3 13h18"/>',
  idcard: '<rect x="3" y="5" width="18" height="14" rx="2"/><circle cx="9" cy="11" r="2.5"/><path d="M5.5 16.5a3.5 3.5 0 0 1 7 0M15 10h3M15 14h3"/>',
  laptop: '<rect x="4" y="5" width="16" height="11" rx="1.5"/><path d="M2 19h20"/>',
  crown: '<path d="m3 8 4.5 4L12 5l4.5 7L21 8l-2 11H5z"/>',
  monitor: '<rect x="3" y="4" width="18" height="12" rx="2"/><path d="M8 20h8M12 16v4"/>',
  whatsapp: '<path d="M3.5 20.5 5 16a8.5 8.5 0 1 1 3.2 3.1z"/><path d="M9 8.5c0 3.5 3 6.5 6.5 6.5l1.2-1.6-2-1-1 1a5 5 0 0 1-2.6-2.6l1-1-1-2z"/>',
  bag: '<path d="M5 8h14l-1 13H6z"/><path d="M9 8V6a3 3 0 0 1 6 0v2"/>',
  expense: '<rect x="2" y="6" width="20" height="12" rx="2"/><circle cx="12" cy="12" r="2.5"/><path d="M18 3l3 3-3 3M21 6h-5"/>',
  help: '<circle cx="12" cy="12" r="9"/><path d="M9.5 9.5a2.5 2.5 0 1 1 3.5 2.3c-.6.3-1 .9-1 1.6v.6M12 17h.01"/>',
  file: '<path d="M6 3h8l4 4v14H6z"/><path d="M14 3v4h4M9 12h6M9 16h6"/>',
  userplus: '<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20a6.5 6.5 0 0 1 13 0"/><path d="M19 8v6M16 11h6"/>',
  send: '<path d="m22 2-7 20-4-9-9-4z"/><path d="M22 2 11 13"/>',
  lock: '<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/>',
  phone: '<path d="M5 3h4l2 5-2.5 1.5a11 11 0 0 0 6 6L16 13l5 2v4a2 2 0 0 1-2 2A17 17 0 0 1 3 5a2 2 0 0 1 2-2"/>',
  pin: '<path d="M12 21s7-6.2 7-11.5A7 7 0 0 0 5 9.5C5 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
  package: '<path d="M21 8 12 3 3 8v8l9 5 9-5z"/><path d="m3 8 9 5 9-5M12 13v8M7.5 5.5l9 5"/>',
  x: '<path d="M6 6l12 12M18 6 6 18"/>',
  minus: '<path d="M5 12h14"/>',
  pause: '<path d="M8 5v14M16 5v14"/>',
  percent: '<path d="M19 5 5 19"/><circle cx="7" cy="7" r="2.5"/><circle cx="17" cy="17" r="2.5"/>',
  share: '<circle cx="18" cy="5" r="2.5"/><circle cx="6" cy="12" r="2.5"/><circle cx="18" cy="19" r="2.5"/><path d="m8.2 10.8 7.6-4.4M8.2 13.2l7.6 4.4"/>',
  gift: '<rect x="3" y="8" width="18" height="5" rx="1"/><path d="M5 13v8h14v-8M12 8v13M12 8S10.5 3 8 4s0 4 4 4c4 0 6.5-3 4-4s-4 4-4 4"/>',
  card: '<rect x="2" y="5" width="20" height="14" rx="2"/><path d="M2 10h20M6 15h4"/>',
  shield: '<path d="M12 3 4 6v6c0 5 3.5 8 8 9 4.5-1 8-4 8-9V6z"/><path d="m9 12 2 2 4-4"/>',
  video: '<rect x="2" y="6" width="14" height="12" rx="2"/><path d="m16 10 6-3v10l-6-3"/>',
  coins: '<ellipse cx="9" cy="7" rx="6" ry="3"/><path d="M3 7v5c0 1.7 2.7 3 6 3s6-1.3 6-3V7"/><path d="M15 11c3.3 0 6 1.3 6 3v4c0 1.7-2.7 3-6 3s-6-1.3-6-3"/>'
};
const I = (n, s) => `<svg class="i" width="${s || 18}" height="${s || 18}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${IC[n] || IC.box}</svg>`;
const EMAP = { "🏠": "home", "📦": "box", "📥": "in", "🛒": "cart", "⚖️": "scale", "🔁": "repeat", "📋": "clipboard", "↩️": "undo", "🧾": "receipt", "🚚": "truck", "👥": "users", "🗓️": "calendar", "📜": "list", "🏷️": "tag", "📊": "chart", "🏬": "building", "⚙️": "settings", "🕘": "history", "⚠️": "alert", "💹": "trend", "💰": "wallet", "💵": "cash", "📒": "book", "📉": "fall", "🔝": "star", "⛔": "ban", "⏳": "hourglass", "🔄": "repeat", "📅": "calendar", "⏱️": "clock", "🔥": "flame", "🐢": "clock", "🪦": "archive", "🥇": "award", "🥈": "award", "🥉": "award", "📈": "trend", "🚨": "alert", "🤖": "bot", "🖨️": "print", "✏️": "edit", "💬": "whatsapp", "💾": "save", "✨": "spark", "📤": "out", "🗂️": "list", "📏": "scale", "👤": "users", "🏪": "building", "⏰": "clock", "🔎": "search", "⬇": "in", "⬆": "out", "↺": "repeat", "＋": "plus", "🧪": "spark", "📝": "edit", "➕": "plus", "🚪": "logout", "🔔": "bell", "🔍": "search", "🙋": "userplus", "⏰": "clock", "📅": "calendar", "💰": "cash", "📈": "trend", "🎯": "target", "📢": "megaphone", "🎂": "gift", "🚪": "logout", "✅": "check", "🎤": "users", "🗂️": "org", "💼": "briefcase", "🪪": "idcard", "💻": "laptop", "🏆": "award", "🏖️": "calendar", "⏱️": "clock", "🛍️": "bag", "💸": "expense", "🖥️": "monitor", "❓": "help", "👑": "crown", "📄": "file", "📲": "send", "🔒": "lock", "📞": "phone", "📍": "pin", "🎁": "gift", "💳": "card", "🛡️": "shield", "🎬": "video", "🟢": "whatsapp", "🙋": "userplus", "⏸️": "pause", "📦️": "package", "❌": "x", "🗑️": "x" };
// logo: bar chart + arrow
const LOGO = `<svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="7" r="3.2"/><circle cx="5" cy="10" r="2.3"/><circle cx="19" cy="10" r="2.3"/><path d="M6.5 20a5.5 5.5 0 0 1 11 0M1.5 19a3.6 3.6 0 0 1 5.3-3.2M22.5 19a3.6 3.6 0 0 0-5.3-3.2"/></svg>`;
// বোতাম আর card-শিরোনামের শুরুর emoji → SVG icon
function iconize(root) {
  const rx = /^\s*(\p{Extended_Pictographic}️?|[＋⬇⬆↺↩]️?)\s*/u;
  $$(".btn, .card h2, .ch h2, .tabs button, .dbar .btn, .pa label.btn, .seg button", root || document).forEach(el => {
    const n = el.firstChild; if (!n || n.nodeType !== 3) return; const m = n.nodeValue.match(rx); if (!m) return; const k = EMAP[m[1]] || EMAP[m[1].replace("️", "")]; if (!k) return;
    n.nodeValue = n.nodeValue.slice(m[0].length); el.insertAdjacentHTML("afterbegin", el.matches("h2") ? `<span class="hi">${I(k, 18)}</span>` : I(k, 17));
  });
}
// ---------- extra charts ----------
function donut(rows, center) {
  const tot = rows.reduce((a, r) => a + r[1], 0) || 1, R = 70, C = 2 * Math.PI * R; let off = 0;
  const segs = rows.map(r => { const len = r[1] / tot * C, s = `<circle r="${R}" cx="90" cy="90" fill="none" stroke="${r[2]}" stroke-width="26" stroke-dasharray="${Math.max(0, len - 2).toFixed(2)} ${C.toFixed(2)}" stroke-dashoffset="${(-off).toFixed(2)}" transform="rotate(-90 90 90)"><title>${esc(r[0])}: ${TK(r[1])}</title></circle>`; off += len; return s; }).join("");
  return `<div class="donut"><svg viewBox="0 0 180 180" role="img" aria-label="${esc(center[1])}"><circle r="${R}" cx="90" cy="90" fill="none" stroke="var(--line2)" stroke-width="26"/>${segs}<text x="90" y="86" text-anchor="middle" class="dv">${center[0]}</text><text x="90" y="106" text-anchor="middle" class="dl">${esc(center[1])}</text></svg>
  <ul>${rows.map(r => `<li><i style="background:${r[2]}"></i><span>${esc(r[0])}</span><b>${N(Math.round(r[1] / tot * 100))}%</b></li>`).join("")}</ul></div>`;
}
function area2(a, b, opts) { // দুটো লাইন: বিক্রি আর কেনা
  opts = opts || {}; const w = 680, h = opts.h || 330, pl = 48, pb = 28, pt = 16, pr = 14, max = Math.max(1, ...a.map(p => p.v), ...(b || []).map(p => p.v)) * 1.12, n = a.length;
  const X = i => pl + (n < 2 ? 0 : i * (w - pl - pr) / (n - 1)), Y = v => pt + (h - pt - pb) * (1 - v / max);
  const smooth = pts => pts.map((p, i) => { if (!i) return `M${X(0)} ${Y(p.v)}`; const x0 = X(i - 1), y0 = Y(pts[i - 1].v), x1 = X(i), y1 = Y(p.v), cx = (x0 + x1) / 2; return `C${cx} ${y0} ${cx} ${y1} ${x1} ${y1}`; }).join(" ");
  let g = ""; for (let k = 0; k <= 4; k++) { const v = max * k / 4; g += `<line x1="${pl}" x2="${w - pr}" y1="${Y(v)}" y2="${Y(v)}" class="gl"/><text x="${pl - 8}" y="${Y(v) + 4}" text-anchor="end" class="ax">${!opts.raw && v >= 1000 ? N(Math.round(v / 1000)) + t("হা", "k") : N(Math.round(v))}</text>`; }
  const step = Math.max(1, Math.round(n / 7)); a.forEach((p, i) => { if ((i % step === 0 && n - 1 - i >= step * 0.6) || i === n - 1) g += `<text x="${X(i)}" y="${h - 7}" text-anchor="middle" class="ax">${esc(p.l)}</text>`; });
  b = b || []; const la = smooth(a), lb = b.length ? smooth(b) : "", last = a[n - 1];
  return `<svg viewBox="0 0 ${w} ${h}" class="chart" role="img" aria-label="${esc(opts.label || "")}"><defs><linearGradient id="gA" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#3B82F6" stop-opacity=".25"/><stop offset="1" stop-color="#3B82F6" stop-opacity="0"/></linearGradient><linearGradient id="gS" x1="0" x2="1"><stop offset="0" stop-color="#2563EB"/><stop offset="1" stop-color="#3B82F6"/></linearGradient></defs>${g}
  <path d="${la} L${X(n - 1)} ${Y(0)} L${X(0)} ${Y(0)}Z" fill="url(#gA)"/>${lb ? `<path d="${lb}" fill="none" stroke="#14B8A6" stroke-width="2.6"/>` : ""}<path d="${la}" fill="none" stroke="url(#gS)" stroke-width="3.2" stroke-linecap="round"/>
  ${a.map((p, i) => `<circle cx="${X(i)}" cy="${Y(p.v)}" r="${n > 31 ? 0 : 3.4}" fill="var(--card)" stroke="#2563EB" stroke-width="2"><title>${esc(p.l)}: ${opts.raw ? N(p.v) : TK(p.v)}</title></circle>`).join("")}
  ${last ? `<g transform="translate(${Math.min(X(n - 1) - 50, w - 104)},${Math.max(Y(last.v) - 40, 2)})"><rect width="100" height="28" rx="9" fill="#1D4ED8"/><text x="50" y="18.5" text-anchor="middle" fill="#fff" font-size="12.5" font-weight="700">${opts.raw ? N(last.v) : TK(last.v)}</text></g>` : ""}</svg>`;
}
const vbars = (rows) => { const mx = Math.max(1, ...rows.map(r => r[1])); return `<div class="vb">${rows.map(r => `<div class="vbc"><span class="vbv">${r[1] >= 1000 ? N(Math.round(r[1] / 1000)) + t("হা", "k") : N(r[1])}</span><i style="height:${Math.max(4, r[1] / mx * 100).toFixed(1)}%"></i><small>${esc(r[0])}</small></div>`).join("")}</div>`; };
const ring = (pct, c) => `<svg class="ring" viewBox="0 0 44 44" aria-hidden="true"><circle cx="22" cy="22" r="18" fill="none" stroke="var(--line2)" stroke-width="5"/><circle cx="22" cy="22" r="18" fill="none" stroke="${c}" stroke-width="5" stroke-linecap="round" stroke-dasharray="${(113 * Math.min(1, pct / 100)).toFixed(1)} 113" transform="rotate(-90 22 22)"/></svg>`;
// theme
const THEME = () => localStorage.getItem("kormi-theme") || "light";
const applyTheme = () => document.documentElement.classList.toggle("dark", THEME() === "dark");
applyTheme();

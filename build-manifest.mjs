#!/usr/bin/env node
/**
 * build-manifest.mjs
 * Scans the repo for demo folders (any top-level dir with an index.html) and
 * writes manifest.json at the repo root. The BanglaAI marketplace fetches this
 * file live from https://demos.banglaai.io/manifest.json and renders one card
 * per entry — so pushing a new demo folder makes it appear with no DB change.
 *
 * FULLY AUTO: a brand-new folder needs zero config. Its card is built from the
 * folder itself (title from <title>, thumbnail from og.jpg, type/price by rule).
 * Optional folder-name prefixes set the type:
 *    biz-<name>   -> business   (price 8000)
 *    ecom-<name>  -> ecommerce  (price 25000)
 *    (no prefix)  -> landing    (price 4000)
 * Software projects live one level down in software/<name>/ (scanned too, url software/<name>/).
 * OVERRIDES below pin the original 17 demos to their curated title/type/price;
 * any folder not in OVERRIDES is handled automatically by the rules above.
 */
import { readFileSync, writeFileSync, readdirSync, statSync, existsSync } from 'node:fs'
import { join, dirname } from 'node:path'
import { fileURLToPath } from 'node:url'

const ROOT = dirname(fileURLToPath(import.meta.url))

// ---- pricing + labels by type ---------------------------------------------
// two promises shown on every card
const COMMON_FEATURES = ['২৪/৭ কাস্টমার সার্ভিস', '৭২ ঘণ্টায় ডেলিভারি']

const TYPE = {
  landing:   { price: 8500,  tag: 'ল্যান্ডিং পেজ', icon: '🚀',
    desc: 'ব্যবসার জন্য হাই-কনভার্টিং ল্যান্ডিং পেজ।',
    features: ['১ পেজ, দ্রুত লোড', 'লিড / অর্ডার ফর্ম', 'মোবাইল অপটিমাইজড', 'আপনার ব্র্যান্ডে কাস্টমাইজ'] },
  business:  { price: 10000, tag: 'বিজনেস',        icon: '🏢',
    desc: 'মাল্টি-পেজ ফুল বিজনেস ওয়েবসাইট + Admin প্যানেল।',
    features: ['অনেক পেজ (হোম, সেবা, যোগাযোগ…)', 'বাংলা/English টগল', 'Admin প্যানেল', 'মোবাইল অপটিমাইজড'] },
  ecommerce: { price: 15000, tag: 'ই-কমার্স',      icon: '🛒',
    desc: 'ফুল অনলাইন শপ — কার্ট, চেকআউট, অর্ডার ট্র্যাক + Admin।',
    features: ['প্রোডাক্ট + কার্ট + চেকআউট', 'COD / bKash / Nagad', 'অর্ডার ট্র্যাক + Admin প্যানেল', 'বাংলা/English'] },
}

// Folders to skip (not demos)
const SKIP = new Set(['.git', '.github', 'node_modules', 'dist', 'tools', 'templates', 'docs', 'img', 'software'])

// ---- curated overrides for the original demos ------------------------------
// name -> { type, title?, icon?, old_price? }  (price comes from type unless set)
const OVERRIDES = {
  'nexora-agency':       { type: 'landing', title: 'Nexora — ডিজিটাল এজেন্সি', icon: '🚀' },
  'fixflow-plumbing':    { type: 'landing', title: 'FixFlow — হোম সার্ভিস', icon: '🔧' },
  'tripnest-travel':     { type: 'landing', title: 'TripNest — ট্রাভেল এজেন্সি', icon: '✈️' },
  'brightnest-cleaning': { type: 'landing', title: 'BrightNest — ক্লিনিং সার্ভিস', icon: '🧹' },
  'arogya-clinic':       { type: 'landing', title: 'আরোগ্য — ডাক্তার/ক্লিনিক', icon: '🩺' },
  'labonno-beauty':      { type: 'landing', title: 'লাবণ্য — বিউটি পার্লার', icon: '💄' },
  'modhubon-fcommerce':  { type: 'landing', title: 'মধুবন — F-commerce অর্ডার পেজ', icon: '🍯' },
  'claude-masterclass':  { type: 'landing', title: 'Claude মাস্টারক্লাস — কোর্স', icon: '🎓' },
  'rydora-car-rental':   { type: 'landing', title: 'Rydora — কার রেন্টাল', icon: '🚗' },
  'reelora-streaming':   { type: 'landing', title: 'Reelora — স্ট্রিমিং', icon: '🎞️' },
  'haventa-real-estate': { type: 'landing', title: 'Haventa — রিয়েল এস্টেট', icon: '🏠' },
  'prosar-consulting':   { type: 'business', title: 'Prosar — কনসাল্টিং (২৩ পেজ)', icon: '🏢', old_price: 14000,
    description: 'ফুল বিজনেস ওয়েবসাইট — Growth Calculator, ক্যালেন্ডার বুকিং, কেস স্টাডি + Admin।',
    features: ['২৩ পেজ, মাল্টি-পেজ', 'Growth Calculator + বুকিং', 'কেস স্টাডি + ইনসাইটস', 'বাংলা/English + Admin প্যানেল'] },
  'sarathi-consulting':  { type: 'business', title: 'Sarathi — অ্যাডভাইজরি (১৭ পেজ)', icon: '🏢', old_price: 14000,
    description: 'কনসাল্টিং বিজনেস ওয়েবসাইট — ৬টা সেবার পেজ, প্রাইসিং, FAQ + Admin।',
    features: ['১৭ পেজ, মাল্টি-পেজ', '৬টা সেবার আলাদা পেজ', 'প্রাইসিং + FAQ', 'বাংলা/English + Admin প্যানেল'] },
  'udyog-business-os': { type: 'business', title: 'উদ্যোগ — Business OS (POS + WhatsApp + হিসাব)', icon: '📈', old_price: 50000,
    description: 'ছোট ব্যবসার সব-এক software — POS billing, WhatsApp অর্ডার board, স্টক, digital invoice ও বাকি, খরচ আর আসল লাভ, subscription upgrade।',
    features: ['POS billing + receipt', 'WhatsApp অর্ডার: কনফার্ম → ডেলিভারি', 'Invoice, বাকি আদায়, খরচ', 'আসল লাভ-ক্ষতি + Pro plan'] },
  'mojud-inventory':  { type: 'business', title: 'মজুদ — Stock & Inventory Management Software', icon: '📦', old_price: 45000,
    description: 'পণ্য, গুদাম, batch-মেয়াদ (FEFO), Stock In/Out, POS invoice, transfer, physical count, PO, barcode আর report — এক software-এ।',
    features: ['৩ গুদাম, FEFO batch ও মেয়াদ', 'POS বিক্রি, GRN, transfer, count', 'PO + নিজে থেকে reorder পরামর্শ', 'ABC, dead stock, turnover, লাভ report'] },
  'kormi-hr':  { type: 'business', title: 'কর্মী — HR Management Software', icon: '👥', old_price: 60000,
    description: 'অফিসের পুরো HR এক software-এ — কর্মীর profile, হাজিরা ও দেরি, ছুটি অনুমোদন, বাংলাদেশি বেতন (PF, আয়কর) ও payslip, নিয়োগ, রিভিউ, চিঠি আর রিপোর্ট।',
    features: ['হাজিরা, দেরি, OT + মাসিক রেজিস্টার', 'ছুটি আবেদন → অনুমোদন → ব্যালান্স', 'বেতন, PF, আয়কর, payslip, ব্যাংক CSV', 'বাসা থেকে কাজ: GPS + selfie + presence check', 'নিয়োগ, রিভিউ, চিঠি, খরচ ফেরত'] },
  'classghor-learning':  { type: 'business', title: 'ক্লাসঘর — রেকর্ড করা ভিডিও ক্লাস + ebook (৩৯ পেজ)', icon: '🎬', old_price: 25000,
    description: 'ভিডিও লার্নিং website — প্রতিটা ভিডিওর সাথে ebook PDF আর learning guideline, নোট, quiz, ফ্রি/Pro subscription + Admin থেকে ভিডিও upload।',
    features: ['৩৯ পেজ, ৬ কোর্স, ১৮ ভিডিও', 'ভিডিও + ebook + গাইডলাইন', 'নোট, quiz, progress, certificate', 'Admin-এ ভিডিও upload + subscription হিসাব'] },
  'nokshighor-fcommerce': { type: 'ecommerce', title: 'নকশিঘর — বৈশাখী F-commerce দোকান (২৭ পেজ)', icon: '🪷', old_price: 20000,
    description: 'দেশি পোশাক আর হস্তশিল্পের Facebook shop — Follow Us Instagram grid, পহেলা বৈশাখ countdown, কোড + Messenger অর্ডার, অগ্রিম + COD + Admin।',
    features: ['২৭ পেজ, ফুল শপ', 'Hero + tile + রঙিন banner', 'কোড + Messenger/WhatsApp অর্ডার', 'ঝুঁকিপূর্ণ গ্রাহক + সাইজ স্টক Admin'] },
  'rongila-fcommerce':   { type: 'ecommerce', title: 'রঙিলা — F-commerce পোশাকের দোকান (২৭ পেজ)', icon: '👗', old_price: 20000,
    description: 'Facebook-based শপ — পণ্যের কোড, Messenger/WhatsApp অর্ডার, ঈদ অফার + কম্বো, অগ্রিম চার্জ + COD, courier tracking + Admin।',
    features: ['২৭ পেজ, ফুল শপ', 'কোড + Messenger/WhatsApp অর্ডার', 'অগ্রিম + COD, courier tracking', 'ঝুঁকিপূর্ণ গ্রাহক + সাইজ স্টক Admin'] },
  'auren-leather':       { type: 'ecommerce', title: 'AUREN — প্রিমিয়াম চামড়ার ব্যাগ ও জুতা (২৯ পেজ)', icon: '👞', old_price: 20000,
    description: 'ফুল e-commerce — ব্যাগ + জুতা (সাইজ), Bespoke অর্ডার ফর্ম, Journal, cart/checkout + কুপন + Admin।',
    features: ['২৯ পেজ, ফুল শপ', 'ব্যাগ + জুতা, সাইজ ভ্যারিয়েন্ট', 'Bespoke অর্ডার → Admin', 'বাংলা/English + Admin প্যানেল'] },
  'kaaru-leather':       { type: 'ecommerce', title: 'Kaaru — লাক্সারি চামড়ার ব্যাগ (২৬ পেজ)', icon: '🛍️', old_price: 20000,
    description: 'ফুল e-commerce — ১২ প্রোডাক্ট (রং+মাপ), cart/wishlist/checkout, কুপন + Admin v3।',
    features: ['২৬ পেজ, ফুল শপ', '১২ প্রোডাক্ট + ভ্যারিয়েন্ট', 'cart/wishlist/checkout + কুপন', 'বাংলা/English + Admin প্যানেল'] },
  'mrinmoy-crockery':    { type: 'ecommerce', title: 'Mrinmoy — ক্রোকারিজ শপ (২৫ পেজ)', icon: '🍽️', old_price: 20000,
    description: 'ফুল e-commerce — ফিল্টার/সর্ট/সার্চ, এলাকা ডেলিভারি, COD/bKash/Nagad + Admin।',
    features: ['২৫ পেজ, ফুল শপ', 'ফিল্টার/সর্ট/সার্চ', 'এলাকা ডেলিভারি + COD/bKash/Nagad', 'বাংলা/English + Admin প্যানেল'] },
  'bitebari-restaurant': { type: 'ecommerce', title: 'BiteBari — রেস্টুরেন্ট (কার্ট+COD)', icon: '🍔', old_price: 20000,
    description: 'রেস্টুরেন্ট/ফাস্ট-ফুড — মেনু, কার্ট, COD, টেবিল রিজার্ভেশন + Admin।',
    features: ['মেনু + কার্ট', 'COD চেকআউট', 'টেবিল রিজার্ভেশন', 'বাংলা + Admin প্যানেল'] },
  'toastiwala-sandwich': { type: 'ecommerce', title: 'Toastiwala — স্যান্ডউইচ ক্যাফে', icon: '🥪', old_price: 20000,
    description: 'স্যান্ডউইচ ক্যাফে — স্যান্ডউইচ বিল্ডার, WhatsApp অর্ডার, কাউন্টডাউন + Admin।',
    features: ['স্যান্ডউইচ বিল্ডার', 'WhatsApp অর্ডার', 'কাউন্টডাউন অফার', 'বাংলা + Admin প্যানেল'] },
}

// ---- helpers ---------------------------------------------------------------
// folder "nexora-agency" -> "Nexora Agency"
const prettify = (name) =>
  name.replace(/^(biz|ecom)-/, '')
      .split('-')
      .map((w) => w.charAt(0).toUpperCase() + w.slice(1))
      .join(' ')

// pull the brand part of <title> (text before — or | or ·); fall back to prettified name
function titleFromHtml(html, name) {
  const m = html.match(/<title>([^<]*)<\/title>/i)
  if (!m) return prettify(name)
  let t = m[1].replace(/&amp;/g, '&').replace(/&mdash;/g, '—').trim()
  // keep just the brand before a separator so cards stay short
  t = t.split(/[—|·–\-]/)[0].trim()
  return t || prettify(name)
}

function typeFromName(name) {
  if (name.startsWith('ecom-')) return 'ecommerce'
  if (name.startsWith('biz-')) return 'business'
  return 'landing'
}

// ---- scan ------------------------------------------------------------------
const entries = readdirSync(ROOT)
  .filter((n) => !n.startsWith('.') && !SKIP.has(n))
  .filter((n) => {
    try { return statSync(join(ROOT, n)).isDirectory() && existsSync(join(ROOT, n, 'index.html')) }
    catch { return false }
  })
  .sort()

// software/<name>/ — software projects (inventory, POS…) kept in their own folder
const isDemo = (p) => { try { return statSync(p).isDirectory() && existsSync(join(p, 'index.html')) } catch { return false } }
const SW = existsSync(join(ROOT, 'software'))
  ? readdirSync(join(ROOT, 'software')).filter((n) => !n.startsWith('.') && isDemo(join(ROOT, 'software', n))).sort()
  : []
const paths = [...entries.map((n) => [n, n]), ...SW.map((n) => [n, `software/${n}`])]

const demos = paths.map(([name, path]) => {
  const ov = OVERRIDES[name] || {}
  const type = ov.type || typeFromName(name)
  const t = TYPE[type] || TYPE.landing
  let title = ov.title
  if (!title) {
    try { title = titleFromHtml(readFileSync(join(ROOT, path, 'index.html'), 'utf8'), name) }
    catch { title = prettify(name) }
  }
  // prefer a clean homepage screenshot (preview.jpg) over the marketing og.jpg
  const hasPreview = existsSync(join(ROOT, path, 'preview.jpg'))
  const hasOg = existsSync(join(ROOT, path, 'og.jpg'))
  const thumbFile = hasPreview ? 'preview.jpg' : hasOg ? 'og.jpg' : null
  return {
    name,
    title,
    type,
    price: t.price,
    old_price: ov.old_price ?? null,
    tag: t.tag,
    icon: ov.icon || t.icon,
    description: ov.description || t.desc,
    features: [...(ov.features || t.features), ...COMMON_FEATURES],
    thumbnail: thumbFile ? `https://demos.banglaai.io/${path}/${thumbFile}` : null,
    url: `https://demos.banglaai.io/${path}/`,
    folder: path.startsWith('software/') ? 'software' : 'root',
  }
})

const manifest = {
  generated_at: new Date().toISOString(),
  count: demos.length,
  demos,
}

writeFileSync(join(ROOT, 'manifest.json'), JSON.stringify(manifest, null, 2) + '\n')
console.log(`manifest.json written: ${demos.length} demos`)

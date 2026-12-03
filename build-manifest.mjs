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
 * OVERRIDES below pin the original 17 demos to their curated title/type/price;
 * any folder not in OVERRIDES is handled automatically by the rules above.
 */
import { readFileSync, writeFileSync, readdirSync, statSync, existsSync } from 'node:fs'
import { join, dirname } from 'node:path'
import { fileURLToPath } from 'node:url'

const ROOT = dirname(fileURLToPath(import.meta.url))

// ---- pricing + labels by type ---------------------------------------------
const TYPE = {
  landing:   { price: 4000,  tag: 'ল্যান্ডিং পেজ', icon: '🚀' },
  business:  { price: 8000,  tag: 'বিজনেস',        icon: '🏢' },
  ecommerce: { price: 25000, tag: 'ই-কমার্স',      icon: '🛒' },
}

// Folders to skip (not demos)
const SKIP = new Set(['.git', '.github', 'node_modules', 'dist', 'tools', 'templates', 'docs', 'img'])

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
  'prosar-consulting':   { type: 'business', title: 'Prosar — কনসাল্টিং (২৩ পেজ)', icon: '🏢', old_price: 15000 },
  'sarathi-consulting':  { type: 'business', title: 'Sarathi — অ্যাডভাইজরি (১৭ পেজ)', icon: '🏢', old_price: 15000 },
  'kaaru-leather':       { type: 'ecommerce', title: 'Kaaru — লাক্সারি চামড়ার ব্যাগ (২৬ পেজ)', icon: '🛍️', old_price: 40000 },
  'mrinmoy-crockery':    { type: 'ecommerce', title: 'Mrinmoy — ক্রোকারিজ শপ (২৫ পেজ)', icon: '🍽️', old_price: 40000 },
  'bitebari-restaurant': { type: 'ecommerce', title: 'BiteBari — রেস্টুরেন্ট (কার্ট+COD)', icon: '🍔', old_price: 40000 },
  'toastiwala-sandwich': { type: 'ecommerce', title: 'Toastiwala — স্যান্ডউইচ ক্যাফে', icon: '🥪', old_price: 40000 },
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

const demos = entries.map((name) => {
  const ov = OVERRIDES[name] || {}
  const type = ov.type || typeFromName(name)
  const t = TYPE[type] || TYPE.landing
  let title = ov.title
  if (!title) {
    try { title = titleFromHtml(readFileSync(join(ROOT, name, 'index.html'), 'utf8'), name) }
    catch { title = prettify(name) }
  }
  // prefer a clean homepage screenshot (preview.jpg) over the marketing og.jpg
  const hasPreview = existsSync(join(ROOT, name, 'preview.jpg'))
  const hasOg = existsSync(join(ROOT, name, 'og.jpg'))
  const thumbFile = hasPreview ? 'preview.jpg' : hasOg ? 'og.jpg' : null
  return {
    name,
    title,
    type,
    price: t.price,
    old_price: ov.old_price ?? null,
    tag: t.tag,
    icon: ov.icon || t.icon,
    thumbnail: thumbFile ? `https://demos.banglaai.io/${name}/${thumbFile}` : null,
    url: `https://demos.banglaai.io/${name}/`,
  }
})

const manifest = {
  generated_at: new Date().toISOString(),
  count: demos.length,
  demos,
}

writeFileSync(join(ROOT, 'manifest.json'), JSON.stringify(manifest, null, 2) + '\n')
console.log(`manifest.json written: ${demos.length} demos`)

# admin_setup — ১১টা single-page demo-তে Admin panel v3 যোগ করার script (2026-12-02)
- `specs.py` (+ `gen.py`): প্রতিটা demo-র `admin.config.js` বানায় — section, status, demo seed (কিছু ফিরে আসা গ্রাহকসহ), finance (retail / invoice), chart, stock।
  চালান repo root থেকে: `python3 tools/admin_setup/specs.py` → তারপর `python3 tools/build_admin.py`।
- `wire.py`: site-এর form submit-এ `adminSave(...)`, ধন্যবাদ popup-এ "🔐 Admin panel-এ দেখুন" link আর footer-এ Admin link বসায় (একবারই; আবার চালালে skip)।
- `e2e.py`: প্রতিটা site-এ form পূরণ → submit → localStorage record → admin-এ "আপনার" badge + গ্রাহক page যাচাই।
- `resp.py`: সব admin-এর সব page × ৪ width overflow check।

/* BanglaAI demo visit tracker — bumps this demo's visit count once per page load.
   The demo's slug is its folder name (from the URL path). Fire-and-forget. */
(function () {
  try {
    var SB = 'https://cxaeqetsttypziqnngst.supabase.co';
    var KEY = 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6ImN4YWVxZXRzdHR5cHppcW5uZ3N0Iiwicm9sZSI6ImFub24iLCJpYXQiOjE3OTUyNTMxMjksImV4cCI6MjExMDgyOTEyOX0.EH85YmSwf59mH7W9MPcrWIWBeK9CnP2H_SZ8OPGjGZ4';
    // slug = first path segment, e.g. /arogya-clinic/ -> arogya-clinic
    var seg = location.pathname.split('/').filter(Boolean);
    var slug = seg.length ? seg[0] : '';
    if (!slug) return;
    // de-dupe within a short window per browser so a refresh doesn't spam
    var k = 'baai_v_' + slug;
    try {
      var last = +(localStorage.getItem(k) || 0);
      if (Date.now() - last < 6 * 60 * 60 * 1000) return; // once per 6h per browser
      localStorage.setItem(k, Date.now());
    } catch (e) { /* ignore storage errors, still count */ }
    fetch(SB + '/rest/v1/rpc/bump_demo_visit', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json', 'apikey': KEY, 'Authorization': 'Bearer ' + KEY },
      body: JSON.stringify({ p_slug: slug }),
      keepalive: true,
    }).catch(function () {});
  } catch (e) { /* never break the demo */ }
})();

// ---------- start (সবার শেষে) ----------
load(); S.user = DB.users.find(u => u.id === localStorage.getItem(SKEY)) || null;
if (S.user) start(); else login();

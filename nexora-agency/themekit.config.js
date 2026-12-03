// ThemeKit config — Nexora Agency (প্রায় কালো page + উজ্জ্বল হাইলাইট)
window.THEMEKIT = {
  demo: "Nexora Agency",
  brand: { names: ["Nexora"] },
  presets: [
    { name: "আসল", base: true, sw: ["#0E0F0C", "#C6F432"] },
    { name: "স্কাই", brand: "#0B1220", accent: "#38BDF8" },
    { name: "বেগুনি", brand: "#120B1F", accent: "#C084FC" },
    { name: "কমলা", brand: "#0F0D0A", accent: "#FB923C" },
    { name: "গোলাপি", brand: "#140A10", accent: "#F472B6" },
    { name: "সোনালি", brand: "#0F0E0A", accent: "#FACC15" }
  ],
  custom: true,
  map: (b, a, U) => { const dark = U.shade(b, 6, 25), lime = U.readable(a, dark, 4.8); return {
    "--dark": dark, "--dark2": U.shade(b, 10, 20), "--dark3": U.shade(b, 13, 18),
    "--lime": lime, "--lime2": U.light(lime, 45), "--lime-text": U.readable(a, "#F5F6F1", 4.8), "--on-lime": U.textOn(lime)
  }; }
};

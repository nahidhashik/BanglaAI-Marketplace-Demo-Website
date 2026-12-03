// ThemeKit config — Claude মাস্টারক্লাস (dark page)
window.THEMEKIT = {
  demo: "Claude মাস্টারক্লাস",
  brand: { names: ["BanglaAI"] },
  presets: [
    { name: "আসল", base: true, sw: ["#0A1228", "#F97316"] },
    { name: "বেগুনি", brand: "#1A1033", accent: "#F472B6" },
    { name: "সবুজ", brand: "#0B2A22", accent: "#F5B841" },
    { name: "মেরুন", brand: "#2A0E14", accent: "#FB923C" },
    { name: "টিল", brand: "#062A2E", accent: "#FACC15" },
    { name: "কালো", brand: "#151515", accent: "#F97316" }
  ],
  custom: true,
  map: (b, a, U) => ({
    "--bg": U.shade(b, 9, 65), "--card": U.shade(b, 15, 55), "--card2": U.shade(b, 22, 60),
    "--muted": U.shade(b, 82, 35), "--soft": U.shade(b, 86, 40), "--dim": U.shade(b, 70, 35),
    "--orange": a, "--orange2": U.light(a, 80), "--peach": U.light(a, 55), "--orange-ink": U.textOn(a)
  })
};

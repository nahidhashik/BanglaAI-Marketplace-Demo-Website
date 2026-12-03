// ThemeKit config — TripNest Travel
window.THEMEKIT = {
  demo: "TripNest Travel",
  brand: { names: ["TripNest"] },
  presets: [
    { name: "আসল", base: true, sw: ["#2A1446", "#FF6B4A"] },
    { name: "সমুদ্র", brand: "#0B2A4A", accent: "#FF7A45" },
    { name: "বন", brand: "#0F3324", accent: "#F2994A" },
    { name: "মেরুন", brand: "#3A0F1E", accent: "#F76B8A" },
    { name: "টিল", brand: "#073B3A", accent: "#FF8C42" },
    { name: "কালো", brand: "#151515", accent: "#E85D3A" }
  ],
  custom: true,
  map: (b, a, U) => ({
    "--plum": U.shade(b, 18, 60), "--plum2": U.shade(b, 30, 50),
    "--coral": U.readable(a, "#FFFFFF", 4.8), "--coral2": U.light(a, 78),
    "--sand": U.shade(a, 96, 90), "--sand2": U.shade(a, 90, 90), "--line": U.shade(b, 93, 30)
  })
};

// ThemeKit config — আরোগ্য ক্লিনিক
window.THEMEKIT = {
  demo: "আরোগ্য ক্লিনিক",
  brand: { names: ["আরোগ্য"] },
  presets: [
    { name: "আসল", base: true, sw: ["#0F1F5C", "#FF6A55"] },
    { name: "সবুজ", brand: "#0B3D2E", accent: "#F59E0B" },
    { name: "টিল", brand: "#0B3A47", accent: "#FF7F50" },
    { name: "বেগুনি", brand: "#2A1458", accent: "#F472B6" },
    { name: "মেরুন", brand: "#4A1024", accent: "#F59E0B" },
    { name: "সমুদ্র", brand: "#0B2E4F", accent: "#10B981" }
  ],
  custom: true,
  map: (b, a, U) => ({
    "--navy": U.shade(b, 21, 70), "--navy2": U.shade(b, 30, 65),
    "--blue": U.readable(U.shade(b, 52, 80), "#FFFFFF", 4.6),
    "--sky": U.shade(b, 97, 90), "--sky2": U.shade(b, 92, 90), "--line": U.shade(b, 93, 50),
    "--coral": U.readable(a, "#FFFFFF", 5.3), "--coral2": U.light(a, 85)
  })
};

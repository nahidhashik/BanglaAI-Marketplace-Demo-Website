// ThemeKit config — Reelora Streaming (dark; poster ছবি বদলায় না)
window.THEMEKIT = {
  demo: "Reelora Streaming",
  brand: { names: ["Reelora", "REELORA"] },
  presets: [
    { name: "আসল", base: true, sw: ["#08070D", "#FF2E88"] },
    { name: "নীল", brand: "#05080F", accent: "#3B82F6" },
    { name: "লাল", brand: "#0D0606", accent: "#EF4444" },
    { name: "সবুজ", brand: "#050C08", accent: "#22C55E" },
    { name: "সোনালি", brand: "#0C0A05", accent: "#F59E0B" },
    { name: "সায়ান", brand: "#040C0E", accent: "#06B6D4" }
  ],
  custom: true,
  map: (b, a, U) => ({
    "--bg": U.shade(b, 4, 40), "--bg2": U.shade(b, 8, 35), "--bg3": U.shade(b, 12, 30),
    "--mag": U.readable(a, U.shade(b, 4, 40), 4.8), "--vio": U.shade(b, 48, 70),
    "--mag-deep": U.readable(a, "#FFFFFF", 4.8), "--on-mag-deep": "#FFFFFF"
  })
};

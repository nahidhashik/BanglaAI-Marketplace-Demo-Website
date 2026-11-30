// ThemeKit config — Rydora Car Rental
window.THEMEKIT = {
  demo: "Rydora Car Rental",
  brand: { names: ["Rydora"] },
  presets: [
    { name: "আসল", base: true, sw: ["#111318", "#E11D48"] },
    { name: "নীল", brand: "#0F1623", accent: "#2563EB" },
    { name: "সবুজ", brand: "#0F1712", accent: "#16A34A" },
    { name: "কমলা", brand: "#16120F", accent: "#EA580C" },
    { name: "বেগুনি", brand: "#130F1A", accent: "#7C3AED" },
    { name: "টিল", brand: "#0D1716", accent: "#0D9488" }
  ],
  custom: true,
  map: (b, a, U) => {
    const red = U.readable(a, "#F6F6F9", 4.8);
    return { "--ink": U.shade(b, 8, 25), "--ink2": U.shade(b, 12, 25), "--red": red, "--red2": U.light(a, 85), "--rose": U.shade(a, 95, 90) };
  }
};

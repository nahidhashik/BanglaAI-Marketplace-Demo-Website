// ThemeKit config — Haventa Real Estate
window.THEMEKIT = {
  demo: "Haventa Real Estate",
  brand: { names: ["Haventa Builders", "Haventa", "HAVENTA"] },
  presets: [
    { name: "আসল", base: true, sw: ["#1F4D3A", "#E0784E"] },
    { name: "নীল", brand: "#1E3A5F", accent: "#E0A04E" },
    { name: "মেরুন", brand: "#4A1F2A", accent: "#D4A15A" },
    { name: "চারকোল", brand: "#2B2F33", accent: "#C9824E" },
    { name: "টিল", brand: "#164A4F", accent: "#E07A5F" },
    { name: "বেগুনি", brand: "#3B2A5A", accent: "#E0904E" }
  ],
  custom: true,
  map: (b, a, U) => {
    const cream = U.shade(a, 97, 60);
    return {
      "--green": U.shade(b, 22, 50), "--green2": U.shade(b, 30, 45), "--mint": U.shade(b, 92, 30),
      "--cream": cream, "--terra": U.readable(a, cream, 4.8), "--terra2": U.light(a, 70)
    };
  }
};

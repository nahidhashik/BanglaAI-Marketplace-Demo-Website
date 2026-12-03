// ThemeKit config — মধুবন। ছবিগুলো সোনালি মধুর, তাই preset-এ highlight রঙ উষ্ণ রাখা হয়েছে।
window.THEMEKIT = {
  demo: "মধুবন",
  brand: { names: ["মধুবন"] },
  presets: [
    { name: "আসল", base: true, sw: ["#163A24", "#E9A21B"] },
    { name: "রয়্যাল", brand: "#14254F", accent: "#F2B33D" },
    { name: "মেরুন", brand: "#4A1020", accent: "#EFAE3A" },
    { name: "চকলেট", brand: "#3A2416", accent: "#F0A72A" },
    { name: "টিল", brand: "#0D3B3E", accent: "#F5B240" },
    { name: "কালো-সোনা", brand: "#1A1A1A", accent: "#E7B14B" }
  ],
  custom: true,
  map: (brand, accent, U) => {
    const cream = U.shade(accent, 96, 90);
    return {
      "--green-d": U.shade(brand, 11, 70), "--green": U.shade(brand, 18, 65), "--green2": U.shade(brand, 32, 45),
      "--honey": accent, "--honey2": U.light(accent, 75),
      "--amber": U.readable(accent, cream, 4.8),
      "--cream": cream, "--cream2": U.shade(accent, 88, 85), "--line": U.shade(accent, 86, 50),
      "--on-honey": U.textOn(accent)
    };
  },
  // hexagon pattern-এর রঙ highlight রঙের সাথে মেলানো
  onApply: () => {
    const c = getComputedStyle(document.documentElement).getPropertyValue("--honey").trim() || "#E9A21B";
    const svg = `<svg xmlns='http://www.w3.org/2000/svg' width='56' height='98' viewBox='0 0 56 98'><path d='M28 66L0 50V16L28 0l28 16v34L28 66zm0 32L0 82V66l28 16 28-16v16L28 98z' fill='none' stroke='${c}' stroke-opacity='.10' stroke-width='1.2'/></svg>`;
    document.documentElement.style.setProperty("--hexpat", `url("data:image/svg+xml,${encodeURIComponent(svg)}")`);
  }
};

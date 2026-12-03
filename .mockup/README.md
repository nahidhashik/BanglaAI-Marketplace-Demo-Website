# Card mockup template

`template.html` is the promo-mockup used for each demo's `preview.jpg` on the
BanglaAI marketplace card: blue gradient + laptop/phone frames showing the real
site, generic (textless) left zone. To (re)generate a demo's preview:

1. Capture a clean 16:9 screenshot of the demo homepage (hide the demo top banner).
2. Render template.html with the screenshot injected into #laptopShot and #phoneShot
   (and an emoji in #ic) at 1280×720, save as <name>/preview.jpg.

The marketplace manifest (manifest.json) auto-points thumbnails at preview.jpg.

## Per-demo theme colors (c1,c2,c3,glow,wave)
Keep these consistent when regenerating a demo's preview.jpg:
- rongila-fcommerce (ecommerce, 👗): #2a0820,#4a0f3a,#6b1655,#d0409a,215,90,170  (magenta)
- auren-leather (ecommerce, 👞): #201404,#3a2608,#54380e,#a8721e,190,140,60  (amber/brown)
New demo with no entry: pick a deep color matching its vibe, distinct from neighbors.

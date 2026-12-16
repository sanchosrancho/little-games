# Table Rivals landing

Static GitHub Pages site, published from this repository's main branch.

- English: https://sanchosrancho.github.io/little-games/table-rivals/
- Russian: https://sanchosrancho.github.io/little-games/table-rivals/ru/
- Privacy and Support under each language.

Updated 16 December 2026 for the cosmic design and seven planets: Orbit, Asteroids,
Solar Wind, Docking, Wormholes, Black Holes and Constellations. Orbit is free;
Full unlocks six premium planets and Arcade Cup through one non-consumable purchase.
Base price: EUR 2.99 in Spain; the App Store supplies local prices elsewhere.

Online uses Game Center invitations, with no public matchmaking. Constellations is
shared-screen and solo only. Online remains labelled beta until physical two-device QA.
The closed-beta email CTA stays in place until a public App Store/TestFlight URL exists.
Publishing this site does not submit or release the iOS app.

## Assets and validation

Court images are native build-12 screenshots from the app repository, exported to
360px and 720px WebP for the web only. No gameplay image was generated or repainted.
Original captures and provenance belong to apps/table-rivals/Release in little-apps.
Header JPEGs are compressed exports of the generated cosmic header illustration;
its source and exact prompt are in Release/creative-assets/cosmic-header-provenance.json.
Updated 17 December 2026: icon-v2.png (180px) and favicon-v2.png (64px) are exports of the new neon app icon. Source artwork and exact built-in image_gen prompt live in apps/table-rivals/Release/creative-assets/table-rivals-icon-v2-provenance.json in little-apps.

Seven tabs work with keyboard navigation. All seven panels remain readable without
JavaScript. English/Russian, widths 320/390/768/1280, loaded images and local links
were checked. CSS/JS are local; no forms, analytics, tracking scripts or cookies.

Preview: python3 -m http.server 8768 from the repository root.

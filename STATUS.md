# STATUS: letras-diferentes (Fonte de Letra softrank, page A)

Target page: https://fontedeletra.com/letras-diferentes/ · Client sheet: "Softrank For Itezaz" (Sheet1).
State: PUBLISHED 8 Dec 2026 (PKT). Re-checked 9 Dec 2026: GitHub, npm, npm.io and Chrome theme Live. Libraries.io still pending (not verifiable, 403).

| Sheet row | Platform | Item | Link type | Site link placement | Anchor | Item URL | Status |
|---|---|---|---|---|---|---|---|
| 8 | NPM Packages | npm `letras-diferentes` (lib + CLI) | Nofollow | package.json `homepage` + README (2 links) | Letras Diferentes · Fontes de letras | https://www.npmjs.com/package/letras-diferentes | Live (1.0.0) |
| 15 | NPM io | same package (auto-indexed) | Dofollow | README rendered | Letras Diferentes | https://npm.io/package/letras-diferentes | Live |
| 10 | Libraries io | same package (auto-indexed) | Nofollow | homepage field | (bare URL) | https://libraries.io/npm/letras-diferentes | Pending Review (not indexed/verifiable yet) |
| 13 | GitHub | repo nbkdevs/letras-diferentes | Nofollow | README (same file as npm) + repo homepage field | Letras Diferentes · Fontes de letras | https://github.com/nbkdevs/letras-diferentes | Live (tag v1.0.0) |
| 2 | Chrome Webstore | theme "Tinta Aquarela" | Nofollow | manifest `homepage_url` + store homepage field | (bare URL) | https://chromewebstore.google.com/detail/haeihemkpabhadkelpcggfoaahanmkec | Live |

Local checks: `npm test` (9 pass), `npm pack --dry-run` (7 files, 10 kB), tarball install + `npx letras-diferentes` OK, theme loads in Chrome 156.
Rebuild theme: `python3 theme/make_theme.py` (zip in theme/dist, store images in store-graphics/). Listing: listings/CHROME_THEME.md.

## Store/registry submissions (Dec 8, 2026)
- RubyGems: https://rubygems.org/gems/espaco-invisivel (Live)
- Packagist: https://packagist.org/packages/fontedeletra/nomes-personalizados (Live)
- Firefox Add-ons: https://addons.mozilla.org/en-US/firefox/addon/fontes-para-bio/ (Pending Review; public page still 404 on 9 Dec)
- Edge Add-ons: https://microsoftedge.microsoft.com/addons/detail/hogemfadlpnghofibkneeeciilimjkpo (Live, store ID 0RDCK9GPR27J)
- Chrome Web Store theme: https://chromewebstore.google.com/detail/haeihemkpabhadkelpcggfoaahanmkec (Live)

## Re-check (9 Dec 2026, PKT)
- Row 2 Chrome theme "Tinta Aquarela": Live. Site link = "support site" -> /letras-diferentes/ (rel="ugc nofollow").
- Row 15 npm.io: Live (page loads and shows the package; its full report/README is not generated yet, and it shows version 0.0.0-stage). Site link = "homepage" -> /letras-diferentes/ (rel="noopener noreferrer", no nofollow = dofollow).
- Row 10 Libraries.io: still Pending Review. The site returns 403 to automated checks (API needs a key), so it could not be verified.
Client sheet totals: 12 Live, 2 Pending Review (Firefox, Libraries.io).

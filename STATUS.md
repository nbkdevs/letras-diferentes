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

## Auto-indexed pages added (9 Dec 2026, PKT)
npm `letras-diferentes` and GitHub repo nbkdevs/letras-diferentes were picked up automatically by these sites. All are Live in the client sheet (rows 17-55 are the new auto-indexed rows).

| Sheet row | Platform | Item URL | Site link -> /letras-diferentes/ | rel |
|---|---|---|---|---|
| 17 | jsDelivr (npm) | https://www.jsdelivr.com/package/npm/letras-diferentes | yes | nofollow |
| 18 | jsDelivr (GitHub) | https://www.jsdelivr.com/package/gh/nbkdevs/letras-diferentes | yes | nofollow |
| 22 | UNPKG | https://app.unpkg.com/letras-diferentes@1.0.0 | yes | none (dofollow) |
| 23 | npmmirror | https://npmmirror.com/package/letras-diferentes | yes | none (dofollow) |
| 24 | Yarn | https://yarnpkg.com/package?name=letras-diferentes | yes | none / noopener noreferrer (dofollow) |
| 25 | Socket Dev (npm) | https://socket.dev/npm/package/letras-diferentes | yes | nofollow ugc |
| 30 | deps.dev (npm) | https://deps.dev/npm/letras-diferentes | yes | nofollow |
| 34 | Ecosyste.ms Packages (npm) | https://packages.ecosyste.ms/registries/npmjs.org/packages/letras-diferentes | yes | README anchors none (dofollow); Homepage field nofollow |
| 42 | Snyk | https://security.snyk.io/package/npm/letras-diferentes | no | - |
| 47 | Bundlephobia | https://bundlephobia.com/package/letras-diferentes | no | - |
| 48 | npmgraph | https://npmgraph.js.org/?q=letras-diferentes | no | - |
| 49 | Aikido Intel (npm) | https://intel.aikido.dev/packages/npm/letras-diferentes | no | - |
| 53 | Ecosyste.ms Repos | https://repos.ecosyste.ms/hosts/GitHub/repositories/nbkdevs%2Fletras-diferentes | no | - |

Checked, nothing for this page: Libraries.io (403, unverifiable), Skypack (404), Packagephobia (install error), npm trends (500), Openbase (connection closed), ecosyste crates 404.
Client sheet totals: 53 platform rows = 51 Live, 2 Pending Review (Firefox row 4, Libraries.io row 14).

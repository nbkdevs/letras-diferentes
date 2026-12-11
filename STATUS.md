# STATUS: letras-diferentes (Fonte de Letra softrank, page A)

Target page: https://fontedeletra.com/letras-diferentes/ · Client sheet: "Softrank For Itezaz" (Sheet1).
State: PUBLISHED 8 Dec 2026 (PKT). Re-checked 9 Dec 2026: GitHub, npm, npm.io and Chrome theme Live. Libraries.io still pending (not verifiable, 403).

| Sheet row | Platform | Item | Link type | Site link placement | Anchor | Item URL | Status |
|---|---|---|---|---|---|---|---|
| 8 | NPM Packages | npm `letras-diferentes` (lib + CLI) | Nofollow | package.json `homepage` + README (2 links) | Letras Diferentes · Fontes de letras | https://www.npmjs.com/package/letras-diferentes | Live (1.0.0) |
| (removed) | NPM io | same package (auto-indexed) | Dofollow | README rendered | Letras Diferentes | https://npm.io/package/letras-diferentes | Removed from sheet 10 Dec 2026 (404 as of Dec 10, approved by Nazzal) |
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
npm `letras-diferentes` and GitHub repo nbkdevs/letras-diferentes were picked up automatically by these sites. All are Live in the client sheet (the 25 auto-indexed rows are now rows 16-40 after npm.io was removed).

| Sheet row | Platform | Item URL | Site link -> /letras-diferentes/ | rel |
|---|---|---|---|---|
| 16 | jsDelivr (npm) | https://www.jsdelivr.com/package/npm/letras-diferentes | yes | nofollow |
| 17 | jsDelivr (GitHub) | https://www.jsdelivr.com/package/gh/nbkdevs/letras-diferentes | yes | nofollow |
| 21 | UNPKG | https://app.unpkg.com/letras-diferentes@1.0.0 | yes | none (dofollow) |
| 22 | npmmirror | https://npmmirror.com/package/letras-diferentes | yes | none (dofollow) |
| 23 | Yarn | https://yarnpkg.com/package?name=letras-diferentes | yes | none / noopener noreferrer (dofollow) |
| 24 | Socket Dev (npm) | https://socket.dev/npm/package/letras-diferentes | yes | nofollow ugc |
| 29 | deps.dev (npm) | https://deps.dev/npm/letras-diferentes | yes | nofollow |
| 33 | Ecosyste.ms Packages (npm) | https://packages.ecosyste.ms/registries/npmjs.org/packages/letras-diferentes | yes | README anchors none (dofollow); Homepage field nofollow |

Checked, nothing for this page: Libraries.io (403, unverifiable), Skypack (404), Packagephobia (install error), npm trends (500), Openbase (connection closed), ecosyste crates 404.
Removed (9 Dec 2026, PKT, approved by Nazzal): the auto-indexed rows that did not link to fontedeletra.com (piwheels, Snyk, pepy.tech, BestGems, Bundlephobia, npmgraph, Aikido Intel, Ecosyste.ms Repos) were deleted from the client sheet.
Client sheet totals: 38 platform rows = 36 Live, 2 Pending Review (Firefox row 4, Libraries.io row 14). Auto-indexed entries kept: 25 (rows 16-40, including lib.rs).

## Re-check (10 Dec 2026, 9:34 AM PKT)
- Row 14 Libraries.io: still Pending Review. The page still returns 403 to automated checks, so it could not be verified.
Client sheet totals: 38 platform rows = 36 Live, 2 Pending Review (Firefox row 4, Libraries.io row 14).

## Re-check (10 Dec 2026, 4:23 PM PKT)
- Row 15 npm.io: BROKEN. https://npm.io/package/letras-diferentes now returns 404 "Package Not Found" (curl and headless Chrome), while npm.io/package/react loads and the npm registry still has letras-diferentes. Sheet left as Live pending Nazzal's decision.
- Row 14 Libraries.io: still Pending Review. Still 403 to automated checks, so it could not be verified.
- Other letras-diferentes rows checked (Chrome theme, npm, GitHub, jsDelivr npm + gh, UNPKG, npmmirror, Yarn, Socket npm, deps.dev npm, Ecosyste.ms npm): all load and still link to /letras-diferentes/.
Client sheet totals: 38 platform rows = 36 Live, 2 Pending Review (Firefox row 4, Libraries.io row 14).

## Change (10 Dec 2026, 4:51 PM PKT, approved by Nazzal)
- npm.io (https://npm.io/package/letras-diferentes) deleted from the client sheet: the page has returned 404 "Package Not Found" since 10 Dec. Rows below it moved up one, so PyPI Stats is now row 15 and the auto-indexed rows are 16-40.

## Re-check (11 Dec 2026, 11:14 AM PKT)
- Row 14 Libraries.io: still Pending Review. Still 403 to automated checks, so it could not be verified.
- Row 4 Firefox (AMO) is now Live (see fontes-para-instagram STATUS).
- Row 8 npm: npmjs.com shows a bot check, but the npm registry confirms letras-diferentes is published.
- npm.io (removed from the sheet on 10 Dec) still returns 404.
Client sheet totals: 38 platform rows = 37 Live, 1 Pending Review (Libraries.io row 14).

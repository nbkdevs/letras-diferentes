# STATUS: letras-diferentes (Fonte de Letra softrank, page A)

Target page: https://fontedeletra.com/letras-diferentes/ · Client sheet: "Softrank For Itezaz" (Sheet1).
State: PUBLISHED 8 Dec 2026 (PKT). Re-checked 9 Dec 2026: GitHub, npm, npm.io and Chrome theme Live. Libraries.io still pending (not verifiable, 403).

| Sheet row | Platform | Item | Link type | Site link placement | Anchor | Item URL | Status |
|---|---|---|---|---|---|---|---|
| 8 | NPM Packages | npm `letras-diferentes` (lib + CLI) | Nofollow | package.json `homepage` + README (2 links) | Letras Diferentes · Fontes de letras | https://www.npmjs.com/package/letras-diferentes | Live (1.0.0) |
| (removed) | NPM io | same package (auto-indexed) | Dofollow | README rendered | Letras Diferentes | https://npm.io/package/letras-diferentes | Removed from sheet 10 Dec 2026 (404 as of Dec 10, approved by Nazzal) |
| (removed) | Libraries io | same package (auto-indexed) | Nofollow | homepage field | (bare URL) | https://libraries.io/npm/letras-diferentes | Removed from sheet 11 Dec 2026 (Nazzal asked to remove the pending row) |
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
npm `letras-diferentes` and GitHub repo nbkdevs/letras-diferentes were picked up automatically by these sites. All are Live in the client sheet (auto-indexed rows are now 15-39).

| Sheet row | Platform | Item URL | Site link -> /letras-diferentes/ | rel |
|---|---|---|---|---|
| 15 | jsDelivr (npm) | https://www.jsdelivr.com/package/npm/letras-diferentes | yes | nofollow |
| 16 | jsDelivr (GitHub) | https://www.jsdelivr.com/package/gh/nbkdevs/letras-diferentes | yes | nofollow |
| 20 | UNPKG | https://app.unpkg.com/letras-diferentes@1.0.0 | yes | none (dofollow) |
| 21 | npmmirror | https://npmmirror.com/package/letras-diferentes | yes | none (dofollow) |
| 22 | Yarn | https://yarnpkg.com/package?name=letras-diferentes | yes | none / noopener noreferrer (dofollow) |
| 23 | Socket Dev (npm) | https://socket.dev/npm/package/letras-diferentes | yes | nofollow ugc |
| 28 | deps.dev (npm) | https://deps.dev/npm/letras-diferentes | yes | nofollow |
| 32 | Ecosyste.ms Packages (npm) | https://packages.ecosyste.ms/registries/npmjs.org/packages/letras-diferentes | yes | README anchors none (dofollow); Homepage field nofollow |

Checked, nothing for this page: Libraries.io (403, unverifiable), Skypack (404), Packagephobia (install error), npm trends (500), Openbase (connection closed), ecosyste crates 404.
Removed (9 Dec 2026, PKT, approved by Nazzal): the auto-indexed rows that did not link to fontedeletra.com (piwheels, Snyk, pepy.tech, BestGems, Bundlephobia, npmgraph, Aikido Intel, Ecosyste.ms Repos) were deleted from the client sheet.
Client sheet totals: 38 platform rows = 36 Live, 2 Pending Review (Firefox row 4, Libraries.io row 14). Auto-indexed entries kept: 25 (rows 15-39, including lib.rs).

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

## Libraries.io row removed + link diversity audit (11 Dec 2026, 11:23 AM PKT)
- Libraries.io (was row 14, Pending Review) deleted from the client sheet at Nazzal's request. Rows below moved up one: PyPI Stats is now row 14, auto-indexed rows are 15-39.
- Client sheet now: 37 platform rows, all Live, 0 Pending Review.

Audit of the live site links (target page and anchor), read from each live page (npm from the registry README, since npmjs.com shows a bot check). Pages: A /letras-diferentes/, B /espaco-invisivel/, C /fontes-de-letras/fontes-para-instagram/, D /letras-diferentes/nomes-personalizados/.

| Row | Platform | Sheet link type | Page | Anchors on the live page (rel) |
|---|---|---|---|---|
| 2 | Chrome theme | Nofollow | A | "support site" (nofollow) |
| 8 | npm | Nofollow | A | "Letras Diferentes", "Fontes de letras" (nofollow) |
| 13 | GitHub (letras-diferentes) | Nofollow | A | bare URL repo homepage, "Letras Diferentes", "Fontes de letras" (nofollow) |
| 15 | jsDelivr (npm) | Nofollow | A | Homepage icon (no text), "Letras Diferentes", "Fontes de letras" (nofollow) |
| 16 | jsDelivr (GitHub) | Nofollow | A | "Letras Diferentes", "Fontes de letras" (nofollow) |
| 20 | UNPKG | Dofollow | A | bare URL (dofollow) |
| 21 | npmmirror | Dofollow | A | "Letras Diferentes", "Fontes de letras", bare URL (dofollow) |
| 22 | Yarn | Dofollow | A | "Website" (dofollow), "Letras Diferentes", "Fontes de letras" (dofollow) |
| 23 | Socket (npm) | Nofollow | A | "Letras Diferentes", "Fontes de letras" (nofollow) |
| 28 | deps.dev (npm) | Nofollow | A | bare URL (nofollow) |
| 32 | Ecosyste.ms (npm) | Dofollow | A | "Letras Diferentes", "Fontes de letras" (dofollow); "Homepage" (nofollow) |

Distribution by page (rows): A 11, B 13, C 4, D 9 (37 rows). Dofollow rows: A 4, B 5, C 1, D 3.
Site links by anchor type (69 links): exact main anchor 20 (5 dofollow / 15 nofollow); partial/variation 21 (6 df / 15 nf); brand 2 (1 df / 1 nf); bare URL 10 (3 df / 7 nf); generic label such as "Homepage" 16 (4 df / 12 nf). Plus 1 dofollow "privacy policy" link to /sobre-nos/politica-de-privacidade/ on Edge.
Most repeated anchors: "Homepage" 10, "Letras Diferentes" 8, "Fontes de letras" 8, bare URL 8 (+1 repo homepage), "Espaco Invisivel" 7, "Nomes personalizados" 7, "Nome personalizado" 6, "Espaço Invisível" 4.

Findings:
1. Page mapping is correct: every row links to its own asset's page. No link goes to the fontedeletra.com homepage. Only exception: Edge's "privacy policy" link goes to /sobre-nos/politica-de-privacidade/.
2. C (/fontes-de-letras/fontes-para-instagram/) has only 4 rows, and its only dofollow row (Edge, row 3) shows the publisher name "NBK Apps", not "Fontes para Instagram". "Fontes para Instagram" appears only once, on Docker Hub, which is now nofollow.
3. 8 of the 13 dofollow rows carry no dofollow link with the main anchor: Edge (3, "NBK Apps"), crates.io (11, bare URL dofollow; the keyword anchors are nofollow), PyPI Stats (14, "Home page"), UNPKG (20, bare URL), Ecosyste.ms RubyGems (34, "Espaco Invisivel"), Safety DB (36, "Package homepage"), RubyDoc.info (37, "Espaco Invisivel"), Ruby Toolbox (38, "Homepage").
4. Anchors repeat because the mirrors render the same README: "Letras Diferentes" + "Fontes de letras" on 8 rows, "Nomes personalizados" on 7, "Nome personalizado" on 6, "Espaco Invisivel" on 7. Client variations never used: "Letras bonitas", "Letras personalizadas", "Fontes Diferentes", "Letra diferente". The plan gave GitHub-A "Letras bonitas" + "Letras personalizadas", but it uses the npm README anchors.
5. Packagist (row 6) does not show the README, so "Nome personalizado" is not on the page; only "Homepage" and the author "Fonte de Letra" link to D.
6. Sheet Link Type differs from the live rel on crates.io (11: keyword anchors nofollow) and GitHub (13: repo homepage field is a bare URL). Left unchanged.

Proposed fixes (need Nazzal's approval; none done):
- GitHub nbkdevs/letras-diferentes README: change anchors to "Letras bonitas" and "Letras personalizadas" (nofollow, as planned). Affects only GitHub; npm keeps the published README.
- Docker Hub overview: keep anchor "Fontes para Instagram" (fine as the only C keyword) or switch to bare URL; optional.
- Edge: the publisher name "NBK Apps" is the account name and can't be changed per listing. Optionally set the privacy URL to the GitHub PRIVACY.md so the extra link doesn't go to /sobre-nos/.
- Packagist: nothing to change without a new release; README not displayed.
- Rows whose anchors are fixed labels (Homepage, Home page, Package homepage, Website, bare URL) can't be changed.

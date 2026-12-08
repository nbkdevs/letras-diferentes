# STATUS: letras-diferentes (Fonte de Letra softrank, page A)

Target page: https://fontedeletra.com/letras-diferentes/ · Client sheet: "Softrank For Itezaz" (Sheet1).
State: PUBLISHED 8 Dec 2026 (PKT): GitHub and npm live. npm.io/Libraries.io pending indexing. Chrome theme to be submitted in the browser.

| Sheet row | Platform | Item | Link type | Site link placement | Anchor | Item URL | Status |
|---|---|---|---|---|---|---|---|
| 8 | NPM Packages | npm `letras-diferentes` (lib + CLI) | Nofollow | package.json `homepage` + README (2 links) | Letras Diferentes · Fontes de letras | https://www.npmjs.com/package/letras-diferentes | Live (1.0.0) |
| 15 | NPM io | same package (auto-indexed) | Dofollow | README rendered | Letras Diferentes | https://npm.io/package/letras-diferentes | Pending Review (not indexed yet) |
| 10 | Libraries io | same package (auto-indexed) | Nofollow | homepage field | (bare URL) | https://libraries.io/npm/letras-diferentes | Pending Review (not indexed/verifiable yet) |
| 13 | GitHub | repo nbkdevs/letras-diferentes | Nofollow | README (same file as npm) + repo homepage field | Letras Diferentes · Fontes de letras | https://github.com/nbkdevs/letras-diferentes | Live (tag v1.0.0) |
| 2 | Chrome Webstore | theme "Tinta Aquarela" | Nofollow | manifest `homepage_url` + store homepage field | (bare URL) | (to submit) | Not submitted |

Local checks: `npm test` (9 pass), `npm pack --dry-run` (7 files, 10 kB), tarball install + `npx letras-diferentes` OK, theme loads in Chrome 156.
Rebuild theme: `python3 theme/make_theme.py` (zip in theme/dist, store images in store-graphics/). Listing: listings/CHROME_THEME.md.

## Store/registry submissions (Dec 8, 2026)
- RubyGems: https://rubygems.org/gems/espaco-invisivel (Live)
- Packagist: https://packagist.org/packages/fontedeletra/nomes-personalizados (Live)
- Firefox Add-ons: https://addons.mozilla.org/en-US/firefox/addon/fontes-para-bio/ (Pending Review)
- Edge Add-ons: store ID 0RDCK9GPR27J (Pending Review)
- Chrome Web Store theme: https://chromewebstore.google.com/detail/haeihemkpabhadkelpcggfoaahanmkec (Pending Review)

# TIME GLOBAL stone collection

A responsive, static stone catalog for Time Global Stone in English, Arabic and Turkish. No build or package installation is required. Use a current Node.js release for the development helpers.

## Preview and checks

```sh
node scripts/serve.mjs
```

Open <http://127.0.0.1:4173>. Pass another port as an argument if needed. The preview server listens only on the local computer and serves public page assets.

```sh
node scripts/check.mjs
```

Checks cover JavaScript syntax, translation coverage, original prices, product content, image references and local assets. Review desktop, mobile and Arabic RTL layouts in a browser as well.

## Content and behavior

- `assets/catalog.js` contains the twelve products with two price lists per tonne (1,000 kg): `prices` in **USD**, shown in English and Arabic, and `tl`, the 2026 Turkish TL price list (excl. KDV, 20 kg packs), shown in Turkish. Pink (A-08) and Mixed (A-09) have TL prices only and show "price on request" in English and Arabic. Their photos are cropped from the 2026 price list. `assets/pricing.js` keeps the old TCMB reference rate but the page no longer converts with it. Prices are ex-factory; VAT, freight and destination costs are excluded. International orders start at 27 tonnes.
- Public supplier research in `pricing-research.md` provides nonbinding comparisons. It does not replace TIME GLOBAL prices or substantiate a lowest-price guarantee. `research-notes.md` records material guidance and sources.
- `assets/translations.js` contains all three languages. Arabic switches the page to RTL. The first visit offers a language picker; the selected language is remembered in browser `localStorage`. A `?lang=en`, `?lang=ar` or `?lang=tr` URL selects that language directly. Storage restrictions may prevent preferences surviving a reload.
- Filters, search, packing comparisons and price sorting run in the browser. Printing uses the browser print dialog.
- This is a browsing catalogue. Buyers call the existing business number to confirm details and arrange orders directly; WhatsApp and Instagram are secondary contact options. There is no online order form or checkout.
- The page scrolls above a separate WhatsApp contact dock, so the icon cannot cover prices or controls. Product photos live in `assets/images/`: nine newly supplied photos replace the old ones, and the previous pumice photo is retained as the missing replacement.
- Bootstrap 5.3.9 (both LTR and RTL stylesheets) is bundled in `assets/vendor/` with its MIT license. Google Fonts needs an internet connection; system fonts provide a fallback. The page and product photos are served from this repository.

Deploy the repository as a static site with `index.html`, `assets/` and the product photographs together.

## Icon attribution

The social, contact, navigation and catalog control icons are from [Bootstrap Icons 1.13.2](https://github.com/twbs/icons/tree/v1.13.2), copyright The Bootstrap Authors, under the MIT license. The 13 original SVGs, a shared `social.svg` sprite and the full `LICENSE-bootstrap-icons` are bundled in `assets/icons/`; these downloaded icons are served locally and need no CDN.

## Prices on request (since 9 December 2026)

The site no longer shows prices. Each stone card offers an "Ask for a price" button that jumps to the contact section. The USD (`prices`) and TL (`tl`) lists remain in `assets/catalog.js` but are not displayed.

## Branding

Navy, red and gold from the Time Global Stone logo. The T mark is `assets/logo-mark.svg`; favicons are `assets/favicon.svg`, `favicon-32.png`, `icon-192.png`, `icon-512.png` and `apple-touch-icon.png`.

# Enhös — Typeface Family

**Typeface:** Enhös · Enhös Sans · Enhös Mono
**Classification:** Editorial display serif + neo-grotesque sans + mono
**Designer:** Peter Archibong
**Licence:** MIT — © 2027 Peter Archibong

## Links

- Repository: https://github.com/ArchibongHQ/Enhos
- Specimen site: https://archibonghq.github.io/Enhos/
- Licence: [LICENSE.md](LICENSE.md)
- Design brief: docs/DESIGN-BRIEF.md
- PDF specimen: docs/Enhos-Specimen.pdf
- Download: [`Enhos-Fonts.zip`](Enhos-Fonts.zip)

## Overview

Enhös is a three-part type system designed for editorial headlines, interface text and code. All build tooling lives in `scripts/`; the serif is built from the project's licensed light editorial reference with upper-zone terminal angles modified for a distinct cut. The sans and mono are generated from scratch.

The system is arranged like a modern financial-editorial brand:

| Role | Family | Styles |
|---|---|---|
| Headlines & display | **Enhös** (serif) | Light 300 · Regular 400 · Medium 500 · Light Italic 300 |
| UI, body text, captions | **Enhös Sans** | Regular 400 · Medium 500 · Bold 700 · Black 900 · Italic 400 |
| Code, tables, figures | **Enhös Mono** | Regular 400 (fixed 600-unit advance) |

## Current status: v0.4

- **Enhös** — light high-contrast editorial serif: thin hairlines, fine serifs, ball terminals, 708 glyphs / 417 mapped codepoints, GPOS kerning, 20 GSUB features (`liga`, `dlig`, `tnum`, `onum`, `zero`, `frac`, `sups`, `sinf`, `ordn`, `smcp`, `c2sc`, `case`, `ss01`, `aalt`, `dnom`, `numr`, `ornm`, `pnum`, `lnum`, `locl`), upper terminals re-angled for uniqueness
- **Enhös Sans** — neo-grotesque sans (cap 720 / x-height 540), four weights + slanted italic
- **Enhös Mono** — 400 weight, 600-unit fixed advance
- Full Basic Latin for all three; extended Latin (accents) in the serif — 0 missing from A–Z/a–z/0–9
- Formats: TTF + WOFF2 for every style
- Generators: `scripts/build_serif_ref.py` (serif), `scripts/build_v2.py` (sans + mono), `scripts/build_fonts_zip.py` (download package), `scripts/build_specimen_pdf.py` (PDF), `scripts/gen_glyphdata.py` (glyph inspector data)

## Specimen site

`index.html` is a static, no-build specimen page (black editorial layout: hero wordmark, Information accordions, styles list, ten live type-testing specimens with size/tracking sliders and editable text, OpenType feature browser, glyph inspector with metrics guides, "Enhös in use" gallery, footer with newsletter form, dark/light toggle).

- Data: `site-data.js` (styles, features, in-use cards), `glyphdata.js` (inspector glyph list)
- Logic/styles: `site.js`, `site.css`
- Local preview: `python -m http.server 8123` from the repo folder, then open `http://127.0.0.1:8123/index.html`
- Downloads: `Enhos-Fonts.zip` (all ten styles, TTF + WOFF2, with licence) and `docs/Enhos-Specimen.pdf`

## Still planned

- Variable `wght` axes (static weights only today)
- True drawn italics and hinting for the serif
- Extended Latin and OpenType features for Sans and Mono; Mono bold/italic

## License

Released under the **MIT License** — see [LICENSE.md](LICENSE.md).

You are free to use, copy, modify, merge, publish, distribute, sublicense and
sell copies of Enhös, including commercially, provided the copyright notice and
permission notice are included. The software is provided "as is", without
warranty. Third-party tool notices are in [NOTICE.md](NOTICE.md).

## Contact

Open an issue on this repository.

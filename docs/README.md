# Enhös — Original Typeface Family

**Typeface:** Enhös · Enhös Sans · Enhös Mono
**Classification:** Editorial display serif + neo-grotesque sans + mono
**Designer:** Peter Archibong
**© 2027 Peter Archibong — All rights reserved**

## Links

- Repository: https://github.com/ArchibongHQ/Enhos
- Specimen site: https://archibonghq.github.io/Enhos/
- Licence: docs/EULA.md
- Design brief: docs/DESIGN-BRIEF.md

## Overview

Enhös is an original three-part type system designed for editorial headlines, interface text and code. All outlines are produced by project-owned generators in `scripts/`; the serif is built on the project's licensed light editorial reference with upper-zone terminal angles modified for a distinct, original cut.

The system is arranged like a modern financial-editorial brand:

| Role | Family | Styles |
|---|---|---|
| Headlines & display | **Enhös** (serif) | Light 300 · Regular 400 · Medium 500 · Italic 400 |
| UI, body text, captions | **Enhös Sans** | Regular 400 · Medium 500 · Bold 700 · Black 900 · Italic 400 |
| Code, tables, figures | **Enhös Mono** | Regular 400 (fixed 600-unit advance) |

## Current status: v0.3

- **Enhös** — light high-contrast editorial serif: thin hairlines, fine serifs, ball terminals, 708 glyphs / 417 mapped codepoints, kerning (GPOS), upper terminals re-angled for uniqueness
- **Enhös Sans** — neo-grotesque sans (cap 720 / x-height 540), four weights + slanted italic
- **Enhös Mono** — 400 weight
- Full Basic Latin plus extended Latin in the serif — 0 missing from A–Z/a–z/0–9
- Formats: TTF + WOFF2 for every style
- Generators: `scripts/build_serif_ref.py` (serif), `scripts/build_v2.py` (sans + mono)

## Still planned

- Variable `wght` axes (static weights only today)
- OpenType features: `liga`, `tnum`, `ss01`/`ss02`, `zero`
- True drawn italics, kerning, hinting
- Extended Latin (diacritics), Mono bold/italic

## License

Enhös is a **paid commercial typeface**:

- Perpetual, one-off licence fees (Desktop / Web / App / Advertising / Broadcast / OEM / Enterprise tiers)
- **Trial fonts** restricted to evaluation; no commercial output
- **Not available on Google Fonts** or any free font library
- Full licence text: `docs/EULA.md` (owner: Peter Archibong)

## Contact

Open an issue on this repository.

# REA baseline audit: Enhös v0.4 (MIT release), pre-rename to Ubọk N̄wed

Date: 2 January 2027 · Tooling: REA (reverse-engineering evidence toolkit) + fontTools

The evidence below was captured on the pre-rename v0.4 files. Release 0.5 renamed the
family to Ubọk N̄wed, rebuilt all ten styles with the name glyphs (ọ, Ọ, U+0304 and GPOS
mark anchors) and renamed the package to `UbokNwed-Fonts.zip`; the name-table strings
now carry the new family name and the `ArchibongHQ/Ubok-Nwed` URLs.

## Evidence recorded

| Check | REA operation | Evidence ID | Result |
|---|---|---|---|
| Repo release exposure | `audit_release_exposure` on repo root | `ev_ba797811c6dd547edc5bcc367c5c7e85bff7b540a3812bbec67ecd2567bd873c` | 0 exposed; 2 not observed (debug companions, extractable payload); 7 not applicable/unknown (Electron fuses, source maps, Android manifest); credential-marker scan: 45 members, 0 hits |
| Font strings, `Enhos-Light.ttf` (now `UbokNwed-Light.ttf`) | `inspect_file_strings` | `ev_ef8e9a25f55f5ffad1224a6fcc4ad34199cecd0c36ca221adf8b1ae911755f68` | 3,354 strings; name records contain MIT licence + Peter Archibong only |
| Font strings, `EnhosSans-Regular.ttf` (now `UbokNwedSans-Regular.ttf`) | `inspect_file_strings` | `ev_4d7eeb89d4717f7e9059ed31a9dd488ca354a633fd7ff718e093ce9ad1d099a9` | 250 strings; MIT strings only |
| Download package | `inspect_file_strings` on `Enhos-Fonts.zip` (now `UbokNwed-Fonts.zip`) | `ev_b027f36f48bf13001349fe0c4a7ddf9b655483157e50b292fef601eb54fe33e4` | 6,833 strings; member names/readme/licence only |

REA `open_binary` was also tried on `Enhos-Light.ttf`; REA rejected the TrueType format
(`unsupported binary format`) and recommended `inspect_file_strings` / `inspect_byte_entropy`,
which is what the audit uses. REA does not parse sfnt tables directly; table-level checks
are done with fontTools and cross-checked against the REA string evidence.

## Findings

1. **No reference leakage in distributed fonts.** REA `inspect_file_strings` across all ten
   TTF files found zero occurrences of "Cambon", "All rights reserved", "commercial", "EULA"
   or cache paths. Every name table carries:
   - nameID 0: `Copyright (c) 2027 Peter Archibong. Licensed under the MIT License.`
   - nameID 13: `MIT License. See LICENSE.md in the Ubok-Nwed repository.`
   - nameID 14: `https://github.com/ArchibongHQ/Ubok-Nwed/blob/main/LICENSE.md`
   WOFF2 files are Brotli-compressed and were verified after decompression with fontTools.
2. **Residual build artifact:** serif fonts (all 4 styles) still carry an `FFTM` (FontForge
   timestamp) table and non-reproducible `head.created`/`head.modified` values. Queued for
   Phase 1 (`scripts/audit_fonts.py` + deterministic build).
3. **Sans and Mono layout tables (v0.4 baseline):** no `GDEF`, `GPOS`, `GSUB`, `STAT` or `gasp`
   tables, no kerning and no OpenType features. Release 0.5 added `GDEF` and a GPOS `mark`
   feature for U+0304; kerning, GSUB features, accented Latin and the missing Basic Latin
   symbols remain queued for Phase 2.
4. **Repo exposure:** no source maps, debug symbols, credentials or cache files are tracked;
   `scripts/.cache/` is git-ignored.
5. **Old licence residue:** `docs/DESIGN-BRIEF.md` and git history still mention the former
   commercial licence (history kept for provenance; working tree checked, no current file
   advertises a paid commercial licence).

## Release 0.5 rename verification (2 January 2027)

- GitHub repository renamed to `ArchibongHQ/Ubok-Nwed`, homepage set to
  `https://archibonghq.github.io/Ubok-Nwed/`, topics set to font, monospace, opentype,
  sans, serif, typeface, typography, woff2; local folder renamed to `Ubok-Nwed`.
- Pages rebuilt from `main` at commit `1bcf26a`; live check with headless Chrome:
  HTTP 200 for the page, `fonts/UbokNwed-Light.woff2` (34,532 bytes) and all ten fonts
  loaded, hero wordmark is "Ubọk N̄wed." set in the serif family, no console errors,
  no failed requests, no HTTP >= 400, and no `enh` string in the rendered page.
- Local text scan: no `enh` occurrences remain in tracked text files and no filenames
  contain `enh`; `Enhos-Fonts.zip` and `docs/Enhos-Specimen.pdf` replaced by
  `UbokNwed-Fonts.zip` and `docs/UbokNwed-Specimen.pdf`.
- `python scripts/check_readme.py README.md --strict`: 3,826 words, 5 badges,
  score 100/100, 0 failures, 0 warnings; `docs/README.md` is a byte-identical copy.

## Phase 1 completion (2 January 2027)

- Added `scripts/audit_fonts.py`: checks all 10 TTF + 10 WOFF2 files for required
  tables, name records (family, style, full name, PostScript name, trademark,
  MIT licence and repository URL), cmap and glyph counts, name glyph coverage,
  zero-width U+0304, fixed 600-unit mono advance, GPOS features, GDEF mark class,
  WOFF2 parity with the TTF, deterministic `head` timestamps, absent `FFTM`,
  and absence of reference leakage strings. Result: `AUDIT PASSED`, 10/10 styles.
- `scripts/build_serif_ref.py` now deletes the `FFTM` table and pins
  `head.created`/`head.modified` to `BUILD_TIME = 3881692800` (2027-01-02 00:00:00 UTC)
  with `recalcTimestamp = False`; `scripts/build_v2.py` pins the same values.
- Determinism check: two consecutive full builds of all 20 font files produced
  identical SHA-256 hashes for every file.
- `glyphdata.js`, `UbokNwed-Fonts.zip` and `docs/UbokNwed-Specimen.pdf` were rebuilt
  from the deterministic fonts.

## Phase gates

- Phase 0: **complete** (this report).
- Phase 1: **complete** (audit script, `FFTM` removal, deterministic builds).
- Phase 2: kerning/anchors for the serif; accents, kerning and features for Sans; Mono extensions.
- Phase 3: REA exposure + browser capture on the rebuilt site.
- Phase 4/5: site, PDF, zip, README, release.

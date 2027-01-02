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

## Phase gates

- Phase 0: **complete** (this report).
- Phase 1: audit script, `FFTM` removal, deterministic builds.
- Phase 2: kerning/anchors for the serif; accents, kerning and features for Sans; Mono extensions.
- Phase 3: REA exposure + browser capture on the rebuilt site.
- Phase 4/5: site, PDF, zip, README, release.

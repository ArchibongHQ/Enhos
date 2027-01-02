<!-- template: master-readme/full v1.0.0 | adopted: 2027-01-02 | Keep this comment after adoption so drift from the master template can be audited. -->

<div align="center">

# Ubọk N̄wed

**Ubọk N̄wed is a ten-style type family to help editors, designers and product teams set headlines, interface text and code from one shared grid, pairing an editorial serif with original sans and mono companions.**

<img src="docs/screenshot-site.png" alt="Ubọk N̄wed specimen site home page showing the large serif wordmark and the three-family summary" width="880">

[![Licence](https://img.shields.io/badge/licence-MIT-blue)](LICENSE.md)
[![Release](https://img.shields.io/badge/release-0.5-blue)](UbokNwed-Fonts.zip)
[![Status](https://img.shields.io/badge/status-active-brightgreen)](#current-status)
[![Platform](https://img.shields.io/badge/platform-TTF%20%2B%20WOFF2-lightgrey)](#download--release-builds)
[![Specimen](https://img.shields.io/badge/specimen-live-e4001c)](https://archibonghq.github.io/Ubok-Nwed/)

**Status:** active · **Latest release:** 0.5 (2 January 2027) · [Download](UbokNwed-Fonts.zip) · [Specimen site](https://archibonghq.github.io/Ubok-Nwed/)

</div>

> **Try it in one minute:** clone the repository, serve the folder and open the live specimen page.
>
> ```bash
> git clone https://github.com/ArchibongHQ/Ubok-Nwed.git
> cd Ubok-Nwed
> python -m http.server 8123
> ```
>
> Then open `http://127.0.0.1:8123/index.html` in a browser.

## Contents

- [The Short Version](#the-short-version)
- [Current Status](#current-status)
- [What It Does](#what-it-does)
- [Who It Is For](#who-it-is-for)
- [Why This Exists](#why-this-exists)
- [Visual Workflow](#visual-workflow)
- [How It Works](#how-it-works)
- [Product Principles](#product-principles)
- [Architecture](#architecture)
- [Quick Start](#quick-start)
- [Download / Release Builds](#download--release-builds)
- [Standard Procedure](#standard-procedure)
- [Agent Skill and MCP](#agent-skill-and-mcp)
- [Core Concepts](#core-concepts)
- [Configuration, Privacy and Safety](#configuration-privacy-and-safety)
- [Honest Limits](#honest-limits)
- [Repository Map](#repository-map)
- [Development Commands](#development-commands)
- [FAQ / Troubleshooting](#faq--troubleshooting)
- [Status and Roadmap](#status-and-roadmap)
- [Contributing](#contributing)
- [Support](#support)
- [Legal and Privacy](#legal-and-privacy)
- [Licence](#licence)
- [Maintainer Note](#maintainer-note)

## The Short Version

Ubọk N̄wed is a three-family type system released under the MIT License. One editorial serif (four styles), one neo-grotesque sans (five styles) and one monospaced face (one style) share a 1000-unit em and closely matched proportions, so a page can move between headline, body copy and code without changing rhythm. The fonts ship as TTF and WOFF2 files alongside a static specimen site, a seven-page PDF specimen and a download package.

- **You give it:** a headline, a paragraph, a table or a line of code, plus one of the ten static styles.
- **You get back:** installed TTF or web-ready WOFF2 font files, a live browser specimen page, and a PDF specimen.
- **It runs:** anywhere fonts run (desktop apps, browsers, print); the site and the fonts need no build step to use.
- **It costs:** nothing. The fonts, site, scripts and PDF are MIT licensed.

## Current Status

Last verified: 2 January 2027 against release 0.5.

| Area | State | Notes |
| --- | --- | --- |
| Serif family | Shipped | Light 300, Regular 400, Medium 500, Light Italic 300. 711 glyphs, 420 mapped codepoints, GPOS kerning, 20 GSUB feature tags and GPOS mark anchors. |
| Sans family | Shipped | Regular 400, Medium 500, Bold 700, Black 900, Italic 400. 86 glyphs, 85 mapped codepoints, GPOS mark anchor for U+0304. |
| Mono family | Shipped | Regular 400 with a fixed 600-unit advance. 86 glyphs, 85 mapped codepoints, GPOS mark anchor for U+0304. |
| Name glyphs | Shipped | ọ (U+1ECD), Ọ (U+1ECC) and combining macron U+0304 exist in all ten styles, so the wordmark sets correctly in every family. |
| Specimen site | Shipped | Static HTML, CSS and JavaScript with ten live specimens, an OpenType browser and a glyph inspector. |
| PDF and package | Shipped | `docs/UbokNwed-Specimen.pdf` (7 pages) and `UbokNwed-Fonts.zip` (20 font files plus `LICENSE.md`, `NOTICE.md` and `README.txt`). |
| Variable fonts | Not supported | Static styles only; no `wght` axis. |
| Hinting and drawn italics | Not supported | Unhinted TrueType outlines; the serif Light Italic is an oblique of Light. |

## What It Does

### Editorial serif for headlines and long-form pages

Ubọk N̄wed is the display and text voice: a high-contrast editorial serif with firm stems, fine hairlines and ball terminals. The serif styles are built from the project's licensed light editorial reference, with the upper zone above 55 percent of the em sheared slightly right for steeper terminal angles, and with Regular and Medium emboldened from Light.

- **Four serif styles**, Light 300, Regular 400, Medium 500 and Light Italic 300, covering display sizes and running text.
- **OpenType typography**, with 20 GSUB feature tags including ligatures (`liga`, `dlig`), figure styles (`tnum`, `onum`, `lnum`, `pnum`), fractions, superiors, inferiors, ordinals, small capitals (`smcp`, `c2sc`), case-sensitive forms (`case`), stylistic set `ss01`, ornaments, localized forms and alternates, plus GPOS kerning.
- **Combining mark positioning**, a GPOS `mark` feature with anchors for every base glyph. This is what places U+0304 over the N in N̄.

### Sans and mono companions for interfaces and code

Ubọk N̄wed Sans and Ubọk N̄wed Mono are drawn from scratch as parametric outlines in `scripts/build_v2.py`, so the family ships without relying on any third-party outlines for these six styles.

- **Five sans styles** (Regular, Medium, Bold, Black, Italic) for UI labels, body copy and captions. Cap height is 720 and x-height 540 on a 1000-unit em.
- **One mono style** with a fixed 600-unit advance for tables, data and code.
- **Name glyph coverage** in both families: ọ, Ọ and the combining macron U+0304 set the family name in sans and mono as well as in serif.

### Specimen site, PDF and download package

- **Live specimen site** with ten type-testing panels (size and tracking sliders, editable text), an OpenType feature browser, a glyph inspector with metric guides, an "in use" gallery and a dark or light theme.
- **Seven-page A4 PDF specimen** for sharing and print without a browser.
- **Download package** with all ten styles in TTF and WOFF2 plus the licence and notices.

## Who It Is For

Ubọk N̄wed is for designers, editors and developers who need a coordinated serif, sans and mono set for editorial pages, product interfaces and technical text.

- **Editorial and brand designers**, who need a high-contrast display serif that still holds at text sizes, with a matching sans for captions and interface copy.
- **Web and product teams**, who want TTF and WOFF2 files with no build step and a self-contained specimen page for testing.
- **Developers and technical writers**, who want a monospaced companion that shares the family's grid and name coverage.

### What This Is Not

- It is not a variable font. Every style is a separate static file.
- It is not a hinted screen font. The TTFs are unhinted TrueType, delivered for the web as WOFF2.
- It is not a full Unicode family. The serif covers Latin and Latin Extended; Sans and Mono cover A-Z, a-z, 0-9, basic punctuation and the name glyphs, not currency or symbol blocks.

## Why This Exists

Most type systems make you pair a display serif with an unrelated sans and mono. Each family carries its own proportions, spacing and quirks, so when a headline, caption and code block sit on the same page the mismatch shows up as uneven colour and inconsistent line lengths.

Before this, setting an editorial page meant stitching three unrelated fonts together, checking each weight's metrics and re-tuning sizes to make them agree. Ubọk N̄wed exists to keep one grid under all three voices: the serif, sans and mono share a 1000-unit em and related proportions, and the specimen site lets you test every style before downloading. For example, a magazine layout can run a Light serif headline, a Regular sans deck and a Mono data table at the same sizes without the page shifting between families.

## Visual Workflow

```mermaid
flowchart LR
    A["Pick a style from ten static fonts"] --> B["Download TTF or link WOFF2"]
    B --> C["Set headlines, copy and code on one grid"]
    C --> D["Test live in the browser specimen"]
    D --> E["Ship print, web and product work"]
```

In words: you choose one of the ten styles, install the TTF or link the WOFF2 file, set your text across the serif, sans and mono families, check the result in the live specimen, and ship the page or product.

## How It Works

1. **Choose a family role.** Use the serif for display and editorial text, the sans for interface and body copy, and the mono for code and tables.
2. **Install or link a style.** Desktop apps take the TTF files; websites take the WOFF2 files. Every style ships in both formats.
3. **Set the text.** All three families use a 1000-unit em with closely matched proportions, and the serif carries kerning, so mixing weights keeps the line.
4. **Check the name glyphs.** ọ and Ọ are precomposed glyphs, and N̄ is set as N followed by U+0304, positioned by the GPOS `mark` feature in every style.
5. **Try it in the specimen.** Serve `index.html` locally, test sizes, tracking, OpenType features and glyphs, then download the package or PDF.

The build is not needed for any of these steps. Rebuilding fonts is only required when you change outlines or naming in `scripts/`.

## Product Principles

1. **One grid, three voices.** Every family uses a 1000-unit em; proportions are tuned so serif, sans and mono sit together without resizing.
2. **Open by default.** Fonts, site, build scripts and PDF are MIT licensed, and every release ships TTF and WOFF2 for all ten styles.
3. **No build step to use it.** The site is static HTML, CSS and JavaScript; the fonts are ready-to-use files.
4. **Say what ships.** The status table, limits and roadmap in this README separate shipped styles from planned ones.

## Architecture

```mermaid
flowchart TD
    SRC["Licensed serif reference (scripts/.cache)"] --> BS["scripts/build_serif_ref.py"]
    GEN["scripts/build_v2.py (original outlines)"] --> FONTS["fonts/ (10 TTF + 10 WOFF2)"]
    BS --> FONTS
    FONTS --> SITE["index.html, site.css, site.js, site-data.js"]
    FONTS --> PDF["scripts/build_specimen_pdf.py -> docs/UbokNwed-Specimen.pdf"]
    FONTS --> ZIP["scripts/build_fonts_zip.py -> UbokNwed-Fonts.zip"]
    FONTS --> GD["scripts/gen_glyphdata.py -> glyphdata.js"]
    DATA["site-data.js"] --> SITE
    GD --> SITE
```

In words: two Python builders write the ten TTF and WOFF2 fonts; those font files then feed the specimen site, the PDF specimen, the download package and the glyph inspector data.

| Part | Responsibility | Built with |
| --- | --- | --- |
| `fonts/` | Ten static styles in TTF and WOFF2 | fontTools, pathops, brotli |
| `scripts/build_serif_ref.py` | Builds the four serif styles from the licensed light editorial reference, adds ọ, Ọ and U+0304 with GPOS mark anchors, and writes TTF and WOFF2 | Python, fontTools, pathops |
| `scripts/build_v2.py` | Draws the five sans and one mono styles from parametric primitives and adds the name glyphs with a GPOS mark feature | Python, fontTools |
| `index.html`, `site.css`, `site.js`, `site-data.js`, `glyphdata.js` | Static specimen site with live testers, feature browser and glyph inspector | HTML, CSS, vanilla JavaScript |
| `scripts/build_specimen_pdf.py` | Renders the seven-page A4 specimen with headless Chrome | Python, Playwright, Chrome |
| `scripts/build_fonts_zip.py` | Packs the fonts, licence, notices and README into the download package | Python |

Architecture notes: the serif builder needs the licensed reference source at `scripts/.cache/serif-source.woff2` (or the path given in `UBOKNWED_SERIF_SOURCE`). That cache is git-ignored and is not redistributed; the built serif fonts are included in every release and download package. The site reads no server APIs: all content lives in `site-data.js` and `glyphdata.js`.

## Quick Start

**Prerequisites:** Python 3.10 or newer for the local server and build scripts. Nothing else is needed to view the specimen site.

```bash
git clone https://github.com/ArchibongHQ/Ubok-Nwed.git
cd Ubok-Nwed
python -m http.server 8123
```

Open `http://127.0.0.1:8123/index.html`. You should see the black specimen page with the serif wordmark "Ubọk N̄wed." and ten loaded font styles. If the page looks unstyled or the wordmark falls back to Georgia, check [FAQ / Troubleshooting](#faq--troubleshooting) before opening an issue.

Other ways in:

- **Download the fonts:** take `UbokNwed-Fonts.zip` from the repository root and install the TTF files, or unzip and link the WOFF2 files on a site.
- **Read the PDF:** open `docs/UbokNwed-Specimen.pdf` for the seven-page print specimen.
- **Visit the live site:** open https://archibonghq.github.io/Ubok-Nwed/.

## Download / Release Builds

The current release is **0.5** (2 January 2027). [Download the full family package](UbokNwed-Fonts.zip).

| Platform | Download | Notes |
| --- | --- | --- |
| Desktop and apps | [UbokNwed-Fonts.zip](UbokNwed-Fonts.zip) | Ten TTF files plus ten WOFF2 files, `LICENSE.md`, `NOTICE.md` and `README.txt`. |
| Web | [fonts/](fonts/) | Link or self-host the WOFF2 files; each style is a separate file. |
| Print and sharing | [UbokNwed-Specimen.pdf](docs/UbokNwed-Specimen.pdf) | Seven A4 pages: styles, display specimens, text, OpenType features, glyphs and licence. |
| Source | [Repository](https://github.com/ArchibongHQ/Ubok-Nwed) | Build scripts, site source, audit notes and design brief. |

The package is rebuilt by `python scripts/build_fonts_zip.py`. No checksums or code signing are published yet; verify downloads against the repository files if you need provenance. Version history lives in the repository commit log and on the [releases page](https://github.com/ArchibongHQ/Ubok-Nwed/releases) when tagged.

## Standard Procedure

### Set up once

1. Clone the repository and confirm Python 3.10 or newer is available (`python --version`).
2. For font rebuilds, install the Python packages used by the builders: `pip install fonttools brotli pathops playwright`.
3. If you rebuild the serif, place the licensed reference source at `scripts/.cache/serif-source.woff2` or set `UBOKNWED_SERIF_SOURCE` to its path.

### Each time you use it

1. Serve the site locally with `python -m http.server 8123` and open `http://127.0.0.1:8123/index.html`.
2. Pick a style in the specimen panels, adjust size and tracking, and try the OpenType features and glyph inspector.
3. Download `UbokNwed-Fonts.zip` or take individual TTF and WOFF2 files from `fonts/`.

### Verify it worked

Open the page and check that the hero wordmark renders with a dot under the o and a macron over the N, and that the browser network panel lists ten loaded font files.

```bash
python -m http.server 8123
# in a second terminal:
curl -s -o /dev/null -w "%{http_code}\n" http://127.0.0.1:8123/fonts/UbokNwed-Light.woff2
```

Expected result: HTTP status `200`, and the specimen page shows the full wordmark with ten loaded fonts.

## Agent Skill and MCP

This repository does not ship an agent skill or an MCP server. Agents work with it the same way a person does: read this README, open the static site at `index.html`, and run the Python scripts in `scripts/` with the commands listed under [Development Commands](#development-commands). No hidden tool surface or network service is involved.

## Core Concepts

| Concept | What it means here |
| --- | --- |
| **Family** | One of the three voices: Ubọk N̄wed (serif), Ubọk N̄wed Sans or Ubọk N̄wed Mono. |
| **Style** | A static font file with a fixed weight and slope, such as Light 300 or Sans Bold 700. Ten styles ship today. |
| **Name glyphs** | ọ (U+1ECD) and Ọ (U+1ECC) are drawn glyphs; N̄ is the letter N followed by combining macron U+0304, positioned by GPOS mark anchors. |
| **GPOS mark feature** | A positioning rule in every font that centres U+0304 above the preceding base letter, which is what makes N̄ set correctly. |
| **Static font** | A single-weight TTF or WOFF2 file; the project ships no variable axes. |
| **Specimen site** | The static `index.html` page that loads the fonts and provides live testers, feature examples and a glyph inspector. |

## Configuration, Privacy and Safety

### Configuration

| Setting | Where | Default | What it controls |
| --- | --- | --- | --- |
| `uboknwed-theme` | Browser `localStorage` | dark | Remembers the light or dark appearance chosen with the theme button. |
| `UBOKNWED_SERIF_SOURCE` | Environment variable | `scripts/.cache/serif-source.woff2` | Path to the licensed reference source used by `scripts/build_serif_ref.py`. |

The site has no configuration file. To preview on another port, pass it to the server, for example `python -m http.server 9000`.

### Privacy and safety

- **Data stored:** one appearance preference, `uboknwed-theme`, in browser `localStorage`.
- **Data sent out:** nothing. The site loads no analytics, trackers, remote fonts or third-party scripts. The footer email form validates the address and shows a confirmation message locally; it does not transmit or store the address.
- **Accounts:** none required for any part of the project.
- **Safety rules:** fonts and site files are static assets; the build scripts write only inside the repository (`fonts/`, `docs/`, `scripts/.cache/`, `glyphdata.js`, `UbokNwed-Fonts.zip`). Do not commit the licensed reference source in `scripts/.cache/`.

## Honest Limits

- **No variable fonts.** Every weight is a separate static file, so a page that needs intermediate weights must pick the nearest style.
- **Unhinted outlines and an oblique serif italic.** The TTFs are unhinted, and the serif Light Italic is a 0.20 shear of the Light cut rather than separately drawn italic forms.
- **Sans and Mono are partial Basic Latin.** Both cover A-Z, a-z, 0-9, basic punctuation, ọ, Ọ and U+0304, but not `` $ % & < > @ [ ] ^ _ ` { | } ~ ``, currency or symbol blocks. Neither has kerning or GSUB features beyond the GPOS mark anchor.
- **Serif depends on a licensed reference.** The four serif styles are built from the project's licensed light editorial reference; the reference cache is not in the repository, so the serif cannot be rebuilt from a clean clone without that source.
- **Not verified:** the specimen site has been tested in Chrome only, not in Firefox or Safari, and the fonts have not been tested in InDesign, Illustrator or Figma for this release.

## Repository Map

```text
Ubok-Nwed/
  fonts/                  Ten static styles, TTF + WOFF2 (UbokNwed-*, UbokNwedSans-*, UbokNwedMono-*)
  scripts/                Font builders, font audit, zip and PDF builders, glyph data generator
  scripts/.cache/         Git-ignored cache for the licensed serif reference source
  docs/                   Design brief, licence note, audit notes, PDF specimen, site screenshot
  index.html              Specimen site entry page
  site.css, site.js       Site styles and interactions
  site-data.js            Styles, OpenType features and in-use gallery content
  glyphdata.js            Glyph inspector data generated from the serif
  favicon.svg             Site icon
  UbokNwed-Fonts.zip      Download package with all fonts, licence and notices
  LICENSE.md              MIT License text
  NOTICE.md               Third-party tool notices and serif source note
  README.md               This file
  docs/README.md          Mirror copy of this README
```

Everything else is generated or optional: `scripts/.cache/` holds the git-ignored serif reference, `scripts/__pycache__/` is Python bytecode, and `docs/audit/REA-BASELINE.md` records the release audit notes.

## Development Commands

**Prerequisites for development:** Python 3.10 or newer, plus `pip install fonttools brotli pathops playwright`. The PDF builder launches headless Chrome from `C:\Program Files\Google\Chrome\Application\chrome.exe`; adjust that path in `scripts/build_specimen_pdf.py` on other machines. Rebuilding the serif also needs the licensed reference source.

| Task | Command |
| --- | --- |
| Install dependencies | `pip install fonttools brotli pathops playwright` |
| Run locally | `python -m http.server 8123` |
| Build serif fonts | `python scripts/build_serif_ref.py` |
| Build sans and mono fonts | `python scripts/build_v2.py` |
| Regenerate glyph inspector data | `python scripts/gen_glyphdata.py` |
| Build download package | `python scripts/build_fonts_zip.py` |
| Build PDF specimen | `python scripts/build_specimen_pdf.py` |
| Audit built fonts | `python scripts/audit_fonts.py` |
| Run tests | No automated test suite yet; see [Standard Procedure](#standard-procedure) for the manual checks |

Both font builders write TTF and WOFF2 files into `fonts/`. The serif builder reads `scripts/.cache/serif-source.woff2` unless `UBOKNWED_SERIF_SOURCE` is set. The PDF builder uses Playwright with local Chrome and writes `docs/UbokNwed-Specimen.pdf`. The site needs no build step.

## FAQ / Troubleshooting

### Do I need to build anything to use the fonts?

No. Install the TTF files from `UbokNwed-Fonts.zip` or link the WOFF2 files from `fonts/`. The specimen site is plain HTML, CSS and JavaScript.

### Why does N̄ show a separate macron in some apps?

N̄ is the letter N followed by combining macron U+0304. Apps that support OpenType GPOS mark positioning place the macron automatically through the font's `mark` feature. Older or simpler text engines may ignore the anchor and leave the macron on its own.

### The wordmark falls back to Georgia

**Cause:** the browser could not load `fonts/UbokNwed-Light.woff2`, usually because the page was opened straight from disk or the server is running in a different folder.
**Fix:** run `python -m http.server 8123` from the repository root and open `http://127.0.0.1:8123/index.html`.

### `scripts/build_serif_ref.py` exits with "serif source missing"

**Cause:** the licensed reference source is not in the git-ignored cache.
**Fix:** place the source at `scripts/.cache/serif-source.woff2` or set `UBOKNWED_SERIF_SOURCE` to its path. The sans and mono build does not need it.

## Status and Roadmap

Current release: **0.5** (2 January 2027). The rename to Ubọk N̄wed, the name glyphs, deterministic builds, the font audit script and this README are done; the font and site hardening below is next.

**Next**

- Add the remaining Basic Latin symbols (`` $ % & < > @ [ ] ^ _ ` { | } ~ ``), accented Latin, kerning and OpenType features to Sans and Mono.
- Publish automated tests around `scripts/audit_fonts.py` and the specimen site checks.

**Later**

- Variable `wght` axes and drawn serif italics.
- Hinting for small sizes and wider language coverage.

**Not planned**

- A separate commercial or trial edition. The family is MIT licensed and every style ships in the free download.

Version history lives in the commit log and on the [releases page](https://github.com/ArchibongHQ/Ubok-Nwed/releases), not in this README.

## Contributing

Contributions are welcome. There is no separate contributing guide yet; the short version:

1. Open an issue before large changes, so work is not duplicated.
2. Branch from `main` and keep commits small and single-purpose.
3. Rebuild any fonts you touch with the scripts in `scripts/` and check the site locally.
4. Open a pull request describing what changed and why.

## Support

- **Bug reports and feature requests:** [open an issue](https://github.com/ArchibongHQ/Ubok-Nwed/issues) with your browser or app version, the font style involved and the steps to reproduce.
- **Questions:** open an issue on the repository and describe what you are trying to set.
- **Security reports:** open a private security advisory through the repository's Security tab.
- **Response expectation:** best effort, from a single maintainer.

## Legal and Privacy

Ubọk N̄wed is a set of static font files and a static website. Nothing in the project collects data, runs a server or provides legal or financial advice.

- **Your data:** the only stored value is the `uboknwed-theme` preference in your browser's local storage.
- **Third-party services:** none at runtime. GitHub hosts the repository and the specimen site.
- **Not advice:** the fonts and specimen are design tools, not professional advice.
- **Full texts:** [LICENSE.md](LICENSE.md) and [NOTICE.md](NOTICE.md).

## Licence

Ubọk N̄wed is released under the **MIT License** (SPDX: `MIT`).

In plain English: you can use, copy, modify, merge, publish, distribute, sublicense and sell the fonts, site and scripts, including in commercial work, as long as the copyright notice and permission notice are included. The software is provided as is, without warranty.

Copyright (c) 2027 Peter Archibong. The full, binding text is in [LICENSE.md](LICENSE.md). Third-party tool notices and the note on the licensed serif reference are in [NOTICE.md](NOTICE.md).

## Maintainer Note

Maintained by Peter Archibong (ArchibongHQ). The family started as a serif design exercise and grew into a three-part system; the aim is to keep the build scripts and the specimen site small enough for one person to maintain.

If Ubọk N̄wed is useful in your work, star the repository or send a specimen you set with it.

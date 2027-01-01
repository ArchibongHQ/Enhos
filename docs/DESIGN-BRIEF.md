# Enhös — Design Brief v1.0

**Type family:** Enhös (original work; © Peter Archibong)
**Classification:** Neo-grotesque sans, engineered for text and interface use
**Family scope:** Variable Roman (wght 200–900), Variable Italic (wght 200–900), Enhös Mono 400

## 1. Proportions & Anatomy
- UPM 1000
- Cap height 720 (72% of em) — slightly taller caps than average for a confident text voice
- x-height 540 (54% of em) — generous, interface-first, keeps small sizes open
- Ascender 800, Descender −250 — deep descenders give the italic and lowercase tail glyphs room
- Bowl counter width: ~58% of stem-to-stem gap at 400; counters stay optically even, not mathematically even
- Diagonals (A, V, W, k, x, y) thinned ~7% vs vertical stems to correct optical weight

## 2. Stroke Weight & Contrast
- Contrast ratio (thinnest bowl stroke / stem) ≈ 1 : 1.45 at Regular
- Weight axis curve: light weights lose less stem than they gain counter (flatter curve at the light end), heavy weights gain more stem and less counter (steeper at the heavy end) — prevents hairline collapse and ink-blob heavy ends
- Horizontal bars thinned ~88% of vertical stems
- Terminals: flat, horizontal-cut with a 4-unit shear on lowercase; vertical terminals blunt-cut

## 3. Structural Classification & Terminals
- Neo-grotesque skeleton: closed apertures on c/e/s, single-storey a (default) with ss01 double-storey, single-storey g (default) with ss02 double-storey
- Junctions: low-branching on n/m/u/r (branch sits just above baseline third), tight and sturdy at heavy weights
- G: open spur, no crossbar curl; R: straight leg, no kick; a: compact bowl, minimal top overlap

## 4. Custom Quirks & Differentiators (Enhös-only)
- **Q tail:** detached-look tail exiting from the bowl's lower-right at a 40° angle
- **t:** short, flat crossbar angled 2° upward, stem terminates blunt at x-height
- **y:** straight tail, no curl
- **1:** flat flag with full base serif-bar; **7:** optional ss03 slab crossbar (roadmap)
- **Ø/ø:** slash passing through the bowl center at a 12° overshoot (roadmap, extended Latin)
- Figures: lining by default; `tnum` tabular widths; `zero` slashed zero (roadmap for v0.2)
- Rhythm: slightly tight sidebearings on straight-sided glyphs (H, I, n, u), generous on round glyphs — even typographic colour at paragraph scale
- Ligatures: fi, fl, ffi, ffl (`liga`)

## 5. Mono 400 (Enhös Mono)
- Fixed advance 600/1000em
- x-height matched to Roman 400 (540); stems +2 units to survive low-DPI code editors
- Clear 0/O, 1/l/I disambiguation; slashed zero default in Mono

## 6. Metrics (deltas vs reference category norms)
| Parameter | Enhös | Rationale |
|---|---|---|
| UPM | 1000 | industry standard tooling |
| Cap | 720 | taller voice, better UI pairing |
| x-height | 540 | small-size legibility |
| Asc/Desc | 800 / −250 | no clipping with line-gap 0 |
| Default spacing | tight straights, open rounds | even colour |

## 7. Features (v1 target)
`liga`, `calt` (roadmap), `ccmp`, `tnum`, `case`, `ordn`, `sups`, `ss01`, `ss02`, `zero` (v0.2), `locl` (roadmap)

## 8. Roadmap
- v0.1: Basic Latin glyph set, 3 masters (200/400/900) → variable Roman + Italic (parametric slant), Mono 400, liga/tnum/kern basics
- v0.2: Latin Extended-A, slashed zero, ordn/sups, full class kerning
- v0.3: cursive italic masters (true drawn, not slanted), Arabic (stretch)

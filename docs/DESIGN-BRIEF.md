# Ubọk N̄wed — Design Brief v2.0 (supersedes v1.0)

**Type family:** Ubọk N̄wed (original work; © Peter Archibong)
**Classification:** Transitional / editorial display **serif** — high stroke contrast, bracketed serifs, ball terminals
**Family scope:** Roman (Regular 400, Medium 500, Semibold 600), Italic, Mono 400

> v1.0 described a neo-grotesque sans. That did not match the target: the reference
> look (financial editorial headline, large sizes) is a high-contrast serif. v2.0
> corrects the direction. Original outlines only — nothing copied from any font.

## 1. Target look (what v2.0 must achieve)
- **Category:** serif, not sans. Visible bracketed/slab serifs on stems and arms.
- **Contrast:** high. Stems thick, horizontals/hairlines thin (~1 : 2.6 at Regular),
  thinnest at hairlines, curved bowls modulated (thick sides, thin top/bottom).
- **Terminals:** ball terminals on `c`, `s`, `a`, `r`, `f`, `y`, `C`, `S`, `G`; pointed
  or sheared ends on diagonals (`v`, `w`, `y`, `A`, `V`, `W`).
- **Colour:** editorial warmth — slightly condensed proportions, generous x-height
  relative to cap, open counters, large display sizes first, text sizes legible.

## 2. Proportions & Anatomy
| Parameter | Value |
|---|---|
| UPM | 1000 |
| Cap height | 700 |
| x-height | 490 |
| Ascender | 760 |
| Descender | −220 |
| Overshoot (round) | 12 / 14 |
| Stem (Regular) | 78 |
| Hairline / thin stroke | 28 (≈ 0.36 stem) |
| Serif thickness | 22 |
| Serif extension | 42 each side of stem |

- Diagonal thick strokes ≈ 0.95 × stem; diagonal thin strokes ≈ hairline × 1.05.
- Curved bowls: thick at 3/9 o'clock, thin at 12/6 o'clock.
- Brackets: serifs join stems with small concave fillets (approximated by short
  curves at large sizes, rectangular at small sizes).

## 3. Structural classification
- Transitional-to-didone axis: moderate stroke modulation, moderate serif
  bracketing (not hairline-thin didone, not slab).
- Axis: vertical stress.
- Terminals: ball terminals where the stroke ends freely (c, s, a, r, f, y);
  hook terminals on `t`, `j`.
- Serif logic: stems get top+bottom serifs; arms get vertical end serifs;
  ascenders/descenders shortened serifs; round letters serifless.

## 4. Custom quirks (Ubọk N̄wed-only)
- **Ball terminals** slightly oversized (radius ≈ 0.42 × stem) and pulled 10 units
  outward for extra sparkle at display sizes.
- **`g`** single-bowl with ear ball, shallow descender loop.
- **`y`** descender ends in a ball, not a point.
- **`Q`** tail crosses the bowl and ends in a small ball.
- Figures: lining by default, slightly narrow; `1` with full base serif + flag.
- **Mono 400:** same skeleton, hairlines raised to ~0.42 × stem for low-dpi code.

## 5. Styles (v0.3 build — three-family system)

Reference audit of griffin.com shows the site sets three faces: an editorial display
serif for headlines (light weight), a neo-grotesque variable sans for interface/body,
and a mono for code. Ubọk N̄wed mirrors that hierarchy with original designs:

- **Ubọk N̄wed** (editorial serif): Light 300, Regular 400, Medium 500, Italic 400
- **Ubọk N̄wed Sans** (neo-grotesque): Regular 400, Medium 500, Bold 700, Black 900, Italic 400
- **Ubọk N̄wed Mono**: Regular 400 (fixed 600-unit advance)

Variable `wght` axis remains planned.

## 6. Features (target, roadmap unchanged)
`liga`, `tnum`, `case`, `zero`, `ss01`/`ss02`; kerning, extended Latin, hinting later.

## 7. Acceptance for this build
- A rendered specimen at display sizes reads immediately as the screenshot's
  category: high-contrast serif with ball terminals and bracketed serifs.
- Full Basic Latin A–Z/a–z/0–9 + punctuation present in every style.
- Fonts load as TTF/WOFF2; site updated; pushed.

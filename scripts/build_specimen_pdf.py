"""Render docs/UbokNwed-Specimen.pdf from a generated print HTML using local fonts + Chrome."""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = Path(HERE).resolve().parent
FONTS = ROOT / 'fonts'
OUT = ROOT / 'docs' / 'UbokNwed-Specimen.pdf'
TMP = ROOT / 'scripts' / '.cache' / 'specimen.html'

FACES = [
    ('Ubọk N̄wed', 'normal', 300, 'UbokNwed-Light.woff2'),
    ('Ubọk N̄wed', 'italic', 300, 'UbokNwed-Italic.woff2'),
    ('Ubọk N̄wed', 'normal', 400, 'UbokNwed-Regular.woff2'),
    ('Ubọk N̄wed', 'normal', 500, 'UbokNwed-Medium.woff2'),
    ('Ubọk N̄wed Sans', 'normal', 400, 'UbokNwedSans-Regular.woff2'),
    ('Ubọk N̄wed Sans', 'italic', 400, 'UbokNwedSans-Italic.woff2'),
    ('Ubọk N̄wed Sans', 'normal', 500, 'UbokNwedSans-Medium.woff2'),
    ('Ubọk N̄wed Sans', 'normal', 700, 'UbokNwedSans-Bold.woff2'),
    ('Ubọk N̄wed Sans', 'normal', 900, 'UbokNwedSans-Black.woff2'),
    ('Ubọk N̄wed Mono', 'normal', 400, 'UbokNwedMono-Regular.woff2'),
]
face_css = '\n'.join(
    "@font-face{font-family:'%s';font-style:%s;font-weight:%d;src:url('%s') format('woff2');}" % (
        fam, style, wt, (FONTS / f).as_uri()) for fam, style, wt, f in FACES)

SERIF = "'Ubọk N̄wed', Georgia, serif"
SANS = "'Ubọk N̄wed Sans', Helvetica, Arial, sans-serif"
MONO = "'Ubọk N̄wed Mono', Consolas, monospace"

styles = [
    ('Light', 300, 'normal', SERIF), ('Light Italic', 300, 'italic', SERIF),
    ('Regular', 400, 'normal', SERIF), ('Medium', 500, 'normal', SERIF),
    ('Sans Regular', 400, 'normal', SANS), ('Sans Italic', 400, 'italic', SANS),
    ('Sans Medium', 500, 'normal', SANS), ('Sans Bold', 700, 'normal', SANS),
    ('Sans Black', 900, 'normal', SANS), ('Mono Regular', 400, 'normal', MONO),
]
style_rows = '\n'.join(
    '<div class="srow"><span class="sname" style="font-family:%s;font-weight:%d;font-style:%s">%s</span><span class="swt">%d</span></div>' % (
        fam, wt, st, nm, wt) for nm, wt, st, fam in styles)

specimens = [
    ('Light', 300, 'normal', SERIF, 'Counterclockwise'),
    ('Light Italic', 300, 'italic', SERIF, 'Uncharacteristically'),
    ('Regular', 400, 'normal', SERIF, 'Phenomenological'),
    ('Medium', 500, 'normal', SERIF, 'Institutionalization'),
    ('Sans Regular', 400, 'normal', SANS, 'Comprehensibility'),
    ('Sans Italic', 400, 'italic', SANS, 'Interdisciplinary'),
    ('Sans Medium', 500, 'normal', SANS, 'Electroencephalograph'),
    ('Sans Bold', 700, 'normal', SANS, 'Mischaracterization'),
    ('Sans Black', 900, 'normal', SANS, 'Overintellectualizing'),
    ('Mono Regular', 400, 'normal', MONO, 'const uboknwed = 0.400;'),
]
from fontTools.ttLib import TTFont
FONT_FILES = {
    ('Light', 300, 'normal'): 'UbokNwed-Light.ttf', ('Light Italic', 300, 'italic'): 'UbokNwed-Italic.ttf',
    ('Regular', 400, 'normal'): 'UbokNwed-Regular.ttf', ('Medium', 500, 'normal'): 'UbokNwed-Medium.ttf',
    ('Sans Regular', 400, 'normal'): 'UbokNwedSans-Regular.ttf', ('Sans Italic', 400, 'italic'): 'UbokNwedSans-Italic.ttf',
    ('Sans Medium', 500, 'normal'): 'UbokNwedSans-Medium.ttf', ('Sans Bold', 700, 'normal'): 'UbokNwedSans-Bold.ttf',
    ('Sans Black', 900, 'normal'): 'UbokNwedSans-Black.ttf', ('Mono Regular', 400, 'normal'): 'UbokNwedMono-Regular.ttf',
}

def fit_pt(word, nm, wt, st, max_pt=52, width_pt=486):
    f = TTFont(str(FONTS / FONT_FILES[(nm, wt, st)]))
    cmap = f.getBestCmap(); hmtx = f['hmtx']; upm = f['head'].unitsPerEm
    units = sum(hmtx[cmap[ord(c)]][0] for c in word if ord(c) in cmap) / upm
    return round(min(max_pt, width_pt / units), 1)

spec_html = '\n'.join(
    '<div class="sp"><div class="spl"><b>%s</b><span>wt %d</span></div><div class="spw" style="font-family:%s;font-weight:%d;font-style:%s;font-size:%spt">%s</div></div>' % (
        nm, wt, fam, wt, st, fit_pt(word, nm, wt, st), word) for nm, wt, st, fam, word in specimens)

features = [
    ('liga', 'Standard ligatures', 'office flow Thames'),
    ('dlig', 'Discretionary ligatures', 'action strict instant'),
    ('tnum', 'Tabular numerals', '1111 8888 0123 4567'),
    ('onum', 'Oldstyle numerals', '012 345 678 9'),
    ('zero', 'Slashed zero', '0 O o 0123456789'),
    ('frac', 'Fractions', '1/2 3/4 7/16'),
    ('sups', 'Superiors', 'Ubọk N̄wed2 cm3 1st'),
    ('sinf', 'Inferiors', 'H2O CO2'),
    ('ordn', 'Ordinals', 'No 12 no 3'),
    ('smcp', 'Small capitals', 'Ubọk N̄wed editorial'),
    ('c2sc', 'Small capitals from capitals', 'UBỌK N̄WED EDITORIAL'),
    ('case', 'Case-sensitive forms', '(Ubọk N̄wed) [A—Z]'),
    ('ss01', 'Alternate bullet', '• List item'),
]
feat_html = '\n'.join(
    '<div class="fr"><code>%s</code><div><b>%s</b><div class="fex" style="font-feature-settings:\'%s\' 1">%s</div></div></div>' % (
        tag, label, tag, ex) for tag, label, ex in features)

GLYPHS = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ abcdefghijklmnopqrstuvwxyz Ọ ọ 0123456789 &@.,;:!?()[]{}—–-«»„“”‚‘’/\\*#%‰€$£¥¢+=<>±×÷'
glyph_html = ''.join('<span>%s</span>' % ('&nbsp;' if c == ' ' else c) for c in GLYPHS)

HTML = '''<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Ubọk N̄wed — Specimen</title>
<style>
%s
@page{size:A4;margin:0}
*{box-sizing:border-box}
html,body{margin:0;padding:0;background:#000;color:#fff;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.page{width:210mm;height:297mm;position:relative;overflow:hidden;padding:18mm 16mm 16mm;page-break-after:always;background:#000;color:#fff}
.page:last-child{page-break-after:auto}
.page.light{background:#f4f1ea;color:#111}
.top{display:flex;justify-content:space-between;font:400 8pt %s;letter-spacing:.14em;text-transform:uppercase;opacity:.7}
.foot{position:absolute;left:16mm;right:16mm;bottom:10mm;display:flex;justify-content:space-between;font:400 7.5pt %s;opacity:.6}
h1{font:300 90pt/0.84 %s;letter-spacing:-.02em;margin:0}
h2{font:300 34pt/1 %s;letter-spacing:-.01em;margin:0 0 4mm}
.kicker{font:400 8.5pt %s;letter-spacing:.16em;text-transform:uppercase;margin-bottom:6mm;opacity:.75}
.lead{font:300 20pt/1.22 %s;max-width:150mm;margin:8mm 0 0}
.dot{color:#e0271b}
.cover{display:flex;flex-direction:column;justify-content:space-between}
.cover .meta{display:flex;gap:10mm;font:400 8.5pt/1.5 %s;max-width:150mm}
.cover .meta b{display:block;font-weight:500;letter-spacing:.12em;text-transform:uppercase;font-size:7.5pt;opacity:.6;margin-bottom:1mm}
.srow{display:flex;align-items:baseline;justify-content:space-between;border-bottom:.3pt solid rgba(0,0,0,.18);padding:2.6mm 0 1.6mm}
.page.light .srow{border-color:rgba(0,0,0,.16)}
.sname{font-size:30pt;line-height:1}
.swt{font:400 8pt %s;opacity:.55}
.sp{margin-bottom:5.2mm}
.spl{display:flex;gap:4mm;align-items:baseline;font:400 7.5pt %s;letter-spacing:.1em;text-transform:uppercase;opacity:.6;margin-bottom:1.2mm}
.spw{font-size:52pt;line-height:.9;letter-spacing:-.015em;white-space:nowrap}
.para{font-size:15pt;line-height:1.34;max-width:165mm;margin-top:4mm}
.para.mono{font:400 10pt/1.55 %s}
.para.sans{font:400 15pt/1.42 %s}
.fr{display:flex;gap:8mm;padding:2.2mm 0;border-bottom:.3pt solid rgba(0,0,0,.14);align-items:baseline}
.fr code{font:400 8pt %s;width:12mm;opacity:.7;flex:none}
.fr b{font:500 8.5pt %s;display:block;margin-bottom:.6mm}
.fex{font:300 20pt/1.1 %s}
.glyphs{font:300 25pt/1.55 %s;letter-spacing:.01em;word-spacing:6pt}
.glyphs span{display:inline-block;margin-right:1.2mm}
.cols{display:flex;gap:12mm}
.cols>div{flex:1}
.small{font:400 9pt/1.55 %s;opacity:.75}
.end{display:flex;flex-direction:column;justify-content:center;height:100%%}
</style></head><body>

<section class="page cover">
  <div class="top"><span>Ubọk N̄wed Type Foundry</span><span>Specimen · v0.5 · 2027</span></div>
  <div>
    <div class="kicker">Editorial serif · Neo-grotesque sans · Mono</div>
    <h1>Ubọk N̄wed<span class="dot">.</span></h1>
    <p class="lead">A three-part type system for editorial headlines, interface text and code. Three families, one grid.</p>
  </div>
  <div class="meta">
    <div><b>Designer</b>Peter Archibong</div>
    <div><b>Styles</b>Ten styles, TTF + WOFF2</div>
    <div><b>Glyphs</b>711 in the serif, 420 mapped codepoints</div>
  </div>
  <div class="foot"><span>© 2027 Peter Archibong · MIT License</span><span>archibonghq.github.io/Ubok-Nwed</span></div>
</section>

<section class="page light">
  <div class="top"><span>Ubọk N̄wed</span><span>01 — Styles</span></div>
  <div class="kicker" style="margin-top:10mm">The family</div>
  <h2>Ten styles,<br>three voices</h2>
  %s
  <p class="small" style="margin-top:6mm;max-width:150mm">Ubọk N̄wed carries display and editorial text; Ubọk N̄wed Sans handles interface, body copy and captions; Ubọk N̄wed Mono keeps code, tables and figures in column. All three share a 1000-unit em and closely matched proportions.</p>
  <div class="foot"><span>Ubọk N̄wed — Specimen</span><span>01</span></div>
</section>

<section class="page light">
  <div class="top"><span>Ubọk N̄wed</span><span>02 — Display specimens</span></div>
  <div style="margin-top:9mm">
  %s
  </div>
  <div class="foot"><span>Ubọk N̄wed — Specimen</span><span>02</span></div>
</section>

<section class="page light">
  <div class="top"><span>Ubọk N̄wed</span><span>03 — Text</span></div>
  <div style="margin-top:10mm">
    <div class="kicker">Long-form text</div>
    <h2>Reading at<br>every size</h2>
    <p class="para" style="font-family:%s;font-weight:300">Ubọk N̄wed began with a headline: one line, set large enough to hold a room. The serif does that work with firm stems, fine hairlines and long, quiet serifs. Around it, Ubọk N̄wed Sans keeps the page legible at reading size, and Ubọk N̄wed Mono keeps figures in their columns.</p>
    <p class="para sans" style="font-family:%s;font-weight:400">Set a page in one family or all three — the proportions are shared, so the rhythm holds. The family is released under the MIT License for print, web, product and broadcast, with static styles for every role. Open counters and low contrast keep long passages calm at 14–18 px.</p>
    <p class="para mono" style="font-family:%s">const uboknwed = { family: 'Ubọk N̄wed', serif: 300, sans: [400, 500, 700, 900], mono: 400 }; // 600-unit advance, no surprises.</p>
    <p class="para" style="font-family:%s;font-weight:300;font-style:italic">Italic leans forward without raising its voice — a gentle slope drawn for emphasis, captions, pull quotes and asides.</p>
  </div>
  <div class="foot"><span>Ubọk N̄wed — Specimen</span><span>03</span></div>
</section>

<section class="page light">
  <div class="top"><span>Ubọk N̄wed</span><span>04 — OpenType features</span></div>
  <div style="margin-top:9mm">
    <div class="kicker">OpenType</div>
    <h2>Thirteen features,<br>one toggle each</h2>
    %s
  </div>
  <div class="foot"><span>Ubọk N̄wed — Specimen</span><span>04</span></div>
</section>

<section class="page light">
  <div class="top"><span>Ubọk N̄wed</span><span>05 — Glyphs</span></div>
  <div style="margin-top:10mm">
    <div class="kicker">Character set</div>
    <h2>Basic Latin and<br>extended Latin</h2>
    <div class="glyphs">%s</div>
    <p class="small" style="margin-top:8mm;max-width:150mm">The serif carries 711 glyphs and 420 mapped codepoints, including small capitals, oldstyle and tabular figures, superiors, inferiors, fractions, accented Latin, ordinals, ọ, Ọ and the combining macron U+0304. Sans and Mono carry 86 glyphs and 85 mapped codepoints: Basic Latin, core punctuation and currency, ọ, Ọ and the combining macron U+0304.</p>
  </div>
  <div class="foot"><span>Ubọk N̄wed — Specimen</span><span>05</span></div>
</section>

<section class="page">
  <div class="top"><span>Ubọk N̄wed Type Foundry</span><span>Licensing</span></div>
  <div class="end">
    <div class="kicker">Licence</div>
    <h1 style="font-size:56pt;line-height:1">Ubọk N̄wed is free<br>and open source.</h1>
    <p class="lead" style="font-size:14pt;max-width:155mm">Released under the MIT License: free to use, modify, distribute and sell, including in commercial work, provided the copyright notice and permission notice are included.</p>
    <p class="small" style="margin-top:8mm;max-width:155mm">Full terms: LICENSE.md · Repository: github.com/ArchibongHQ/Ubok-Nwed · Specimen site: archibonghq.github.io/Ubok-Nwed</p>
  </div>
  <div class="foot"><span>© 2027 Peter Archibong · MIT License</span><span>Ubọk N̄wed — Specimen</span></div>
</section>

</body></html>
''' % (face_css, MONO, SANS, SERIF, SERIF, SANS, SERIF, SANS, MONO, SANS, MONO, SANS, MONO, SANS, SERIF, SERIF, SANS, style_rows, spec_html, SERIF, SANS, MONO, SERIF, feat_html, glyph_html)

TMP.parent.mkdir(parents=True, exist_ok=True)
TMP.write_text(HTML, encoding='utf-8')

with sync_playwright() as p:
    b = p.chromium.launch(executable_path=r'C:\Program Files\Google\Chrome\Application\chrome.exe', headless=True)
    pg = b.new_page()
    pg.goto(TMP.as_uri(), wait_until='load')
    pg.evaluate('document.fonts.ready')
    pg.wait_for_timeout(800)
    pg.pdf(path=str(OUT), format='A4', print_background=True, margin={'top': '0', 'bottom': '0', 'left': '0', 'right': '0'}, prefer_css_page_size=True)
    b.close()
print('wrote', OUT, os.path.getsize(OUT), 'bytes')

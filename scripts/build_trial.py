"""Build Enhos-Trial.zip: evaluation-only subset fonts (renamed, fsType=2, Latin-1 scope)."""
import os, shutil, zipfile
from fontTools.ttLib import TTFont
from fontTools import subset

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..'))
FONTS = os.path.join(ROOT, 'fonts')
STAGE = os.path.join(ROOT, 'scripts', '.cache', 'Enhos-Trial')
OUT = os.path.join(ROOT, 'Enhos-Trial.zip')

FILES = [
    ('Enhos-Light.ttf', 'Enhös', 'Light', 'EnhosTrial-Light'),
    ('Enhos-Italic.ttf', 'Enhös', 'Italic', 'EnhosTrial-Italic'),
    ('Enhos-Regular.ttf', 'Enhös', 'Regular', 'EnhosTrial-Regular'),
    ('Enhos-Medium.ttf', 'Enhös', 'Medium', 'EnhosTrial-Medium'),
    ('EnhosSans-Regular.ttf', 'Enhös Sans', 'Regular', 'EnhosSansTrial-Regular'),
    ('EnhosSans-Italic.ttf', 'Enhös Sans', 'Italic', 'EnhosSansTrial-Italic'),
    ('EnhosSans-Medium.ttf', 'Enhös Sans', 'Medium', 'EnhosSansTrial-Medium'),
    ('EnhosSans-Bold.ttf', 'Enhös Sans', 'Bold', 'EnhosSansTrial-Bold'),
    ('EnhosSans-Black.ttf', 'Enhös Sans', 'Black', 'EnhosSansTrial-Black'),
    ('EnhosMono-Regular.ttf', 'Enhös Mono', 'Regular', 'EnhosMonoTrial-Regular'),
]

UNICODES = list(range(0x20, 0x7F)) + list(range(0xA0, 0x100)) + [0x2013, 0x2014, 0x2018, 0x2019, 0x201C, 0x201D, 0x2022, 0x2026, 0x20AC, 0x2122]

def set_name(font, nid, value):
    for rec in list(font['name'].names):
        if rec.nameID == nid:
            font['name'].removeNames(nameID=nid)
            break
    font['name'].setName(value, nid, 3, 1, 0x409)

os.makedirs(STAGE, exist_ok=True)
for f in os.listdir(STAGE):
    p = os.path.join(STAGE, f)
    if os.path.isdir(p):
        shutil.rmtree(p)
    else:
        os.remove(p)

for src, fam, sub, ps in FILES:
    font = TTFont(os.path.join(FONTS, src))
    opts = subset.Options()
    opts.layout_features = ['*']
    opts.name_IDs = ['*']
    opts.notdef_outline = True
    opts.glyph_names = True
    opts.drop_tables += ['DSIG']
    sub_ = subset.Subsetter(opts)
    sub_.populate(unicodes=UNICODES)
    sub_.subset(font)
    # rename to Trial families
    full = fam + ' Trial ' + sub if sub != 'Regular' else fam + ' Trial'
    set_name(font, 1, fam + ' Trial')
    set_name(font, 2, sub)
    set_name(font, 3, full + ' Trial v0.3')
    set_name(font, 4, full)
    set_name(font, 6, ps)
    for nid in (16, 17, 21, 22):
        try:
            font['name'].removeNames(nameID=nid)
        except Exception:
            pass
    font['OS/2'].fsType = 2
    font['name'].setName('Evaluation only. Not for commercial use. (c) 2027 Peter Archibong. See TRIAL.txt.', 10, 3, 1, 0x409)
    out = os.path.join(STAGE, ps + '.ttf')
    font.save(out)
    print('built', os.path.basename(out), 'glyphs', font['maxp'].numGlyphs, 'cmap', len(font.getBestCmap()))

with open(os.path.join(STAGE, 'TRIAL.txt'), 'w', encoding='utf-8') as f:
    f.write('''ENHÖS TRIAL FONTS — EVALUATION ONLY
(c) 2027 Peter Archibong. All rights reserved.

These trial fonts are supplied so you can evaluate Enhös, Enhös Sans and Enhös Mono
in your own documents. They are a Latin-1 subset of the full family, renamed
"... Trial" and flagged restricted-embedding (fsType = 2).

You MAY:
  - install and use them for internal evaluation and mock-ups;
  - share them unmodified with colleagues inside your organisation for the same purpose.

You MAY NOT:
  - use them in any commercial, published or client-facing output;
  - embed them in websites, apps, products or documents distributed outside your organisation;
  - modify, rename, sublicense, sell or redistribute them.

A commercial licence is required for any production use. See docs/EULA.md in the
repository or contact the foundry.
''')

if os.path.exists(OUT):
    os.remove(OUT)
with zipfile.ZipFile(OUT, 'w', zipfile.ZIP_DEFLATED) as z:
    for f in sorted(os.listdir(STAGE)):
        z.write(os.path.join(STAGE, f), 'Enhos-Trial/' + f)
print('wrote', OUT, os.path.getsize(OUT), 'bytes')

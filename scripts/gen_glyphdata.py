import json, os, unicodedata
from fontTools.ttLib import TTFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..'))
font = TTFont(os.path.join(ROOT, 'fonts', 'UbokNwed-Light.ttf'))
cmap = font.getBestCmap()

groups = {'Uppercase': [], 'Lowercase': [], 'Numerals': [], 'Punctuation': [], 'Symbols & currency': [],
          'Uppercase accents': [], 'Lowercase accents': [], 'Miscellaneous': []}
for cp in sorted(cmap):
    ch = chr(cp)
    if cp < 0x21 or cp in (0xA0, 0xAD) or ch.isspace() or unicodedata.category(ch) in ('Cc', 'Cf', 'Mn', 'Zl', 'Zp'):
        continue
    name = cmap[cp]
    cat = unicodedata.category(ch)
    if 'A' <= ch <= 'Z':
        g = 'Uppercase'
    elif 'a' <= ch <= 'z':
        g = 'Lowercase'
    elif '0' <= ch <= '9':
        g = 'Numerals'
    elif cat.startswith('P'):
        g = 'Punctuation'
    elif cat == 'Lu':
        g = 'Uppercase accents'
    elif cat == 'Ll':
        g = 'Lowercase accents'
    elif cat.startswith('S') or cat in ('No', 'Lm', 'Sk'):
        g = 'Symbols & currency'
    else:
        g = 'Miscellaneous'
    groups[g].append([ch, name])

order = ['Uppercase', 'Lowercase', 'Numerals', 'Punctuation', 'Symbols & currency', 'Uppercase accents', 'Lowercase accents', 'Miscellaneous']
data = [{'cat': k, 'items': groups[k]} for k in order if groups[k]]
out = '/* Ubọk N̄wed glyph set for the glyph inspector — generated from fonts/UbokNwed-Light.ttf */\nwindow.UBOKNWED_GLYPHS = ' + json.dumps(data, ensure_ascii=False, separators=(',', ':')) + ';\n'
with open(os.path.join(ROOT, 'glyphdata.js'), 'w', encoding='utf-8') as f:
    f.write(out)
print('groups:', [(d['cat'], len(d['items'])) for d in data], 'total', sum(len(d['items']) for d in data), 'bytes', len(out.encode('utf-8')))

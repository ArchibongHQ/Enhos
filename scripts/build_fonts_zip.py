"""Build Enhos-Fonts.zip: the full family (TTF + WOFF2) with licence and readme."""
import os, zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..'))
FONTS = os.path.join(ROOT, 'fonts')
OUT = os.path.join(ROOT, 'Enhos-Fonts.zip')

README = """ENHÖS — TYPE FAMILY
Enhös · Enhös Sans · Enhös Mono
Designer: Peter Archibong
Licence: MIT (see LICENSE.md)

Contents
  Enhös (serif)        Enhos-Light, Enhos-Regular, Enhos-Medium, Enhos-Italic   (.ttf + .woff2)
  Enhös Sans           EnhosSans-Regular, -Medium, -Bold, -Black, -Italic       (.ttf + .woff2)
  Enhös Mono           EnhosMono-Regular                                       (.ttf + .woff2)

Install the .ttf files for desktop use; use the .woff2 files on the web.
Specimen: https://archibonghq.github.io/Enhos/
Repository: https://github.com/ArchibongHQ/Enhos
"""

if os.path.exists(OUT):
    os.remove(OUT)
n = 0
with zipfile.ZipFile(OUT, 'w', zipfile.ZIP_DEFLATED) as z:
    for f in sorted(os.listdir(FONTS)):
        if f.lower().endswith(('.ttf', '.woff2')):
            z.write(os.path.join(FONTS, f), 'Enhos-Fonts/' + f)
            n += 1
    for src, dst in (('LICENSE.md', 'LICENSE.md'), ('NOTICE.md', 'NOTICE.md')):
        z.write(os.path.join(ROOT, src), 'Enhos-Fonts/' + dst)
    z.writestr('Enhos-Fonts/README.txt', README)
print('wrote', OUT, os.path.getsize(OUT), 'bytes,', n, 'font files')

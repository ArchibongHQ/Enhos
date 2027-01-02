"""Build UbokNwed-Fonts.zip: the full family (TTF + WOFF2) with licence and readme."""
import os, zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..'))
FONTS = os.path.join(ROOT, 'fonts')
OUT = os.path.join(ROOT, 'UbokNwed-Fonts.zip')

README = """UBỌK N̄WED — TYPE FAMILY
Ubọk N̄wed · Ubọk N̄wed Sans · Ubọk N̄wed Mono
Designer: Peter Archibong
Licence: MIT (see LICENSE.md)

Contents
  Ubọk N̄wed (serif)   UbokNwed-Light, UbokNwed-Regular, UbokNwed-Medium, UbokNwed-Italic  (.ttf + .woff2)
  Ubọk N̄wed Sans      UbokNwedSans-Regular, -Medium, -Bold, -Black, -Italic              (.ttf + .woff2)
  Ubọk N̄wed Mono      UbokNwedMono-Regular                                              (.ttf + .woff2)

Install the .ttf files for desktop use; use the .woff2 files on the web.
Specimen: https://archibonghq.github.io/Ubok-Nwed/
Repository: https://github.com/ArchibongHQ/Ubok-Nwed
"""

if os.path.exists(OUT):
    os.remove(OUT)
n = 0
with zipfile.ZipFile(OUT, 'w', zipfile.ZIP_DEFLATED) as z:
    for f in sorted(os.listdir(FONTS)):
        if f.lower().endswith(('.ttf', '.woff2')):
            z.write(os.path.join(FONTS, f), 'UbokNwed-Fonts/' + f)
            n += 1
    for src, dst in (('LICENSE.md', 'LICENSE.md'), ('NOTICE.md', 'NOTICE.md')):
        z.write(os.path.join(ROOT, src), 'UbokNwed-Fonts/' + dst)
    z.writestr('UbokNwed-Fonts/README.txt', README)
print('wrote', OUT, os.path.getsize(OUT), 'bytes,', n, 'font files')

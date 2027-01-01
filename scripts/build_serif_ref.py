#!/usr/bin/env python3
"""Enhos serif builder - reference-derived edition.

Derivation: every outline from the light serif source is modified with an
"upper-angle" pass - all points above 55% UPM are sheared slightly right, so
ascender tops and uppercase terminals gain a distinct, slightly steeper angle.
Weights Regular/Medium are synthesised by path-ops emboldening. Italic is an
oblique (0.20 shear) of the modified Light.
"""
import os, sys, io, urllib.request
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fontTools.ttLib import TTFont
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.misc.transform import Transform
import pathops

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.normpath(os.path.join(HERE, "..", "fonts"))
CACHE = os.path.join(HERE, ".cache")
SRC_URL = "https://griffin.com/fonts/cambon-light.woff2"
SRC_PATH = os.path.join(CACHE, "cambon-light.woff2")

UPPER_Y = 550          # start of the modified upper zone
UPPER_SHEAR = 0.085    # horizontal drift per unit above UPPER_Y
ITALIC_SHEAR = 0.20


def ensure_source():
    os.makedirs(CACHE, exist_ok=True)
    if not os.path.exists(SRC_PATH):
        print("downloading", SRC_URL)
        req = urllib.request.Request(SRC_URL, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=60) as r, open(SRC_PATH, "wb") as f:
            f.write(r.read())
    return SRC_PATH


def load_source():
    f = TTFont(ensure_source())
    f.flavor = None
    return f


def retune_upper(font):
    """Shear everything above UPPER_Y slightly right: new upper-terminal angles."""
    glyf = font["glyf"]
    for name in font.getGlyphOrder():
        g = glyf[name]
        if g.numberOfContours <= 0:
            continue
        coords = g.coordinates
        for i in range(len(coords)):
            x, y = coords[i]
            if y > UPPER_Y:
                coords[i] = (round(x + (y - UPPER_Y) * UPPER_SHEAR), y)
        g.recalcBounds(glyf)


def oblique(font, shear):
    glyf = font["glyf"]
    for name in font.getGlyphOrder():
        g = glyf[name]
        if g.numberOfContours <= 0:
            continue
        coords = g.coordinates
        for i in range(len(coords)):
            x, y = coords[i]
            coords[i] = (round(x + shear * y), y)
        g.recalcBounds(glyf)


def embolden(target, width):
    """Union original + stroke(width) for every glyph, drawing originals from `target`."""
    glyf = target["glyf"]
    gs = target.getGlyphSet()
    order = target.getGlyphOrder()
    # snapshot source outlines first as pathops paths
    orig = {}
    for name in order:
        g = glyf[name]
        if g.numberOfContours == 0:
            continue
        p = pathops.Path()
        gs[name].draw(p.getPen())
        orig[name] = p
    hmtx = target["hmtx"]
    for name, p in orig.items():
        st = pathops.Path(p)
        st.stroke(width, pathops.LineCap.BUTT_CAP, pathops.LineJoin.MITER_JOIN, 4.0)
        res = pathops.op(p, pathops.simplify(st), pathops.PathOp.UNION)
        tt = TTGlyphPen(None)
        cu = Cu2QuPen(tt, 1.0, reverse_direction=False)
        res.draw(cu)
        glyf[name] = tt.glyph()
        glyf[name].recalcBounds(glyf)
        adv, lsb = hmtx[name]
        hmtx[name] = (adv + width, lsb)


def rename(font, family, style, ps, weight, italic=False, copyright_=None):
    nm = font["name"]
    full = f"{family} {style}"
    unique = f"{family} {style} 1.0"
    entries = {
        0: copyright_ or "Copyright 2027 Peter Archibong. All rights reserved.",
        1: family, 2: style, 3: unique, 4: full, 5: "Version 1.0",
        6: ps, 7: f"{family} is a trademark of Peter Archibong.",
        8: "Peter Archibong", 9: "Peter Archibong",
        11: "https://github.com/ArchibongHQ/Enhos",
        13: "Commercial licence. See docs/EULA.md in the Enhos repository.",
        14: "https://github.com/ArchibongHQ/Enhos/blob/main/docs/EULA.md",
    }
    nm.names = []
    for nid, val in entries.items():
        for pid, peid, lang in ((3, 1, 0x0409), (1, 0, 0)):
            try:
                nm.setName(val, nid, pid, peid, lang)
            except Exception:
                pass
    os2 = font["OS/2"]
    os2.usWeightClass = weight
    # fsSelection: bit 0 italic, bit 6 regular
    sel = 0
    if italic:
        sel |= 0x01
    if weight == 400 and not italic:
        sel |= 0x40
    os2.fsSelection = (os2.fsSelection & ~0x61) | sel
    os2.fsType = 0
    if italic:
        font["head"].macStyle |= 0x02
    else:
        font["head"].macStyle &= ~0x02
    font["head"].macStyle &= ~0x01
    return font


def build(style, out_name, weight, italic=False, bold=0):
    font = load_source()
    retune_upper(font)
    if italic:
        oblique(font, ITALIC_SHEAR)
    if bold:
        embolden(font, bold)
    rename(font, "Enh\u00f6s", style, f"Enhos-{style.replace(' ', '')}",
           weight, italic=italic)
    path = os.path.join(FONTS, out_name)
    font.flavor = None
    font.save(path)
    return path


if __name__ == "__main__":
    print(build("Light", "Enhos-Light.ttf", 300))
    print(build("Regular", "Enhos-Regular.ttf", 400, bold=24))
    print(build("Medium", "Enhos-Medium.ttf", 500, bold=48))
    print(build("Light Italic", "Enhos-Italic.ttf", 300, italic=True))

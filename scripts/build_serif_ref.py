#!/usr/bin/env python3
"""Ubok Nwed serif builder - reference-derived edition.

Derivation: every outline from the light serif source is modified with an
"upper-angle" pass - all points above 55% UPM are sheared slightly right, so
ascender tops and uppercase terminals gain a distinct, slightly steeper angle.
Weights Regular/Medium are synthesised by path-ops emboldening. Italic is an
oblique (0.20 shear) of the modified Light.

Build extras for the Ubok Nwed name: dotted O/o (U+1ECC/U+1ECD) and the
combining macron (U+0304) with GPOS mark-to-base anchors across the family.
Outputs TTF and WOFF2 for every style.
"""
import os, sys, unicodedata
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fontTools.ttLib import TTFont
from fontTools.ttLib.tables import otTables
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.transformPen import TransformPen
from fontTools.misc.transform import Transform
from fontTools.otlLib.builder import buildAnchor, buildMarkBasePosSubtable
import pathops

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.normpath(os.path.join(HERE, "..", "fonts"))
CACHE = os.path.join(HERE, ".cache")
SRC_PATH = os.environ.get("UBOKNWED_SERIF_SOURCE") or os.path.join(CACHE, "serif-source.woff2")

FAMILY = "Ub\u1ecdk N\u0304wed"
PS_PREFIX = "UbokNwed"
REPO_URL = "https://github.com/ArchibongHQ/Ubok-Nwed"

# Fixed build timestamp (2027-01-02 00:00:00 UTC, seconds since 1904-01-01) so that
# repeated builds produce byte-identical files.
BUILD_TIME = 3881692800

UPPER_Y = 550          # start of the modified upper zone
UPPER_SHEAR = 0.085    # horizontal drift per unit above UPPER_Y
ITALIC_SHEAR = 0.20


def load_source():
    if not os.path.exists(SRC_PATH):
        raise SystemExit(
            "serif source missing: put the licensed reference source at "
            "scripts/.cache/serif-source.woff2 or set UBOKNWED_SERIF_SOURCE")
    f = TTFont(SRC_PATH)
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
        # combining marks stay zero-width after emboldening
        hmtx[name] = (0 if name == "uni0304" else adv + width, lsb)


def _cmap_add(font, cp, name):
    for table in font["cmap"].tables:
        if table.isUnicode():
            table.cmap[cp] = name


def add_extras(font):
    """Add dotted O/o (U+1ECC/U+1ECD) and combining macron (U+0304)."""
    glyf = font["glyf"]
    hmtx = font["hmtx"]
    gs = font.getGlyphSet()
    order = list(font.getGlyphOrder())
    if "uni1ECD" in glyf:
        return

    def add_dotted(new_name, base_name, cp):
        tt = TTGlyphPen(None)
        cu = Cu2QuPen(tt, 1.0, reverse_direction=False)
        gs[base_name].draw(cu)
        bg = glyf[base_name]
        pg = glyf["period"]
        dx = round((bg.xMin + bg.xMax) / 2.0 - (pg.xMin + pg.xMax) / 2.0)
        gs["period"].draw(TransformPen(cu, Transform(1, 0, 0, 1, dx, -168)))
        g = tt.glyph()
        glyf[new_name] = g
        g.recalcBounds(glyf)
        hmtx[new_name] = (hmtx[base_name][0], g.xMin)
        _cmap_add(font, cp, new_name)
        order.append(new_name)

    add_dotted("uni1ECD", "o", 0x1ECD)
    add_dotted("uni1ECC", "O", 0x1ECC)

    # combining macron U+0304 from the spacing overscore, zero advance, centred on x=0
    og = glyf["overscore"]
    tt = TTGlyphPen(None)
    cu = Cu2QuPen(tt, 1.0, reverse_direction=False)
    gs["overscore"].draw(TransformPen(cu, Transform(1, 0, 0, 1, -round((og.xMin + og.xMax) / 2.0), 0)))
    g = tt.glyph()
    glyf["uni0304"] = g
    g.recalcBounds(glyf)
    hmtx["uni0304"] = (0, g.xMin)
    _cmap_add(font, 0x0304, "uni0304")
    order.append("uni0304")
    font.setGlyphOrder(order)


def add_mark_feature(font):
    """Append a GPOS `mark` feature positioning U+0304 over every base glyph."""
    glyf = font["glyf"]
    hmtx = font["hmtx"].metrics
    mark = "uni0304"
    mg = glyf[mark]
    marks = {mark: (0, buildAnchor(round((mg.xMin + mg.xMax) / 2.0), mg.yMin))}
    bases = {}
    for name in font.getGlyphOrder():
        if name in (".notdef", mark, "space", "nonmarkingreturn"):
            continue
        g = glyf[name]
        if g.numberOfContours <= 0 or not hasattr(g, "xMin"):
            continue
        if hmtx[name][0] <= 0:
            continue
        ax = round((g.xMin + g.xMax) / 2.0)
        ay = max(g.yMax + 90, 640)
        bases[name] = {0: buildAnchor(ax, ay)}
    sub = buildMarkBasePosSubtable(marks, bases, font.getReverseGlyphMap())
    gpos = font["GPOS"].table
    lookup = otTables.Lookup()
    lookup.LookupType = 4
    lookup.LookupFlag = 0
    lookup.SubTable = [sub]
    lookup.SubTableCount = 1
    gpos.LookupList.Lookup.append(lookup)
    gpos.LookupList.LookupCount = len(gpos.LookupList.Lookup)
    li = gpos.LookupList.LookupCount - 1
    rec = otTables.FeatureRecord()
    rec.FeatureTag = "mark"
    rec.Feature = otTables.Feature()
    rec.Feature.FeatureParams = None
    rec.Feature.LookupListIndex = [li]
    rec.Feature.LookupCount = 1
    gpos.FeatureList.FeatureRecord.append(rec)
    gpos.FeatureList.FeatureCount = len(gpos.FeatureList.FeatureRecord)
    fi = gpos.FeatureList.FeatureCount - 1
    for sr in gpos.ScriptList.ScriptRecord:
        if sr.Script.DefaultLangSys is not None:
            sr.Script.DefaultLangSys.FeatureIndex.append(fi)
            sr.Script.DefaultLangSys.FeatureCount = len(sr.Script.DefaultLangSys.FeatureIndex)
        for lr in sr.Script.LangSysRecord:
            lr.LangSys.FeatureIndex.append(fi)
            lr.LangSys.FeatureCount = len(lr.LangSys.FeatureIndex)
    gdef = font["GDEF"].table
    gcd = getattr(gdef, "GlyphClassDef", None)
    if gcd is None:
        gdef.GlyphClassDef = otTables.GlyphClassDef()
        gdef.GlyphClassDef.Format = 1
        gdef.GlyphClassDef.classDefs = {}
    gdef.GlyphClassDef.classDefs[mark] = 3


def rename(font, family, style, ps, weight, italic=False, copyright_=None):
    nm = font["name"]
    full = f"{family} {style}"
    unique = f"{family} {style} 1.0"
    entries = {
        0: copyright_ or "Copyright (c) 2027 Peter Archibong. Licensed under the MIT License.",
        1: family, 2: style, 3: unique, 4: full, 5: "Version 1.0",
        6: ps, 7: f"{family} is a trademark of Peter Archibong.",
        8: "Peter Archibong", 9: "Peter Archibong",
        11: REPO_URL,
        13: "MIT License. See LICENSE.md in the Ubok-Nwed repository.",
        14: REPO_URL + "/blob/main/LICENSE.md",
    }
    # Mac Roman cannot encode U+1ECD / U+0304, so Mac records carry an ASCII
    # fallback ("Ubok Nwed") while Windows records keep the exact Unicode name.
    def mac_safe(v):
        return unicodedata.normalize("NFKD", v).encode("ascii", "ignore").decode("ascii")
    nm.names = []
    for nid, val in entries.items():
        nm.setName(val, nid, 3, 1, 0x0409)
        try:
            nm.setName(mac_safe(val), nid, 1, 0, 0)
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
    add_extras(font)
    if italic:
        oblique(font, ITALIC_SHEAR)
    if bold:
        embolden(font, bold)
    add_mark_feature(font)
    ps = PS_PREFIX + "-" + style.replace(" ", "")
    rename(font, FAMILY, style, ps, weight, italic=italic)
    # Drop the reference's FontForge timestamp table and pin head timestamps so
    # that rebuilds are byte-identical.
    if "FFTM" in font:
        del font["FFTM"]
    font["head"].created = BUILD_TIME
    font["head"].modified = BUILD_TIME
    font.recalcTimestamp = False
    path = os.path.join(FONTS, out_name)
    font.flavor = None
    font.save(path)
    woff2 = os.path.join(FONTS, os.path.splitext(out_name)[0] + ".woff2")
    font.flavor = "woff2"
    font.save(woff2)
    return path, woff2


if __name__ == "__main__":
    print(build("Light", "UbokNwed-Light.ttf", 300))
    print(build("Regular", "UbokNwed-Regular.ttf", 400, bold=24))
    print(build("Medium", "UbokNwed-Medium.ttf", 500, bold=48))
    print(build("Light Italic", "UbokNwed-Italic.ttf", 300, italic=True))

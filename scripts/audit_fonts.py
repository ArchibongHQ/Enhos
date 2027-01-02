#!/usr/bin/env python3
"""Audit the built Ubok Nwed font files (TTF + WOFF2) in fonts/.

Checks structure, naming, licence records, glyph coverage, OpenType features,
deterministic timestamps and reference leakage. Exits non-zero on any failure.

Usage: python scripts/audit_fonts.py
"""
import os
import re
import sys
from fontTools.ttLib import TTFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.normpath(os.path.join(HERE, "..", "fonts"))

BUILD_TIME = 3881692800  # 2027-01-02 00:00:00 UTC, seconds since 1904-01-01
FAMILY = "Ub\u1ecdk N\u0304wed"
FAMILY_SANS = FAMILY + " Sans"
FAMILY_MONO = FAMILY + " Mono"
REPO_URL = "https://github.com/ArchibongHQ/Ubok-Nwed"
NAME_GLYPHS = (0x1ECD, 0x1ECC, 0x0304)

# file stem -> (family, style, weight, italic, mapped count, glyph count)
EXPECTED = {
    "UbokNwed-Light": (FAMILY, "Light", 300, False, 420, 711),
    "UbokNwed-Regular": (FAMILY, "Regular", 400, False, 420, 711),
    "UbokNwed-Medium": (FAMILY, "Medium", 500, False, 420, 711),
    "UbokNwed-Italic": (FAMILY, "Light Italic", 300, True, 420, 711),
    "UbokNwedSans-Regular": (FAMILY_SANS, "Regular", 400, False, 85, 86),
    "UbokNwedSans-Medium": (FAMILY_SANS, "Medium", 500, False, 85, 86),
    "UbokNwedSans-Bold": (FAMILY_SANS, "Bold", 700, False, 85, 86),
    "UbokNwedSans-Black": (FAMILY_SANS, "Black", 900, False, 85, 86),
    "UbokNwedSans-Italic": (FAMILY_SANS, "Italic", 400, True, 85, 86),
    "UbokNwedMono-Regular": (FAMILY_MONO, "Regular", 400, False, 85, 86),
}

PS_NAMES = {
    "UbokNwed-Light": "UbokNwed-Light",
    "UbokNwed-Regular": "UbokNwed-Regular",
    "UbokNwed-Medium": "UbokNwed-Medium",
    "UbokNwed-Italic": "UbokNwed-LightItalic",
}

LEAK_STRINGS = [b"Cambon", b"Klim", b"Sohne", b"S\xc3\xb6hne", b"EULA", b"trial"]
# "All rights reserved" in the name table would signal a reference copyright record.
FORBIDDEN_NAME = re.compile(r"all rights reserved|cambon|klim|s[o\xf6]hne", re.I)


def name_record(font, nid, platform=3):
    for rec in font["name"].names:
        if rec.nameID == nid and rec.platformID == platform:
            return rec.toUnicode()
    return None


def features(font, tag):
    if tag not in font:
        return []
    return sorted({fr.FeatureTag for fr in font[tag].table.FeatureList.FeatureRecord})


def audit_one(stem, spec):
    errs = []
    family, style, weight, italic, mapped_n, glyph_n = spec
    ttf_path = os.path.join(FONTS, stem + ".ttf")
    woff_path = os.path.join(FONTS, stem + ".woff2")
    for p in (ttf_path, woff_path):
        if not os.path.exists(p):
            return ["missing file: " + os.path.basename(p)]

    raw = open(ttf_path, "rb").read()
    for needle in LEAK_STRINGS:
        if needle.lower() in raw.lower():
            errs.append("raw TTF contains reference string %r" % needle.decode("utf-8", "replace"))

    f = TTFont(ttf_path)
    tables = set(f.keys())
    if "FFTM" in tables:
        errs.append("FFTM table still present")
    for required in ("cmap", "glyf", "head", "hhea", "hmtx", "maxp", "name", "OS/2", "post", "GDEF", "GPOS"):
        if required not in tables:
            errs.append("missing table " + required)
    if "GSUB" not in tables and family == FAMILY:
        errs.append("serif missing GSUB")

    head = f["head"]
    if head.unitsPerEm != 1000:
        errs.append("UPM is %r, expected 1000" % head.unitsPerEm)
    if head.created != BUILD_TIME or head.modified != BUILD_TIME:
        errs.append("non-deterministic head timestamps: created=%r modified=%r" % (head.created, head.modified))
    exp_mac = (0x01 if style == "Bold" else 0) | (0x02 if italic else 0)
    if head.macStyle != exp_mac:
        errs.append("macStyle is 0x%x, expected 0x%x" % (head.macStyle, exp_mac))

    os2 = f["OS/2"]
    if os2.fsType != 0:
        errs.append("fsType is %r, expected 0 (installable)" % os2.fsType)
    if os2.usWeightClass != weight:
        errs.append("usWeightClass %r != %r" % (os2.usWeightClass, weight))
    sel = os2.fsSelection
    if bool(sel & 0x01) != italic:
        errs.append("fsSelection italic bit mismatch (0x%x)" % sel)
    if weight == 400 and not italic and not (sel & 0x40):
        errs.append("fsSelection regular bit missing (0x%x)" % sel)
    if style == "Bold" and not (sel & 0x20):
        errs.append("fsSelection bold bit missing (0x%x)" % sel)

    # name table (Windows Unicode records)
    exp_full = "%s %s" % (family, style)
    exp_ps = PS_NAMES.get(stem, stem)
    checks = {
        1: family, 2: style, 4: exp_full, 5: "Version 1.0", 6: exp_ps,
        7: family + " is a trademark of Peter Archibong.",
        8: "Peter Archibong", 9: "Peter Archibong", 11: REPO_URL,
    }
    for nid, want in checks.items():
        got = name_record(f, nid)
        if got != want:
            errs.append("nameID %d is %r, expected %r" % (nid, got, want))
    cp = name_record(f, 0) or ""
    if "Peter Archibong" not in cp or "MIT License" not in cp:
        errs.append("nameID 0 copyright record is not the MIT record: %r" % cp)
    n13 = name_record(f, 13) or ""
    if "MIT" not in n13:
        errs.append("nameID 13 licence record is not MIT: %r" % n13)
    if (name_record(f, 14) or "") != REPO_URL + "/blob/main/LICENSE.md":
        errs.append("nameID 14 licence URL mismatch: %r" % name_record(f, 14))
    for rec in f["name"].names:
        if rec.nameID != 0 and FORBIDDEN_NAME.search(rec.toUnicode()):
            errs.append("forbidden reference text in nameID %d: %r" % (rec.nameID, rec.toUnicode()))

    # glyphs and cmap
    cmap = f.getBestCmap()
    if len(cmap) != mapped_n:
        errs.append("cmap has %d mapped codepoints, expected %d" % (len(cmap), mapped_n))
    if len(f.getGlyphOrder()) != glyph_n:
        errs.append("glyph order has %d glyphs, expected %d" % (len(f.getGlyphOrder()), glyph_n))
    for cp_ in NAME_GLYPHS:
        if cp_ not in cmap:
            errs.append("missing name glyph U+%04X" % cp_)
    if "uni0304" in f["hmtx"].metrics and f["hmtx"].metrics["uni0304"][0] != 0:
        errs.append("combining macron U+0304 advance is %d, expected 0" % f["hmtx"].metrics["uni0304"][0])
    if family == FAMILY_MONO:
        advs = {f["hmtx"].metrics[g][0] for g in f.getGlyphOrder() if g not in (".notdef", "uni0304")}
        if advs != {600}:
            errs.append("mono advances not fixed at 600: %r" % sorted(advs))

    # OpenType layout
    gpos_feats = features(f, "GPOS")
    if "mark" not in gpos_feats:
        errs.append("GPOS mark feature missing (have %r)" % gpos_feats)
    if family == FAMILY:
        if "kern" not in gpos_feats:
            errs.append("serif GPOS kern missing")
        gsub_feats = features(f, "GSUB")
        if len(gsub_feats) < 20:
            errs.append("serif GSUB feature count %d < 20" % len(gsub_feats))
    else:
        if "GSUB" in tables:
            errs.append("unexpected GSUB in sans/mono")
    gdef = f["GDEF"].table
    gcd = getattr(gdef, "GlyphClassDef", None)
    classes = getattr(gcd, "classDefs", {}) if gcd is not None else {}
    if classes.get("uni0304") != 3:
        errs.append("GDEF class for uni0304 is %r, expected 3 (mark)" % classes.get("uni0304"))

    # WOFF2 parity
    w = TTFont(woff_path)
    if w.flavor != "woff2":
        errs.append("WOFF2 file did not open as woff2")
    if w.getGlyphOrder() != f.getGlyphOrder():
        errs.append("WOFF2 glyph order differs from TTF")
    if w.getBestCmap() != cmap:
        errs.append("WOFF2 cmap differs from TTF")
    if features(w, "GPOS") != gpos_feats:
        errs.append("WOFF2 GPOS features differ from TTF")
    if w["head"].created != BUILD_TIME or w["head"].modified != BUILD_TIME:
        errs.append("WOFF2 head timestamps not deterministic")
    w.close()
    f.close()
    return errs


def main():
    stems = sorted(EXPECTED)
    on_disk = sorted(os.path.splitext(n)[0] for n in os.listdir(FONTS)
                     if n.lower().endswith((".ttf", ".woff2")))
    failures = []
    for stem in stems:
        errs = audit_one(stem, EXPECTED[stem])
        status = "PASS" if not errs else "FAIL"
        print("%-24s %s" % (stem, status))
        for e in errs:
            print("    - " + e)
            failures.append((stem, e))
    extra = sorted(set(on_disk) - set(stems))
    if extra:
        print("Unexpected font files in fonts/: %r" % extra)
        failures.append(("fonts/", "unexpected files"))
    expected_files = len(stems) * 2
    actual_files = sum(1 for n in os.listdir(FONTS) if n.lower().endswith((".ttf", ".woff2")))
    if actual_files != expected_files:
        print("Expected %d font files, found %d" % (expected_files, actual_files))
        failures.append(("fonts/", "file count mismatch"))
    if failures:
        print("\nAUDIT FAILED: %d issue(s)" % len(failures))
        return 1
    print("\nAUDIT PASSED: 10 styles x (TTF + WOFF2), deterministic build time %d" % BUILD_TIME)
    return 0


if __name__ == "__main__":
    sys.exit(main())

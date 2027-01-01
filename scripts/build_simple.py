#!/usr/bin/env python3
"""Enhos v0.1 skeleton builder.

Original outlines drawn from rectangles/parallelograms.
Builds Regular, Italic (slanted) and Mono TTFs via fontTools FontBuilder.
"""
import os
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.normpath(os.path.join(HERE, "..", "fonts"))
os.makedirs(FONTS, exist_ok=True)

UPM, ASC, DESC = 1000, 800, -250
CAP, XH, S = 720, 540, 92


def stem(x, y0, y1, w=S):
    return [(x, y0), (x + w, y0), (x + w, y1), (x, y1)]


def bar(x0, x1, y, h=S):
    return [(x0, y), (x1, y), (x1, y + h), (x0, y + h)]


def diag(x0, y0, x1, y1, w=130):
    dx, dy = x1 - x0, y1 - y0
    L = (dx * dx + dy * dy) ** 0.5 or 1
    nx, ny = -dy / L * w / 2, dx / L * w / 2
    return [(x0 - nx, y0 - ny), (x1 - nx, y1 - ny), (x1 + nx, y1 + ny), (x0 + nx, y0 + ny)]


def ring(cx, cy, rx, ry, w=S):
    dx, dy = rx * 0.3, ry * 0.3
    irx, iry = max(rx - w, 8), max(ry - w, 8)
    outer = [
        (cx - rx + dx, cy - ry), (cx + rx - dx, cy - ry),
        (cx + rx, cy - ry + dy), (cx + rx, cy + ry - dy),
        (cx + rx - dx, cy + ry), (cx - rx + dx, cy + ry),
        (cx - rx, cy + ry - dy), (cx - rx, cy - ry + dy),
    ]
    inner = [
        (cx - irx + dx * 0.7, cy - iry + dy * 0.7),
        (cx + irx - dx * 0.7, cy + iry - dy * 0.7),
        (cx + irx, cy - iry + dy), (cx + irx, cy + iry - dy),
        (cx + irx - dx * 0.7, cy + iry - dy * 0.7),
        (cx - irx + dx * 0.7, cy + iry - dy * 0.7),
        (cx - irx, cy + iry - dy), (cx - irx, cy - iry + dy),
    ]
    # inner reversed for counter winding
    inner.reverse()
    return [outer, inner]


G = {}


def put(name, adv, *contours):
    G[name] = (adv, [list(c) for c in contours])


put("I", 300, stem(104, 0, CAP))
put("H", 740, stem(60, 0, CAP), stem(588, 0, CAP), bar(60, 680, 314))
put("E", 610, stem(60, 0, CAP), bar(60, 550, CAP - S), bar(60, 314, 520), bar(60, 0, 520))
put("F", 580, stem(60, 0, CAP), bar(60, 550, 510), bar(60, 314, 470))
put("T", 610, bar(40, 570, CAP - S), stem(254, 0, CAP - S))
put("L", 560, stem(60, 0, CAP), bar(60, 500, 0))
put("M", 860, stem(60, 0, CAP), stem(710, 0, CAP))
put("N", 760, stem(60, 0, CAP), stem(610, 0, CAP))
put("O", 760, *ring(380, 360, 320, 360))
put("o", 580, *ring(290, 270, 290, 270))
put("zero", 600, *ring(300, 360, 280, 342))
put("U", 720, stem(60, 200, CAP), stem(580, 200, CAP), bar(60, 640, 100))
put("V", 660, diag(60, CAP, 330, 0), diag(600, CAP, 330, 0))
put("W", 960, diag(60, CAP, 230, 0), diag(900, CAP, 230, 0), diag(230, 0, 565, CAP))
put("X", 640, diag(60, CAP, 580, 0), diag(60, 0, 580, CAP))
put("Y", 640, diag(60, CAP, 310, 330), diag(580, CAP, 310, 330), stem(264, 0, 330))
put("Z", 580, bar(60, 500, CAP - S), bar(60, 560, 0))
put("A", 734, diag(60, 0, 367, CAP), diag(674, 0, 367, CAP), bar(150, 585, 300))
put("J", 420, stem(280, 200, CAP), bar(150, 348, 0))
put("K", 640, stem(60, 0, CAP), diag(500, CAP, 150, 340), diag(150, 314, 520, 0))
put("l", 280, stem(90, 0, ASC))
put("i", 280, stem(90, 0, XH), bar(90, 90 + S, XH + 130, 130))
put("j", 300, stem(90, -150, XH), bar(90, 90 + S, XH + 130, 130))
put("t", 380, stem(140, 0, 620), bar(20, 300, 500))
put("f", 380, stem(120, 0, ASC), bar(40, 280, 560))
put("n", 600, stem(60, 0, XH), stem(500, 0, XH), bar(60, 560, XH - 100))
put("m", 900, stem(60, 0, XH), stem(470, 0, XH), stem(830, 0, XH), bar(60, 470, XH - 100), bar(470, 830, XH - 100))
put("u", 600, stem(60, 0, XH), stem(500, 0, XH), bar(60, 500, 0))
put("h", 600, stem(60, 0, ASC), stem(500, 0, XH), bar(60, 500, XH - 100))
put("b", 600, stem(60, 0, ASC), *ring(300, 270, 240, 270))
put("p", 600, stem(60, DESC, XH), *ring(300, 270, 240, 270))
put("d", 600, stem(500, 0, ASC), *ring(300, 270, 240, 270))
put("q", 600, stem(500, DESC, XH), *ring(300, 270, 240, 270))
put("g", 580, stem(480, DESC, XH), *ring(290, 270, 240, 270))
put("r", 420, stem(60, 0, XH), bar(60, 360, XH - 100))
put("v", 540, diag(60, XH, 270, 0), diag(480, XH, 270, 0))
put("x", 540, diag(60, XH, 480, 0), diag(60, 0, 480, XH))
put("y", 560, diag(60, XH, 270, 0), diag(480, XH, 250, DESC))
put("w", 820, diag(40, XH, 200, 0), diag(380, XH, 200, 0), diag(200, 0, 560, XH))
put("k", 580, stem(60, 0, ASC), diag(420, ASC - 60, 150, 300), diag(150, 280, 440, 0))
put("z", 500, bar(60, 460, XH - S), bar(60, 520, 0))
put("c", 540, *ring(300, 270, 260, 270))
put("e", 560, *ring(290, 270, 270, 270))
put("a", 560, *ring(290, 270, 270, 270), stem(480, 0, XH))
put("s", 520, *ring(290, 270, 260, 270))
put("one", 380, stem(140, 0, CAP), diag(20, CAP - 120, 140, CAP, S), bar(20, 300, 0))
put("four", 610, stem(420, 0, CAP), bar(120, 520, 300))
put("seven", 520, bar(60, 560, CAP - S), diag(500, CAP - S, 260, 0))
put("period", 280, bar(80, 200, 0, 120))
put("comma", 280, [(80, 120), (200, 120), (160, -60), (80, -60)])
put("hyphen", 380, bar(40, 340, 270))
put("exclam", 300, stem(100, 200, CAP), bar(100, 220, 0, 120))
put("colon", 280, bar(80, 200, 380, 120), bar(80, 200, 0, 120))
put("semicolon", 280, bar(80, 200, 380, 120), [(80, 120), (200, 120), (160, -60), (80, -60)])
put("slash", 420, diag(60, 0, 340, CAP, S))
put("backslash", 420, diag(60, CAP, 340, 0, S))
put("asterisk", 460, diag(120, 500, 380, 700, 74), diag(120, 700, 380, 500, 74))
put("plus", 580, bar(40, 540, 320), stem(250, 100, 540))
put("equal", 600, bar(40, 560, 220), bar(40, 560, 420))
put("numbersign", 700, stem(160, 60, 640, 82), stem(460, 60, 640, 82), bar(60, 640, 160, 82), bar(60, 640, 440, 82))
put("space", 260)
put("quotedblleft", 420, [(40, 620), (120, 620), (100, 500), (50, 500)], [(220, 620), (300, 620), (280, 500), (230, 500)])
put("quotedblright", 420, [(40, 660), (120, 660), (110, 540), (40, 560)], [(220, 660), (300, 660), (290, 540), (220, 560)])
put("quoteleft", 280, [(60, 620), (140, 620), (120, 500), (70, 500)])
put("quoteright", 280, [(60, 660), (140, 660), (130, 540), (60, 560)])
put("parenleft", 340, [(240, CAP), (240, 660), (60, 500), (60, 100), (240, -60), (240, -100), (100, -60), (20, 100), (20, 500), (100, 660)])
put("parenright", 340, [(100, CAP), (240, 660), (240, 620), (60, 460), (60, 140), (240, -60), (100, -100), (20, 140), (20, 460)])
put("question", 520, [(80, 560), (200, 680), (380, 680), (500, 560), (500, 440), (280, 300), (280, 200), (188, 200), (188, 300), (408, 440), (420, 588), (200, 588), (100, 560)], bar(240, 260, 0, 120))

AGL = {
    "period": 0x2E, "comma": 0x2C, "hyphen": 0x2D, "space": 0x20,
    "exclam": 0x21, "question": 0x3F, "colon": 0x3A, "semicolon": 0x3B,
    "slash": 0x2F, "backslash": 0x5C, "asterisk": 0x2A, "plus": 0x2B,
    "equal": 0x3D, "numbersign": 0x23, "parenleft": 0x28, "parenright": 0x29,
    "quotedblleft": 0x201C, "quotedblright": 0x201D,
    "quoteleft": 0x2018, "quoteright": 0x2019,
}
DIGITS = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine"]


def uord(name):
    if name in AGL:
        return AGL[name]
    if name in DIGITS:
        return 0x30 + DIGITS.index(name)
    if len(name) == 1:
        return ord(name)
    return None


def build_glyph(name, slant=0.0):
    adv, contours = G[name]
    pen = TTGlyphPen(None)
    for c in contours:
        pts = c
        if slant:
            pts = [(x + (-y) * slant if False else x + y * slant, y) for (x, y) in pts]
        pen.moveTo(pts[0])
        for p in pts[1:]:
            pen.lineTo(p)
        pen.closePath()
    return pen.glyph()


def build(family, style, weight, out_name, slant=0.0, mono=0):
    order = list(G.keys())
    cmap = {}
    for n in order:
        cp = uord(n)
        if cp is not None:
            cmap[cp] = n

    slant_for_style = slant
    fb = FontBuilder(UPM)
    fb.setupGlyphOrder(order)
    fb.setupCharacterMap(cmap)
    fb.setupGlyf({n: build_glyph(n, slant_for_style if style == "Italic" else 0.0) for n in order})
    metrics = {}
    for n in order:
        adv = 600 if mono else G[n][0]
        metrics[n] = (adv, 40)
    fb.setupHorizontalMetrics(metrics)
    fb.setupHorizontalHeader(ascent=ASC, descent=DESC)
    fb.setupNameTable({
        "familyName": family,
        "styleName": style,
        "uniqueFontIdentifier": f"{family} {style} 1.0",
        "fullName": f"{family} {style}",
        "psName": f"Enhos-{style}",
        "version": "Version 1.0",
        "copyright": "Copyright 2027 Peter Archibong. All rights reserved.",
    })
    # Rewrite name records so non-ASCII (ö) encodes correctly (UTF-16BE for Windows).
    nm = fb.font["name"]
    nm.names = []
    for nameID, value in (
        (1, family), (2, style),
        (3, f"{family}:2027:{style}"),
        (4, f"{family} {style}"),
        (5, "Version 1.0"),
        (6, f"Enhos-{style}"),
        (0, "Copyright 2027 Peter Archibong. All rights reserved."),
    ):
        nm.setName(value, nameID, 3, 1, 0x0409)
        try:
            nm.setName(value, nameID, 1, 0, 0)
        except Exception:
            pass
    fb.setupOS2(
        sTypoAscender=ASC, sTypoDescender=DESC,
        usWinAscent=ASC, usWinDescent=abs(DESC),
        sxHeight=XH, sCapHeight=CAP, usWeightClass=weight,
    )
    fb.setupPost()
    path = os.path.join(FONTS, out_name)
    fb.save(path)
    return path


if __name__ == "__main__":
    print(build("Enhös", "Regular", 400, "Enhos-Regular.ttf"))
    print(build("Enhös", "Italic", 400, "Enhos-Italic.ttf", slant=0.21))
    print(build("Enhös Mono", "Regular", 400, "EnhosMono-Regular.ttf", mono=1))

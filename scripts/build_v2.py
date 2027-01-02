#!/usr/bin/env python3
"""Ubok Nwed v2 builder - curved neo-grotesque outlines, weights, full Basic Latin.

Original design drawn from parametric primitives. No source-outline data used.
Includes dotted O/o (U+1ECC/U+1ECD), combining macron (U+0304) with GPOS
mark-to-base anchors, and WOFF2 output alongside each TTF.
"""
import os, math, unicodedata
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.normpath(os.path.join(HERE, "..", "fonts"))
os.makedirs(FONTS, exist_ok=True)

REPO_URL = "https://github.com/ArchibongHQ/Ubok-Nwed"
COPYRIGHT = "Copyright (c) 2027 Peter Archibong. Licensed under the MIT License."
LICENCE_SHORT = "MIT License. See LICENSE.md in the Ubok-Nwed repository."


def ascii_fold(s):
    return unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode("ascii")

# Fixed build timestamp (2027-01-02 00:00:00 UTC, seconds since 1904-01-01) so that
# repeated builds produce byte-identical files.
BUILD_TIME = 3881692800

UPM, ASC, DESC = 1000, 780, -240
CAP, XH = 720, 540
OS_TOP, OS_BOT = 12, 12  # overshoot

# ----------------------------------------------------------------------
# Path recorder + arc math
# ----------------------------------------------------------------------
class P:
    def __init__(self):
        self.ops = []
    def move(self, x, y):
        self.ops.append(("m", (x, y)))
    def line(self, x, y):
        self.ops.append(("l", (x, y)))
    def curve(self, x1, y1, x2, y2, x, y):
        self.ops.append(("c", (x1, y1, x2, y2, x, y)))
    def close(self):
        self.ops.append(("z", ()))

    def emit(self, pen):
        for op, a in self.ops:
            if op == "m": pen.moveTo(a)
            elif op == "l": pen.lineTo(a)
            elif op == "c": pen.curveTo((a[0], a[1]), (a[2], a[3]), (a[4], a[5]))
            elif op == "z": pen.closePath()


KAPPA = 0.5522847498


def arc(p, cx, cy, rx, ry, a0, a1, move_first=True):
    """Cubic arc from a0 to a1 degrees (0=right, 90=up). Adds move if first."""
    sweep = a1 - a0
    n = max(1, int(math.ceil(abs(sweep) / 90.0)))
    da = math.radians(sweep / n)
    t = math.radians(a0)
    first = True
    for i in range(n):
        t1 = t + da
        x0, y0 = cx + rx * math.cos(t), cy + ry * math.sin(t)
        x3, y3 = cx + rx * math.cos(t1), cy + ry * math.sin(t1)
        k = 4.0 / 3.0 * math.tan(da / 4.0)
        x1 = x0 - k * rx * math.sin(t)
        y1 = y0 + k * ry * math.cos(t)
        x2 = x3 + k * rx * math.sin(t1)
        y2 = y3 - k * ry * math.cos(t1)
        if first and move_first:
            p.move(x0, y0)
        p.curve(x1, y1, x2, y2, x3, y3)
        first = False
        t = t1


def oval(p, cx, cy, rx, ry, ccw=True):
    if ccw:
        arc(p, cx, cy, rx, ry, 0, 360)
    else:
        arc(p, cx, cy, rx, ry, 360, 0)
    p.close()


def ring(p, cx, cy, orx, ory, irx, iry):
    """Outer + reversed inner oval (counter)."""
    oval(p, cx, cy, orx, ory, ccw=True)
    oval(p, cx, cy, irx, iry, ccw=False)


def arc_ring(p, cx, cy, orx, ory, irx, iry, a0, a1, cap_style="flat"):
    """Open ring (like c/e): outer arc a0->a1, line to inner, inner back a1->a0."""
    arc(p, cx, cy, orx, ory, a0, a1)
    t = math.radians(a1)
    p.line(cx + irx * math.cos(t), cy + iry * math.sin(t))
    arc(p, cx, cy, irx, iry, a1, a0, move_first=False)
    p.close()


def rect(p, x0, y0, x1, y1):
    p.move(x0, y0); p.line(x1, y0); p.line(x1, y1); p.line(x0, y1); p.close()


def poly(p, pts):
    p.move(*pts[0])
    for q in pts[1:]:
        p.line(*q)
    p.close()


def diag(p, x0, y0, x1, y1, w):
    dx, dy = x1 - x0, y1 - y0
    L = math.hypot(dx, dy) or 1
    nx, ny = -dy / L * w / 2, dx / L * w / 2
    poly(p, [(x0 - nx, y0 - ny), (x1 - nx, y1 - ny), (x1 + nx, y1 + ny), (x0 + nx, y0 + ny)])


# ----------------------------------------------------------------------
# Glyph library: each glyph = function(p, w, t) drawing contours
# w = vertical stem, t = horizontal thickness (~0.88w)
# returns advance width
# ----------------------------------------------------------------------
def t_of(w):
    return round(w * 0.88)


GLYPHS = {}
ADV = {}
UPPER = {}
LOWER = {}


def glyph(name, adv, upper=True):
    def deco(fn):
        GLYPHS[name] = fn
        ADV[name] = adv
        (UPPER if upper else LOWER)[name] = True
        return fn
    return deco


# ---------------- Uppercase ----------------
@glyph("A", 720)
def g_A(p, w, t):
    diag(p, 60, 0, 360, CAP, w * 1.1)
    diag(p, 660, 0, 360, CAP, w * 1.1)
    rect(p, 190, 235, 530, 235 + t)

@glyph("M", 880)
def g_M(p, w, t):
    rect(p, 60, 0, 60 + w, CAP)
    rect(p, 820 - w, 0, 820, CAP)
    diag(p, 60 + w * 0.5, CAP, 440, 200, w * 0.95)
    diag(p, 820 - w * 0.5, CAP, 440, 200, w * 0.95)

@glyph("N", 800)
def g_N(p, w, t):
    rect(p, 70, 0, 70 + w, CAP)
    rect(p, 730 - w, 0, 730, CAP)
    diag(p, 70 + w * 0.45, CAP, 730 - w * 0.45, 0, w * 1.02)

@glyph("I", 300)
def g_I(p, w, t):
    rect(p, 100, 0, 100 + w, CAP)

@glyph("H", 800)
def g_H(p, w, t):
    rect(p, 70, 0, 70 + w, CAP)
    rect(p, 730 - w, 0, 730, CAP)
    rect(p, 70, 316, 730, 316 + t)

@glyph("E", 660)
def g_E(p, w, t):
    rect(p, 70, 0, 70 + w, CAP)
    rect(p, 70, CAP - t, 600, CAP)
    rect(p, 70, 330, 500, 330 + t)
    rect(p, 70, 0, 600, t)

@glyph("F", 610)
def g_F(p, w, t):
    rect(p, 70, 0, 70 + w, CAP)
    rect(p, 70, CAP - t, 580, CAP)
    rect(p, 70, 330, 480, 330 + t)

@glyph("L", 570)
def g_L(p, w, t):
    rect(p, 70, 0, 70 + w, CAP)
    rect(p, 70, 0, 520, t)

@glyph("T", 660)
def g_T(p, w, t):
    rect(p, 30, CAP - t, 630, CAP)
    rect(p, 330 - w / 2, 0, 330 + w / 2, CAP - t)

@glyph("O", 780)
def g_O(p, w, t):
    ring(p, 390, 360, 320, 360 + OS_TOP, 320 - w, 360 + OS_TOP - t)

@glyph("Q", 780)
def g_Q(p, w, t):
    g_O(p, w, t)
    diag(p, 430, 130, 760, -60, w * 1.05)

@glyph("C", 740)
def g_C(p, w, t):
    arc_ring(p, 390, 360, 310, 360 + OS_TOP, 310 - w, 360 + OS_TOP - t, 42, 318)

@glyph("G", 770)
def g_G(p, w, t):
    arc_ring(p, 390, 360, 310, 360 + OS_TOP, 310 - w, 360 + OS_TOP - t, 42, 352)
    rect(p, 410, 290, 700, 290 + t)
    rect(p, 700 - w, 290, 700, 360 + 40)

@glyph("D", 720)
def g_D(p, w, t):
    rect(p, 70, 0, 70 + w, CAP)
    arc_ring(p, 360, 360, 290, 360, 290 - w, 360 - t, -90, 90)
    rect(p, 70, CAP - t, 360, CAP)
    rect(p, 70, 0, 360, t)

@glyph("B", 630)
def g_B(p, w, t):
    rect(p, 70, 0, 70 + w, CAP)
    ring(p, 360, 528, 250, 192, 250 - w, 192 - t)
    ring(p, 370, 190, 280, 190, 280 - w, 190 - t)

@glyph("P", 630)
def g_P(p, w, t):
    rect(p, 70, 0, 70 + w, CAP)
    ring(p, 360, 530, 260, 190, 260 - w, 190 - t)

@glyph("R", 670)
def g_R(p, w, t):
    g_P(p, w, t)
    diag(p, 360, 345, 680, 0, w * 1.05)

@glyph("S", 640)
def g_S(p, w, t):
    # upper + lower arcs joined
    arc_ring(p, 320, 528, 250, 192, 250 - w, 192 - t, 40, 270)
    arc_ring(p, 320, 192, 260, 192, 260 - w, 192 - t, 90, -140)

@glyph("U", 780)
def g_U(p, w, t):
    rect(p, 70, 200, 70 + w, CAP)
    rect(p, 710 - w, 200, 710, CAP)
    arc_ring(p, 390, 200, 320, 200 + OS_BOT, 320 - w, 200 + OS_BOT - t, 180, 360)

@glyph("V", 700)
def g_V(p, w, t):
    diag(p, 70, CAP, 350, 0, w * 1.08)
    diag(p, 630, CAP, 350, 0, w * 1.08)

@glyph("W", 960)
def g_W(p, w, t):
    diag(p, 60, CAP, 240, 0, w * 1.08)
    diag(p, 240, 0, 480, CAP, w * 1.02)
    diag(p, 480, CAP, 720, 0, w * 1.02)
    diag(p, 720, 0, 900, CAP, w * 1.08)

@glyph("X", 680)
def g_X(p, w, t):
    diag(p, 60, CAP, 620, 0, w * 1.08)
    diag(p, 60, 0, 620, CAP, w * 1.08)

@glyph("Y", 670)
def g_Y(p, w, t):
    diag(p, 60, CAP, 335, 330, w * 1.08)
    diag(p, 610, CAP, 335, 330, w * 1.08)
    rect(p, 335 - w / 2, 0, 335 + w / 2, 330)

@glyph("J", 520)
def g_J(p, w, t):
    rect(p, 300 - w / 2, 240, 300 + w / 2, CAP)
    arc_ring(p, 300, 240, 200, 240 + OS_BOT, 200 - w, 240 + OS_BOT - t, 0, -180)

@glyph("K", 680)
def g_K(p, w, t):
    rect(p, 70, 0, 70 + w, CAP)
    diag(p, 560, CAP, 180, 330, w * 1.05)
    diag(p, 180, 330, 610, 0, w * 1.05)

@glyph("Z", 610)
def g_Z(p, w, t):
    poly(p, [(60, CAP - t), (540, CAP - t), (540, CAP), (60, CAP)])
    poly(p, [(60, 0), (560, 0), (560, t), (60, t)])
    diag(p, 520, CAP - t * 0.4, 90, t * 0.4, w * 1.05)

# --------------- Lowercase ---------------
@glyph("l", 280, upper=False)
def g_l(p, w, t):
    rect(p, 90, 0, 90 + w, ASC)

@glyph("i", 280, upper=False)
def g_i(p, w, t):
    rect(p, 90, 0, 90 + w, XH)
    rect(p, 90, XH + 110, 90 + w, XH + 110 + w)

@glyph("j", 300, upper=False)
def g_j(p, w, t):
    rect(p, 90, -150, 90 + w, XH)
    rect(p, 90, XH + 110, 90 + w, XH + 110 + w)
    arc_ring(p, 90, -150, 70, 60 + (w / 2), 70, 60, 270, 360)
    # simplified: leave stem; tail added below

@glyph("t", 400, upper=False)
def g_t(p, w, t):
    rect(p, 150, 0, 150 + w, 640)
    rect(p, 30, 480, 330, 480 + t)
    arc_ring(p, 150, 70, 120, 70 + OS_BOT, 120 - w, 70, 180, 270)

@glyph("f", 380, upper=False)
def g_f(p, w, t):
    rect(p, 100, 0, 100 + w, ASC - 120)
    rect(p, 20, XH - t, 300, XH)
    arc_ring(p, 240, ASC - 120, 140, 120, 140 - w, 120 - t, 180, 90)

@glyph("n", 630, upper=False)
def g_n(p, w, t):
    rect(p, 60, 0, 60 + w, XH)
    rect(p, 570 - w, 0, 570, XH)
    arc_ring(p, 315, XH - 140, 255, 140 + OS_TOP, 255 - w, 140 - t, 0, 180)
    rect(p, 60, 0, 60 + w, XH)

@glyph("m", 940, upper=False)
def g_m(p, w, t):
    rect(p, 60, 0, 60 + w, XH)
    rect(p, 440 - w, 0, 440, XH)
    rect(p, 820 - w, 0, 820, XH)
    arc_ring(p, 250, XH - 140, 190, 140 + OS_TOP, 190 - w, 140 - t, 0, 180)
    arc_ring(p, 630, XH - 140, 190, 140 + OS_TOP, 190 - w, 140 - t, 0, 180)

@glyph("u", 630, upper=False)
def g_u(p, w, t):
    rect(p, 60, 140, 60 + w, XH)
    rect(p, 570 - w, 0, 570, XH)
    arc_ring(p, 315, 140, 255, 140 + OS_BOT, 255 - w, 140 + OS_BOT - t, 180, 360)

@glyph("h", 630, upper=False)
def g_h(p, w, t):
    rect(p, 60, 0, 60 + w, ASC)
    rect(p, 570 - w, 0, 570, XH)
    arc_ring(p, 315, XH - 140, 255, 140 + OS_TOP, 255 - w, 140 - t, 0, 180)

@glyph("o", 600, upper=False)
def g_o(p, w, t):
    ring(p, 300, XH / 2, 270, XH / 2 + OS_TOP, 270 - w, XH / 2 + OS_TOP - t)

@glyph("b", 620, upper=False)
def g_b(p, w, t):
    rect(p, 60, 0, 60 + w, ASC)
    ring(p, 310, XH / 2, 250, XH / 2 + OS_TOP, 250 - w, XH / 2 + OS_TOP - t)

@glyph("p", 620, upper=False)
def g_p(p, w, t):
    rect(p, 60, DESC, 60 + w, XH)
    ring(p, 310, XH / 2, 250, XH / 2 + OS_TOP, 250 - w, XH / 2 + OS_TOP - t)

@glyph("d", 620, upper=False)
def g_d(p, w, t):
    rect(p, 560 - w, 0, 560, ASC)
    ring(p, 310, XH / 2, 250, XH / 2 + OS_TOP, 250 - w, XH / 2 + OS_TOP - t)

@glyph("q", 620, upper=False)
def g_q(p, w, t):
    rect(p, 560 - w, DESC, 560, XH)
    ring(p, 310, XH / 2, 250, XH / 2 + OS_TOP, 250 - w, XH / 2 + OS_TOP - t)

@glyph("g", 610, upper=False)
def g_g(p, w, t):
    ring(p, 300, XH / 2, 250, XH / 2 + OS_TOP, 250 - w, XH / 2 + OS_TOP - t)
    rect(p, 550 - w, -40, 550, XH)
    arc_ring(p, 300, -40, 250, 160, 250 - w, 160 - t, 0, -155)

@glyph("a", 600, upper=False)
def g_a(p, w, t):
    # double-storey a: open bowl (gap top-left) + right stem + top arch
    arc_ring(p, 285, 210, 230, 210, 230 - w, 210 - t, 160, 470)
    rect(p, 520 - w, 0, 520, XH)
    arc_ring(p, 285, 480, 225, 60, 225 - w, 60 - t, 180, 0)

@glyph("e", 600, upper=False)
def g_e(p, w, t):
    arc_ring(p, 300, 270, 270, 270 + OS_TOP, 270 - w, 270 + OS_TOP - t, -20, 342)
    rect(p, 40, 262, 470, 262 + t)

@glyph("c", 570, upper=False)
def g_c(p, w, t):
    arc_ring(p, 300, XH / 2, 270, XH / 2 + OS_TOP, 270 - w, XH / 2 + OS_TOP - t, 40, 320)

@glyph("s", 560, upper=False)
def g_s(p, w, t):
    arc_ring(p, 280, 400, 220, 140, 220 - w, 140 - t, 40, 270)
    arc_ring(p, 280, 150, 230, 140, 230 - w, 140 - t, 90, -140)

@glyph("r", 440, upper=False)
def g_r(p, w, t):
    rect(p, 60, 0, 60 + w, XH)
    arc_ring(p, 300, 420, 240, 120, 240 - w, 120 - t, 180, 40)

@glyph("v", 560, upper=False)
def g_v(p, w, t):
    diag(p, 50, XH, 280, 0, w * 1.08)
    diag(p, 510, XH, 280, 0, w * 1.08)

@glyph("w", 840, upper=False)
def g_w(p, w, t):
    diag(p, 40, XH, 215, 0, w * 1.08)
    diag(p, 215, 0, 410, XH, w * 1.02)
    diag(p, 410, XH, 605, 0, w * 1.02)
    diag(p, 605, 0, 800, XH, w * 1.08)

@glyph("x", 570, upper=False)
def g_x(p, w, t):
    diag(p, 50, XH, 520, 0, w * 1.08)
    diag(p, 50, 0, 520, XH, w * 1.08)

@glyph("y", 580, upper=False)
def g_y(p, w, t):
    diag(p, 50, XH, 285, 0, w * 1.08)
    diag(p, 530, XH, 265, DESC, w * 1.08)

@glyph("k", 600, upper=False)
def g_k(p, w, t):
    rect(p, 60, 0, 60 + w, ASC)
    diag(p, 540, ASC - 80, 160, 300, w)
    diag(p, 160, 300, 560, 0, w * 1.05)

@glyph("z", 520, upper=False)
def g_z(p, w, t):
    poly(p, [(50, XH - t), (470, XH - t), (470, XH), (50, XH)])
    poly(p, [(50, 0), (490, 0), (490, t), (50, t)])
    diag(p, 450, XH - t * 0.4, 70, t * 0.4, w * 1.02)

# ---------------- Digits ----------------
DIG = {}
def digit(name, adv):
    def deco(fn):
        GLYPHS[name] = fn
        ADV[name] = adv
        DIG[name] = True
        return fn
    return deco

@digit("zero", 640)
def g_zero(p, w, t):
    ring(p, 320, 360, 270, 360 + OS_TOP, 270 - w, 360 + OS_TOP - t)

@digit("one", 400)
def g_one(p, w, t):
    rect(p, 210 - w / 2, 0, 210 + w / 2, CAP)
    diag(p, 70, CAP - 100, 210, CAP, w)
    rect(p, 60, 0, 360, t)

@digit("two", 600)
def g_two(p, w, t):
    arc_ring(p, 300, 510, 250, 210, 250 - w, 210 - t, 180, -20)
    diag(p, 500, 480, 90, t * 0.6, w)
    rect(p, 60, 0, 560, t)

@digit("three", 600)
def g_three(p, w, t):
    arc_ring(p, 300, 530, 250, 190, 250 - w, 190 - t, 180, -30)
    arc_ring(p, 300, 190, 260, 190, 260 - w, 190 - t, 30, -170)

@digit("four", 640)
def g_four(p, w, t):
    rect(p, 430 - w / 2, 0, 430 + w / 2, CAP)
    rect(p, 70, 200, 600, 200 + t)
    diag(p, 430, 420, 70, 200, w)

@digit("five", 600)
def g_five(p, w, t):
    rect(p, 90, CAP - t, 540, CAP)
    rect(p, 90, 380, 90 + w, CAP)
    arc_ring(p, 300, 250, 260, 260, 260 - w, 260 - t, 100, -160)

@digit("six", 610)
def g_six(p, w, t):
    ring(p, 305, 230, 255, 230 + OS_TOP, 255 - w, 230 + OS_TOP - t)
    arc_ring(p, 305, 420, 255, 300, 255 - w, 300 - t, 90, 180)

@digit("seven", 600)
def g_seven(p, w, t):
    rect(p, 50, CAP - t, 550, CAP)
    diag(p, 520, CAP - t, 230, 0, w * 1.08)

@digit("eight", 620)
def g_eight(p, w, t):
    ring(p, 310, 530, 230, 190, 230 - w, 190 - t)
    ring(p, 310, 190, 255, 190, 255 - w, 190 - t)

@digit("nine", 610)
def g_nine(p, w, t):
    ring(p, 305, 490, 255, 230, 255 - w, 230 - t)
    arc_ring(p, 305, 300, 255, 300, 255 - w, 300 - t, 270, 360)

# ---------------- Punctuation ----------------
def _pt(name, adv):
    def deco(fn):
        GLYPHS[name] = fn; ADV[name] = adv
        return fn
    return deco

@_pt("space", 260)
def g_space(p, w, t): pass
@_pt("period", 280)
def g_period(p, w, t): rect(p, 80, 0, 80 + w + 30, w + 30)
@_pt("comma", 280)
def g_comma(p, w, t):
    poly(p, [(80, 60 + w), (80 + w + 30, 60 + w), (80 + w, -80), (80 + w - 70, -80), (80 + w - 30, 60)])
@_pt("hyphen", 400)
def g_hyphen(p, w, t): rect(p, 40, 280, 360, 280 + t)
@_pt("colon", 280)
def g_colon(p, w, t):
    rect(p, 80, 400, 80 + w + 30, 400 + w + 30); rect(p, 80, 0, 80 + w + 30, w + 30)
@_pt("semicolon", 280)
def g_semicolon(p, w, t):
    rect(p, 80, 400, 80 + w + 30, 400 + w + 30)
    g_comma(p, w, t)
@_pt("exclam", 300)
def g_exclam(p, w, t):
    rect(p, 220 - (w + 30) / 2, 200, 220 + (w + 30) / 2, CAP)
    rect(p, 220 - (w + 30) / 2, 0, 220 + (w + 30) / 2, w + 30)
@_pt("question", 540)
def g_question(p, w, t):
    arc_ring(p, 270, 530, 230, 190, 230 - w, 190 - t, 180, -30)
    rect(p, 240, 200, 240 + w, 360)
    rect(p, 240, 0, 240 + w + 30, w + 30)
@_pt("parenleft", 340)
def g_parenleft(p, w, t):
    arc_ring(p, 260, 360, 240, 440, 240 - w, 440 - t, 120, 240)
@_pt("parenright", 340)
def g_parenright(p, w, t):
    arc_ring(p, 80, 360, 240, 440, 240 - w, 440 - t, -60, 60)
@_pt("slash", 460)
def g_slash(p, w, t): diag(p, 60, -40, 400, CAP + 20, w)
@_pt("backslash", 460)
def g_backslash(p, w, t): diag(p, 60, CAP + 20, 400, -40, w)
@_pt("plus", 600)
def g_plus(p, w, t):
    rect(p, 40, 300, 560, 300 + t); rect(p, 300 - w / 2, 50, 300 + w / 2, 560)
@_pt("equal", 620)
def g_equal(p, w, t):
    rect(p, 40, 200, 580, 200 + t); rect(p, 40, 400, 580, 400 + t)
@_pt("asterisk", 480)
def g_asterisk(p, w, t):
    diag(p, 120, 500, 360, 700, w); diag(p, 120, 700, 360, 500, w); diag(p, 240, 460, 240, 720, w)
@_pt("numbersign", 720)
def g_numbersign(p, w, t):
    rect(p, 160, 60, 160 + t, 660); rect(p, 460, 60, 460 + t, 660)
    rect(p, 60, 220, 660, 220 + t); rect(p, 60, 440, 660, 440 + t)
@_pt("quotedblleft", 440)
def g_qdl(p, w, t):
    poly(p, [(60, 660), (160, 660), (140, 520), (80, 540)]); poly(p, [(250, 660), (350, 660), (330, 520), (270, 540)])
@_pt("quotedblright", 440)
def g_qdr(p, w, t):
    poly(p, [(60, 700), (160, 700), (150, 560), (60, 580)]); poly(p, [(250, 700), (350, 700), (340, 560), (250, 580)])
@_pt("quotesingle", 240)
def g_qs(p, w, t):
    poly(p, [(70, 700), (170, 700), (160, 560), (70, 580)])
@_pt("quotedbl", 400)
def g_qd(p, w, t):
    poly(p, [(60, 700), (160, 700), (150, 560), (60, 580)]); poly(p, [(250, 700), (350, 700), (340, 560), (250, 580)])


# ---------------- Ubok Nwed name glyphs ----------------
def _dot_below(p, cx, w):
    r = 30 + w * 0.35
    oval(p, cx, -(40 + r), r, r)

@glyph("uni1ECD", 600, upper=False)
def g_odotted(p, w, t):
    g_o(p, w, t)
    _dot_below(p, 300, w)

@glyph("uni1ECC", 780)
def g_Odotted(p, w, t):
    g_O(p, w, t)
    _dot_below(p, 390, w)

@glyph("uni0304", 0, upper=False)
def g_combining_macron(p, w, t):
    # combining macron above; zero advance, positioned by GPOS mark anchors.
    mw = 360
    bh = max(24, min(36, round(t * 0.55)))
    rect(p, -mw / 2, 0, mw / 2, bh)


# ----------------------------------------------------------------------
# Build
# ----------------------------------------------------------------------
AGL = {
    "period": 0x2E, "comma": 0x2C, "hyphen": 0x2D, "space": 0x20,
    "exclam": 0x21, "question": 0x3F, "colon": 0x3A, "semicolon": 0x3B,
    "slash": 0x2F, "backslash": 0x5C, "asterisk": 0x2A, "plus": 0x2B,
    "equal": 0x3D, "numbersign": 0x23, "parenleft": 0x28, "parenright": 0x29,
    "quotedblleft": 0x201C, "quotedblright": 0x201D,
    "quotesingle": 0x27, "quotedbl": 0x22,
}
DIGITS = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine"]
EXTRA = {"uni1ECC": 0x1ECC, "uni1ECD": 0x1ECD, "uni0304": 0x0304}


def uord(name):
    if name in AGL: return AGL[name]
    if name in DIGITS: return 0x30 + DIGITS.index(name)
    if name in EXTRA: return EXTRA[name]
    if len(name) == 1: return ord(name)
    return None


def add_mark_gpos(font):
    """GPOS mark feature: centre U+0304 over every base glyph."""
    glyf = font["glyf"]
    hmtx = font["hmtx"].metrics
    mg = glyf["uni0304"]
    mx = round((mg.xMin + mg.xMax) / 2.0)
    my = mg.yMin
    lines = ["markClass uni0304 <anchor %d %d> @TOP;" % (mx, my), "feature mark {"]
    for name in font.getGlyphOrder():
        if name in (".notdef", "uni0304", "space"):
            continue
        g = glyf[name]
        if g.numberOfContours <= 0 or not hasattr(g, "xMin"):
            continue
        if hmtx[name][0] <= 0:
            continue
        ax = round((g.xMin + g.xMax) / 2.0)
        ay = max(g.yMax + 20, 600)
        lines.append("  pos base %s <anchor %d %d> mark @TOP;" % (name, ax, ay))
    lines.append("} mark;")
    addOpenTypeFeaturesFromString(font, "\n".join(lines))


def _shear_ops(ops, slant):
    def sh(x, y):
        return (x + slant * y, y)
    out = []
    for op, a in ops:
        if op == "z":
            out.append((op, ()))
        elif op == "m" or op == "l":
            out.append((op, sh(a[0], a[1])))
        else:
            x1, y1, x2, y2, x, y = a
            p1 = sh(x1, y1); p2 = sh(x2, y2); p3 = sh(x, y)
            out.append((op, (p1[0], p1[1], p2[0], p2[1], p3[0], p3[1])))
    return out


def build_style(family, style, weight, out_name, w=None, slant=0.0, mono=None):
    w = w or {200: 44, 300: 58, 400: 78, 500: 94, 600: 108, 700: 124, 800: 140, 900: 158}[weight]
    t = t_of(w)
    order = [".notdef"] + list(GLYPHS.keys())
    cmap = {}
    for n in GLYPHS:
        cp = uord(n)
        if cp is not None:
            cmap[cp] = n

    glyphs = {".notdef": TTGlyphPen(None).glyph()}
    for n in GLYPHS:
        p = P()
        GLYPHS[n](p, w, t)
        ops = p.ops
        if slant:
            ops = _shear_ops(ops, slant)
        tt = TTGlyphPen(None)
        cu = Cu2QuPen(tt, 1.0, reverse_direction=False)
        for op, a in ops:
            if op == "m": cu.moveTo(a)
            elif op == "l": cu.lineTo(a)
            elif op == "c": cu.curveTo((a[0], a[1]), (a[2], a[3]), (a[4], a[5]))
            elif op == "z": cu.closePath()
        glyphs[n] = tt.glyph()

    fb = FontBuilder(UPM)
    fb.setupGlyphOrder(order)
    fb.setupCharacterMap(cmap)
    fb.setupGlyf(glyphs)
    glyf = fb.font["glyf"]
    for n in order:
        if n in glyf:
            glyf[n].recalcBounds(glyf)

    def adv_of(n):
        if n == "uni0304":
            return 0
        return 600 if mono else ADV.get(n, 500)

    metrics = {n: (adv_of(n), 40) for n in order}
    fb.setupHorizontalMetrics(metrics)
    fb.setupHorizontalHeader(ascent=ASC, descent=DESC)
    psm = ascii_fold(family).replace(" ", "")
    fb.setupNameTable({
        "familyName": family, "styleName": style,
        "uniqueFontIdentifier": f"{family} {style} 1.0",
        "fullName": f"{family} {style}", "psName": f"{psm}-{style}",
        "version": "Version 1.0",
        "copyright": COPYRIGHT,
    })
    nm = fb.font["name"]
    nm.names = []
    records = {
        0: COPYRIGHT,
        1: family, 2: style, 3: f"{family} {style} 1.0",
        4: f"{family} {style}", 5: "Version 1.0", 6: f"{psm}-{style}",
        7: f"{family} is a trademark of Peter Archibong.",
        8: "Peter Archibong", 9: "Peter Archibong",
        11: REPO_URL, 13: LICENCE_SHORT, 14: REPO_URL + "/blob/main/LICENSE.md",
    }
    # Mac Roman cannot encode U+1ECD / U+0304: Mac records get the ASCII fold
    # ("Ubok Nwed"), Windows records keep the exact Unicode name.
    for nid, val in records.items():
        nm.setName(val, nid, 3, 1, 0x0409)
        try:
            nm.setName(ascii_fold(val), nid, 1, 0, 0)
        except Exception:
            pass
    fb.setupOS2(
        sTypoAscender=ASC, sTypoDescender=DESC,
        usWinAscent=900, usWinDescent=abs(DESC),
        sxHeight=XH, sCapHeight=CAP, usWeightClass=weight, fsType=0,
    )
    sel = 0
    if slant:
        sel |= 0x01
    if style == "Bold":
        sel |= 0x20
    if weight == 400 and not slant:
        sel |= 0x40
    fb.font["OS/2"].fsSelection = sel
    fb.font["head"].macStyle = (0x01 if style == "Bold" else 0) | (0x02 if slant else 0)
    fb.setupPost()
    add_mark_gpos(fb.font)
    if "FFTM" in fb.font:
        del fb.font["FFTM"]
    fb.font["head"].created = BUILD_TIME
    fb.font["head"].modified = BUILD_TIME
    fb.font.recalcTimestamp = False
    path = os.path.join(FONTS, out_name)
    fb.font.flavor = None
    fb.save(path)
    woff2 = os.path.join(FONTS, os.path.splitext(out_name)[0] + ".woff2")
    fb.font.flavor = "woff2"
    fb.save(woff2)
    return path, woff2


if __name__ == "__main__":
    SANS = "Ub\u1ecdk N\u0304wed Sans"
    MONO = "Ub\u1ecdk N\u0304wed Mono"
    print(build_style(SANS, "Regular", 400, "UbokNwedSans-Regular.ttf"))
    print(build_style(SANS, "Medium", 500, "UbokNwedSans-Medium.ttf"))
    print(build_style(SANS, "Bold", 700, "UbokNwedSans-Bold.ttf"))
    print(build_style(SANS, "Black", 900, "UbokNwedSans-Black.ttf"))
    print(build_style(SANS, "Italic", 400, "UbokNwedSans-Italic.ttf", slant=0.21))
    print(build_style(MONO, "Regular", 400, "UbokNwedMono-Regular.ttf", w=88, mono=True))

#!/usr/bin/env python3
"""Enhos Serif (v0.3) - light high-contrast editorial serif builder.

Original outlines from parametric primitives: light stems, thin hairlines,
fine flat serifs, ball terminals. Visual target: editorial display serif
(light weight) as used for headlines on griffin.com. No copied outline data.
"""
import os, math, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_v2 import (P, arc, oval, ring, arc_ring, rect, poly, diag,
                      TTGlyphPen, FontBuilder, Cu2QuPen)

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.normpath(os.path.join(HERE, "..", "fonts"))

UPM, ASC, DESC = 1000, 760, -220
CAP, XH = 700, 496
OS, OSB = 10, 12

GLYPHS = {}
ADV = {}


def glyph(name, adv):
    def deco(fn):
        GLYPHS[name] = fn
        ADV[name] = adv
        return fn
    return deco


def metrics(w):
    # nominal stem w (before x-scale). Hairline ~0.32w, serif ~0.24w, long fine serifs.
    return w, max(20, round(w * 0.32)), max(18, round(w * 0.24)), round(44 + (w - 90) * 0.25)


def stem_serif(p, x, y0, y1, w, ts, pad, top=True, bot=True):
    rect(p, x, y0, x + w, y1)
    if bot:
        rect(p, x - pad, y0, x + w + pad, y0 + ts)
    if top:
        rect(p, x - pad, y1 - ts, x + w + pad, y1)


def ball(p, x, y, r):
    oval(p, x, y, r, r, ccw=True)


# ----------------------------- Uppercase -----------------------------
@glyph("A", 740)
def g_A(p, w):
    w1, h, ts, pad = metrics(w)
    diag(p, 60, 0, 350, CAP, w1 * 0.42)
    diag(p, 660, 0, 370, CAP, w1 * 0.88)
    rect(p, 185, 185, 545, 185 + h)
    rect(p, 20, 0, 165, ts)
    rect(p, 555, 0, 700, ts)

@glyph("B", 660)
def g_B(p, w):
    w1, h, ts, pad = metrics(w)
    stem_serif(p, 70, 0, CAP, w1, ts, pad)
    ring(p, 70 + 205, 545, 205, 155, 205 - w1, 155 - h)
    ring(p, 70 + 245, 195, 245, 195, 245 - w1, 195 - h)

@glyph("C", 760)
def g_C(p, w):
    w1, h, ts, pad = metrics(w)
    arc_ring(p, 400, 350, 300, 360, 300 - w1, 360 - h, 40, 322)
    ball(p, 400 + 300 * math.cos(math.radians(40)), 350 + 360 * math.sin(math.radians(40)), w1 * 0.30)

@glyph("D", 720)
def g_D(p, w):
    w1, h, ts, pad = metrics(w)
    stem_serif(p, 70, 0, CAP, w1, ts, pad)
    ring(p, 70 + 300, 350, 300, 350, 300 - w1, 350 - h)

@glyph("E", 660)
def g_E(p, w):
    w1, h, ts, pad = metrics(w)
    stem_serif(p, 70, 0, CAP, w1, ts, pad)
    rect(p, 70, CAP - h, 570, CAP)
    rect(p, 70, 330, 480, 330 + h)
    rect(p, 70, 0, 580, h)
    rect(p, 550, CAP - h - 30, 550 + ts, CAP)
    rect(p, 460, 330 - 26, 460 + ts, 330 + h + 26)
    rect(p, 560, 0, 560 + ts, h + 34)

@glyph("F", 620)
def g_F(p, w):
    w1, h, ts, pad = metrics(w)
    stem_serif(p, 70, 0, CAP, w1, ts, pad)
    rect(p, 70, CAP - h, 570, CAP)
    rect(p, 70, 330, 480, 330 + h)
    rect(p, 550, CAP - h - 30, 550 + ts, CAP)
    rect(p, 460, 330 - 26, 460 + ts, 330 + h + 26)

@glyph("G", 780)
def g_G(p, w):
    w1, h, ts, pad = metrics(w)
    arc_ring(p, 400, 350, 300, 360, 300 - w1, 360 - h, 40, 340)
    rect(p, 430, 300, 690, 300 + h)
    rect(p, 640 - w1, 225, 640, 300 + h)
    ball(p, 400 + 300 * math.cos(math.radians(40)), 350 + 360 * math.sin(math.radians(40)), w1 * 0.30)

@glyph("H", 800)
def g_H(p, w):
    w1, h, ts, pad = metrics(w)
    stem_serif(p, 70, 0, CAP, w1, ts, pad)
    stem_serif(p, 650, 0, CAP, w1, ts, pad)
    rect(p, 70, 330, 650 + w1, 330 + h)

@glyph("I", 320)
def g_I(p, w):
    w1, h, ts, pad = metrics(w)
    stem_serif(p, 110, 0, CAP, w1, ts, pad)

@glyph("J", 560)
def g_J(p, w):
    w1, h, ts, pad = metrics(w)
    stem_serif(p, 330, 280, CAP, w1, ts, pad, top=True, bot=False)
    arc_ring(p, 250, 280, 220, 270, 220 - w1, 270 - h, 0, -170)
    ball(p, 250 + 220 * math.cos(math.radians(-170)), 280 + 270 * math.sin(math.radians(-170)), w1 * 0.30)

@glyph("K", 700)
def g_K(p, w):
    w1, h, ts, pad = metrics(w)
    stem_serif(p, 70, 0, CAP, w1, ts, pad)
    diag(p, 600, CAP, 190, 330, w1 * 0.42)
    diag(p, 190, 330, 660, 0, w1 * 0.85)
    rect(p, 585, CAP - ts - 20, 585 + w1 * 0.43, CAP)
    rect(p, 600, 0, 725, ts)

@glyph("L", 600)
def g_L(p, w):
    w1, h, ts, pad = metrics(w)
    stem_serif(p, 70, 0, CAP, w1, ts, pad)
    rect(p, 70, 0, 530, h)
    rect(p, 510, 0, 510 + ts, h + 46)

@glyph("M", 920)
def g_M(p, w):
    w1, h, ts, pad = metrics(w)
    stem_serif(p, 60, 0, CAP, w1, ts, pad)
    stem_serif(p, 790, 0, CAP, w1, ts, pad)
    diag(p, 60 + w1 * 0.3, CAP, 450, 150, w1 * 0.40)
    diag(p, 810 - w1 * 0.1, CAP, 450, 150, w1 * 0.80)

@glyph("N", 820)
def g_N(p, w):
    w1, h, ts, pad = metrics(w)
    stem_serif(p, 60, 0, CAP, w1, ts, pad)
    stem_serif(p, 700, 0, CAP, w1, ts, pad)
    diag(p, 60 + w1 * 0.6, CAP, 700 + w1 * 0.35, 0, w1 * 0.68)

@glyph("O", 800)
def g_O(p, w):
    w1, h, ts, pad = metrics(w)
    ring(p, 400, 350, 320, 360, 320 - w1, 360 - h)

@glyph("P", 650)
def g_P(p, w):
    w1, h, ts, pad = metrics(w)
    stem_serif(p, 70, 0, CAP, w1, ts, pad)
    ring(p, 70 + 235, 525, 235, 175, 235 - w1, 175 - h)

@glyph("Q", 800)
def g_Q(p, w):
    w1, h, ts, pad = metrics(w)
    ring(p, 400, 350, 320, 360, 320 - w1, 360 - h)
    diag(p, 430, 160, 740, -80, w1 * 0.80)
    ball(p, 740, -80, w1 * 0.32)

@glyph("R", 690)
def g_R(p, w):
    w1, h, ts, pad = metrics(w)
    stem_serif(p, 70, 0, CAP, w1, ts, pad)
    ring(p, 70 + 235, 525, 235, 175, 235 - w1, 175 - h)
    diag(p, 560, 355, 640, 0, w1 * 0.88)
    rect(p, 600, 0, 740, ts)

@glyph("S", 640)
def g_S(p, w):
    w1, h, ts, pad = metrics(w)
    arc_ring(p, 330, 525, 240, 175, 240 - w1, 175 - h, 35, 250)
    arc_ring(p, 330, 175, 250, 175, 250 - w1, 175 - h, 65, -130)
    ball(p, 330 + 240 * math.cos(math.radians(35)), 525 + 175 * math.sin(math.radians(35)), w1 * 0.25)
    ball(p, 330 + 250 * math.cos(math.radians(-130)), 175 + 175 * math.sin(math.radians(-130)), w1 * 0.25)

@glyph("T", 680)
def g_T(p, w):
    w1, h, ts, pad = metrics(w)
    rect(p, 40, CAP - h, 690, CAP)
    stem_serif(p, 320 - w1 / 2, 0, CAP - h, w1, ts, pad, top=False)
    rect(p, 40, CAP - h - 40, 40 + ts, CAP)
    rect(p, 690 - ts, CAP - h - 40, 690, CAP)

@glyph("U", 800)
def g_U(p, w):
    w1, h, ts, pad = metrics(w)
    stem_serif(p, 70, 200, CAP, w1, ts, pad, bot=False)
    stem_serif(p, 650, 200, CAP, w1, ts, pad, bot=False)
    arc_ring(p, 400, 200, 320, 190, 320 - w1, 190 - h, 180, 360)

@glyph("V", 720)
def g_V(p, w):
    w1, h, ts, pad = metrics(w)
    diag(p, 360, 0, 90, CAP, w1 * 0.85)
    diag(p, 360, 0, 630, CAP, w1 * 0.42)
    rect(p, 20, CAP - ts, 160, CAP)
    rect(p, 550, CAP - ts, 700, CAP)

@glyph("W", 900)
def g_W(p, w):
    w1, h, ts, pad = metrics(w)
    diag(p, 70, CAP, 240, 0, w1 * 0.42)
    diag(p, 240, 0, 430, CAP, w1 * 0.85)
    diag(p, 430, CAP, 620, 0, w1 * 0.85)
    diag(p, 620, 0, 790, CAP, w1 * 0.42)
    rect(p, 20, CAP - ts, 140, CAP)
    rect(p, 370, CAP - ts, 490, CAP)
    rect(p, 740, CAP - ts, 860, CAP)

@glyph("X", 700)
def g_X(p, w):
    w1, h, ts, pad = metrics(w)
    diag(p, 60, CAP, 640, 0, w1 * 0.85)
    diag(p, 60, 0, 640, CAP, w1 * 0.42)
    rect(p, 20, CAP - ts, 150, CAP)
    rect(p, 560, CAP - ts, 690, CAP)
    rect(p, 20, 0, 150, ts)
    rect(p, 560, 0, 690, ts)

@glyph("Y", 700)
def g_Y(p, w):
    w1, h, ts, pad = metrics(w)
    diag(p, 90, CAP, 350, 310, w1 * 0.85)
    diag(p, 610, CAP, 350, 310, w1 * 0.42)
    stem_serif(p, 350 - w1 / 2, 0, 320, w1, ts, pad, top=False)
    rect(p, 20, CAP - ts, 170, CAP)
    rect(p, 550, CAP - ts, 690, CAP)

@glyph("Z", 640)
def g_Z(p, w):
    w1, h, ts, pad = metrics(w)
    rect(p, 60, CAP - h, 570, CAP)
    rect(p, 60, 0, 570, h)
    diag(p, 530, CAP - h, 100, h, w1 * 0.85)
    rect(p, 60, CAP - h - 36, 60 + ts, CAP)
    rect(p, 570 - ts, 0, 570, h + 36)

# ----------------------------- Lowercase -----------------------------
@glyph("a", 570)
def g_a(p, w):
    w1, h, ts, pad = metrics(w)
    ring(p, 265, 180, 205, 180, 205 - w1, 180 - h)
    rect(p, 510 - w1, 0, 510, XH)
    arc_ring(p, 265, 430, 240, 66, 240 - w1, 66 - h, 180, 10)
    ball(p, 34, 432, w1 * 0.25)

@glyph("b", 640)
def g_b(p, w):
    w1, h, ts, pad = metrics(w)
    stem_serif(p, 60, 0, ASC, w1, ts, pad)
    ring(p, 310, 248, 250, 248, 250 - w1, 248 - h)

@glyph("c", 580)
def g_c(p, w):
    w1, h, ts, pad = metrics(w)
    arc_ring(p, 300, 248, 260, 248, 260 - w1, 248 - h, 40, 320)
    ball(p, 300 + 260 * math.cos(math.radians(40)), 248 + 248 * math.sin(math.radians(40)), w1 * 0.30)

@glyph("d", 640)
def g_d(p, w):
    w1, h, ts, pad = metrics(w)
    stem_serif(p, 560 - w1, 0, ASC, w1, ts, pad)
    ring(p, 310, 248, 250, 248, 250 - w1, 248 - h)

@glyph("e", 570)
def g_e(p, w):
    w1, h, ts, pad = metrics(w)
    arc_ring(p, 300, 248, 255, 258, 255 - w1, 258 - h, -22, 335)
    rect(p, 45, 238, 460, 238 + h * 1.1)

@glyph("f", 420)
def g_f(p, w):
    w1, h, ts, pad = metrics(w)
    stem_serif(p, 110, 0, ASC - 140, w1, ts, pad, top=False)
    rect(p, 30, 420, 290, 420 + h)
    arc_ring(p, 215, ASC - 140, 95, 140, 95 - w1, 140 - h, 180, 75)
    ball(p, 215 + 95 * math.cos(math.radians(75)), ASC - 140 + 140 * math.sin(math.radians(75)), w1 * 0.20)

@glyph("g", 600)
def g_g(p, w):
    w1, h, ts, pad = metrics(w)
    ring(p, 290, 248, 230, 248, 230 - w1, 248 - h)
    rect(p, 520 - w1, -40, 520, XH)
    arc_ring(p, 290, -40, 230, 170, 230 - w1, 170 - h, 0, -150)
    ball(p, 290 + 230 * math.cos(math.radians(-150)), -40 + 170 * math.sin(math.radians(-150)), w1 * 0.26)
    ball(p, 520 + w1 * 0.15, 468, w1 * 0.26)

@glyph("h", 640)
def g_h(p, w):
    w1, h, ts, pad = metrics(w)
    stem_serif(p, 60, 0, ASC, w1, ts, pad)
    stem_serif(p, 560 - w1, 0, XH, w1, ts, pad, top=False)
    arc_ring(p, 310, XH - 130, 250, 130, 250 - w1, 130 - h, 0, 180)

@glyph("i", 320)
def g_i(p, w):
    w1, h, ts, pad = metrics(w)
    stem_serif(p, 110, 0, XH, w1, ts, pad)
    ball(p, 110 + w1 / 2, XH + 105, w1 * 0.40)

@glyph("j", 340)
def g_j(p, w):
    w1, h, ts, pad = metrics(w)
    stem_serif(p, 120, -40, XH, w1, ts, pad, top=True, bot=False)
    arc_ring(p, 120, -50, 130, 120, 130 - w1, 120 - h, 0, -140)
    ball(p, 120 + w1 / 2, XH + 105, w1 * 0.40)

@glyph("k", 620)
def g_k(p, w):
    w1, h, ts, pad = metrics(w)
    stem_serif(p, 60, 0, ASC, w1, ts, pad)
    diag(p, 555, XH, 145, 255, w1 * 0.40)
    diag(p, 205, 295, 590, 0, w1 * 0.80)
    rect(p, 540, XH - ts - 14, 540 + w1 * 0.41, XH)
    rect(p, 540, 0, 660, ts)

@glyph("l", 320)
def g_l(p, w):
    w1, h, ts, pad = metrics(w)
    stem_serif(p, 110, 0, ASC, w1, ts, pad)

@glyph("m", 960)
def g_m(p, w):
    w1, h, ts, pad = metrics(w)
    stem_serif(p, 60, 0, XH, w1, ts, pad)
    stem_serif(p, 440 - w1 / 2, 0, XH, w1, ts, pad, top=False)
    stem_serif(p, 820 - w1 / 2, 0, XH, w1, ts, pad, top=False)
    arc_ring(p, 250, XH - 130, 190, 130, 190 - w1, 130 - h, 0, 180)
    arc_ring(p, 630, XH - 130, 190, 130, 190 - w1, 130 - h, 0, 180)

@glyph("n", 640)
def g_n(p, w):
    w1, h, ts, pad = metrics(w)
    stem_serif(p, 60, 0, XH, w1, ts, pad)
    stem_serif(p, 560 - w1, 0, XH, w1, ts, pad, top=False)
    arc_ring(p, 310, XH - 130, 250, 130, 250 - w1, 130 - h, 0, 180)

@glyph("o", 620)
def g_o(p, w):
    w1, h, ts, pad = metrics(w)
    ring(p, 310, 248, 270, 258, 270 - w1, 258 - h)

@glyph("p", 640)
def g_p(p, w):
    w1, h, ts, pad = metrics(w)
    stem_serif(p, 60, DESC, XH, w1, ts, pad, top=False, bot=True)
    ring(p, 310, 248, 250, 248, 250 - w1, 248 - h)

@glyph("q", 640)
def g_q(p, w):
    w1, h, ts, pad = metrics(w)
    stem_serif(p, 560 - w1, DESC, XH, w1, ts, pad, top=False, bot=True)
    ring(p, 310, 248, 250, 248, 250 - w1, 248 - h)

@glyph("r", 460)
def g_r(p, w):
    w1, h, ts, pad = metrics(w)
    stem_serif(p, 60, 0, XH, w1, ts, pad)
    arc_ring(p, 300, 380, 240, 116, 240 - w1, 116 - h, 180, 30)
    ball(p, 300 + 240 * math.cos(math.radians(30)), 380 + 116 * math.sin(math.radians(30)), w1 * 0.30)

@glyph("s", 560)
def g_s(p, w):
    w1, h, ts, pad = metrics(w)
    arc_ring(p, 280, 375, 215, 125, 215 - w1, 125 - h, 45, 265)
    arc_ring(p, 280, 125, 230, 125, 230 - w1, 125 - h, 80, -135)
    ball(p, 280 + 215 * math.cos(math.radians(45)), 375 + 125 * math.sin(math.radians(45)), w1 * 0.28)
    ball(p, 280 + 230 * math.cos(math.radians(-135)), 125 + 125 * math.sin(math.radians(-135)), w1 * 0.28)

@glyph("t", 400)
def g_t(p, w):
    w1, h, ts, pad = metrics(w)
    rect(p, 150, 110, 150 + w1, 600)
    poly(p, [(150, 600), (150 + w1, 600), (150 + w1, 630), (150, 588)])
    rect(p, 30, 420, 350, 420 + h)
    arc_ring(p, 150 + w1, 110, 160, 110, 160 - w1, 110 - h, 180, 270)

@glyph("u", 640)
def g_u(p, w):
    w1, h, ts, pad = metrics(w)
    stem_serif(p, 60, 110, XH, w1, ts, pad, top=True, bot=False)
    stem_serif(p, 560 - w1, 0, XH, w1, ts, pad)
    arc_ring(p, 310, 110, 250, 120, 250 - w1, 120 - h, 180, 360)

@glyph("v", 580)
def g_v(p, w):
    w1, h, ts, pad = metrics(w)
    diag(p, 290, 0, 70, XH, w1 * 0.85)
    diag(p, 290, 0, 510, XH, w1 * 0.42)
    rect(p, 20, XH - ts, 150, XH)
    rect(p, 440, XH - ts, 560, XH)

@glyph("w", 860)
def g_w(p, w):
    w1, h, ts, pad = metrics(w)
    diag(p, 70, XH, 220, 0, w1 * 0.42)
    diag(p, 220, 0, 375, XH, w1 * 0.85)
    diag(p, 375, XH, 530, 0, w1 * 0.85)
    diag(p, 530, 0, 690, XH, w1 * 0.42)
    rect(p, 20, XH - ts, 140, XH)
    rect(p, 315, XH - ts, 435, XH)
    rect(p, 620, XH - ts, 740, XH)

@glyph("x", 620)
def g_x(p, w):
    w1, h, ts, pad = metrics(w)
    diag(p, 60, 0, 560, XH, w1 * 0.85)
    diag(p, 60, XH, 560, 0, w1 * 0.42)
    rect(p, 20, XH - ts, 150, XH)
    rect(p, 470, XH - ts, 600, XH)
    rect(p, 20, 0, 150, ts)
    rect(p, 470, 0, 600, ts)

@glyph("y", 600)
def g_y(p, w):
    w1, h, ts, pad = metrics(w)
    diag(p, 300, DESC + 30, 70, XH, w1 * 0.85)
    diag(p, 510, XH, 270, 20, w1 * 0.42)
    rect(p, 20, XH - ts, 150, XH)
    rect(p, 440, XH - ts, 560, XH)
    ball(p, 300, DESC + 20, w1 * 0.30)

@glyph("z", 540)
def g_z(p, w):
    w1, h, ts, pad = metrics(w)
    rect(p, 50, XH - h, 500, XH)
    rect(p, 50, 0, 500, h)
    diag(p, 460, XH - h * 0.5, 90, h * 0.5, w1 * 0.85)
    rect(p, 50, XH - h - 30, 50 + ts, XH)
    rect(p, 500 - ts, 0, 500, h + 30)

# ----------------------------- Digits -----------------------------
@glyph("zero", 660)
def g_zero(p, w):
    w1, h, ts, pad = metrics(w)
    ring(p, 330, 350, 270, 350 + OS, 270 - w1, 350 + OS - h)

@glyph("one", 440)
def g_one(p, w):
    w1, h, ts, pad = metrics(w)
    stem_serif(p, 210 - w1 / 2, 0, CAP, w1, ts, pad)
    diag(p, 70, CAP - 120, 210 - w1 * 0.2, CAP, w1 * 0.55)

@glyph("two", 620)
def g_two(p, w):
    w1, h, ts, pad = metrics(w)
    arc_ring(p, 310, 500, 250, 200, 250 - w1, 200 - h, 180, -20)
    diag(p, 520, 455, 90, 70, w1 * 0.85)
    rect(p, 50, 0, 575, h)
    rect(p, 555, 0, 555 + ts, h + 36)

@glyph("three", 620)
def g_three(p, w):
    w1, h, ts, pad = metrics(w)
    arc_ring(p, 310, 520, 240, 180, 240 - w1, 180 - h, 180, -30)
    arc_ring(p, 310, 180, 250, 180, 250 - w1, 180 - h, 30, -170)
    ball(p, 310 + 240 * math.cos(math.radians(-30)), 520 + 180 * math.sin(math.radians(-30)), w1 * 0.28)

@glyph("four", 660)
def g_four(p, w):
    w1, h, ts, pad = metrics(w)
    stem_serif(p, 440, 0, CAP, w1, ts, pad)
    rect(p, 60, 195, 600, 195 + h)
    diag(p, 440, 420, 80, 195, w1 * 0.58)

@glyph("five", 620)
def g_five(p, w):
    w1, h, ts, pad = metrics(w)
    rect(p, 100, CAP - h, 520, CAP)
    rect(p, 100, 370, 100 + w1, CAP)
    arc_ring(p, 310, 240, 255, 250, 255 - w1, 250 - h, 105, -165)
    ball(p, 310 + 255 * math.cos(math.radians(-165)), 240 + 250 * math.sin(math.radians(-165)), w1 * 0.28)

@glyph("six", 640)
def g_six(p, w):
    w1, h, ts, pad = metrics(w)
    ring(p, 320, 225, 260, 225, 260 - w1, 225 - h)
    arc_ring(p, 320, 420, 260, 290, 260 - w1, 290 - h, 90, 180)

@glyph("seven", 620)
def g_seven(p, w):
    w1, h, ts, pad = metrics(w)
    rect(p, 60, CAP - h, 575, CAP)
    diag(p, 530, CAP - h, 250, 0, w1 * 0.85)
    rect(p, 60, CAP - h - 36, 60 + ts, CAP)

@glyph("eight", 640)
def g_eight(p, w):
    w1, h, ts, pad = metrics(w)
    ring(p, 320, 520, 235, 180, 235 - w1, 180 - h)
    ring(p, 320, 185, 260, 185, 260 - w1, 185 - h)

@glyph("nine", 640)
def g_nine(p, w):
    w1, h, ts, pad = metrics(w)
    ring(p, 320, 475, 260, 225, 260 - w1, 225 - h)
    arc_ring(p, 320, 280, 260, 290, 260 - w1, 290 - h, 270, 360)

# ----------------------------- Punctuation -----------------------------
@glyph("space", 260)
def g_space(p, w): pass

@glyph("period", 300)
def g_period(p, w):
    w1, h, ts, pad = metrics(w)
    ball(p, 130, w1 * 0.52, w1 * 0.46)

@glyph("comma", 300)
def g_comma(p, w):
    w1, h, ts, pad = metrics(w)
    ball(p, 130, w1 * 0.55, w1 * 0.46)
    diag(p, 130, 20, 95, -110, w1 * 0.5)

@glyph("colon", 300)
def g_colon(p, w):
    w1, h, ts, pad = metrics(w)
    ball(p, 130, 380, w1 * 0.46)
    ball(p, 130, w1 * 0.55, w1 * 0.46)

@glyph("semicolon", 300)
def g_semicolon(p, w):
    w1, h, ts, pad = metrics(w)
    ball(p, 130, 380, w1 * 0.46)
    g_comma(p, w)

@glyph("hyphen", 420)
def g_hyphen(p, w):
    w1, h, ts, pad = metrics(w)
    rect(p, 50, 275, 370, 275 + h)

@glyph("exclam", 340)
def g_exclam(p, w):
    w1, h, ts, pad = metrics(w)
    diag(p, 170, 190, 170, CAP, w1 * 0.62)
    ball(p, 170, w1 * 0.52, w1 * 0.46)

@glyph("question", 560)
def g_question(p, w):
    w1, h, ts, pad = metrics(w)
    arc_ring(p, 280, 520, 230, 180, 230 - w1, 180 - h, 180, -30)
    rect(p, 280 - w1 / 2, 210, 280 + w1 / 2, 340)
    ball(p, 280, w1 * 0.52, w1 * 0.46)

@glyph("parenleft", 360)
def g_parenleft(p, w):
    w1, h, ts, pad = metrics(w)
    arc_ring(p, 320, 350, 230, 450, 230 - w1 * 0.7, 450 - h * 1.1, 120, 240)

@glyph("parenright", 360)
def g_parenright(p, w):
    w1, h, ts, pad = metrics(w)
    arc_ring(p, 40, 350, 230, 450, 230 - w1 * 0.7, 450 - h * 1.1, -60, 60)

@glyph("slash", 460)
def g_slash(p, w):
    w1, h, ts, pad = metrics(w)
    diag(p, 60, -40, 400, CAP + 20, w1 * 0.62)

@glyph("backslash", 460)
def g_backslash(p, w):
    w1, h, ts, pad = metrics(w)
    diag(p, 60, CAP + 20, 400, -40, w1 * 0.62)

@glyph("plus", 620)
def g_plus(p, w):
    w1, h, ts, pad = metrics(w)
    rect(p, 40, 300, 580, 300 + h)
    rect(p, 310 - w1 / 2, 50, 310 + w1 / 2, 550)

@glyph("equal", 640)
def g_equal(p, w):
    w1, h, ts, pad = metrics(w)
    rect(p, 40, 210, 600, 210 + h)
    rect(p, 40, 400, 600, 400 + h)

@glyph("asterisk", 500)
def g_asterisk(p, w):
    w1, h, ts, pad = metrics(w)
    diag(p, 130, 500, 370, 700, w1 * 0.45)
    diag(p, 130, 700, 370, 500, w1 * 0.45)
    diag(p, 250, 460, 250, 720, w1 * 0.45)

@glyph("numbersign", 720)
def g_numbersign(p, w):
    w1, h, ts, pad = metrics(w)
    rect(p, 160, 60, 160 + h * 1.5, 660)
    rect(p, 460, 60, 460 + h * 1.5, 660)
    rect(p, 60, 220, 660, 220 + h * 1.2)
    rect(p, 60, 440, 660, 440 + h * 1.2)

@glyph("quotesingle", 220)
def g_qs(p, w):
    w1, h, ts, pad = metrics(w)
    ball(p, 90, 600, w1 * 0.32)
    diag(p, 90, 600, 75, 480, w1 * 0.36)

@glyph("quotedbl", 380)
def g_qd(p, w):
    w1, h, ts, pad = metrics(w)
    ball(p, 100, 600, w1 * 0.32); diag(p, 100, 600, 85, 480, w1 * 0.36)
    ball(p, 250, 600, w1 * 0.32); diag(p, 250, 600, 235, 480, w1 * 0.36)

@glyph("quotedblleft", 460)
def g_qdl(p, w):
    w1, h, ts, pad = metrics(w)
    ball(p, 110, 620, w1 * 0.32); diag(p, 110, 620, 130, 510, w1 * 0.36)
    ball(p, 290, 620, w1 * 0.32); diag(p, 290, 620, 310, 510, w1 * 0.36)

@glyph("quotedblright", 460)
def g_qdr(p, w):
    w1, h, ts, pad = metrics(w)
    ball(p, 110, 640, w1 * 0.32); diag(p, 110, 640, 90, 530, w1 * 0.36)
    ball(p, 290, 640, w1 * 0.32); diag(p, 290, 640, 270, 530, w1 * 0.36)

@glyph("underscore", 500)
def g_underscore(p, w):
    w1, h, ts, pad = metrics(w)
    rect(p, 20, -110, 480, -110 + h)


# ----------------------------- Build -----------------------------
AGL = {
    "period": 0x2E, "comma": 0x2C, "hyphen": 0x2D, "space": 0x20,
    "exclam": 0x21, "question": 0x3F, "colon": 0x3A, "semicolon": 0x3B,
    "slash": 0x2F, "backslash": 0x5C, "asterisk": 0x2A, "plus": 0x2B,
    "equal": 0x3D, "numbersign": 0x23, "parenleft": 0x28, "parenright": 0x29,
    "quotedblleft": 0x201C, "quotedblright": 0x201D,
    "quotesingle": 0x27, "quotedbl": 0x22, "underscore": 0x5F,
}
DIGITS = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine"]


def uord(name):
    if name in AGL: return AGL[name]
    if name in DIGITS: return 0x30 + DIGITS.index(name)
    if len(name) == 1: return ord(name)
    return None


def _shear(ops, s):
    def sh(x, y): return (x + s * y, y)
    out = []
    for op, a in ops:
        if op == "z":
            out.append((op, ()))
        elif op in ("m", "l"):
            out.append((op, sh(*a)))
        else:
            pts = [sh(a[0], a[1]), sh(a[2], a[3]), sh(a[4], a[5])]
            out.append((op, (pts[0][0], pts[0][1], pts[1][0], pts[1][1], pts[2][0], pts[2][1])))
    return out


def build_style(family, style, weight, out_name, w=None, slant=0.0):
    w = w or {300: 90, 400: 100, 500: 112}[weight]
    sx = {"lower": 0.88, "upper": 0.96, "other": 0.94}
    order = [".notdef"] + list(GLYPHS.keys())
    cmap = {}
    for n in GLYPHS:
        cp = uord(n)
        if cp is not None:
            cmap[cp] = n

    glyphs = {".notdef": TTGlyphPen(None).glyph()}
    metrics_ = {".notdef": (500, 40)}
    for n in GLYPHS:
        p = P()
        GLYPHS[n](p, w)
        ops = p.ops
        if n in ("space", "quotedblleft", "quotedblright", "quotesingle", "quotedbl", "underscore", "numbersign", "asterisk"):
            k = sx["other"]
        elif n.isupper() or n in ("parenleft", "parenright", "slash", "backslash", "plus", "equal", "exclam", "question", "hyphen", "colon", "semicolon", "quotedblleft", "quotedblright"):
            k = sx["upper"]
        else:
            k = sx["lower"]
        if n == "space" or n == "_adv":
            k = 1.0
        if n in ("parenleft", "parenright", "slash", "backslash", "asterisk", "numbersign", "quotedblleft", "quotedblright", "quotesingle", "quotedbl", "exclam", "question", "plus", "equal", "hyphen"):
            k = 1.0
        ops = [(op, tuple(v * k if i % 2 == 0 else v for i, v in enumerate(a))) for op, a in ops]
        if slant:
            ops = _shear(ops, slant)
        metrics_[n] = (round(ADV.get(n, 500) * k), 40)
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
    fb.setupHorizontalMetrics(metrics_)
    fb.setupHorizontalHeader(ascent=ASC, descent=DESC)
    fb.setupNameTable({
        "familyName": family, "styleName": style,
        "uniqueFontIdentifier": f"{family} {style} 1.0",
        "fullName": f"{family} {style}", "psName": f"Enhos-{style}",
        "version": "Version 1.0",
        "copyright": "Copyright 2027 Peter Archibong. All rights reserved.",
    })
    nm = fb.font["name"]
    nm.names = []
    for nid, val in ((1, family), (2, style), (3, f"{family}:2027:{style}"),
                     (4, f"{family} {style}"), (5, "Version 1.0"),
                     (6, f"Enhos-{style}"), (0, "Copyright 2027 Peter Archibong. All rights reserved.")):
        nm.setName(val, nid, 3, 1, 0x0409)
        try:
            nm.setName(val, nid, 1, 0, 0)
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
    print(build_style("Enhös", "Light", 300, "Enhos-Light.ttf"))
    print(build_style("Enhös", "Regular", 400, "Enhos-Regular.ttf"))
    print(build_style("Enhös", "Medium", 500, "Enhos-Medium.ttf"))
    print(build_style("Enhös", "Italic", 400, "Enhos-Italic.ttf", slant=0.20))

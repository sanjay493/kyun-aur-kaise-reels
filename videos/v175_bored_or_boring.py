import math
from engine import font, text_c, ease, pop, prog

SERIES = "english"
TITLE = "“I am boring”? Bored vs boring"
WHITE, DARK = (255, 255, 255), (25, 30, 45)
RED, GREEN, CYAN = (255, 120, 120), (130, 230, 140), (110, 215, 255)
SKIN, HAIR = (225, 170, 130), (40, 28, 28)


def face(d, cx, cy, r, mood, col=(250, 250, 255)):
    """mood: 'sleepy', 'happy' or 'puzzled'"""
    d.rounded_rectangle([cx - r * 1.2, cy + r * 0.8, cx + r * 1.2, cy + r * 2.0], int(r * 0.5), fill=col)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=SKIN)
    d.chord([cx - r - 5, cy - r - 12, cx + r + 5, cy + r * 0.5], 180, 360, fill=HAIR)
    e = r * 0.12
    for ex in (-0.36, 0.36):
        x = cx + ex * r
        if mood == "sleepy":
            d.line([x - e * 1.6, cy + 6, x + e * 1.6, cy + 6], fill=DARK, width=6)
        else:
            d.ellipse([x - e, cy - e + 4, x + e, cy + e + 4], fill=DARK)
    m = r * 0.32
    if mood == "happy":
        d.chord([cx - m, cy + r * 0.1, cx + m, cy + r * 0.72], 0, 180, fill=(120, 40, 50))
    elif mood == "sleepy":
        d.ellipse([cx - m * 0.5, cy + r * 0.35, cx + m * 0.5, cy + r * 0.72], fill=(120, 40, 50))
    else:
        d.line([(cx - m, cy + r * 0.55), (cx - m / 3, cy + r * 0.45), (cx + m / 3, cy + r * 0.55),
                (cx + m, cy + r * 0.45)], fill=(120, 40, 50), width=6)


def word(d, x, y, stem, end, size, col, end_col):
    f = font(size)
    a, b = d.textlength(stem, font=f), d.textlength(end, font=f)
    x0 = x - (a + b) / 2
    d.text((x0, y), stem, font=f, fill=col, anchor="lm")
    d.text((x0 + a, y), end, font=f, fill=end_col, anchor="lm")


def tv(d, x0, y0, x1, y1, label):
    d.rounded_rectangle([x0, y0, x1, y1], 24, fill=(20, 22, 34), outline=(200, 200, 215), width=8)
    text_c(d, ((x0 + x1) / 2, (y0 + y1) / 2), label, font(40, "semi"), (190, 195, 215))
    cx = (x0 + x1) / 2
    d.rectangle([cx - 60, y1, cx + 60, y1 + 22], fill=(200, 200, 215))


def s1(img, d, t, T, th):
    face(d, 540, 850, 110, "sleepy")
    g = pop(prog(t, 0.15, 0.4))
    d.rounded_rectangle([150, 380, 930, 600], 44, fill=WHITE)
    d.polygon([(500, 595), (560, 595), (520, 670)], fill=WHITE)
    text_c(d, (540, 440), "Ma'am,", font(46, "semi"), DARK)
    text_c(d, (540, 525), "I am boring!", font(int(80 * g) + 1), DARK)
    if t > T * 0.48:
        k = ease(prog(t, T * 0.48, 0.25))
        f = font(80)
        right = 540 + d.textlength("I am boring!", font=f) / 2 - d.textlength("!", font=f)
        w = d.textlength("boring", font=f)
        d.line([(right - w - 6, 532), (right - w - 6 + (w + 12) * k, 532)], fill=RED, width=12)
    if t > T * 0.62:
        g2 = pop(prog(t, T * 0.62, 0.3))
        d.rounded_rectangle([290, 1085, 790, 1190], 40, fill=th["accent"])
        text_c(d, (540, 1137), "You meant bored", font(int(48 * g2) + 1), DARK)


def s2(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.5))
    word(d, 540, 390, "bor", "ed", int(130 * g) + 1, WHITE, CYAN)
    face(d, 540, 720, 130, "sleepy")
    for i in range(3):
        p = (t * 0.5 + i / 3) % 1
        text_c(d, (700 + 90 * p, 640 - 130 * p), "z", font(int(34 + 30 * p)), WHITE)
    d.rounded_rectangle([200, 1060, 880, 1165], 40, fill=CYAN)
    text_c(d, (540, 1112), "-ed = the feeling", font(52), DARK)


def s3(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.5))
    word(d, 540, 390, "bor", "ing", int(130 * g) + 1, WHITE, th["accent"])
    tv(d, 270, 540, 810, 890, "Part 1 of 47…")
    for i in range(3):
        r = 40 + ((t * 60 + i * 40) % 120)
        a = int(200 * (1 - (r - 40) / 120))
        d.arc([270 - r, 715 - r, 270 + r, 715 + r], 130, 230, fill=th["accent"] + (a,), width=8)
        d.arc([810 - r, 715 - r, 810 + r, 715 + r], -50, 50, fill=th["accent"] + (a,), width=8)
    d.rounded_rectangle([200, 1060, 880, 1165], 40, fill=th["accent"])
    text_c(d, (540, 1112), "-ing = the cause", font(52), DARK)


def s4(img, d, t, T, th):
    text_c(d, (540, 340), "cause → feeling", font(50, "sym"), th["soft"])
    tv(d, 110, 520, 470, 760, "film")
    face(d, 800, 640, 100, "sleepy")
    k = ease(prog(t, 0.8, 0.5))
    if k > 0:
        d.line([(515, 640), (515 + 110 * k, 640)], fill=WHITE, width=12)
        d.polygon([(515 + 110 * k, 612), (515 + 110 * k + 40, 640), (515 + 110 * k, 668)], fill=WHITE)
    word(d, 290, 960, "bor", "ing", 80, WHITE, th["accent"])
    if t > 1.2:
        word(d, 800, 960, "bor", "ed", int(80 * pop(prog(t, 1.2, 0.4))) + 1, WHITE, CYAN)
    text_c(d, (290, 1050), "the film is", font(38, "reg"), th["soft"])
    text_c(d, (800, 1050), "I am", font(38, "reg"), th["soft"])


def bat_ball(d, x, y):
    d.line([(x - 60, y + 70), (x - 30, y + 25)], fill=(60, 60, 70), width=16)
    d.line([(x - 30, y + 25), (x + 40, y - 80)], fill=(230, 190, 120), width=40)
    d.ellipse([x + 55, y + 10, x + 105, y + 60], fill=(210, 50, 50))


def map_icon(d, x, y):
    for i, c in enumerate([(190, 225, 170), (225, 235, 190), (190, 225, 170)]):
        o = 14 if i % 2 else 0
        d.polygon([(x - 105 + 70 * i, y - 70 + o), (x - 35 + 70 * i, y - 56 - o), (x - 35 + 70 * i, y + 74 - o),
                   (x - 105 + 70 * i, y + 60 + o)], fill=c)
    d.line([(x - 85, y + 40), (x - 40, y - 20), (x + 10, y + 30), (x + 50, y - 30), (x + 85, y + 20)],
           fill=RED, width=8, joint="curve")


def s5(img, d, t, T, th):
    half = T * 0.5
    rows = [(530, "excit", bat_ball, "happy", 0.1), (930, "confus", map_icon, "puzzled", half)]
    for y, stem, icon, mood, t0 in rows:
        if t < t0:
            continue
        g = pop(prog(t, t0, 0.5))
        d.rounded_rectangle([80, y - 180, 1000, y + 190], 40, fill=(255, 255, 255, 32))
        icon(d, 290, y - 50)
        face(d, 790, y - 60, 72, mood)
        d.line([(490, y - 40), (570, y - 40)], fill=WHITE, width=10)
        d.polygon([(570, y - 64), (606, y - 40), (570, y - 16)], fill=WHITE)
        word(d, 290, y + 130, stem, "ing", int(60 * g) + 1, WHITE, th["accent"])
        word(d, 790, y + 130, stem, "ed", int(60 * g) + 1, WHITE, CYAN)


def s6(img, d, t, T, th):
    for i, (q, a, c) in enumerate([("Feeling it?", "-ed", CYAN), ("Causing it?", "-ing", th["accent"])]):
        t0 = 0.1 + i * T * 0.48
        if t < t0:
            continue
        g = pop(prog(t, t0, 0.45))
        y = 540 + i * 320
        d.rounded_rectangle([120, y - 120, 960, y + 120], 50, fill=c)
        text_c(d, (380, y), q, font(56, "semi"), DARK)
        text_c(d, (800, y), a, font(int(108 * g) + 1), DARK)


SCENES = [
    dict(say="Ma'am, I am boring! Oops. You meant bored.",
         show="“Ma'am, I am boring!” Oops. You meant bored.", draw=s1),
    dict(say="Bored, with E.D., is the feeling inside you.", show="Bored, with -ed, is the feeling inside you.", draw=s2),
    dict(say="Boring, with I.N.G., is the thing that causes it.",
         show="Boring, with -ing, is the thing that causes it.", draw=s3),
    dict(say="The film is boring, so I am bored.", draw=s4),
    dict(say="The match is exciting, so the crowd is excited. The map is confusing, so Papa is confused.", draw=s5),
    dict(say="Feeling it? Use E.D. Causing it? Use I.N.G.", show="Feeling it? Use -ed. Causing it? Use -ing.", draw=s6),
]

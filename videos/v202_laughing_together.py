import math
from engine import font, text_c, ease, pop, prog

SERIES = "teen"
TITLE = "Why we laugh so much more with friends"
WHITE, DARK = (255, 255, 255), (25, 30, 45)
SKIN1, SKIN2, SKIN3 = (240, 195, 155), (200, 145, 105), (225, 170, 125)


def tag(d, y, s, col, g=1.0, size=50):
    f = font(int(size * g) + 1)
    tw = d.textlength(s, font=f)
    d.rounded_rectangle([540 - tw / 2 - 40, y - 50, 540 + tw / 2 + 40, y + 50], 40, fill=col)
    text_c(d, (540, y), s, f, DARK)


def face(d, cx, cy, r, skin, laugh=0.0, shirt=(120, 160, 240), bob=0.0):
    cy = cy - bob
    d.rounded_rectangle([cx - r * 1.1, cy + r * 0.9, cx + r * 1.1, cy + r * 2.4], int(r * 0.5), fill=shirt)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=skin)
    if laugh > 0.3:  # happy closed eyes
        for ex in (-0.38, 0.38):
            d.arc([cx + (ex - 0.16) * r, cy - 0.35 * r, cx + (ex + 0.16) * r, cy - 0.05 * r], 200, 340, fill=DARK,
                  width=max(3, int(r * 0.07)))
        d.chord([cx - 0.45 * r, cy + 0.05 * r, cx + 0.45 * r, cy + (0.3 + 0.35 * laugh) * r], 0, 180,
                fill=(120, 40, 50))
    else:
        for ex in (-0.38, 0.38):
            d.ellipse([cx + (ex - 0.08) * r, cy - 0.28 * r, cx + (ex + 0.08) * r, cy - 0.12 * r], fill=DARK)
        d.line([(cx - 0.25 * r, cy + 0.35 * r), (cx + 0.25 * r, cy + 0.35 * r)], fill=DARK,
               width=max(3, int(r * 0.07)))


def haha(d, x, y, t, col, size=44):
    g = 0.8 + 0.2 * math.sin(t * 9)
    text_c(d, (x, y), "ha!", font(int(size * g)), col)


def s1(img, d, t, T, th):
    # someone alone with a phone, straight face
    face(d, 540, 560, 120, SKIN1, 0.0)
    d.rounded_rectangle([600, 700, 690, 850], 14, fill=DARK, outline=WHITE, width=4)
    if t > 0.9:
        g = pop(prog(t, 0.9, 0.4))
        text_c(d, (780, 440), "?", font(int(110 * g) + 1), th["accent"])
    if t > 1.4:
        tag(d, 1090, "laughing out loud, alone?", th["accent"], pop(prog(t, 1.4, 0.4)), 48)


def s2(img, d, t, T, th):
    face(d, 270, 560, 90, SKIN1, 0.0)
    text_c(d, (270, 830), "alone", font(44, "semi"), th["soft"])
    for i, (x, sk, sh) in enumerate(((680, SKIN2, (240, 150, 90)), (880, SKIN3, (120, 200, 140)))):
        face(d, x, 560, 90, sk, 1.0, sh, 8 * abs(math.sin(t * 6 + i)))
    haha(d, 680, 400, t, th["accent"])
    haha(d, 900, 420, t + 0.4, th["accent"])
    text_c(d, (780, 830), "together", font(44, "semi"), th["soft"])
    g = pop(prog(t, 0.6, 0.5))
    text_c(d, (540, 1000), "≈ 30×", font(int(110 * g) + 1, "sym"), th["accent"])
    if t > 1.2:
        text_c(d, (540, 1110), "more likely to laugh", font(42, "semi"), WHITE)


def bubble(d, x, y, w, s, col, txt_col=DARK, size=40):
    d.rounded_rectangle([x - w / 2, y - 55, x + w / 2, y + 55], 30, fill=col)
    text_c(d, (x, y), s, font(size, "semi"), txt_col)


def s3(img, d, t, T, th):
    face(d, 300, 700, 90, SKIN2, 1.0 if t > 1.2 else 0.0, (240, 150, 90))
    face(d, 780, 700, 90, SKIN3, 1.0 if t > 1.2 else 0.0, (120, 200, 140))
    if t > 0.3:
        bubble(d, 420, 420, 440, "See you later!", WHITE)
    if t > 1.2:
        haha(d, 300, 560, t, th["accent"]); haha(d, 780, 560, t + 0.3, th["accent"])
        tag(d, 1100, "not a joke, still laughter", th["accent"], pop(prog(t, 1.2, 0.4)), 46)


def s4(img, d, t, T, th):
    face(d, 540, 520, 100, SKIN1, 1.0, (200, 120, 220), 6 * abs(math.sin(t * 6)))
    for i, lab in enumerate(("I like you", "I get you", "we're together")):
        if t > 0.4 + i * 0.45:
            g = pop(prog(t, 0.4 + i * 0.45, 0.4))
            d.rounded_rectangle([290, 820 + i * 120, 790, 920 + i * 120], 40, fill=WHITE)
            text_c(d, (540, 870 + i * 120), lab, font(int(46 * g) + 1, "semi"), th["bg1"])


def s5(img, d, t, T, th):
    xs = (200, 420, 640, 860)
    sk = (SKIN1, SKIN2, SKIN3, SKIN1)
    sh = ((120, 160, 240), (240, 150, 90), (120, 200, 140), (200, 120, 220))
    for i, x in enumerate(xs):
        on = t > 0.2 + i * 0.45
        face(d, x, 620, 80, sk[i], 1.0 if on else 0.0, sh[i], 6 * abs(math.sin(t * 6 + i)) if on else 0)
        if on:
            haha(d, x, 470, t + i * 0.3, th["accent"], 38)
    if t > 1.8:
        tag(d, 1060, "laughter is contagious", th["accent"], pop(prog(t, 1.8, 0.4)), 48)


def s6(img, d, t, T, th):
    for i, (x, skn, sh) in enumerate(((330, SKIN2, (240, 150, 90)), (750, SKIN3, (120, 200, 140)))):
        face(d, x, 600, 110, skn, 1.0, sh, 6 * abs(math.sin(t * 5 + i)))
    # a heart between them
    g = pop(prog(t, 0.5, 0.5))
    cx, cy, r = 540, 520, 40 * g + 1
    d.ellipse([cx - r, cy - r, cx + 0.1 * r, cy + 0.6 * r], fill=th["accent"])
    d.ellipse([cx - 0.1 * r, cy - r, cx + r, cy + 0.6 * r], fill=th["accent"])
    d.polygon([(cx - r, cy - 0.1 * r), (cx + r, cy - 0.1 * r), (cx, cy + 1.3 * r)], fill=th["accent"])
    if t > 1.0:
        tag(d, 1060, "laughing = connecting", th["accent"], pop(prog(t, 1.0, 0.4)), 50)


SCENES = [
    dict(say="Laughed out loud alone lately? Probably not.", draw=s1),
    dict(say="Scientists find we're about thirty times more likely to laugh with someone than alone.",
         show="Scientists find we're about 30 times more likely to laugh with someone than alone.", draw=s2),
    dict(say="Most laughs aren't even at jokes. They follow ordinary comments.", draw=s3),
    dict(say="Laughter is a signal. It says: I like you, I get you, we're together.", draw=s4),
    dict(say="And it's contagious. We often laugh just because others are laughing.", draw=s5),
    dict(say="Laughter isn't just about funny. It's how we connect.", draw=s6),
]

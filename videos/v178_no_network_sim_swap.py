import math
from engine import font, text_c, ease, pop, prog

SERIES = "safe"
TITLE = "No network for hours? It could be a SIM swap"
WHITE, DARK = (255, 255, 255), (25, 30, 45)
RED, GREEN, CYAN = (255, 110, 110), (130, 230, 140), (110, 215, 255)


def bars(d, x, y, n, s=1.0, on=GREEN, off=(255, 255, 255, 70)):
    for i in range(4):
        h = (22 + 20 * i) * s
        d.rounded_rectangle([x + i * 26 * s, y - h, x + i * 26 * s + 18 * s, y], int(5 * s), fill=on if i < n else off)


def phone(d, cx, cy, w, h, n, label=None, lab_col=WHITE, screen=(38, 48, 78)):
    d.rounded_rectangle([cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2], 38, fill=(15, 17, 28), outline=(205, 210, 225), width=6)
    d.rounded_rectangle([cx - w / 2 + 18, cy - h / 2 + 22, cx + w / 2 - 18, cy + h / 2 - 22], 24, fill=screen)
    s = w / 330
    bars(d, cx - 48 * s, cy - h * 0.16, n, s * 1.05)
    if n == 0:
        q = 44 * s
        y0 = cy - h * 0.16 - 40 * s
        d.line([(cx - q, y0 - q), (cx + q, y0 + q)], fill=RED, width=max(6, int(12 * s)))
        d.line([(cx - q, y0 + q), (cx + q, y0 - q)], fill=RED, width=max(6, int(12 * s)))
    if label:
        text_c(d, (cx, cy + h * 0.12), label, font(int(40 * s) + 2, "semi"), lab_col)


def sim(d, cx, cy, s, col, x=False):
    w, h = 80 * s, 105 * s
    d.polygon([(cx - w, cy - h), (cx + w * .4, cy - h), (cx + w, cy - h * .55), (cx + w, cy + h), (cx - w, cy + h)], fill=col)
    d.rounded_rectangle([cx - 45 * s, cy - 25 * s, cx + 45 * s, cy + 60 * s], int(10 * s), fill=(235, 200, 90))
    for o in (-15, 15):
        d.line([(cx + o * s, cy - 25 * s), (cx + o * s, cy + 60 * s)], fill=(150, 120, 40), width=max(2, int(4 * s)))
    d.line([(cx - 45 * s, cy + 18 * s), (cx + 45 * s, cy + 18 * s)], fill=(150, 120, 40), width=max(2, int(4 * s)))
    if x:
        for a in (-1, 1):
            d.line([(cx - w, cy - a * h), (cx + w, cy + a * h)], fill=RED, width=int(16 * s))


def thief(d, cx, cy, r):
    d.rounded_rectangle([cx - r * 1.25, cy + r * .75, cx + r * 1.25, cy + r * 2.2], int(r * .5), fill=(55, 58, 75))
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(225, 170, 130))
    d.chord([cx - r * 1.08, cy - r * 1.15, cx + r * 1.08, cy + r * .5], 180, 360, fill=(35, 38, 52))
    d.rounded_rectangle([cx - r * .98, cy - r * .12, cx + r * .98, cy + r * .32], int(r * .2), fill=(20, 20, 28))
    for ex in (-.38, .38):
        d.ellipse([cx + ex * r - r * .13, cy - r * .03, cx + ex * r + r * .13, cy + r * .23], fill=WHITE)
    d.arc([cx - r * .3, cy + r * .3, cx + r * .4, cy + r * .75], 10, 150, fill=(110, 40, 45), width=6)


def tag(d, y, s, col, g=1.0, size=48, x=540):
    f = font(size)
    tw = d.textlength(s, font=f)
    d.rounded_rectangle([x - tw / 2 - 40, y - 50, x + tw / 2 + 40, y + 50], 40, fill=col)
    text_c(d, (x, y), s, font(int(size * g) + 1), DARK)


def s1(img, d, t, T, th):
    phone(d, 540, 650, 360, 640, 0, "No service", WHITE)
    if t > T * 0.52:
        g = pop(prog(t, T * 0.52, 0.4))
        tag(d, 1090, "bad signal?", WHITE, g, 46, 310)
    if t > T * 0.72:
        g = pop(prog(t, T * 0.72, 0.4))
        tag(d, 1090, "or a thief?", RED, g, 46, 770)


def s2(img, d, t, T, th):
    t0 = T * 0.3
    if t < t0:
        d.line([(540, 480), (440, 900)], fill=WHITE, width=12)
        d.line([(540, 480), (640, 900)], fill=WHITE, width=12)
        for y, w in ((620, 34), (760, 67)):
            d.line([(540 - w, y), (540 + w, y)], fill=WHITE, width=8)
        for r in (70, 120, 170):
            d.arc([540 - r, 470 - r, 540 + r, 470 + r], -45, 45, fill=th["accent"], width=9)
            d.arc([540 - r, 470 - r, 540 + r, 470 + r], 135, 225, fill=th["accent"], width=9)
        tag(d, 1060, "usually: just the signal", GREEN, 1, 48)
        return
    text_c(d, (540, 340), "SIM swap", font(int(84 * pop(prog(t, t0, 0.4))) + 1), th["accent"])
    sim(d, 250, 640, 1.1, CYAN)
    text_c(d, (250, 820), "your number", font(42, "semi"), WHITE)
    k = ease(prog(t, t0 + 0.6, 0.6))
    if k > 0:
        d.line([(375, 640), (375 + 120 * k, 640)], fill=WHITE, width=12)
        d.polygon([(375 + 120 * k, 612), (415 + 120 * k, 640), (375 + 120 * k, 668)], fill=WHITE)
    if t > t0 + 1.2:
        thief(d, 790, 600, 95)
        sim(d, 640, 740, 0.62, CYAN)
        text_c(d, (770, 860), "duplicate SIM", font(42, "semi"), RED)
        tag(d, 1070, "same number, their hands", WHITE, pop(prog(t, t0 + 1.2, 0.4)), 46)


def s3(img, d, t, T, th):
    phone(d, 290, 640, 300, 520, 0, "you", WHITE)
    phone(d, 790, 640, 300, 520, 4, "thief", RED, (70, 35, 50))
    t0 = T * 0.4
    k = prog(t, t0, 0.8)
    if t > t0:
        x, y = 540 + 250 * ease(k), 390 + 430 * ease(k)
        d.rounded_rectangle([x - 115, y - 48, x + 115, y + 48], 22, fill=th["accent"])
        text_c(d, (x, y), "OTP", font(50), DARK)
    else:
        d.rounded_rectangle([425, 342, 655, 438], 22, fill=th["accent"])
        text_c(d, (540, 390), "OTP", font(50), DARK)
    if k >= 1:
        tag(d, 1070, "bank OTP goes to them", RED, pop(prog(t, t0 + 0.8, 0.4)), 48)


def s4(img, d, t, T, th):
    for i, (x, n, lab) in enumerate([(210, 4, "Mummy"), (540, 0, "you"), (870, 4, "Bhaiya")]):
        g = pop(prog(t, 0.1 + 0.25 * i, 0.4))
        if g > 0.2:
            phone(d, x, 640, 260, 460, n, lab)
    text_c(d, (540, 350), "same room, same operator", font(46, "semi"), th["soft"])
    if t > T * 0.6:
        tag(d, 1040, "don't just wait", th["accent"], pop(prog(t, T * 0.6, 0.4)), 56)


def s5(img, d, t, T, th):
    phone(d, 540, 640, 330, 560, 4, "calling…", WHITE)
    for i in range(3):
        r = 200 + (t * 90 + i * 45) % 135
        a = int(220 * (1 - (r - 200) / 135))
        d.arc([540 - r, 600 - r, 540 + r, 600 + r], -35, 35, fill=GREEN + (a,), width=9)
        d.arc([540 - r, 600 - r, 540 + r, 600 + r], 145, 215, fill=GREEN + (a,), width=9)
    text_c(d, (540, 310), "from another phone", font(46, "semi"), th["soft"])
    if t > T * 0.45:
        d.rounded_rectangle([110, 985, 970, 1165], 44, fill=WHITE)
        g = pop(prog(t, T * 0.45, 0.4))
        text_c(d, (540, 1040), "“Was a new SIM issued", font(int(48 * g) + 1), DARK)
        text_c(d, (540, 1110), "for my number?”", font(int(48 * g) + 1), DARK)


def s6(img, d, t, T, th):
    phone(d, 540, 560, 270, 440, 0 if t < T * 0.55 else 4)
    tag(d, 900, "no network for long?", WHITE, pop(prog(t, 0.1, 0.4)), 54)
    if t > T * 0.55:
        tag(d, 1050, "ask early", th["accent"], pop(prog(t, T * 0.55, 0.4)), 70)


SCENES = [
    dict(say="Your phone shows no network for hours. Bad signal, or a thief?", draw=s1),
    dict(say="Usually it's the signal. But in a SIM swap, a fraudster gets a duplicate SIM for your number.", draw=s2),
    dict(say="Your SIM goes dead. Your bank's O.T.P. now reaches their phone.",
         show="Your SIM goes dead. Your bank's OTP now reaches their phone.", draw=s3),
    dict(say="Others have network, but you don't? Don't just wait.", draw=s4),
    dict(say="Call your operator from another phone and ask if a new SIM was issued.", draw=s5),
    dict(say="No network for long? Ask early.", draw=s6),
]

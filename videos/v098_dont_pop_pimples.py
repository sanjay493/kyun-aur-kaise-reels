import math
from engine import font, text_c, ease, pop, prog, clamp, W

SERIES = "teen"
TITLE = "Should you pop that pimple?"
WHITE, DARK = (255, 255, 255), (20, 30, 40)
SKIN, SKIN_D = (240, 195, 160), (215, 165, 130)
PIMPLE, PUS = (235, 110, 110), (255, 245, 210)
GERM = (130, 220, 120)
RED, GREEN = (255, 110, 110), (120, 230, 140)


def skin_block(d, top=600, bottom=1050):
    d.rectangle([110, top, 970, bottom], fill=SKIN)
    d.rectangle([110, top + 120, 970, bottom], fill=SKIN_D)
    d.line([(110, top), (970, top)], fill=(200, 140, 110), width=5)


def pimple(d, cx, cy, s=1.0):
    d.pieslice([cx - 90 * s, cy - 80 * s, cx + 90 * s, cy + 80 * s], 180, 360, fill=PIMPLE)
    d.ellipse([cx - 28 * s, cy - 62 * s, cx + 28 * s, cy - 18 * s], fill=PUS)


def s1(img, d, t, T, th):
    text_c(d, (540, 330), "Pop it? Quick fix?", font(62, "bold"), WHITE)
    # simple face with a pimple
    cx, cy = 540, 700
    d.ellipse([cx - 230, cy - 270, cx + 230, cy + 270], fill=SKIN)
    d.ellipse([cx - 110, cy - 70, cx - 70, cy - 30], fill=DARK)
    d.ellipse([cx + 70, cy - 70, cx + 110, cy - 30], fill=DARK)
    d.arc([cx - 70, cy + 60, cx + 70, cy + 150], 20, 160, fill=DARK, width=8)
    g = pop(prog(t, 0.3, 0.5))
    d.ellipse([cx + 90 - 26 * g, cy + 40 - 26 * g, cx + 90 + 26 * g, cy + 40 + 26 * g], fill=PIMPLE)
    if t > 1.2:
        g2 = pop(prog(t, 1.2, 0.5))
        text_c(d, (540, 1060), "It can make it worse", font(int(56 * g2) + 1, "bold"), th["accent"])


def s2(img, d, t, T, th):
    text_c(d, (540, 330), "Squeeze...", font(64, "bold"), WHITE)
    skin_block(d)
    pimple(d, 540, 600, 1.2)
    sq = ease(prog(t, 0.2, 0.8))
    for side in (-1, 1):
        x = 540 + side * (260 - 90 * sq)
        d.rounded_rectangle([x - 45, 440, x + 45, 600], 40, fill=(250, 205, 170), outline=(200, 140, 110), width=4)
    k = ease(prog(t, 0.8, 1.2))
    for i in range(7):
        a = math.pi / 2 + (i - 3) * 0.35
        dist = 40 + 260 * k
        x, y = 540 + math.cos(a) * dist, 630 + math.sin(a) * dist * 0.9
        d.ellipse([x - 14, y - 14, x + 14, y + 14], fill=PUS)
    if t > 1.5:
        text_c(d, (540, 1120), "pushed deeper = more inflammation", font(42, "bold"), th["accent"])


def germ(d, x, y, r=22):
    for k in range(8):
        a = 2 * math.pi * k / 8
        d.line([(x, y), (x + math.cos(a) * r * 1.6, y + math.sin(a) * r * 1.6)], fill=GERM, width=4)
    d.ellipse([x - r, y - r, x + r, y + r], fill=GERM)
    d.ellipse([x - 8, y - 8, x - 2, y - 2], fill=DARK)
    d.ellipse([x + 3, y - 8, x + 9, y - 2], fill=DARK)


def s3(img, d, t, T, th):
    text_c(d, (540, 330), "Germs on fingers", font(62, "bold"), WHITE)
    d.rounded_rectangle([170, 480, 470, 900], 120, fill=(250, 205, 170))
    text_c(d, (320, 960), "finger", font(42, "semi"), th["soft"])
    for i in range(5):
        k = ease(prog(t, 0.3 + i * 0.15, 1.0))
        x0, y0 = 280 + (i % 3) * 60, 560 + (i * 70)
        tx, ty = 700 + i * 38, 740 - (i % 2) * 50
        x = x0 + (tx - x0) * k
        y = y0 + (ty - y0) * k + 20 * math.sin(t * 4 + i)
        germ(d, x, y)
    pimple(d, 780, 820, 1.0)
    if t > 1.5:
        g = pop(prog(t, 1.5, 0.5))
        text_c(d, (540, 1080), "infection risk", font(int(62 * g) + 1, "bold"), RED)


def s4(img, d, t, T, th):
    text_c(d, (540, 330), "Some leave scars", font(62, "bold"), WHITE)
    skin_block(d, 560, 1000)
    k = ease(prog(t, 0.2, 1.4))
    # pimple fades, a dent remains
    if k < 1:
        pimple(d, 540, 560, 1.2 * (1 - k) + 0.01)
    d.chord([440, 520, 640, 620], 0, 180, fill=(190, 135, 105))
    if t > 1.4:
        g = pop(prog(t, 1.4, 0.5))
        text_c(d, (540, 1080), "can be permanent", font(int(60 * g) + 1, "bold"), th["accent"])


def s5(img, d, t, T, th):
    text_c(d, (540, 330), "Instead", font(66, "bold"), th["accent"])
    items = [("✓", "hands off", 0.1), ("✓", "acne treatment", 1.3), ("✓", "4–6 weeks: no change?", 2.7)]
    for i, (ic, txt, st) in enumerate(items):
        if t > st:
            g = pop(prog(t, st, 0.4))
            y = 520 + i * 200
            d.rounded_rectangle([110, y - 75, 970, y + 75], 35, fill=(255, 255, 255, 35))
            text_c(d, (230, y), ic, font(int(64 * g) + 1, "sym"), GREEN)
            d.text((340, y), txt, font=font(int(52 * g) + 1, "bold"), fill=WHITE, anchor="lm")
    if t > 3.6:
        text_c(d, (540, 1110), "see a dermatologist", font(54, "bold"), th["accent"])


def s6(img, d, t, T, th):
    d.rounded_rectangle([90, 400, W - 90, 1080], 50, fill=(255, 255, 255, 30), outline=th["accent"], width=6)
    g = pop(prog(t, 0.1, 0.5))
    text_c(d, (540, 600), "Hands off.", font(int(96 * g) + 1, "bold"), WHITE)
    if t > 0.7:
        g2 = pop(prog(t, 0.7, 0.5))
        text_c(d, (540, 790), "Let it heal.", font(int(96 * g2) + 1, "bold"), th["accent"])


SCENES = [
    dict(say="Popping a pimple seems like a quick fix. It can make things worse.", draw=s1),
    dict(say="Squeezing can push what's inside deeper into the skin, increasing inflammation.", draw=s2),
    dict(say="Bacteria from your fingers can also cause an infection.", draw=s3),
    dict(say="And some people get acne scars that can be permanent.", draw=s4),
    dict(say="Instead: hands off, and try an acne treatment from the chemist. No change in four to six weeks? See a dermatologist.",
         show="Instead: hands off, and try an acne treatment from the chemist. No change in 4–6 weeks? See a dermatologist.", draw=s5),
    dict(say="Hands off. Let it heal.", draw=s6),
]

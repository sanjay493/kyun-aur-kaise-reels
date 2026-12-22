import math, random
from engine import font, text_c, ease, pop, prog

SERIES = "science"
TITLE = "Why water makes hot oil spit"
WHITE, DARK = (255, 255, 255), (25, 30, 45)
OIL, OIL2, WATER, STEAM, RED = (245, 190, 60), (215, 150, 30), (90, 180, 255), (235, 240, 255), (255, 110, 90)


def tag(d, y, s, col, g=1.0, size=50, x=540):
    f = font(int(size * g) + 1)
    tw = d.textlength(s, font=f)
    d.rounded_rectangle([x - tw / 2 - 40, y - 50, x + tw / 2 + 40, y + 50], 40, fill=col)
    text_c(d, (x, y), s, f, DARK)


def kadhai(d, cx, top, w, depth, t, flame=True):
    """Bowl-shaped kadhai with an oil surface at y=top."""
    if flame:
        for i in range(7):
            x = cx - w * 0.36 + i * w * 0.12
            h = 55 + 16 * math.sin(t * 12 + i * 1.7)
            d.polygon([(x - 22, top + depth + 95), (x + 22, top + depth + 95), (x, top + depth + 95 - h)],
                      fill=(90, 160, 255))
    d.chord([cx - w / 2, top - depth, cx + w / 2, top + depth], 0, 180, fill=(70, 74, 90))
    d.chord([cx - w / 2 + 18, top - depth + 18, cx + w / 2 - 18, top + depth - 18], 0, 180, fill=OIL)
    d.rectangle([cx - w / 2 - 50, top - 12, cx - w / 2 + 10, top + 12], fill=(70, 74, 90))
    d.rectangle([cx + w / 2 - 10, top - 12, cx + w / 2 + 50, top + 12], fill=(70, 74, 90))
    d.line([(cx - w / 2 + 18, top), (cx + w / 2 - 18, top)], fill=(255, 225, 120), width=6)


def drop(d, x, y, r, col=WATER):
    d.ellipse([x - r, y - r * 0.8, x + r, y + r], fill=col)
    d.polygon([(x - r * 0.72, y - r * 0.5), (x, y - r * 2.0), (x + r * 0.72, y - r * 0.5)], fill=col)


def s1(img, d, t, T, th):
    kadhai(d, 540, 700, 640, 240, t)
    for i in range(3):
        y = 330 + ((t * 1.3 + i * 0.33) % 1) * 360
        if y < 680:
            drop(d, 480 + i * 60, y, 22)
    rnd = random.Random(int(t * 8))
    if t > 0.8:
        for k in range(14):
            a = rnd.uniform(-2.6, -0.5)
            r = rnd.uniform(60, 260)
            x, y = 540 + math.cos(a) * r, 690 + math.sin(a) * r
            d.ellipse([x - 9, y - 9, x + 9, y + 9], fill=OIL)
        tag(d, 1150, "tss-tss-pop!", th["accent"], pop(prog(t, 0.8, 0.4)), 54)


def thermo(d, x, top, bot, k, col):
    d.rounded_rectangle([x - 30, top, x + 30, bot], 30, fill=(255, 255, 255, 60))
    lv = bot - 20 - (bot - top - 40) * k
    d.rounded_rectangle([x - 16, lv, x + 16, bot + 10], 16, fill=col)
    d.ellipse([x - 50, bot - 10, x + 50, bot + 90], fill=col)


def s2(img, d, t, T, th):
    k1 = ease(prog(t, 0.2, 0.8))
    thermo(d, 330, 420, 900, 0.45 * k1, WATER)
    text_c(d, (330, 1060), "water boils", font(42, "semi"), WATER)
    text_c(d, (330, 1115), "100°C", font(56, "sym"), WHITE)
    if t > 1.2:
        k2 = ease(prog(t, 1.2, 1.0))
        thermo(d, 750, 420, 900, 0.95 * k2, RED)
        text_c(d, (750, 1060), "frying oil", font(42, "semi"), OIL)
        text_c(d, (750, 1115), "far hotter", font(56), WHITE)
        y100 = 900 - 20 - 440 * 0.45
        d.line([(240, y100), (840, y100)], fill=(255, 255, 255, 140), width=4)
    text_c(d, (540, 330), "the clash", font(56), th["accent"])


def s3(img, d, t, T, th):
    d.rounded_rectangle([240, 400, 840, 1080], 30, outline=(200, 200, 210), width=10)
    d.rectangle([250, 560, 830, 1070], fill=OIL)
    text_c(d, (720, 620), "oil", font(46), DARK)
    k = ease(prog(t, 0.2, 1.3))
    y = 470 + (970 - 470) * k
    drop(d, 450, y, 38)
    text_c(d, (450, y - 110) if k < 0.5 else (600, y), "water", font(44), WATER if k < 0.5 else (30, 90, 170),
           anchor="mm" if k < 0.5 else "lm")
    if t > 1.8:
        tag(d, 1160, "water is heavier: it sinks", WHITE, pop(prog(t, 1.8, 0.4)), 46)


def s4(img, d, t, T, th):
    text_c(d, (540, 330), "1 drop of water", font(52), WATER)
    drop(d, 220, 640, 30)
    k = ease(prog(t, 0.6, 1.6))
    r = 30 + 250 * k
    cx, cy = 650, 680
    rnd = random.Random(5)
    for i in range(int(6 + 30 * k)):
        a, q = rnd.uniform(0, 6.28), rnd.uniform(0, 1) ** 0.5 * r
        x, y = cx + math.cos(a) * q, cy + math.sin(a) * q
        s = 16 + 14 * k
        d.ellipse([x - s, y - s, x + s, y + s], fill=STEAM + (150,))
    d.line([(280, 640), (380, 660)], fill=th["accent"], width=10)
    d.polygon([(380, 640), (420, 668), (372, 684)], fill=th["accent"])
    if t > 2.0:
        tag(d, 1120, "≈ 1,700 × more space as steam", th["accent"], pop(prog(t, 2.0, 0.4)), 44)


def s5(img, d, t, T, th):
    kadhai(d, 540, 820, 640, 220, t)
    b = prog(t, 0.2, 1.4)
    d.ellipse([540 - 120 * ease(b), 820 - 60 * ease(b), 540 + 120 * ease(b), 820 + 40], fill=STEAM + (200,))
    rnd = random.Random(9)
    for i in range(22):
        a = rnd.uniform(-2.9, -0.25)
        v = rnd.uniform(250, 520)
        x = 540 + math.cos(a) * v * b
        y = 800 + math.sin(a) * v * b + 300 * b * b
        if y < 1180:
            d.ellipse([x - 12, y - 12, x + 12, y + 12], fill=OIL)
    if t > 1.0:
        tag(d, 360, "steam flings hot oil", RED, pop(prog(t, 1.0, 0.4)), 54)


def s6(img, d, t, T, th):
    # cloth patting a wet piece of food
    d.rounded_rectangle([300, 520, 780, 680], 60, fill=(230, 200, 150))
    for i in range(5):
        if t < 1.2:
            drop(d, 380 + i * 80, 500, 14)
    cx = 540 + 140 * math.sin(t * 5) * (1 - prog(t, 1.4, 0.2))
    d.rounded_rectangle([cx - 120, 420 - 30 * abs(math.sin(t * 5)), cx + 120, 500 - 30 * abs(math.sin(t * 5))],
                        25, fill=(130, 200, 255))
    text_c(d, (540, 340), "pat food dry", font(56), th["accent"])
    if t > 1.6:
        g = pop(prog(t, 1.6, 0.4))
        tag(d, 830, "oil fire? NEVER water", RED, g, 56)
        text_c(d, (540, 960), "cover the pan with a metal lid", font(40, "semi"), WHITE)


SCENES = [
    dict(say="Why do a few drops of water make hot oil spit?", draw=s1),
    dict(say="Frying oil is far hotter than one hundred degrees Celsius, where water boils.",
         show="Frying oil is far hotter than 100°C, where water boils.", draw=s2),
    dict(say="Water is heavier than oil, so a drop sinks underneath.", draw=s3),
    dict(say="There it flashes into steam, taking up about seventeen hundred times more space.",
         show="There it flashes into steam, taking up about 1,700 times more space.", draw=s4),
    dict(say="The steam bursts out, flinging hot oil everywhere.", draw=s5),
    dict(say="So pat food dry before frying. And never pour water on an oil fire.", draw=s6),
]

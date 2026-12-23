import math
from engine import font, text_c, ease, pop, prog

SERIES = "science"
TITLE = "Why is the sea salty?"
WHITE, DARK = (255, 255, 255), (25, 30, 45)
SEA, SEA2, RIVER = (40, 120, 190), (30, 95, 160), (120, 200, 255)
ROCK, ROCK2, SUN = (140, 125, 115), (110, 98, 92), (255, 210, 80)
SALT = (255, 255, 255)


def sea(d, y, x0=0, x1=1080, t=0.0):
    pts = [(x, y + 10 * math.sin(x / 70 + t * 3)) for x in range(int(x0), int(x1) + 1, 20)]
    d.polygon(pts + [(x1, 1200), (x0, 1200)], fill=SEA)
    d.rectangle([x0, y + 110, x1, 1200], fill=SEA2)


def rock(d, cx, base, s):
    d.polygon([(cx - 1.3 * s, base), (cx - 0.8 * s, base - 0.9 * s), (cx - 0.1 * s, base - 1.2 * s),
               (cx + 0.7 * s, base - 0.8 * s), (cx + 1.3 * s, base)], fill=ROCK)
    d.polygon([(cx - 0.1 * s, base - 1.2 * s), (cx + 0.7 * s, base - 0.8 * s), (cx + 1.3 * s, base),
               (cx + 0.3 * s, base)], fill=ROCK2)


def rain(d, x0, x1, y0, y1, t, n=14):
    for i in range(n):
        x = x0 + (x1 - x0) * ((i * 0.618) % 1)
        y = y0 + ((t * 600 + i * 97) % (y1 - y0))
        d.line([(x, y), (x - 8, y + 34)], fill=RIVER, width=6)


def grains(d, pts, r=9):
    for x, y in pts:
        d.rectangle([x - r, y - r, x + r, y + r], fill=SALT, outline=(200, 210, 230), width=2)


def s1(img, d, t, T, th):
    sea(d, 820, t=t)
    # river flowing down to the sea
    d.polygon([(80, 380), (200, 380), (420, 830), (250, 830)], fill=RIVER)
    text_c(d, (180, 330), "river", font(44, "semi"), WHITE)
    text_c(d, (760, 960), "sea", font(56), WHITE)
    if t > 0.9:
        g = pop(prog(t, 0.9, 0.4))
        d.rounded_rectangle([110, 1050, 520, 1150], 40, fill=RIVER)
        text_c(d, (315, 1100), "fresh", font(int(52 * g) + 1), DARK)
    if t > 1.6:
        g = pop(prog(t, 1.6, 0.4))
        d.rounded_rectangle([560, 1050, 970, 1150], 40, fill=th["accent"])
        text_c(d, (765, 1100), "salty?!", font(int(52 * g) + 1), DARK)


def s2(img, d, t, T, th):
    d.ellipse([360, 280, 720, 420], fill=(140, 150, 175))
    d.ellipse([260, 320, 560, 440], fill=(140, 150, 175))
    d.ellipse([520, 320, 820, 440], fill=(140, 150, 175))
    rain(d, 300, 780, 450, 760, t)
    rock(d, 540, 960, 260)
    k = ease(prog(t, 0.8, 1.2))
    pts = [(420 + 40 * i, 900 - 20 * (i % 3)) for i in range(6)]
    grains(d, [(x + 60 * k * (i - 2.5) * 0.3, y + 60 * k) for i, (x, y) in enumerate(pts)])
    text_c(d, (540, 1045), "rain is slightly acidic", font(44, "semi"), th["soft"])
    if t > 1.6:
        g = pop(prog(t, 1.6, 0.4))
        d.rounded_rectangle([170, 1100, 910, 1190], 40, fill=th["accent"])
        text_c(d, (540, 1145), "it dissolves tiny bits of salt", font(int(44 * g) + 1), DARK)


def s3(img, d, t, T, th):
    sea(d, 900, 560, 1080, t)
    d.polygon([(40, 420), (200, 420), (640, 940), (520, 940)], fill=RIVER)
    rock(d, 120, 420, 90)
    for i in range(7):
        p = ((t * 0.35 + i / 7) % 1)
        x = 120 + 470 * p
        y = 430 + 480 * p
        grains(d, [(x, y)], 8)
    text_c(d, (820, 1010), "salt collects", font(46, "semi"), WHITE)
    if t > 1.0:
        g = pop(prog(t, 1.0, 0.4))
        rain(d, 60, 340, 280, 400, t, 6)
        d.rounded_rectangle([590, 360, 1030, 600], 36, fill=(255, 255, 255, 40))
        text_c(d, (810, 430), "rain refills rivers", font(int(38 * g) + 1, "semi"), WHITE)
        text_c(d, (810, 520), "with fresh water", font(int(38 * g) + 1, "semi"), RIVER)


def s4(img, d, t, T, th):
    d.ellipse([780, 290, 960, 470], fill=SUN)
    for a in range(0, 360, 45):
        r = math.radians(a)
        d.line([(870 + 110 * math.cos(r), 380 + 110 * math.sin(r)), (870 + 145 * math.cos(r), 380 + 145 * math.sin(r))],
               fill=SUN, width=10)
    sea(d, 860, t=t)
    for i in range(5):
        p = ((t * 0.45 + i / 5) % 1)
        x = 180 + i * 130
        y = 840 - 380 * p
        a = int(255 * (1 - p))
        d.arc([x - 20, y - 30, x + 20, y + 30], 90, 270, fill=(255, 255, 255, a), width=7)
        d.arc([x - 20, y - 90, x + 20, y - 30], 270, 90, fill=(255, 255, 255, a), width=7)
    text_c(d, (330, 380), "water rises", font(46, "semi"), WHITE)
    grains(d, [(200 + 80 * i, 950 + 30 * (i % 2)) for i in range(9)], 10)
    if t > 1.3:
        g = pop(prog(t, 1.3, 0.4))
        d.rounded_rectangle([200, 1060, 880, 1160], 40, fill=th["accent"])
        text_c(d, (540, 1110), "salt stays behind", font(int(54 * g) + 1), DARK)


def s5(img, d, t, T, th):
    # a 1 kg jug of sea water and the 35 g of salt in it
    k = ease(prog(t, 0.2, 0.8))
    d.rounded_rectangle([170, 420, 470, 900], 30, outline=WHITE, width=8)
    d.rounded_rectangle([178, 480, 462, 892], 24, fill=SEA)
    text_c(d, (320, 960), "1 kg sea water", font(42, "semi"), WHITE)
    if k > 0:
        d.line([(500, 660), (500 + 90 * k, 660)], fill=WHITE, width=10)
        d.polygon([(500 + 90 * k, 638), (530 + 90 * k, 660), (500 + 90 * k, 682)], fill=WHITE)
    if t > 0.9:
        g = pop(prog(t, 0.9, 0.5))
        pts = [(700 + 32 * c + 16 * (r % 2), 800 - 26 * r) for r in range(5) for c in range(6 - r)]
        grains(d, pts[: int(len(pts) * min(1, g))], 13)
        text_c(d, (780, 960), "about 35 g salt", font(int(42 * g) + 1, "semi"), th["accent"])
    if t > 1.6:
        g = pop(prog(t, 1.6, 0.4))
        text_c(d, (540, 1110), "≈ 3.5%", font(int(96 * g) + 1, "sym"), th["accent"])


def s6(img, d, t, T, th):
    sea(d, 820, t=t)
    d.polygon([(60, 460), (190, 460), (430, 830), (290, 830)], fill=RIVER)
    for i in range(6):
        p = ((t * 0.4 + i / 6) % 1)
        grains(d, [(125 + 235 * p, 470 + 350 * p)], 9)
    for i in range(4):
        p = ((t * 0.5 + i / 4) % 1)
        x = 650 + i * 90
        y = 800 - 360 * p
        a = int(255 * (1 - p))
        d.arc([x - 18, y - 26, x + 18, y + 26], 90, 270, fill=(255, 255, 255, a), width=7)
        d.arc([x - 18, y - 78, x + 18, y - 26], 270, 90, fill=(255, 255, 255, a), width=7)
    text_c(d, (240, 360), "salt comes in", font(46), WHITE)
    text_c(d, (790, 340), "water leaves", font(46), WHITE)
    text_c(d, (790, 395), "salt can't", font(46), th["accent"])
    if t > 0.8:
        g = pop(prog(t, 0.8, 0.5))
        d.rounded_rectangle([150, 1040, 930, 1160], 50, fill=th["accent"])
        text_c(d, (540, 1100), "so the sea stays salty", font(int(54 * g) + 1), DARK)


SCENES = [
    dict(say="Rivers pour fresh water into the sea. So why is the sea salty?", draw=s1),
    dict(say="Rain is slightly acidic. It wears away rocks, dissolving tiny bits of salt.",
         draw=s2),
    dict(say="Rivers carry this salt to the sea, while rain keeps the rivers fresh.",
         draw=s3),
    dict(say="At sea, the Sun evaporates water, but the salt stays behind.", draw=s4),
    dict(say="A kilogram of sea water holds about thirty-five grams of salt.",
         show="A kilogram of sea water holds about 35 grams of salt.", draw=s5),
    dict(say="Salt comes in. Water leaves as vapour, salt can't.", draw=s6),
]

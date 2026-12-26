import math
from engine import font, text_c, ease, pop, prog

SERIES = "science"
TITLE = "How does a matka keep water cool?"
WHITE, DARK = (255, 255, 255), (25, 30, 45)
CLAY, CLAY2, WATER, SUN, HOT, COOL = (200, 110, 70), (160, 80, 50), (110, 190, 255), (255, 210, 80), (255, 120, 80), (110, 200, 255)


def tag(d, y, s, col, g=1.0, size=50):
    f = font(int(size * g) + 1)
    tw = d.textlength(s, font=f)
    d.rounded_rectangle([540 - tw / 2 - 40, y - 50, 540 + tw / 2 + 40, y + 50], 40, fill=col)
    text_c(d, (540, y), s, f, DARK)


def matka(d, cx, cy, s=1.0, water=False, pores=False, t=0.0):
    d.ellipse([cx - 200 * s, cy - 170 * s, cx + 200 * s, cy + 210 * s], fill=CLAY)
    d.rounded_rectangle([cx - 80 * s, cy - 250 * s, cx + 80 * s, cy - 140 * s], int(20 * s), fill=CLAY)
    d.rounded_rectangle([cx - 105 * s, cy - 270 * s, cx + 105 * s, cy - 230 * s], int(18 * s), fill=CLAY2)
    d.arc([cx - 160 * s, cy - 40 * s, cx + 160 * s, cy + 40 * s], 0, 180, fill=CLAY2, width=max(1, int(8 * s)))
    if water:
        d.chord([cx - 165 * s, cy - 110 * s, cx + 165 * s, cy + 175 * s], 0, 180, fill=WATER)
    if pores:
        for i in range(26):
            a = math.radians(i * 137.5)
            r = 60 + (i * 47) % 130
            x, y = cx + r * math.cos(a) * s, cy + 20 * s + r * 0.9 * math.sin(a) * s
            d.ellipse([x - 5 * s, y - 5 * s, x + 5 * s, y + 5 * s], fill=CLAY2)


def drops(d, cx, cy, t, k=1.0):
    for i, deg in enumerate((-170, -155, -140, -125, -55, -40, -25, -10, 5, 175)):
        a = math.radians(deg)
        p = (t * 0.6 + i * 0.13) % 1.0
        r = 225 + p * 150 * k
        x, y = cx + r * math.cos(a), cy + 20 + r * math.sin(a)
        rr = 9 * (1 - p) + 3
        d.ellipse([x - rr, y - rr, x + rr, y + rr], outline=WHITE, width=3)


def thermo(d, x, y, level, col):
    d.rounded_rectangle([x - 22, y - 200, x + 22, y + 40], 22, fill=WHITE)
    d.ellipse([x - 40, y + 10, x + 40, y + 90], fill=WHITE)
    d.ellipse([x - 30, y + 20, x + 30, y + 80], fill=col)
    d.rounded_rectangle([x - 11, y + 30 - 220 * level, x + 11, y + 40], 11, fill=col)


def s1(img, d, t, T, th):
    matka(d, 540, 720, pop(prog(t, 0.1, 0.5)))
    if t > 0.9:
        g = pop(prog(t, 0.9, 0.4))
        d.line([(170, 360), (330, 520)], fill=(240, 80, 80), width=int(12 * g) + 1)
        d.rounded_rectangle([170, 360, 330, 520], 20, outline=(240, 80, 80), width=int(8 * g) + 1)
        text_c(d, (250, 440), "⚡", font(int(80 * g) + 1, "sym"), WHITE)
    if t > 1.6:
        tag(d, 1100, "no fridge, no power", th["accent"], pop(prog(t, 1.6, 0.4)), 48)


def s2(img, d, t, T, th):
    matka(d, 540, 700, 1.0, water=True, pores=True)
    g = pop(prog(t, 0.4, 0.5))
    if g > 0:
        d.ellipse([700, 340, 980, 620], fill=WHITE, outline=th["accent"], width=6)
        d.rectangle([730, 370, 950, 590], fill=CLAY)
        for x, y in ((760, 400), (860, 420), (930, 470), (790, 500), (880, 520), (760, 570), (920, 570), (840, 460), (820, 575)):
            d.ellipse([x - 12, y - 12, x + 12, y + 12], fill=WATER)
        d.ellipse([700, 340, 980, 620], outline=th["accent"], width=8)
        text_c(d, (840, 660), "tiny pores", font(42, "semi"), th["soft"])
    if t > 1.4:
        tag(d, 1110, "water seeps out", th["accent"], pop(prog(t, 1.4, 0.4)), 50)


def s3(img, d, t, T, th):
    for a in range(0, 360, 45):
        q = math.radians(a + t * 25)
        d.line([(880 + 85 * math.cos(q), 360 + 85 * math.sin(q)), (880 + 115 * math.cos(q), 360 + 115 * math.sin(q))],
               fill=SUN, width=9)
    d.ellipse([815, 295, 945, 425], fill=SUN)
    matka(d, 500, 760, 0.95, water=True)
    drops(d, 500, 760, t, ease(prog(t, 0.2, 0.6)))
    if t > 1.2:
        tag(d, 1120, "it evaporates", th["accent"], pop(prog(t, 1.2, 0.4)), 50)


def s4(img, d, t, T, th):
    matka(d, 400, 760, 0.95, water=True)
    drops(d, 400, 760, t)
    k = ease(prog(t, 0.3, 1.6))
    for i in range(3):
        y = 640 + i * 90
        x0 = 300 + k * 40
        d.line([(x0, y), (x0 + 200, y)], fill=HOT, width=10)
        d.polygon([(x0 + 225, y), (x0 + 195, y - 20), (x0 + 195, y + 20)], fill=HOT)
    text_c(d, (840, 380), "evaporation", font(46), WHITE)
    text_c(d, (840, 440), "needs heat", font(46), th["accent"])
    if t > 1.0:
        text_c(d, (850, 1020), "taken from", font(40, "semi"), th["soft"])
        text_c(d, (850, 1070), "the water inside", font(40, "semi"), th["soft"])


def s5(img, d, t, T, th):
    matka(d, 380, 760, 0.9, water=True)
    lvl = 0.75 - 0.35 * ease(prog(t, 0.2, 1.6))
    col = tuple(int(HOT[j] + (COOL[j] - HOT[j]) * ease(prog(t, 0.2, 1.6))) for j in range(3))
    thermo(d, 820, 760, lvl, col)
    if t > 1.4:
        tag(d, 1120, "evaporative cooling", th["accent"], pop(prog(t, 1.4, 0.4)), 50)


def s6(img, d, t, T, th):
    matka(d, 300, 760, 0.75, water=True)
    drops(d, 300, 760, t, 0.6)
    g = pop(prog(t, 0.4, 0.4))
    # simple person sweating
    x, y = 780, 700
    d.ellipse([x - 70 * g, y - 200 * g, x + 70 * g, y - 60 * g], fill=(240, 200, 160))
    d.rounded_rectangle([x - 95 * g, y - 50 * g, x + 95 * g, y + 170 * g], int(40 * g) + 1, fill=th["accent"])
    for ex in (-28, 28):
        d.ellipse([x + ex * g - 9, y - 140 * g - 9, x + ex * g + 9, y - 140 * g + 9], fill=DARK)
    d.arc([x - 30 * g, y - 130 * g, x + 30 * g, y - 85 * g], 20, 160, fill=DARK, width=5)
    for i, (ox, oy) in enumerate(((-80, -150), (85, -120), (-60, -90))):
        d.ellipse([x + ox * g - 10, y + oy * g - 14, x + ox * g + 10, y + oy * g + 14], fill=WATER)
    text_c(d, (540, 330), "both cool by sweating", font(52), WHITE)


SCENES = [
    dict(say="No fridge, no electricity. So how does a matka keep water cool in summer?", draw=s1),
    dict(say="Its clay is full of tiny pores, so a little water seeps out to the surface.", draw=s2),
    dict(say="There, in the hot, dry air, that water evaporates.", draw=s3),
    dict(say="Evaporation needs heat. It takes that heat from the water inside.", draw=s4),
    dict(say="So the water left inside gets cooler. That's evaporative cooling.", draw=s5),
    dict(say="A matka stays cool by sweating, just like you.", draw=s6),
]

import math
from engine import font, text_c, ease, pop, prog

SERIES = "science"
TITLE = "Why is a rain cloud grey?"
WHITE, DARK = (255, 255, 255), (25, 30, 45)
CLOUD, GREY, DGREY, SUN, DROP = (250, 250, 252), (150, 155, 165), (95, 100, 112), (255, 215, 80), (130, 190, 255)
RAYS = [(255, 80, 80), (255, 160, 60), (255, 230, 80), (110, 210, 120), (90, 160, 255), (160, 110, 230)]


def tag(d, y, s, col, g=1.0, size=50):
    f = font(int(size * g) + 1)
    tw = d.textlength(s, font=f)
    d.rounded_rectangle([540 - tw / 2 - 40, y - 50, 540 + tw / 2 + 40, y + 50], 40, fill=col)
    text_c(d, (540, y), s, f, DARK)


def cloud(d, cx, cy, s, top, base=None):
    """Puffy cloud; base colour (bottom band) can be darker than the top."""
    base = base or top
    for ox, oy, r in ((-1.1, 0.25, 0.75), (1.1, 0.25, 0.75), (-0.45, -0.25, 0.95), (0.5, -0.15, 0.85)):
        d.ellipse([cx + (ox - r) * 100 * s, cy + (oy - r) * 100 * s, cx + (ox + r) * 100 * s, cy + (oy + r) * 100 * s],
                  fill=top)
    d.rounded_rectangle([cx - 185 * s, cy + 10 * s, cx + 185 * s, cy + 100 * s], int(45 * s), fill=base)


def sun(d, cx, cy, r):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=SUN)


def s1(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.5))
    sun(d, 900, 330, 60)
    cloud(d, 300, 470, 0.9 * g + 0.01, CLOUD)
    cloud(d, 760, 560, 0.75 * g + 0.01, CLOUD)
    if t > 0.8:
        k = pop(prog(t, 0.8, 0.5))
        cloud(d, 540, 800, 1.3 * k + 0.01, GREY, DGREY)
        for i in range(7):
            x = 400 + i * 45
            y = 940 + ((t * 300 + i * 50) % 80)
            d.line([(x, y), (x - 8, y + 30)], fill=DROP, width=6)
    if t > 1.6:
        tag(d, 1120, "white vs grey?", th["accent"], pop(prog(t, 1.6, 0.4)), 50)


def s2(img, d, t, T, th):
    # zoom into a cloud: many droplets
    d.ellipse([190, 330, 890, 1030], outline=WHITE, width=6)
    k = ease(prog(t, 0.1, 1.5))
    n = int(60 * k)
    for i in range(n):
        a = i * 2.39996
        rr = 320 * math.sqrt((i + 0.5) / 60)
        x, y = 540 + rr * math.cos(a), 680 + rr * math.sin(a)
        r = 16 + 4 * math.sin(i)
        d.ellipse([x - r, y - r, x + r, y + r], fill=DROP)
    tag(d, 1110, "tiny water droplets", th["accent"], pop(prog(t, 0.6, 0.4)), 48)


def s3(img, d, t, T, th):
    # white light in, every colour scattered out equally
    cx, cy = 600, 690
    d.ellipse([cx - 70, cy - 70, cx + 70, cy + 70], fill=DROP)
    k = ease(prog(t, 0.1, 0.8))
    d.line([(150, cy), (150 + (cx - 220) * k, cy)], fill=WHITE, width=16)
    text_c(d, (250, cy - 60), "sunlight", font(40, "semi"), WHITE)
    if t > 0.9:
        m = ease(prog(t, 0.9, 1.0))
        for i, col in enumerate(RAYS):
            a = math.radians(-75 + i * 30)
            x1, y1 = cx + 90 * math.cos(a), cy + 90 * math.sin(a)
            x2, y2 = cx + (90 + 230 * m) * math.cos(a), cy + (90 + 230 * m) * math.sin(a)
            d.line([(x1, y1), (x2, y2)], fill=col, width=12)
    if t > 1.8:
        tag(d, 1100, "all colours = white", th["accent"], pop(prog(t, 1.8, 0.4)), 50)


def s4(img, d, t, T, th):
    # thin white cloud vs thick rain cloud with bigger droplets
    cloud(d, 270, 520, 0.7, CLOUD)
    text_c(d, (270, 680), "thin", font(44, "semi"), WHITE)
    g = pop(prog(t, 0.3, 0.5))
    cloud(d, 780, 520, 1.0 * g + 0.01, GREY, DGREY)
    text_c(d, (780, 700), "thick", font(44, "semi"), WHITE)
    for i in range(4):
        r = 14
        x = 190 + i * 55
        d.ellipse([x - r, 860 - r, x + r, 860 + r], fill=DROP)
    if t > 0.9:
        for i in range(3):
            r = int(34 * pop(prog(t, 0.9 + i * 0.2, 0.4))) + 1
            x = 680 + i * 100
            d.ellipse([x - r, 860 - r, x + r, 860 + r], fill=DROP)
    if t > 1.7:
        tag(d, 1080, "more water, bigger drops", th["accent"], pop(prog(t, 1.7, 0.4)), 46)


def s5(img, d, t, T, th):
    sun(d, 540, 300, 50)
    # tall rain cloud, light scattered up and sideways, little reaches the bottom
    d.rounded_rectangle([290, 420, 790, 900], 80, fill=GREY)
    shade = int(160 * ease(prog(t, 0.6, 1.4)))
    for j in range(6):
        y0 = 420 + j * 80
        c = tuple(max(60, v - int(shade * j / 6)) for v in GREY)
        d.rounded_rectangle([290, y0, 790, y0 + 80 + (80 if j < 5 else 0)], 40 if j else 80, fill=c)
    m = ease(prog(t, 0.2, 1.2))
    for a in (-150, -120, -60, -30, 180, 0):
        r = math.radians(a)
        d.line([(540, 480), (540 + 260 * m * math.cos(r), 480 + 160 * m * math.sin(r))], fill=SUN, width=8)
    if t > 1.6:
        text_c(d, (540, 960), "little light at the bottom", font(46, "semi"), WHITE)


def s6(img, d, t, T, th):
    cloud(d, 540, 560, 1.4, GREY, DGREY)
    for i in range(9):
        x = 340 + i * 50
        y = 760 + ((t * 300 + i * 40) % 140)
        d.line([(x, y), (x - 8, y + 30)], fill=DROP, width=6)
    if t > 0.7:
        tag(d, 1040, "not dirt, less light", th["accent"], pop(prog(t, 0.7, 0.4)), 52)


SCENES = [
    dict(say="Why is a rain cloud grey, when the clouds around it are white?", draw=s1),
    dict(say="A cloud is made of tiny water droplets.", draw=s2),
    dict(say="They scatter every colour of sunlight almost equally, so the cloud looks white.", draw=s3),
    dict(say="But a rain cloud is thick, with more water and bigger droplets.", draw=s4),
    dict(say="They scatter so much light up and sideways, little reaches the bottom.", draw=s5),
    dict(say="So its base looks grey. It isn't dirt, just less light.", draw=s6),
]

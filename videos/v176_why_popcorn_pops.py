import math, random
from engine import font, text_c, ease, pop, prog, clamp

SERIES = "science"
TITLE = "Why popcorn pops"
WHITE, DARK = (255, 255, 255), (25, 30, 45)
SHELL, SHELL2, STARCH = (240, 175, 40), (200, 130, 25), (255, 240, 200)
WATER, RED = (90, 180, 255), (255, 110, 90)


def kernel_pts(cx, cy, s):
    """Teardrop outline, pointed tip at the bottom."""
    pts = []
    for a in range(0, 360, 6):
        r = math.radians(a)
        x, y = math.sin(r), -math.cos(r)
        w = 1.0 if y < 0 else 1.0 - 0.55 * y ** 1.5
        pts.append((cx + x * w * s, cy + y * s * (1.0 if y < 0 else 1.25)))
    return pts


def kernel(d, cx, cy, s):
    d.polygon(kernel_pts(cx, cy, s), fill=SHELL)
    d.ellipse([cx - s * 0.55, cy - s * 0.7, cx - s * 0.15, cy - s * 0.3], fill=(255, 215, 110))
    d.polygon(kernel_pts(cx, cy + s * 0.95, s * 0.22), fill=(250, 235, 200))


def cut_kernel(d, cx, cy, s):
    d.polygon(kernel_pts(cx, cy, s), fill=SHELL2)
    d.polygon(kernel_pts(cx, cy, s * 0.88), fill=STARCH)


def fluffy(d, cx, cy, s):
    for ox, oy, r in ((-0.6, 0.1, 0.55), (0.6, 0.05, 0.55), (0, -0.5, 0.62), (-0.35, 0.55, 0.45), (0.4, 0.55, 0.45),
                      (0, 0.1, 0.6)):
        x, y, q = cx + ox * s, cy + oy * s, r * s
        d.ellipse([x - q, y - q + 5, x + q, y + q + 5], fill=(225, 212, 180))
        d.ellipse([x - q, y - q, x + q, y + q], fill=(255, 252, 240))
    d.ellipse([cx - 0.2 * s, cy + 0.1 * s, cx + 0.2 * s, cy + 0.4 * s], fill=SHELL)


def pan(d, y, t, flame=True):
    if flame:
        for i in range(7):
            x = 330 + i * 70
            h = 62 + 18 * math.sin(t * 12 + i * 1.7)
            d.polygon([(x - 24, y + 125), (x + 24, y + 125), (x, y + 125 - h)], fill=(90, 160, 255))
    d.rounded_rectangle([250, y, 830, y + 46], 22, fill=(70, 74, 90))
    d.rounded_rectangle([820, y + 6, 1000, y + 32], 12, fill=(110, 70, 50))


def tag(d, y, s, col, g=1.0, size=50, x=540):
    f = font(size)
    tw = d.textlength(s, font=f)
    d.rounded_rectangle([x - tw / 2 - 40, y - 50, x + tw / 2 + 40, y + 50], 40, fill=col)
    text_c(d, (x, y), s, font(int(size * g) + 1), DARK)


def s1(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.4))
    kernel(d, 290, 670, 110 * g)
    text_c(d, (290, 900), "hard seed", font(46, "semi"), WHITE)
    k = ease(prog(t, 0.8, 0.4))
    if k > 0:
        d.line([(460, 680), (460 + 110 * k, 680)], fill=th["accent"], width=14)
        d.polygon([(460 + 110 * k, 648), (506 + 110 * k, 680), (460 + 110 * k, 712)], fill=th["accent"])
    if t > 1.3:
        fluffy(d, 790, 670, 145 * pop(prog(t, 1.3, 0.35)))
        text_c(d, (790, 900), "soft popcorn", font(46, "semi"), WHITE)
    text_c(d, (540, 380), "How?", font(100), th["accent"])


def drops(d, cx, cy, n, t, spread, steam=0.0):
    rnd = random.Random(3)
    for i in range(n):
        a, r = rnd.uniform(0, 6.28), rnd.uniform(0.1, 1) ** 0.6 * spread
        j = 10 * steam
        x = cx + math.cos(a) * r + j * math.sin(t * 25 + i * 2)
        y = cy + math.sin(a) * r + j * math.cos(t * 22 + i * 3)
        q = 11 + 5 * steam
        c = tuple(int(WATER[m] * (1 - steam) + RED[m] * steam) for m in range(3))
        d.ellipse([x - q, y - q, x + q, y + q], fill=c)


def s2(img, d, t, T, th):
    cut_kernel(d, 540, 600, 200)
    drops(d, 540, 590, 16, t, 130)
    if t > 0.5:
        text_c(d, (195, 480), "shell", font(46), SHELL)
        d.line([(265, 490), (352, 530)], fill=SHELL, width=6)
        text_c(d, (890, 480), "water", font(46), WATER)
        d.line([(815, 490), (630, 570)], fill=WATER, width=6)
    pan(d, 900, t, flame=t > T * 0.45)
    if t > T * 0.55:
        tag(d, 1110, "a tiny pressure cooker", th["accent"], pop(prog(t, T * 0.55, 0.4)))


def s3(img, d, t, T, th):
    sh = 4 * math.sin(t * 40)
    cx = 540 + sh
    cut_kernel(d, cx, 650, 190)
    drops(d, cx, 640, 16, t, 120, 1.0)
    k = 0.5 + 0.5 * math.sin(t * 6)
    for a in range(0, 360, 45):
        c, s = math.sin(math.radians(a)), -math.cos(math.radians(a))
        r0, r1 = 255, 300 + 25 * k
        if a == 180:
            r0, r1 = r0 + 45, r1 + 45
        x0, y0, x1, y1 = 540 + c * r0, 650 + s * r0, 540 + c * r1, 650 + s * r1
        d.line([(x0, y0), (x1, y1)], fill=RED, width=12)
        px, py = -s, c
        d.polygon([(x1 + px * 20, y1 + py * 20), (x1 - px * 20, y1 - py * 20), (x1 + c * 30, y1 + s * 30)], fill=RED)
    g = pop(prog(t, 0.8, 0.5))
    tag(d, 1120, "about 10× normal air pressure", WHITE, g, 46)


def s4(img, d, t, T, th):
    # thermometer
    k = ease(prog(t, 0.1, T * 0.42))
    d.rounded_rectangle([150, 400, 210, 880], 30, fill=(255, 255, 255, 60))
    top = 860 - 400 * k
    d.rounded_rectangle([163, top, 197, 890], 17, fill=RED)
    d.ellipse([130, 850, 230, 950], fill=RED)
    text_c(d, (180, 350), f"{int(30 + 150 * k)}°C", font(56), WHITE)
    tb = T * 0.5
    cx, cy = 620, 660
    if t < tb:
        kernel(d, cx + 5 * math.sin(t * 45), cy, 130)
    else:
        b = prog(t, tb, 0.5)
        for a in range(0, 360, 30):
            c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
            r0 = 220 + 90 * ease(b)
            d.line([(cx + c * r0, cy + s * r0), (cx + c * (r0 + 50), cy + s * (r0 + 50))],
                   fill=th["accent"] + (int(255 * (1 - b * 0.6)),), width=10)
        fluffy(d, cx, cy, 90 + 100 * pop(b))
        tag(d, 1110, "shell bursts, starch puffs", th["accent"], pop(b), 46)


def s5(img, d, t, T, th):
    text_c(d, (540, 350), "the unpopped ones", font(54), WHITE)
    cx, cy = 540, 680
    kernel(d, cx, cy, 170)
    d.line([(cx + 60, cy - 160), (cx + 30, cy - 95), (cx + 75, cy - 50), (cx + 40, cy + 20)], fill=(90, 50, 10),
           width=10, joint="curve")
    for i in range(5):
        p = (t * 0.55 + i / 5) % 1
        x, y, q = cx + 85 + 210 * p, cy - 90 - 170 * p + 18 * math.sin(p * 9 + i), 12 + 18 * p
        d.ellipse([x - q, y - q, x + q, y + q], fill=(220, 235, 255, int(210 * (1 - p))))
    if t > 0.9:
        text_c(d, (250, 600), "crack", font(48), RED)
        d.line([(325, 605), (cx + 15, 605)], fill=RED, width=6)
    if t > T * 0.5:
        tag(d, 1090, "moisture leaks out", WHITE, pop(prog(t, T * 0.5, 0.4)))


def s6(img, d, t, T, th):
    tag(d, 420, "no trapped steam", WHITE, pop(prog(t, 0.1, 0.4)), 60)
    if t > 0.9:
        tag(d, 570, "= no pop", th["accent"], pop(prog(t, 0.9, 0.4)), 64)
    pan(d, 1010, t)
    for i in range(5):
        ph = (t * 1.1 + i * 0.23) % 1
        x = 330 + i * 100
        fluffy(d, x, 960 - 220 * 4 * ph * (1 - ph), 42)


SCENES = [
    dict(say="How does a hard seed become soft popcorn in a blink?", draw=s1),
    dict(say="Its shell locks in a little water. On a hot pan, it becomes a tiny pressure cooker.", draw=s2),
    dict(say="Steam inside pushes at about ten times normal air pressure.",
         show="Steam inside pushes at about 10 times normal air pressure.", draw=s3),
    dict(say="Near one hundred eighty degrees Celsius, the shell bursts and soft starch puffs out.",
         show="Near 180°C, the shell bursts and soft starch puffs out.", draw=s4),
    dict(say="Unpopped seeds? Often their shell was cracked, so moisture leaked out.", draw=s5),
    dict(say="No trapped steam, no pop.", draw=s6),
]

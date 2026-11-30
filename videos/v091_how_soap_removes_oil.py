import math
from engine import font, text_c, ease, pop, prog, clamp, W

SERIES = "science"
TITLE = "How soap washes away oil"
WHITE, DARK = (255, 255, 255), (20, 30, 40)
OIL, OIL_EDGE = (245, 190, 60), (200, 140, 30)
WATER = (90, 170, 240)
HEAD = (255, 110, 150)
CX, CY = 540, 720


def soap(d, x, y, ang, L=110, head_r=20):
    """One soap molecule: head at (x, y), tail pointing along angle ang (radians)."""
    pts = []
    for i in range(9):
        s = i / 8
        px = x + math.cos(ang) * L * s + math.sin(ang) * 8 * math.sin(s * 12)
        py = y + math.sin(ang) * L * s - math.cos(ang) * 8 * math.sin(s * 12)
        pts.append((px, py))
    d.line(pts, fill=(235, 235, 235), width=7)
    d.ellipse([x - head_r, y - head_r, x + head_r, y + head_r], fill=HEAD, outline=WHITE, width=3)


def drop(d, r):
    d.ellipse([CX - r, CY - r, CX + r, CY + r], fill=OIL, outline=OIL_EDGE, width=6)


def s1(img, d, t, T, th):
    text_c(d, (540, 330), "Water alone? Oil stays.", font(60, "bold"), WHITE)
    # hand-like plate with oil drop; water drops bouncing off
    drop(d, 150)
    text_c(d, (CX, CY), "oil", font(56, "bold"), DARK)
    for i in range(5):
        k = (t * 0.9 + i * 0.2) % 1.0
        x = 300 + i * 120
        y = 420 + 260 * k
        if y > CY - 150 and abs(x - CX) < 150:
            continue
        d.ellipse([x - 16, y - 24, x + 16, y + 16], fill=WATER)
    if t > 1.0:
        g = pop(prog(t, 1.0, 0.5))
        text_c(d, (540, 1050), "So how does soap do it?", font(int(56 * g) + 1, "bold"), th["accent"])


def s2(img, d, t, T, th):
    text_c(d, (540, 330), "One soap molecule", font(62, "bold"), WHITE)
    g = pop(prog(t, 0.1, 0.5))
    soap(d, 320, 660, 0, L=420 * max(g, 0.05), head_r=int(55 * g) + 1)
    if t > 0.6:
        text_c(d, (320, 790), "head", font(50, "bold"), HEAD)
        text_c(d, (320, 850), "loves water", font(40, "semi"), th["soft"])
    if t > 1.2:
        text_c(d, (560, 560), "tail", font(50, "bold"), OIL)
        text_c(d, (560, 500), "loves oil", font(40, "semi"), th["soft"])


def ring(d, k, r=150, n=14, inside=True):
    for i in range(n):
        a = 2 * math.pi * i / n
        dist = r + 110 + 260 * (1 - k)
        hx, hy = CX + math.cos(a) * dist, CY + math.sin(a) * dist
        soap(d, hx, hy, a + math.pi, L=105)


def s3(img, d, t, T, th):
    text_c(d, (540, 330), "Tails dig into the oil", font(60, "bold"), WHITE)
    drop(d, 150)
    k = ease(prog(t, 0.1, 1.3))
    ring(d, k)


def s4(img, d, t, T, th):
    text_c(d, (540, 330), "A micelle", font(66, "bold"), th["accent"])
    r = 150 - 30 * ease(prog(t, 0.0, 0.8))
    drop(d, r)
    for i in range(16):
        a = 2 * math.pi * i / 16
        dist = r + 95
        soap(d, CX + math.cos(a) * dist, CY + math.sin(a) * dist, a + math.pi, L=95)
    if t > 0.8:
        g = pop(prog(t, 0.8, 0.5))
        text_c(d, (540, 1080), "oil trapped inside", font(int(54 * g) + 1, "bold"), OIL)


def s5(img, d, t, T, th):
    text_c(d, (540, 330), "Rinse...", font(64, "bold"), WHITE)
    k = ease(prog(t, 0.3, 1.4))
    ox = -330 * k + 60
    # flowing water lines
    for j in range(6):
        y = 470 + j * 100
        off = (t * 300 + j * 70) % 160
        for x0 in range(-160, W, 160):
            xs = x0 + 160 - off
            d.line([(xs, y), (xs + 80, y)], fill=WATER + (150,), width=8)
    r = 95
    cx = CX + ox
    d.ellipse([cx - r, CY - r, cx + r, CY + r], fill=OIL, outline=OIL_EDGE, width=5)
    for i in range(14):
        a = 2 * math.pi * i / 14
        dist = r + 80
        soap(d, cx + math.cos(a) * dist, CY + math.sin(a) * dist, a + math.pi, L=80, head_r=16)
    if t > 1.0:
        g = pop(prog(t, 1.0, 0.5))
        text_c(d, (540, 1090), "washed away!", font(int(60 * g) + 1, "bold"), th["accent"])


def s6(img, d, t, T, th):
    d.rounded_rectangle([90, 330, W - 90, 1100], 50, fill=(255, 255, 255, 30), outline=th["accent"], width=6)
    g = pop(prog(t, 0.1, 0.45))
    soap(d, 300, 560, 0, L=480 * max(g, 0.05), head_r=int(45 * g) + 1)
    if t > 0.4:
        g2 = pop(prog(t, 0.4, 0.45))
        text_c(d, (300, 700), "grabs water", font(int(46 * g2) + 1, "bold"), HEAD)
        text_c(d, (760, 700), "grabs oil", font(int(46 * g2) + 1, "bold"), OIL)
    if t > 0.9:
        g3 = pop(prog(t, 0.9, 0.45))
        text_c(d, (540, 900), "That's soap.", font(int(76 * g3) + 1, "bold"), th["accent"])


SCENES = [
    dict(say="Rinse oily hands with just water, and the oil stays. So how does soap clean it?", draw=s1),
    dict(say="A soap molecule has two ends: a head that loves water, and a tail that loves oil.", draw=s2),
    dict(say="The tails dig into the oil, heads facing out.", draw=s3),
    dict(say="They form a ball called a micelle, oil trapped inside.", draw=s4),
    dict(say="Rinse, and water carries the micelles away.", draw=s5),
    dict(say="One end grabs oil, the other grabs water.", draw=s6),
]

import math, random
from engine import font, text_c, ease, pop, prog

SERIES = "india"
TITLE = "Mumbai gets soaked, Pune much less: the rain shadow"
WHITE, DARK = (255, 255, 255), (20, 30, 40)
SEA, LAND, HILL, DRY = (40, 110, 190), (70, 150, 90), (60, 110, 70), (190, 160, 100)
CLOUD, GREY = (235, 240, 250), (150, 160, 180)
RND = random.Random(11)
DROPS = [(RND.uniform(0, 1), RND.uniform(0, 1)) for _ in range(40)]

GX, GTOP, BASE = 470, 760, 1060  # ghats peak x, peak y, ground level


def ground(d, dry_k=1.0):
    """Cross-section: sea on the left, Western Ghats in the middle, Deccan plateau on the right."""
    d.rectangle([60, BASE, 300, 1180], fill=SEA)
    d.polygon([(300, BASE), (300, 1180), (1020, 1180), (1020, 960), (640, 960), (GX, GTOP), (340, BASE)], fill=HILL)
    d.polygon([(300, BASE - 4), (340, BASE - 4), (GX, GTOP), (GX - 30, GTOP + 60), (360, BASE)], fill=LAND)
    c = tuple(int(HILL[i] + (DRY[i] - HILL[i]) * dry_k) for i in range(3))
    d.polygon([(GX, GTOP), (640, 960), (1020, 960), (1020, 1000), (600, 1000)], fill=c)


def cloud(d, x, y, s=1.0, col=CLOUD):
    for dx, dy, r in ((-60, 10, 50), (0, -15, 65), (60, 10, 50), (0, 25, 45)):
        d.ellipse([x + (dx - r) * s, y + (dy - r) * s, x + (dx + r) * s, y + (dy + r) * s], fill=col)


def rain(d, x, y, w, t, n=14, col=(140, 200, 255)):
    for i, (fx, fy) in enumerate(DROPS[:n]):
        yy = y + ((fy + t * 1.4) % 1.0) * 160
        xx = x - w / 2 + fx * w
        d.line([(xx, yy), (xx - 6, yy + 26)], fill=col, width=5)


def label(d, x, y, s, col=WHITE, size=40):
    text_c(d, (x, y), s, font(size, "semi"), col)


def s1(img, d, t, T, th):
    text_c(d, (540, 330), "Same monsoon…", font(70), WHITE)
    for k, (x, name, col, n) in enumerate(((310, "Mumbai", (120, 190, 255), 16), (770, "Pune", DRY, 3))):
        g = pop(prog(t, 0.2 + 0.4 * k, 0.5))
        d.rounded_rectangle([x - 200, 450, x + 200, 1000], 36, fill=(255, 255, 255, 30))
        cloud(d, x, 560, 1.0 * g, CLOUD if k == 0 else (210, 215, 225))
        rain(d, x, 640, 260, t, n, col if k == 0 else (140, 200, 255))
        text_c(d, (x, 920), name, font(int(60 * g) + 1), th["accent"])
    if t > 1.3:
        g = pop(prog(t, 1.3, 0.5))
        text_c(d, (540, 1110), "far less rain. Why?", font(int(60 * g) + 1), WHITE)


def s2(img, d, t, T, th):
    text_c(d, (540, 330), "Winds from the sea", font(70), WHITE)
    ground(d, 0.0)
    label(d, 180, 1120, "Arabian Sea")
    k = ease(prog(t, 0.2, 2.0))
    cloud(d, 120 + 140 * k, 620, 1.0)
    for i in range(3):
        ph = (t * 0.8 + i * 0.33) % 1.0
        x = 80 + 260 * ph
        d.line([(x, 500 + i * 40), (x + 80, 500 + i * 40)], fill=(200, 230, 255), width=8)
        d.polygon([(x + 80, 486 + i * 40), (x + 80, 514 + i * 40), (x + 108, 500 + i * 40)], fill=(200, 230, 255))
    text_c(d, (540, 415), "full of moisture", font(50, "semi"), th["soft"])


def s3(img, d, t, T, th):
    text_c(d, (540, 330), "Forced up the Ghats", font(68), WHITE)
    ground(d, 0.3)
    k = ease(prog(t, 0.1, 1.6))
    x, y = 260 + (GX - 290) * k, 760 - 220 * k
    cloud(d, x, y, 1.1, tuple(int(c - 70 * k) for c in CLOUD))
    if k > 0.4:
        rain(d, x, y + 50, 220, t, 16)
    text_c(d, (540, 430), "rising air cools, it rains", font(52, "semi"), th["accent"])
    label(d, GX + 20, 1120, "Western Ghats", WHITE, 40)


def s4(img, d, t, T, th):
    text_c(d, (540, 330), "Over the hills", font(70), WHITE)
    ground(d, 0.7)
    k = ease(prog(t, 0.1, 2.0))
    x = 520 + 360 * k
    s = 1.0 - 0.45 * k
    cloud(d, x, 560, s, (225, 230, 240))
    text_c(d, (540, 430), "much of the water is gone", font(52, "semi"), th["accent"])
    label(d, 830, 1120, "Deccan side", WHITE)


def s5(img, d, t, T, th):
    text_c(d, (540, 330), "The rain shadow", font(74), th["accent"])
    ground(d, 1.0)
    cloud(d, 300, 640, 1.0, GREY)
    rain(d, 300, 690, 220, t, 18)
    g = pop(prog(t, 0.3, 0.5))
    d.rounded_rectangle([640, 560, 1000, 900], 30, fill=(0, 0, 0, int(60 * g)))
    text_c(d, (820, 680), "rain", font(int(54 * g) + 1), WHITE)
    text_c(d, (820, 760), "shadow", font(int(54 * g) + 1), WHITE)
    text_c(d, (300, 480), "windward", font(44, "semi"), th["soft"])
    text_c(d, (300, 535), "over 250 cm", font(44, "semi"), (140, 200, 255))
    label(d, 820, 1120, "much drier", DRY, 44)


def s6(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.5))
    text_c(d, (540, 360), "One side catches", font(int(72 * g) + 1), (140, 200, 255))
    text_c(d, (540, 450), "the rain", font(int(72 * g) + 1), (140, 200, 255))
    ground(d, 1.0)
    cloud(d, 330, 650, 0.9, GREY)
    rain(d, 330, 700, 200, t, 14)
    if t > 0.9:
        g2 = pop(prog(t, 0.9, 0.5))
        text_c(d, (800, 800), "the other", font(int(54 * g2) + 1), DRY)
        text_c(d, (800, 870), "stays dry", font(int(54 * g2) + 1), DRY)


SCENES = [
    dict(say="Mumbai gets drenched every monsoon. Pune, just across the hills, gets far less. Why?", draw=s1),
    dict(say="Monsoon winds blow in from the sea, heavy with moisture.", draw=s2),
    dict(say="They hit the Western Ghats and rise. Rising air cools, and its moisture falls as rain.", draw=s3),
    dict(say="Crossing the hills, the winds have lost much of their water.", draw=s4),
    dict(say="The land beyond lies in the rain shadow.", draw=s5),
    dict(say="One side catches the rain. The other stays dry.", draw=s6),
]

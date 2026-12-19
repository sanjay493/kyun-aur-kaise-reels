import math
from engine import font, text_c, ease, pop, prog

SERIES = "science"
TITLE = "Why a ripe banana ripens the mangoes next to it"
WHITE, DARK = (255, 255, 255), (25, 30, 45)
GREEN_M, RIPE_M = (110, 170, 60), (250, 180, 40)
BAN_Y, BAN_B = (250, 215, 60), (120, 80, 30)
GAS = (200, 240, 255)
BAG = (200, 160, 110)


def mix(a, b, k):
    return tuple(int(a[i] + (b[i] - a[i]) * k) for i in range(3))


def mango(d, cx, cy, k=0.0, s=1.0):
    col = mix(GREEN_M, RIPE_M, k)
    d.ellipse([cx - 70 * s, cy - 95 * s, cx + 70 * s, cy + 95 * s], fill=col)
    d.ellipse([cx - 40 * s, cy - 70 * s, cx - 10 * s, cy - 20 * s], fill=(255, 255, 255, 60))
    d.line([(cx, cy - 95 * s), (cx + 10 * s, cy - 125 * s)], fill=(90, 60, 30), width=int(8 * s))
    d.ellipse([cx + 8 * s, cy - 140 * s, cx + 60 * s, cy - 115 * s], fill=(60, 140, 60))


def banana(d, cx, cy, s=1.0, spots=True):
    d.arc([cx - 150 * s, cy - 150 * s, cx + 150 * s, cy + 150 * s], 20, 160, fill=BAN_Y, width=int(55 * s))
    if spots:
        for a in (40, 70, 100, 130):
            r = 150 * s - 27 * s
            x, y = cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a))
            d.ellipse([x - 7 * s, y - 7 * s, x + 7 * s, y + 7 * s], fill=BAN_B)


def gas_puffs(d, t, cx, cy, spread=260, n=10, alpha=170, base=None):
    """base: opaque colour underneath (RGBA layer pixels are replaced, not blended)."""
    for i in range(n):
        ph = (t * 0.45 + i / n) % 1.0
        ang = i * 2.4
        r = 40 + spread * ph
        x, y = cx + r * math.cos(ang), cy + r * math.sin(ang) * 0.7 - 60 * ph
        rr = 12 + 14 * ph
        if base is None:
            d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=(*GAS, int(alpha * (1 - ph))))
        else:
            d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=mix(base, GAS, 0.8 * (1 - ph)))


def s1(img, d, t, T, th):
    banana(d, 540, 520, 1.0)
    for i, x in enumerate((320, 540, 760)):
        mango(d, x, 900, 0.0)
    if t > 0.6:
        g = pop(prog(t, 0.6, 0.5))
        d.rounded_rectangle([300, 1080, 780, 1170], 40, fill=th["accent"])
        text_c(d, (540, 1125), "ripen faster?", font(int(56 * g) + 1), DARK)


def s2(img, d, t, T, th):
    gas_puffs(d, t, 540, 680, 330, 14)
    banana(d, 540, 620, 1.1)
    g = pop(prog(t, 0.6, 0.5))
    d.rounded_rectangle([280, 940, 800, 1060], 40, fill=WHITE)
    text_c(d, (540, 1000), "ETHYLENE gas", font(int(60 * g) + 1), DARK)
    text_c(d, (540, 340), "invisible", font(48, "semi"), th["soft"])


def s3(img, d, t, T, th):
    gas_puffs(d, t, 540, 1000, 160, 8, 120)
    g = pop(prog(t, 0.2, 0.5))
    d.rounded_rectangle([160, 420, 920, 620], 50, fill=th["accent"])
    text_c(d, (540, 520), "the fruit-ripening", font(int(62 * g) + 1), DARK)
    if t > 0.8:
        g2 = pop(prog(t, 0.8, 0.5))
        text_c(d, (540, 760), "HORMONE", font(int(110 * g2) + 1), WHITE)


def s4(img, d, t, T, th):
    k = ease(prog(t, 0.2, 2.0))
    mango(d, 540, 700, k, 1.6)
    labels = [("sweeter", 0.4), ("softer", 0.9), ("more colourful", 1.4)]
    for i, (lab, st) in enumerate(labels):
        if t > st:
            g = pop(prog(t, st, 0.5))
            y = 1000 + i * 0  # one row of chips
            x = (220, 460, 770)[i]
            w = 110 if i < 2 else 190
            d.rounded_rectangle([x - w, 1010, x + w, 1100], 40, fill=WHITE)
            text_c(d, (x, 1055), lab, font(int((40 if i < 2 else 34) * g) + 1, "semi"), DARK)


def s5(img, d, t, T, th):
    gas_puffs(d, t, 540, 560, 360, 16, 190)
    banana(d, 540, 470, 0.8)
    k = ease(prog(t, 0.6, 2.0))
    for x in (300, 540, 780):
        mango(d, x, 900, k, 0.9)
    if t > 1.2:
        g = pop(prog(t, 1.2, 0.5))
        d.rounded_rectangle([290, 300, 790, 380], 36, fill=th["accent"])
        text_c(d, (540, 340), "signal received!", font(int(46 * g) + 1, "semi"), DARK)


def s6(img, d, t, T, th):
    # paper bag
    d.polygon([(250, 520), (830, 520), (870, 1120), (210, 1120)], fill=BAG)
    d.polygon([(250, 520), (830, 520), (800, 470), (280, 470)], fill=(180, 140, 95))
    gas_puffs(d, t, 540, 860, 200, 10, 150, base=BAG)
    banana(d, 400, 860, 0.6)
    mango(d, 640, 900, ease(prog(t, 0.3, 2.0)), 0.9)
    g = pop(prog(t, 0.8, 0.5))
    d.rounded_rectangle([200, 310, 880, 430], 40, fill=WHITE)
    text_c(d, (540, 370), "bag traps the gas", font(int(56 * g) + 1), DARK)


SCENES = [
    dict(say="Why does a ripe banana make the hard mangoes next to it ripen faster?",
         draw=s1),
    dict(say="Ripening fruit gives off an invisible gas called ethylene.", draw=s2),
    dict(say="Scientists call it the fruit-ripening hormone.", draw=s3),
    dict(say="It signals fruit to turn sweeter, softer and more colourful.", draw=s4),
    dict(say="A ripe banana releases plenty, so nearby mangoes get the signal too.", draw=s5),
    dict(say="Put them in a paper bag to trap the gas. One ripe fruit helps ripen the rest.",
         draw=s6),
]

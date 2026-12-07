import math
from engine import font, text_c, ease, pop, prog, clamp, W

SERIES = "science"
TITLE = "Why coconut oil turns solid in winter"
WHITE, DARK = (255, 255, 255), (20, 30, 40)
OIL = (250, 225, 120)        # clear, pale-yellow liquid oil
SOLID = (248, 246, 236)      # white, solid oil
COLD, HOT = (120, 190, 255), (255, 120, 70)
GLASS = (255, 255, 255, 70)


def bottle(d, x, y, solid=1.0, s=1.0):
    """Bottle with its bottom at y. solid = fraction of the oil that is white and solid (from the bottom)."""
    w, h = 130 * s, 330 * s
    fill_h = h * 0.8
    d.rounded_rectangle([x - w, y - h, x + w, y], 40 * s, fill=GLASS, outline=WHITE, width=5)
    d.rounded_rectangle([x - 45 * s, y - h - 70 * s, x + 45 * s, y - h + 5], 10 * s, fill=GLASS, outline=WHITE, width=5)
    d.rounded_rectangle([x - 55 * s, y - h - 110 * s, x + 55 * s, y - h - 65 * s], 12 * s, fill=(60, 160, 90))
    top = y - fill_h
    d.rounded_rectangle([x - w + 12, top, x + w - 12, y - 12], 30 * s, fill=OIL)
    if solid > 0:
        st = y - 12 - (fill_h - 12) * solid
        d.rounded_rectangle([x - w + 12, st, x + w - 12, y - 12], 30 * s, fill=SOLID)
    text_c(d, (x, y - h * 0.45), "COCONUT", font(int(32 * s), "bold"), (60, 120, 70))


def thermo(d, x, y_bot, level, col, s=1.0):
    d.rounded_rectangle([x - 34 * s, y_bot - 420 * s, x + 34 * s, y_bot], 34 * s, fill=(255, 255, 255, 60))
    d.ellipse([x - 60 * s, y_bot - 40 * s, x + 60 * s, y_bot + 80 * s], fill=col)
    d.rounded_rectangle([x - 18 * s, y_bot - 40 * s - 360 * s * level, x + 18 * s, y_bot], 18 * s, fill=col)


def s1(img, d, t, T, th):
    text_c(d, (540, 340), "Winter morning...", font(68, "bold"), WHITE)
    for i in range(12):  # cold air
        yy = 440 + ((t * 140 + i * 61) % 640)
        xx = 120 + (i * 151) % 840
        d.line([xx, yy, xx + 46, yy + 18], fill=COLD + (140,), width=5)
    bottle(d, 540, 1060, solid=ease(prog(t, 0.3, 1.2)))
    if t > 1.6:
        g = pop(prog(t, 1.6, 0.5))
        text_c(d, (850, 560), "?", font(int(130 * g) + 1, "bold"), th["accent"])


def s2(img, d, t, T, th):
    text_c(d, (540, 340), "Has it gone bad? No!", font(64, "bold"), WHITE)
    g = pop(prog(t, 0.6, 0.5))
    text_c(d, (540, 470), "Each substance has its", font(int(52 * g) + 1, "semi"), WHITE)
    text_c(d, (540, 540), "own melting point", font(int(58 * g) + 1, "bold"), th["accent"])
    # ice cube melting into a puddle at 0 °C
    k = ease(prog(t, 1.4, 1.6))
    side = 220 * (1 - 0.6 * k)
    x, yb = 400, 1060
    d.ellipse([x - 60 - 120 * k, yb - 20, x + 60 + 120 * k, yb + 25], fill=(140, 200, 255, 160))
    d.rounded_rectangle([x - side / 2, yb - side, x + side / 2, yb], 24, fill=(200, 235, 255, 220), outline=WHITE, width=4)
    thermo(d, 800, 1020, 0.2, COLD, 0.85)
    text_c(d, (800, 1150), "ice: 0 °C", font(54, "bold"), WHITE)


def s3(img, d, t, T, th):
    text_c(d, (540, 340), "Coconut oil melts at", font(64, "bold"), WHITE)
    lvl = 0.55 * ease(prog(t, 0.2, 1.0))
    thermo(d, 330, 1090, lvl, HOT)
    ymark = 1050 - 360 * 0.55
    if t > 1.1:
        d.line([(380, ymark), (480, ymark)], fill=th["accent"], width=6)
        g = pop(prog(t, 1.1, 0.5))
        text_c(d, (690, ymark), "about 24 °C", font(int(70 * g) + 1, "bold"), th["accent"])
        text_c(d, (690, ymark + 110), "(above: liquid", font(44, "semi"), WHITE)
        text_c(d, (690, ymark + 165), "below: solid)", font(44, "semi"), WHITE)


def s4(img, d, t, T, th):
    text_c(d, (540, 340), "Kitchen below 24 °C", font(64, "bold"), WHITE)
    thermo(d, 260, 1080, 0.55 - 0.3 * ease(prog(t, 0.2, 1.2)), COLD, 0.9)
    bottle(d, 680, 1080, solid=ease(prog(t, 0.6, 1.6)))
    if t > 1.8:
        g = pop(prog(t, 1.8, 0.5))
        text_c(d, (680, 520), "it freezes!", font(int(66 * g) + 1, "bold"), th["accent"])


def s5(img, d, t, T, th):
    text_c(d, (540, 340), "Warm water bath", font(66, "bold"), WHITE)
    k = ease(prog(t, 0.5, 2.0))
    bottle(d, 540, 1000, solid=1 - k)
    # bowl of warm water in front of the bottle
    d.chord([250, 840, 830, 1160], 0, 180, fill=(110, 170, 230, 200), outline=WHITE, width=5)
    for i in range(2):  # steam, either side of the bottle
        x = 330 + 420 * i
        ph = (t * 1.5 + i * 0.3) % 1
        y = 860 - 90 * ph
        d.arc([x - 20, y - 40, x + 20, y], 90, 270, fill=(255, 255, 255, int(200 * (1 - ph))), width=5)
    if t > 2.2:
        g = pop(prog(t, 2.2, 0.5))
        text_c(d, (540, 470), "liquid again", font(int(62 * g) + 1, "bold"), th["accent"])


def s6(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.5))
    bottle(d, 330, 960, solid=1.0, s=0.75)
    bottle(d, 750, 960, solid=0.0, s=0.75)
    text_c(d, (540, 760), "=", font(int(110 * g) + 1, "bold"), WHITE)
    text_c(d, (330, 1050), "solid", font(50, "bold"), WHITE)
    text_c(d, (750, 1050), "liquid", font(50, "bold"), WHITE)
    if t > 0.9:
        g2 = pop(prog(t, 0.9, 0.5))
        text_c(d, (540, 380), "Same oil,", font(int(72 * g2) + 1, "bold"), WHITE)
        text_c(d, (540, 470), "different temperature", font(int(60 * g2) + 1, "bold"), th["accent"])


SCENES = [
    dict(say="Why does coconut oil turn white and solid in winter?", draw=s1),
    dict(say="It hasn't gone bad. Every substance has its own melting point. Ice: zero degrees Celsius.",
         show="It hasn't gone bad. Every substance has its own melting point. Ice: 0 °C.", draw=s2),
    dict(say="Coconut oil melts at about twenty-four degrees Celsius.",
         show="Coconut oil melts at about 24 °C.", draw=s3),
    dict(say="A winter kitchen can be colder than that, so the oil freezes.", draw=s4),
    dict(say="Stand the bottle in warm water and it melts back into liquid.", draw=s5),
    dict(say="Solid or liquid, it's the same oil. Only the temperature changed.", draw=s6),
]

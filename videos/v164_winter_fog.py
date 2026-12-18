import math
from engine import font, text_c, ease, pop, prog

SERIES = "science"
TITLE = "Why North India wakes up inside a cloud"
WHITE, DARK = (255, 255, 255), (25, 30, 45)
NIGHT, GROUND = (25, 30, 70), (70, 110, 70)
WARM, COLD = (255, 140, 90), (120, 190, 255)
DROP = (220, 235, 255)


def house(d, x, base, w=150, h=130, col=(200, 160, 120)):
    d.rectangle([x - w / 2, base - h, x + w / 2, base], fill=col)
    d.polygon([(x - w / 2 - 15, base - h), (x, base - h - 70), (x + w / 2 + 15, base - h)], fill=(160, 70, 60))
    d.rectangle([x - 20, base - 60, x + 20, base], fill=(90, 60, 40))


def fog_layer(d, k, y0=820, y1=1120, alpha=200):
    """Bands of fog that thicken with k."""
    for i in range(7):
        y = y0 + (y1 - y0) * i / 6
        a = int(alpha * k * (0.55 + 0.45 * math.sin(i * 1.7) ** 2))
        d.rounded_rectangle([100, y - 40, 980, y + 40], 40, fill=(235, 240, 250, a))


def s1(img, d, t, T, th):
    d.rounded_rectangle([100, 300, 980, 1140], 40, fill=(150, 170, 200))
    d.rectangle([100, 1060, 980, 1140], fill=GROUND)
    for x in (260, 540, 820):
        house(d, x, 1060)
    k = ease(prog(t, 0.2, 1.6))
    for i in range(9):
        y = 420 + i * 85
        a = int(175 * k)
        d.rounded_rectangle([100, y - 50, 980, y + 50], 50, fill=(240, 243, 250, a))
    if t > 1.6:
        g = pop(prog(t, 1.6, 0.5))
        d.rounded_rectangle([190, 560, 890, 720], 40, fill=th["accent"])
        text_c(d, (540, 640), "inside a cloud?", font(int(70 * g) + 1), DARK)


def s2(img, d, t, T, th):
    d.rounded_rectangle([100, 300, 980, 1140], 40, fill=NIGHT)
    for (x, y) in ((200, 380), (380, 430), (600, 370), (800, 450), (900, 360), (300, 520), (700, 540)):
        d.ellipse([x - 6, y - 6, x + 6, y + 6], fill=WHITE)
    d.ellipse([820, 360, 900, 440], fill=(250, 240, 200))
    text_c(d, (330, 650), "clear sky", font(44, "semi"), th["soft"])
    d.rectangle([100, 1000, 980, 1140], fill=GROUND)
    k = prog(t, 0.3, 2.0)
    for i, x in enumerate((220, 400, 580, 760, 900)):
        ph = (k * 1.3 + i * 0.17) % 1.0
        y = 980 - 380 * ph
        d.line([(x, y), (x, y - 70)], fill=WARM, width=10)
        d.polygon([(x - 20, y - 60), (x + 20, y - 60), (x, y - 95)], fill=WARM)
    if t > 1.2:
        g = pop(prog(t, 1.2, 0.5))
        d.rounded_rectangle([230, 1030, 850, 1110], 30, fill=WHITE)
        text_c(d, (540, 1070), "ground cools fast", font(int(48 * g) + 1, "semi"), DARK)


def s3(img, d, t, T, th):
    d.rounded_rectangle([100, 300, 980, 1140], 40, fill=NIGHT)
    d.rectangle([100, 1000, 980, 1140], fill=GROUND)
    k = ease(prog(t, 0.2, 1.4))
    d.rectangle([100, 1000 - 260 * k, 980, 1000], fill=(*COLD, 90))
    text_c(d, (540, 880), "cold air", font(int(56 * k) + 1), WHITE)
    if t > 1.2:
        g = pop(prog(t, 1.2, 0.5))
        text_c(d, (540, 420), "light wind", font(int(56 * g) + 1), th["accent"])
        for i, x in enumerate((260, 460, 660)):
            d.line([(x, 520), (x + 120, 520)], fill=WHITE, width=6)
            d.arc([x + 100, 490, x + 160, 550], 270, 90, fill=WHITE, width=6)
        text_c(d, (540, 640), "cold air stays low", font(int(48 * g) + 1, "semi"), WHITE)


def s4(img, d, t, T, th):
    text_c(d, (540, 330), "Water vapour → droplets", font(56, "sym"), WHITE)
    # specks of dust and smoke
    specks = [(200, 520), (380, 600), (560, 500), (740, 620), (880, 520), (300, 760), (500, 820), (700, 760),
              (860, 840), (240, 940)]
    k = ease(prog(t, 0.8, 1.4))
    for (x, y) in specks:
        d.ellipse([x - 9, y - 9, x + 9, y + 9], fill=(150, 120, 90))
        r = 7 + 26 * k
        if k > 0:
            d.ellipse([x - r, y - r, x + r, y + r], outline=DROP, width=5, fill=(220, 235, 255, int(80 * k)))
            d.ellipse([x - 9, y - 9, x + 9, y + 9], fill=(150, 120, 90))
    g = pop(prog(t, 0.1, 0.5))
    d.rounded_rectangle([140, 1020, 940, 1150], 36, fill=th["accent"])
    text_c(d, (540, 1085), "dew point: vapour condenses", font(int(46 * g) + 1, "semi"), DARK)


def s5(img, d, t, T, th):
    d.rounded_rectangle([100, 300, 980, 1140], 40, fill=(150, 170, 200))
    d.rectangle([100, 1060, 980, 1140], fill=GROUND)
    for x in (260, 540, 820):
        house(d, x, 1060)
    fog_layer(d, ease(prog(t, 0.1, 1.2)), 640, 1100, 150)
    if t > 1.0:
        g = pop(prog(t, 1.0, 0.5))
        d.rounded_rectangle([170, 380, 910, 540], 40, fill=WHITE)
        text_c(d, (540, 460), "FOG = cloud at ground level", font(int(46 * g) + 1, "semi"), DARK)


def s6(img, d, t, T, th):
    items = [("Clear night", COLD), ("Light wind", WHITE), ("Moist air", DROP)]
    for i, (lab, col) in enumerate(items):
        g = pop(prog(t, 0.2 + 0.4 * i, 0.5))
        y = 400 + i * 170
        d.rounded_rectangle([170, y - 60, 910, y + 60], 40, fill=(255, 255, 255, 50), outline=col, width=6)
        text_c(d, (540, y), lab, font(int(60 * g) + 1), WHITE)
    if t > 1.6:
        g = pop(prog(t, 1.6, 0.5))
        d.rounded_rectangle([170, 920, 910, 1080], 40, fill=th["accent"])
        text_c(d, (540, 1000), "= foggy morning", font(int(64 * g) + 1), DARK)


SCENES = [
    dict(say="On many winter mornings, North India wakes up inside a cloud.", draw=s1),
    dict(say="On clear winter nights, the ground loses heat and cools fast.", draw=s2),
    dict(say="It chills the air above. With a light wind, that cold air stays low.", draw=s3),
    dict(say="Cold air holds less vapour, so it condenses into tiny droplets on dust and smoke.", draw=s4),
    dict(say="That's fog: a cloud at ground level.", draw=s5),
    dict(say="Clear night, light wind, moist air: a foggy morning.", draw=s6),
]

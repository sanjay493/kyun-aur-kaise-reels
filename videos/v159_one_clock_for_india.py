import math
from engine import font, text_c, ease, pop, prog

SERIES = "india"
TITLE = "Sunrise two hours apart, one clock for India"
WHITE, DARK = (255, 255, 255), (25, 30, 45)
NIGHT, DAWN, SUN = (20, 25, 60), (255, 170, 90), (255, 215, 80)
EARTH, LANDC = (60, 130, 210), (110, 190, 120)

# No map is drawn: India's west-east spread is shown as a simple scale, not a map.


def clock(d, cx, cy, r, ang_h=0.0, ang_m=0.0):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=WHITE, outline=DARK, width=6)
    for i in range(12):
        a = math.radians(i * 30)
        d.line([(cx + math.sin(a) * r * 0.82, cy - math.cos(a) * r * 0.82),
                (cx + math.sin(a) * r * 0.92, cy - math.cos(a) * r * 0.92)], fill=DARK, width=4)
    for ang, ln, w in ((ang_h, 0.5, 9), (ang_m, 0.75, 6)):
        a = math.radians(ang)
        d.line([(cx, cy), (cx + math.sin(a) * r * ln, cy - math.cos(a) * r * ln)], fill=DARK, width=w)
    d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=DARK)


def sun(d, cx, cy, r, col=SUN):
    for i in range(12):
        a = math.radians(i * 30)
        d.line([(cx + math.cos(a) * r * 1.25, cy + math.sin(a) * r * 1.25),
                (cx + math.cos(a) * r * 1.6, cy + math.sin(a) * r * 1.6)], fill=col, width=7)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col)


def scale(d, th, k=1.0):
    """West-east scale, about 30 degrees wide."""
    x0, x1, y = 140, 940, 700
    d.line([(x0, y), (x0 + (x1 - x0) * k, y)], fill=WHITE, width=8)
    for i in range(7):
        x = x0 + (x1 - x0) * i / 6
        if x <= x0 + (x1 - x0) * k + 1:
            d.line([(x, y - 18), (x, y + 18)], fill=WHITE, width=5)
    text_c(d, (x0, y + 70), "WEST", font(40), th["soft"])
    text_c(d, (x1, y + 70), "EAST", font(40), th["soft"])


def s1(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.5))
    # two windows: Gujarat (still dark) and Arunachal Pradesh (sunrise)
    d.rounded_rectangle([110, 330, 520, 760], 30, fill=NIGHT)
    for (x, y) in ((180, 400), (300, 450), (430, 390), (240, 560), (460, 520)):
        d.ellipse([x - 5, y - 5, x + 5, y + 5], fill=WHITE)
    d.rounded_rectangle([560, 330, 970, 760], 30, fill=(250, 150, 110))
    k = ease(prog(t, 0.3, 1.6))
    sun(d, 765, 700 - 180 * k, 50)
    d.rectangle([560, 690, 970, 760], fill=(80, 150, 90))
    d.rectangle([110, 690, 520, 760], fill=(30, 60, 40))
    text_c(d, (315, 800), "Gujarat", font(int(46 * g) + 1, "semi"), WHITE)
    text_c(d, (765, 800), "Arunachal Pradesh", font(int(42 * g) + 1, "semi"), WHITE)
    if t > 1.6:
        g2 = pop(prog(t, 1.6, 0.5))
        clock(d, 315, 1000, 95 * g2 + 1, 180, 0)
        clock(d, 765, 1000, 95 * g2 + 1, 180, 0)
        text_c(d, (540, 1000), "=", font(int(90 * g2) + 1), th["accent"])
        text_c(d, (540, 1150), "same time on both clocks", font(int(44 * g2) + 1, "semi"), th["soft"])


def s2(img, d, t, T, th):
    text_c(d, (540, 380), "India, west to east", font(66), WHITE)
    scale(d, th, ease(prog(t, 0.2, 1.4)))
    if t > 1.3:
        g = pop(prog(t, 1.3, 0.5))
        d.rounded_rectangle([290, 860, 790, 1010], 40, fill=th["accent"])
        text_c(d, (540, 935), "about 30°", font(int(80 * g) + 1, "sym"), DARK)


def s3(img, d, t, T, th):
    text_c(d, (540, 360), "Earth spins", font(70), WHITE)
    cx, cy, r = 540, 650, 190
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=EARTH)
    rot = t * 60
    for i in range(3):
        a = math.radians(rot + i * 120)
        x = cx + math.cos(a) * r * 0.55
        if math.sin(a) > -0.2:
            d.ellipse([x - 60, cy - 70 + i * 40, x + 40, cy + 10 + i * 40], fill=LANDC)
    d.arc([cx - r - 30, cy - r - 30, cx + r + 30, cy + r + 30], 200, 330, fill=th["accent"], width=8)
    if t > 0.6:
        g = pop(prog(t, 0.6, 0.5))
        text_c(d, (540, 940), "1° every 4 minutes", font(int(62 * g) + 1, "sym"), WHITE)
    if t > 1.8:
        g = pop(prog(t, 1.8, 0.5))
        text_c(d, (540, 1070), "30° × 4 min = 2 hours", font(int(60 * g) + 1, "sym"), th["accent"])


def s4(img, d, t, T, th):
    text_c(d, (540, 380), "One line near the middle", font(62), WHITE)
    scale(d, th)
    k = ease(prog(t, 0.3, 0.9))
    x = 540
    d.line([(x, 700 - 240 * k), (x, 700 + 120 * k)], fill=th["accent"], width=10)
    if t > 0.9:
        g = pop(prog(t, 0.9, 0.5))
        d.rounded_rectangle([250, 880, 830, 1120], 40, fill=WHITE)
        text_c(d, (540, 950), "82°30′ E", font(int(72 * g) + 1, "sym"), DARK)
        text_c(d, (540, 1050), "through Mirzapur, U.P.", font(int(44 * g) + 1, "semi"), (200, 90, 20))


def s5(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.5))
    clock(d, 540, 620, 200 * g + 1, 60 * (t / max(T, 1)) * 6, 360 * (t / max(T, 1)))
    if t > 0.7:
        g2 = pop(prog(t, 0.7, 0.5))
        d.rounded_rectangle([170, 880, 910, 1080], 40, fill=th["accent"])
        text_c(d, (540, 950), "Indian Standard Time", font(int(56 * g2) + 1), DARK)
        text_c(d, (540, 1025), "for the whole country", font(int(40 * g2) + 1, "semi"), DARK)


def s6(img, d, t, T, th):
    lines = [("One country", WHITE), ("two hours of sunrise", th["soft"]), ("one clock", th["accent"])]
    for i, (s, col) in enumerate(lines):
        if t > 0.1 + 0.45 * i:
            g = pop(prog(t, 0.1 + 0.45 * i, 0.45))
            text_c(d, (540, 470 + i * 190), s, font(int(76 * g) + 1), col)
    if t > 1.4:
        sun(d, 870, 1060, 40 * pop(prog(t, 1.4, 0.5)) + 1)


SCENES = [
    dict(say="The sun rises in Arunachal Pradesh two hours before Gujarat. Yet both clocks show the same time.",
         draw=s1),
    dict(say="India stretches about thirty degrees, west to east.",
         show="India stretches about 30°, west to east.", draw=s2),
    dict(say="Earth turns one degree every four minutes, so that's about two hours.",
         show="Earth turns 1° every 4 minutes, so that's about 2 hours.", draw=s3),
    dict(say="So India uses one line near the middle, through Mirzapur in Uttar Pradesh.", draw=s4),
    dict(say="Its time is the time for the whole country: Indian Standard Time.", draw=s5),
    dict(say="One country, two hours of sunrise, one clock.", draw=s6),
]

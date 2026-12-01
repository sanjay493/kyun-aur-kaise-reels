import math
from engine import font, text_c, ease, pop, prog, clamp, W

SERIES = "science"
TITLE = "Why space is silent"
WHITE, DARK = (255, 255, 255), (20, 30, 40)
GLASS = (200, 230, 255)
BELL = (250, 200, 70)
ORANGE, RED = (255, 150, 50), (255, 90, 80)


def stars(d, t):
    for i in range(40):
        x = (i * 263) % 1000 + 40
        y = 300 + (i * 157) % 880
        r = 2 + (i % 3)
        a = 120 + int(100 * (0.5 + 0.5 * math.sin(t * 3 + i)))
        d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, a))


def waves(d, cx, cy, t, n=4, strength=1.0, col=WHITE):
    for i in range(n):
        r = 60 + ((t * 120 + i * 70) % 280)
        a = int(220 * strength * (1 - (r - 60) / 280))
        if a <= 0:
            continue
        d.arc([cx - r, cy - r, cx + r, cy + r], -50, 50, fill=col + (a,), width=7)
        d.arc([cx - r, cy - r, cx + r, cy + r], 130, 230, fill=col + (a,), width=7)


def s1(img, d, t, T, th):
    stars(d, t)
    text_c(d, (540, 330), "Boom in space?", font(64, "bold"), WHITE)
    g = pop(prog(t, 0.2, 0.6))
    cx, cy = 540, 680
    # jagged comic-style blast: red outer star, orange middle, yellow core
    for col, sc in ((RED, 1.0), (ORANGE, 0.72), ((255, 225, 90), 0.45)):
        pts = []
        for k in range(28):
            a = 2 * math.pi * k / 28 + 0.1 * math.sin(k * 7)
            r = (230 if k % 2 == 0 else 120) * sc * g * (1 + 0.12 * math.sin(k * 3.3))
            pts.append((cx + math.cos(a) * r, cy + math.sin(a) * r))
        d.polygon(pts, fill=col)
    # debris
    for k in range(10):
        a = 2 * math.pi * k / 10 + 0.3
        r = 260 * g + 40 * ease(prog(t, 0.6, 1.5))
        d.rectangle([cx + math.cos(a) * r - 9, cy + math.sin(a) * r - 9,
                     cx + math.cos(a) * r + 9, cy + math.sin(a) * r + 9], fill=(170, 170, 185))
    if t > 1.2:
        g2 = pop(prog(t, 1.2, 0.5))
        text_c(d, (540, 1020), "...total silence", font(int(66 * g2) + 1, "bold"), th["accent"])


def s2(img, d, t, T, th):
    text_c(d, (540, 330), "Sound = a vibration", font(62, "bold"), WHITE)
    text_c(d, (540, 400), "passed along by particles", font(44, "semi"), th["soft"])
    # row of particles nudging each other
    for i in range(9):
        ph = t * 6 - i * 0.7
        x = 150 + i * 98 + 18 * math.sin(ph)
        d.ellipse([x - 28, 620 - 28, x + 28, 620 + 28], fill=th["accent"])
    d.line([(100, 620), (100, 620)], fill=WHITE)
    labels = [("air", 0.6), ("water", 1.0), ("solids", 1.4)]
    for j, (lab, st) in enumerate(labels):
        if t > st:
            g = pop(prog(t, st, 0.4))
            x = 230 + j * 310
            d.rounded_rectangle([x - 130, 860, x + 130, 980], 30, fill=(255, 255, 255, 35))
            text_c(d, (x, 920), lab, font(int(56 * g) + 1, "bold"), WHITE)


def bell(d, cx, cy, s=1.0, ring=0.0):
    sw = 10 * math.sin(ring) * s
    d.pieslice([cx - 70 * s + sw, cy - 70 * s, cx + 70 * s + sw, cy + 70 * s], 180, 360, fill=BELL)
    d.rectangle([cx - 70 * s + sw, cy, cx + 70 * s + sw, cy + 30 * s], fill=BELL)
    d.ellipse([cx - 14 * s + sw * 1.6, cy + 30 * s, cx + 14 * s + sw * 1.6, cy + 58 * s], fill=(200, 150, 40))


def s3(img, d, t, T, th):
    text_c(d, (540, 330), "Pump the air out", font(62, "bold"), WHITE)
    cx, cy = 540, 720
    air = 1 - ease(prog(t, 0.3, 2.2))
    # jar
    d.rounded_rectangle([cx - 230, 470, cx + 230, 960], 80, fill=GLASS + (30,), outline=GLASS, width=6)
    d.rectangle([cx - 290, 960, cx + 290, 1000], fill=(150, 150, 165))
    # air dots
    for i in range(int(30 * air)):
        x = cx - 190 + (i * 97) % 380
        y = 520 + (i * 53) % 400
        d.ellipse([x - 6, y - 6, x + 6, y + 6], fill=(255, 255, 255, 140))
    bell(d, cx, cy - 40, 1.2, t * 25)
    waves(d, cx, cy - 20, t, strength=max(0.15, air), col=th["accent"])
    # pump pipe
    d.line([(cx + 290, 980), (cx + 400, 980), (cx + 400, 1100)], fill=(150, 150, 165), width=16)
    if t > 1.2:
        text_c(d, (540, 1110), "fainter... and fainter", font(50, "bold"), th["accent"])


def s4(img, d, t, T, th):
    stars(d, t)
    text_c(d, (540, 330), "Space: nearly a vacuum", font(60, "bold"), WHITE)
    g = pop(prog(t, 0.3, 0.5))
    d.rounded_rectangle([170, 560, 910, 820], 50, outline=th["soft"], width=5)
    text_c(d, (540, 690), "no particles", font(int(76 * g) + 1, "bold"), th["accent"])
    if t > 1.0:
        g2 = pop(prog(t, 1.0, 0.5))
        text_c(d, (540, 950), "nothing to carry", font(int(54 * g2) + 1, "semi"), WHITE)
        text_c(d, (540, 1020), "the vibration", font(int(54 * g2) + 1, "semi"), WHITE)


def astronaut(d, cx, cy):
    d.rounded_rectangle([cx - 75, cy - 10, cx + 75, cy + 190], 40, fill=(235, 235, 240))
    d.ellipse([cx - 85, cy - 170, cx + 85, cy], fill=(235, 235, 240))
    d.ellipse([cx - 60, cy - 140, cx + 60, cy - 30], fill=(40, 60, 110))
    d.line([(cx + 40, cy - 160), (cx + 55, cy - 230)], fill=(200, 200, 210), width=6)
    d.ellipse([cx + 47, cy - 240, cx + 63, cy - 224], fill=RED)


def s5(img, d, t, T, th):
    stars(d, t)
    text_c(d, (540, 330), "Spacewalk chat?", font(62, "bold"), WHITE)
    astronaut(d, 270, 720)
    astronaut(d, 810, 720)
    if t > 0.5:
        g = pop(prog(t, 0.5, 0.5))
        text_c(d, (540, 520), "RADIO", font(int(64 * g) + 1, "bold"), th["accent"])
        for i in range(3):
            k = ((t * 1.2 + i * 0.33) % 1.0)
            x = 340 + 400 * k
            d.arc([x - 30, 560, x + 30, 640], -60, 60, fill=th["accent"], width=6)
    if t > 1.3:
        text_c(d, (540, 1060), "radios fitted in their suits", font(48, "semi"), th["soft"])


def s6(img, d, t, T, th):
    d.rounded_rectangle([90, 400, W - 90, 1080], 50, fill=(255, 255, 255, 30), outline=th["accent"], width=6)
    g = pop(prog(t, 0.1, 0.5))
    text_c(d, (540, 620), "No medium,", font(int(90 * g) + 1, "bold"), WHITE)
    if t > 0.6:
        g2 = pop(prog(t, 0.6, 0.5))
        text_c(d, (540, 800), "no sound.", font(int(100 * g2) + 1, "bold"), th["accent"])


SCENES = [
    dict(say="Movies show loud explosions in space. Real space would be silent. Why?", draw=s1),
    dict(say="Sound is a vibration passed along by a medium: air, water or a solid.", draw=s2),
    dict(say="Put a ringing bell in a jar and pump the air out. The sound gets fainter.", draw=s3),
    dict(say="Space is nearly a vacuum, with almost nothing to carry the vibration.", draw=s4),
    dict(say="So astronauts on a spacewalk talk through radios in their suits.", draw=s5),
    dict(say="No medium, no sound.", draw=s6),
]

import math
from engine import font, text_c, ease, pop, prog, clamp, W

SERIES = "science"
TITLE = "Why you can see your breath in winter"
WHITE, DARK = (255, 255, 255), (20, 30, 40)
SKIN, HAIR = (240, 190, 150), (35, 25, 25)
COLD, WARM = (120, 190, 255), (255, 150, 80)
VAPOUR = (255, 200, 150)


def face(d, cx, cy, s=1.0, scarf=True):
    """Side-view head facing right, mouth at about (cx + 120s, cy + 45s)."""
    d.ellipse([cx - 130 * s, cy - 140 * s, cx + 130 * s, cy + 140 * s], fill=SKIN)
    d.chord([cx - 135 * s, cy - 150 * s, cx + 135 * s, cy + 40 * s], 180, 330, fill=HAIR)
    d.ellipse([cx + 55 * s, cy - 20 * s, cx + 80 * s, cy + 8 * s], fill=(30, 30, 30))
    d.ellipse([cx + 102 * s, cy + 32 * s, cx + 132 * s, cy + 60 * s], fill=(120, 40, 50))
    if scarf:
        d.rounded_rectangle([cx - 120 * s, cy + 110 * s, cx + 110 * s, cy + 175 * s], 30 * s, fill=(220, 60, 70))
        d.rectangle([cx - 90 * s, cy + 160 * s, cx - 40 * s, cy + 280 * s], fill=(220, 60, 70))


def puff(d, x0, y0, t, n=14, col=(255, 255, 255), spread=1.0, alpha=200, speed=160):
    """Little cloud of breath drifting right from (x0, y0)."""
    for i in range(n):
        ph = ((t * 0.7 + i / n) % 1)
        x = x0 + speed * 2.6 * ph * spread
        y = y0 - 40 * ph + 30 * math.sin(i * 2.3 + t * 2) * ph
        r = 14 + 46 * ph
        a = int(alpha * (1 - ph) ** 0.8)
        d.ellipse([x - r, y - r, x + r, y + r], fill=col + (a,))


def thermo(d, x, y_bot, level, col, s=1.0):
    d.rounded_rectangle([x - 30 * s, y_bot - 360 * s, x + 30 * s, y_bot], 30 * s, fill=(255, 255, 255, 60))
    d.ellipse([x - 52 * s, y_bot - 34 * s, x + 52 * s, y_bot + 70 * s], fill=col)
    d.rounded_rectangle([x - 15 * s, y_bot - 34 * s - 300 * s * level, x + 15 * s, y_bot], 15 * s, fill=col)


def s1(img, d, t, T, th):
    # winter vs summer, side by side
    text_c(d, (540, 330), "Breath you can see?", font(66, "bold"), WHITE)
    for k, (lab, col, cold) in enumerate((("December", COLD, True), ("May", WARM, False))):
        cx = 300 + 480 * k
        d.rounded_rectangle([cx - 220, 440, cx + 220, 1150], 40, fill=col + (45,), outline=col, width=5)
        text_c(d, (cx, 500), lab, font(58, "bold"), col)
        face(d, cx - 70, 790, 0.62, scarf=cold)
        if cold:
            puff(d, cx + 5, 815, t, n=12, spread=0.45)
        else:
            sx, sy = cx + 120, 600
            d.ellipse([sx - 40, sy - 40, sx + 40, sy + 40], fill=(255, 210, 80))
    if t > 1.4:
        g = pop(prog(t, 1.4, 0.5))
        text_c(d, (780, 1030), "nothing?", font(int(52 * g) + 1, "bold"), WHITE)
        text_c(d, (300, 1030), "a cloud!", font(int(52 * g) + 1, "bold"), WHITE)


def s2(img, d, t, T, th):
    text_c(d, (540, 330), "Breath is warm and moist", font(60, "bold"), WHITE)
    face(d, 260, 760, 0.9, scarf=False)
    # invisible water vapour: faint dotted molecules
    for i in range(18):
        ph = ((t * 0.5 + i / 18) % 1)
        x = 400 + 560 * ph
        y = 800 + 120 * math.sin(i * 1.7) * ph
        r = 9
        d.ellipse([x - r, y - r, x + r, y + r], outline=VAPOUR + (int(220 * (1 - ph)),), width=3)
    if t > 0.9:
        g = pop(prog(t, 0.9, 0.5))
        text_c(d, (680, 1030), "water vapour", font(int(64 * g) + 1, "bold"), th["accent"])
        text_c(d, (680, 1110), "a gas you can't see", font(int(46 * g) + 1, "semi"), WHITE)


def s3(img, d, t, T, th):
    text_c(d, (540, 330), "It meets cold air", font(64, "bold"), WHITE)
    face(d, 230, 780, 0.8)
    # cold air streaks
    for i in range(12):
        yy = 470 + ((t * 120 + i * 57) % 660)
        xx = 470 + (i * 97) % 480
        d.line([xx, yy, xx + 46, yy + 18], fill=COLD + (150,), width=5)
    thermo(d, 900, 1080, 0.55 - 0.42 * ease(prog(t, 0.3, 1.4)), COLD, 0.9)
    if t > 1.2:
        g = pop(prog(t, 1.2, 0.5))
        text_c(d, (620, 1130), "cools fast", font(int(64 * g) + 1, "bold"), th["accent"])


def s4(img, d, t, T, th):
    text_c(d, (540, 330), "Gas to tiny droplets", font(64, "bold"), WHITE)
    text_c(d, (540, 410), "condensation", font(56, "bold"), th["accent"])
    # magnifier: vapour rings turning into filled drops
    cx, cy, R = 540, 800, 300
    d.ellipse([cx - R, cy - R, cx + R, cy + R], fill=(255, 255, 255, 30), outline=WHITE, width=8)
    d.line([(cx + R * 0.72, cy + R * 0.72), (cx + R * 1.05, cy + R * 1.05)], fill=WHITE, width=24)
    k = ease(prog(t, 0.4, 1.6))
    for i in range(16):
        a = i * 2.4
        rr = 60 + (i * 37) % 200
        x = cx + rr * math.cos(a)
        y = cy + rr * math.sin(a)
        r = 16
        if k < 0.5 or i % 3 == 0 and k < 0.8:
            d.ellipse([x - r, y - r, x + r, y + r], outline=VAPOUR, width=4)
        else:
            d.ellipse([x - r, y - r, x + r, y + r], fill=(220, 240, 255), outline=WHITE, width=2)


def s5(img, d, t, T, th):
    text_c(d, (540, 330), "Millions of droplets", font(64, "bold"), WHITE)
    face(d, 230, 800, 0.8)
    puff(d, 330, 830, t, n=26, spread=1.0, alpha=230, speed=200)
    if t > 1.0:
        g = pop(prog(t, 1.0, 0.5))
        text_c(d, (700, 1100), "= a little cloud", font(int(64 * g) + 1, "bold"), th["accent"])


def s6(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.5))
    text_c(d, (540, 340), "Warm air: stays a gas", font(int(58 * g) + 1, "bold"), WARM)
    thermo(d, 200, 760, 0.8, WARM, 0.8)
    for i in range(8):
        ph = ((t * 0.5 + i / 8) % 1)
        x = 340 + 520 * ph
        d.ellipse([x - 9, 640 - 9, x + 9, 640 + 9], outline=VAPOUR + (int(200 * (1 - ph)),), width=3)
    if t > 1.2:
        g2 = pop(prog(t, 1.2, 0.5))
        text_c(d, (540, 860), "Cold air: you see it", font(int(58 * g2) + 1, "bold"), COLD)
        thermo(d, 200, 1170, 0.15, COLD, 0.8)
        puff(d, 340, 1060, t, n=14, spread=0.75, alpha=220)


SCENES = [
    dict(say="Why can you see your breath on a cold morning, but not in May?", draw=s1),
    dict(say="Your breath is warm and moist. It carries water vapour, an invisible gas.", draw=s2),
    dict(say="It meets cold air and cools quickly.", draw=s3),
    dict(say="The vapour condenses into tiny droplets of liquid water.", draw=s4),
    dict(say="Millions of them look like a little cloud, just like fog.", draw=s5),
    dict(say="In warm air, vapour stays invisible. Cold air turns breath into a cloud.", draw=s6),
]

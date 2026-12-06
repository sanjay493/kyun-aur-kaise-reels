import math
from engine import font, text_c, ease, pop, prog, clamp, W

SERIES = "science"
TITLE = "Why do you shiver when it's cold?"
WHITE, DARK = (255, 255, 255), (20, 30, 40)
SKIN = (240, 190, 150)
COLD, HOT = (120, 190, 255), (255, 120, 70)
MUSCLE, MUSCLE2 = (215, 80, 90), (180, 55, 70)


def kid(d, x, y, shake=0.0, scarf=True):
    dx = shake
    d.ellipse([x - 90 + dx, y - 260, x + 90 + dx, y - 80], fill=SKIN)
    d.rounded_rectangle([x - 120, y - 80, x + 120, y + 200], 50, fill=(90, 120, 200))
    if scarf:
        d.rounded_rectangle([x - 100 + dx, y - 100, x + 100 + dx, y - 55], 20, fill=(230, 70, 80))
    d.ellipse([x - 45 + dx, y - 190, x - 25 + dx, y - 170], fill=DARK)
    d.ellipse([x + 25 + dx, y - 190, x + 45 + dx, y - 170], fill=DARK)
    # chattering mouth
    d.rectangle([x - 30 + dx, y - 130, x + 30 + dx, y - 115], fill=WHITE, outline=DARK, width=3)


def s1(img, d, t, T, th):
    text_c(d, (540, 330), "Cold winter morning", font(68, "bold"), WHITE)
    for i in range(14):  # falling cold breeze lines
        yy = 440 + ((t * 160 + i * 53) % 700)
        xx = 130 + (i * 137) % 820
        d.line([xx, yy, xx + 50, yy + 20], fill=COLD + (150,), width=5)
    shake = 10 * math.sin(t * 60) if t > 0.6 else 0
    kid(d, 540, 840, shake)
    for s in (-1, 1):
        if t > 0.6:
            d.arc([540 + s * 170 - 40, 700, 540 + s * 170 + 40, 780], 0, 360, fill=COLD, width=5)
    if t > 1.6:
        g = pop(prog(t, 1.6, 0.5))
        text_c(d, (540, 1160), "heating up!", font(int(70 * g) + 1, "bold"), th["accent"])


def thermo(d, x, y, level, col):
    d.rounded_rectangle([x - 40, y - 330, x + 40, y + 40], 40, fill=(255, 255, 255, 60))
    d.ellipse([x - 70, y - 20, x + 70, y + 120], fill=col)
    d.rounded_rectangle([x - 22, y - 320 * level, x + 22, y + 40], 22, fill=col)


def s2(img, d, t, T, th):
    text_c(d, (540, 330), "Your brain's target", font(66, "bold"), WHITE)
    # brain blob
    d.ellipse([140, 520, 480, 800], fill=(240, 160, 180))
    for k in range(4):
        d.arc([170 + 60 * k, 560, 290 + 60 * k, 760], 200, 340, fill=(200, 110, 140), width=6)
    k = ease(prog(t, 0.3, 1.0))
    thermo(d, 760, 880, 0.3 + 0.5 * k, HOT)
    if t > 0.9:
        g = pop(prog(t, 0.9, 0.5))
        text_c(d, (330, 980), "about", font(int(48 * g) + 1, "semi"), WHITE)
        text_c(d, (330, 1080), "37 °C", font(int(110 * g) + 1, "bold"), th["accent"])


def muscle(d, cx, cy, squeeze):
    w = 300 - 70 * squeeze
    h = 110 + 50 * squeeze
    d.line([cx - 330, cy, cx - w, cy], fill=(240, 240, 240), width=18)
    d.line([cx + w, cy, cx + 330, cy], fill=(240, 240, 240), width=18)
    d.ellipse([cx - w, cy - h, cx + w, cy + h], fill=MUSCLE)
    for k in (-0.5, 0, 0.5):
        d.line([cx - w * 0.8, cy + k * h, cx + w * 0.8, cy + k * h], fill=MUSCLE2, width=5)


def s3(img, d, t, T, th):
    text_c(d, (540, 330), "Brain to muscles:", font(66, "bold"), WHITE)
    sq = 0.5 + 0.5 * math.sin(t * 22) if t > 0.4 else 0
    muscle(d, 540, 700, sq)
    if t > 0.6:
        g = pop(prog(t, 0.6, 0.5))
        text_c(d, (540, 950), "tighten, relax,", font(int(64 * g) + 1, "bold"), th["accent"])
    if t > 1.3:
        g = pop(prog(t, 1.3, 0.5))
        text_c(d, (540, 1060), "again and again!", font(int(64 * g) + 1, "bold"), th["accent"])


def s4(img, d, t, T, th):
    text_c(d, (540, 330), "Working muscles", font(66, "bold"), WHITE)
    text_c(d, (540, 410), "use energy", font(66, "bold"), WHITE)
    sq = 0.5 + 0.5 * math.sin(t * 22)
    muscle(d, 540, 720, sq)
    # heat waves rising
    for i in range(5):
        x = 330 + 105 * i
        ph = (t * 1.2 + i * 0.23) % 1
        y = 600 - 110 * ph
        a = int(255 * (1 - ph))
        pts = [(x + 14 * math.sin(k * 0.9 + t * 6), y - k * 12) for k in range(7)]
        d.line(pts, fill=HOT + (a,), width=8)
    if t > 1.0:
        g = pop(prog(t, 1.0, 0.5))
        text_c(d, (540, 960), "much of it", font(int(56 * g) + 1, "semi"), WHITE)
        text_c(d, (540, 1060), "becomes HEAT", font(int(80 * g) + 1, "bold"), th["accent"])


def s5(img, d, t, T, th):
    d.rounded_rectangle([90, 420, W - 90, 1150], 50, fill=(255, 255, 255, 30), outline=th["accent"], width=6)
    g = pop(prog(t, 0.1, 0.5))
    text_c(d, (540, 560), "A shiver is your", font(int(66 * g) + 1, "bold"), WHITE)
    text_c(d, (540, 660), "built-in heater.", font(int(70 * g) + 1, "bold"), th["accent"])
    if t > 1.0:
        g2 = pop(prog(t, 1.0, 0.5))
        # sweater icon
        cx, cy = 540, 860
        d.polygon([(cx - 150, cy - 90), (cx - 60, cy - 120), (cx + 60, cy - 120), (cx + 150, cy - 90),
                   (cx + 210, cy + 40), (cx + 140, cy + 70), (cx + 110, cy + 10), (cx + 110, cy + 150),
                   (cx - 110, cy + 150), (cx - 110, cy + 10), (cx - 140, cy + 70), (cx - 210, cy + 40)],
                  fill=(230, 70, 80))
        text_c(d, (540, 1090), "Help it: wrap up warm", font(int(54 * g2) + 1, "bold"), WHITE)


SCENES = [
    dict(say="Stepped out on a cold winter morning and started shaking? Your body isn't failing. It's heating up.", draw=s1),
    dict(say="Your brain tries to keep you near thirty-seven degrees Celsius.",
         show="Your brain tries to keep you near 37 °C.", draw=s2),
    dict(say="When it senses cold, it tells your muscles to tighten and relax, again and again, very fast.", draw=s3),
    dict(say="Working muscles use energy, and much of it comes out as heat. That's shivering.", draw=s4),
    dict(say="A shiver is your built-in heater. Help it out: wrap up warm.", draw=s5),
]

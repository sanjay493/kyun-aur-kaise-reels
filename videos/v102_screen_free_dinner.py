import math
from engine import font, text_c, ease, pop, prog, clamp, W

SERIES = "family"
TITLE = "Phones at the dinner table? Make it a screen-free zone"
WHITE, DARK = (255, 255, 255), (40, 30, 30)
TABLE, TABLE_EDGE = (150, 95, 60), (110, 65, 40)
PHONE, GLOW = (30, 35, 50), (140, 200, 255)
SKINS = [(235, 185, 145), (205, 150, 110), (225, 170, 130), (240, 195, 160)]
HAIRS = [(40, 28, 25), (60, 40, 30), (200, 200, 205), (30, 22, 20)]
NAMES = ["Papa", "Mummy", "Dadi", "You"]


def head(d, cx, cy, i, r=62, look_down=False, smile=False):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=SKINS[i])
    d.chord([cx - r - 2, cy - r - 6, cx + r + 2, cy + r * 0.4], 180, 360, fill=HAIRS[i])
    ey = cy + (14 if look_down else 4)
    for ex in (-22, 22):
        if look_down:
            d.line([(cx + ex - 9, ey), (cx + ex + 9, ey)], fill=DARK, width=5)
        else:
            d.ellipse([cx + ex - 7, ey - 7, cx + ex + 7, ey + 7], fill=DARK)
    if smile:
        d.arc([cx - 24, cy + 10, cx + 24, cy + 44], 20, 160, fill=DARK, width=5)
    else:
        d.line([(cx - 14, cy + 34), (cx + 14, cy + 34)], fill=DARK, width=4)


def table(d, y=820):
    d.rounded_rectangle([110, y, 970, y + 150], 30, fill=TABLE, outline=TABLE_EDGE, width=6)


def plates(d, y=860, food=True):
    for x in (260, 450, 640, 830):
        d.ellipse([x - 70, y - 30, x + 70, y + 30], fill=WHITE, outline=(210, 210, 215), width=3)
        if food:
            d.ellipse([x - 50, y - 18, x - 6, y + 14], fill=(235, 175, 60))   # dal
            d.ellipse([x + 4, y - 20, x + 52, y + 16], fill=(225, 190, 130))  # roti


def phone(d, cx, cy, s=1.0):
    d.rounded_rectangle([cx - 30 * s, cy - 50 * s, cx + 30 * s, cy + 50 * s], int(10 * s), fill=PHONE, outline=GLOW, width=3)
    d.rounded_rectangle([cx - 22 * s, cy - 40 * s, cx + 22 * s, cy + 40 * s], int(6 * s), fill=GLOW)


def s1(img, d, t, T, th):
    text_c(d, (540, 330), "Dinner time...", font(66, "bold"), WHITE)
    for i, x in enumerate((260, 450, 640, 830)):
        head(d, x, 690, i, look_down=True)
    table(d)
    plates(d)
    k = pop(prog(t, 0.5, 0.6))
    if k > 0:
        for x in (260, 450, 640, 830):
            phone(d, x, 780, 0.9 * k)
    if t > 1.4:
        g = pop(prog(t, 1.4, 0.5))
        text_c(d, (540, 1110), "or phone time?", font(int(70 * g) + 1, "bold"), th["accent"])


def s2(img, d, t, T, th):
    text_c(d, (540, 330), "Paediatricians suggest", font(58, "bold"), th["soft"])
    g = pop(prog(t, 0.2, 0.5))
    text_c(d, (540, 430), "screen-free zones", font(int(80 * g) + 1, "bold"), th["accent"])
    table(d, 700)
    plates(d, 740)
    if t > 1.0:
        g2 = pop(prog(t, 1.0, 0.5))
        r = 70 * g2
        d.ellipse([540 - r, 600 - r, 540 + r, 600 + r], fill=(230, 80, 80))
        phone(d, 540, 600, 0.8 * g2)
        d.line([(540 - r * 0.7, 600 - r * 0.7), (540 + r * 0.7, 600 + r * 0.7)], fill=WHITE, width=10)
    text_c(d, (540, 960), "like the dinner table", font(54, "bold"), WHITE)
    text_c(d, (540, 1080), "American Academy of Pediatrics", font(38, "semi"), th["soft"])


def s3(img, d, t, T, th):
    text_c(d, (540, 330), "Why?", font(72, "bold"), th["accent"])
    head(d, 330, 680, 1, r=110, smile=True)
    head(d, 750, 680, 3, r=110, smile=True)
    if t > 0.6:
        g = pop(prog(t, 0.6, 0.5))
        d.rounded_rectangle([420, 470, 660, 560], 40, fill=WHITE)
        text_c(d, (540, 515), "...and then?", font(int(36 * g) + 1, "bold"), DARK)
    if t > 1.0:
        g = pop(prog(t, 1.0, 0.5))
        text_c(d, (540, 940), "stronger face-to-face", font(int(60 * g) + 1, "bold"), WHITE)
        text_c(d, (540, 1030), "family connections", font(int(60 * g) + 1, "bold"), WHITE)


def s4(img, d, t, T, th):
    text_c(d, (540, 330), "A plan for everyone", font(62, "bold"), WHITE)
    for i, x in enumerate((210, 430, 650, 870)):
        st = 0.2 + i * 0.3
        if t > st:
            g = pop(prog(t, st, 0.4))
            head(d, x, 600, i, r=int(70 * g) + 1, smile=True)
            text_c(d, (x, 720), NAMES[i], font(int(42 * g) + 1, "bold"), WHITE)
    if t > 1.6:
        g = pop(prog(t, 1.6, 0.5))
        text_c(d, (540, 900), "parents included", font(int(64 * g) + 1, "bold"), th["accent"])
        text_c(d, (540, 1010), "adults are role models too", font(int(48 * g) + 1, "semi"), th["soft"])


def s5(img, d, t, T, th):
    text_c(d, (540, 330), "Try it tonight", font(66, "bold"), WHITE)
    # basket
    d.rounded_rectangle([380, 560, 700, 700], 30, fill=(200, 150, 80), outline=(150, 100, 50), width=6)
    for k in range(5):
        d.line([(400 + k * 70, 570), (400 + k * 70, 690)], fill=(160, 110, 55), width=4)
    for i in range(4):
        st = 0.2 + i * 0.3
        k = ease(prog(t, st, 0.5))
        y = 420 + 180 * k
        if k < 1:
            phone(d, 430 + i * 75, y, 0.7)
    for i, x in enumerate((260, 450, 640, 830)):
        head(d, x, 820, i, r=55, smile=t > 1.6)
    table(d, 900)
    plates(d, 940)
    if t > 1.6:
        g = pop(prog(t, 1.6, 0.4))
        text_c(d, (540, 1120), "dal, roti and your day", font(int(52 * g) + 1, "bold"), th["accent"])


def s6(img, d, t, T, th):
    d.rounded_rectangle([90, 400, W - 90, 1100], 50, fill=(255, 255, 255, 30), outline=th["accent"], width=6)
    g = pop(prog(t, 0.1, 0.5))
    text_c(d, (540, 620), "Phones down.", font(int(96 * g) + 1, "bold"), WHITE)
    if t > 0.6:
        g2 = pop(prog(t, 0.6, 0.5))
        text_c(d, (540, 820), "Faces up.", font(int(110 * g2) + 1, "bold"), th["accent"])


SCENES = [
    dict(say="Everyone at the dinner table, and everyone on their phone. Sound familiar?", draw=s1),
    dict(say="Doctors at the American Academy of Pediatrics suggest screen-free zones, like the dinner table.",
         draw=s2),
    dict(say="Why? To strengthen face-to-face family connections.", draw=s3),
    dict(say="And the plan is for everyone, parents included. Adults are role models too.", draw=s4),
    dict(say="Try it tonight: phones in a basket, then talk about your day over dal and roti.", draw=s5),
    dict(say="Phones down. Faces up.", draw=s6),
]

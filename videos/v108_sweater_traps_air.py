import math
from engine import font, text_c, ease, pop, prog, clamp, W

SERIES = "science"
TITLE = "Does your sweater make heat?"
WHITE, DARK = (255, 255, 255), (20, 30, 40)
WOOL, WOOL2 = (200, 70, 80), (165, 50, 65)
HEAT, COLD = (255, 130, 70), (140, 200, 255)
RED, GREEN = (255, 95, 95), (90, 210, 120)


def sweater(d, cx, cy, s=1.0, col=WOOL, col2=WOOL2):
    # body
    d.rounded_rectangle([cx - 170 * s, cy - 150 * s, cx + 170 * s, cy + 200 * s], int(30 * s) + 1, fill=col)
    # sleeves
    d.polygon([(cx - 170 * s, cy - 150 * s), (cx - 290 * s, cy + 120 * s), (cx - 220 * s, cy + 150 * s),
               (cx - 170 * s, cy + 20 * s)], fill=col)
    d.polygon([(cx + 170 * s, cy - 150 * s), (cx + 290 * s, cy + 120 * s), (cx + 220 * s, cy + 150 * s),
               (cx + 170 * s, cy + 20 * s)], fill=col)
    # neck and ribbing
    d.ellipse([cx - 70 * s, cy - 185 * s, cx + 70 * s, cy - 115 * s], fill=col2)
    d.ellipse([cx - 50 * s, cy - 170 * s, cx + 50 * s, cy - 130 * s], fill=(30, 50, 45))
    d.rectangle([cx - 170 * s, cy + 165 * s, cx + 170 * s, cy + 200 * s], fill=col2)
    # knit pattern
    for row in range(4):
        y = cy - 60 * s + row * 55 * s
        for k in range(5):
            x = cx - 120 * s + k * 60 * s
            d.line([(x - 15 * s, y - 12 * s), (x, y + 10 * s), (x + 15 * s, y - 12 * s)], fill=col2,
                   width=max(2, int(6 * s)))


def s1(img, d, t, T, th):
    sweater(d, 540, 640, pop(prog(t, 0.1, 0.6)) or 0.01)
    if t > 0.9:
        g = pop(prog(t, 0.9, 0.5))
        text_c(d, (540, 330), "Does it make heat?", font(int(70 * g) + 1, "bold"), WHITE)
    if t > 1.7:
        g = pop(prog(t, 1.7, 0.4))
        r = 70 * g
        d.ellipse([820 - r, 520 - r, 820 + r, 520 + r], fill=RED)
        text_c(d, (820, 520), "✗", font(int(80 * g) + 1, "sym"), WHITE)
        text_c(d, (540, 1000), "It can't.", font(int(80 * g) + 1, "bold"), th["accent"])


def person(d, cx, cy, s=1.0, col=(255, 200, 160)):
    d.ellipse([cx - 60 * s, cy - 230 * s, cx + 60 * s, cy - 110 * s], fill=col)
    d.rounded_rectangle([cx - 90 * s, cy - 100 * s, cx + 90 * s, cy + 150 * s], int(40 * s), fill=col)


def s2(img, d, t, T, th):
    text_c(d, (540, 320), "Your body makes the heat", font(58, "bold"), WHITE)
    person(d, 540, 720)
    # warm core glow
    pulse = 0.5 + 0.5 * math.sin(t * 4)
    r = 60 + 10 * pulse
    d.ellipse([540 - r, 690 - r, 540 + r, 690 + r], fill=HEAT)
    # heat arrows flowing out
    k = ease(prog(t, 0.6, 1.2))
    for ang in (-150, -30, 0, 180, 150, 30):
        a = math.radians(ang)
        x0, y0 = 540 + math.cos(a) * 130, 690 + math.sin(a) * 130
        x1, y1 = 540 + math.cos(a) * (130 + 170 * k), 690 + math.sin(a) * (130 + 170 * k)
        if k > 0.05:
            d.line([(x0, y0), (x1, y1)], fill=HEAT, width=10)
            d.ellipse([x1 - 12, y1 - 12, x1 + 12, y1 + 12], fill=HEAT)
    text_c(d, (170, 480), "cold air", font(42, "semi"), COLD)
    text_c(d, (910, 480), "cold air", font(42, "semi"), COLD)
    if t > 1.6:
        g = pop(prog(t, 1.6, 0.5))
        text_c(d, (540, 1060), "Heat flows out into the cold", font(int(50 * g) + 1, "bold"), th["accent"])


def s3(img, d, t, T, th):
    text_c(d, (540, 320), "Wool traps AIR", font(70, "bold"), th["accent"])
    text_c(d, (540, 400), "in its tiny gaps", font(48, "semi"), th["soft"])
    # zoomed fibres circle
    d.ellipse([190, 470, 890, 1170], fill=(40, 30, 50), outline=WHITE, width=6)
    for i in range(7):
        y = 560 + i * 85
        pts = [(230 + j * 30, y + 25 * math.sin(j * 0.8 + i)) for j in range(22)]
        pts = [(x, yy) for x, yy in pts if (x - 540) ** 2 + (yy - 820) ** 2 < 330 ** 2]
        if len(pts) > 1:
            d.line(pts, fill=WOOL, width=14)
    n = int(14 * clamp(prog(t, 0.5, 1.5)))
    for k in range(n):
        x = 300 + (k * 137) % 480
        y = 600 + (k * 89) % 440
        bob = 6 * math.sin(t * 3 + k)
        d.ellipse([x - 22, y - 22 + bob, x + 22, y + 22 + bob], fill=(200, 230, 255), outline=WHITE, width=3)


def s4(img, d, t, T, th):
    text_c(d, (540, 320), "Air = poor conductor", font(64, "bold"), WHITE)
    text_c(d, (540, 400), "of heat", font(52, "semi"), th["soft"])
    # body | air layer | cold
    d.rounded_rectangle([100, 520, 360, 960], 30, fill=HEAT)
    text_c(d, (230, 740), "BODY", font(48, "bold"), DARK)
    d.rounded_rectangle([390, 520, 690, 960], 30, fill=(200, 230, 255, 70), outline=WHITE, width=4)
    text_c(d, (540, 740), "AIR", font(56, "bold"), WHITE)
    d.rounded_rectangle([720, 520, 980, 960], 30, fill=(60, 110, 170))
    text_c(d, (850, 740), "COLD", font(48, "bold"), COLD)
    # slow-moving heat dot
    k = (t * 0.25) % 1.0
    x = 360 + 360 * k
    d.ellipse([x - 20, 620 - 20, x + 20, 620 + 20], fill=HEAT)
    if t > 1.2:
        g = pop(prog(t, 1.2, 0.5))
        text_c(d, (540, 1060), "Body heat escapes SLOWLY", font(int(54 * g) + 1, "bold"), th["accent"])


def s5(img, d, t, T, th):
    text_c(d, (540, 320), "Two thin blankets", font(66, "bold"), WHITE)
    g = pop(prog(t, 0.2, 0.5))
    if g > 0:
        d.rounded_rectangle([140, 520, 940, 600], 30, fill=(90, 140, 220))
    k = ease(prog(t, 0.5, 0.8))
    gap = 170 * k
    if k > 0:
        d.rounded_rectangle([140, 600 + gap, 940, 680 + gap], 30, fill=(240, 170, 60))
    if k > 0.6:
        for i in range(6):
            x = 220 + i * 128
            bob = 6 * math.sin(t * 3 + i)
            d.ellipse([x - 24, 685 + bob - 24, x + 24, 685 + bob + 24], fill=(200, 230, 255),
                      outline=WHITE, width=3)
        text_c(d, (540, 455), "trapped air between", font(48, "semi"), th["soft"])
    if t > 1.6:
        g2 = pop(prog(t, 1.6, 0.5))
        text_c(d, (540, 1010), "keeps you warm", font(int(64 * g2) + 1, "bold"), th["accent"])


def s6(img, d, t, T, th):
    d.rounded_rectangle([90, 420, W - 90, 1080], 50, fill=(255, 255, 255, 30), outline=th["accent"], width=6)
    g = pop(prog(t, 0.1, 0.5))
    text_c(d, (540, 580), "A sweater doesn't", font(int(62 * g) + 1, "bold"), WHITE)
    text_c(d, (540, 670), "make you warm.", font(int(62 * g) + 1, "bold"), WHITE)
    if t > 0.9:
        g2 = pop(prog(t, 0.9, 0.5))
        text_c(d, (540, 820), "It keeps", font(int(62 * g2) + 1, "bold"), WHITE)
        text_c(d, (540, 930), "YOUR warmth in", font(int(78 * g2) + 1, "bold"), th["accent"])


SCENES = [
    dict(say="Does your sweater make heat? It can't.", draw=s1),
    dict(say="Your body makes it. In winter, that heat flows out into the cold air.", draw=s2),
    dict(say="Woollen fabric traps air in its tiny gaps.", draw=s3),
    dict(say="Air is a poor conductor of heat, so body heat escapes slowly.", draw=s4),
    dict(say="Same trick with two thin blankets: the air trapped between them keeps you warm.", draw=s5),
    dict(say="A sweater doesn't make you warm. It keeps your own warmth in.", draw=s6),
]

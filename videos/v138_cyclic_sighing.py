import math
from engine import font, text_c, ease, pop, prog, clamp, W

SERIES = "teen"
TITLE = "Nervous before a test? Try the double-inhale sigh"
WHITE, DARK = (255, 255, 255), (20, 30, 40)
AIR = (140, 210, 255)
CALM = (120, 220, 170)
RED = (255, 100, 110)


def lungs(d, cx, cy, fill):
    """Two lung shapes; fill 0..1 controls size and colour level."""
    s = 0.7 + 0.35 * fill
    for sgn in (-1, 1):
        x = cx + sgn * 120
        d.ellipse([x - 95 * s, cy - 170 * s, x + 95 * s, cy + 170 * s], fill=(255, 150, 170), outline=WHITE, width=5)
        h = 340 * s * fill
        if h > 4:
            d.ellipse([x - 70 * s, cy + 150 * s - h, x + 70 * s, cy + 150 * s], fill=AIR + (150,))
    d.line([(cx, cy - 260), (cx, cy - 150)], fill=WHITE, width=14)


def heart(d, cx, cy, r, col):
    d.ellipse([cx - r, cy - r, cx + 0.1 * r, cy + 0.6 * r], fill=col)
    d.ellipse([cx - 0.1 * r, cy - r, cx + r, cy + 0.6 * r], fill=col)
    d.polygon([(cx - 0.97 * r, cy), (cx + 0.97 * r, cy), (cx, cy + 1.3 * r)], fill=col)


def s1(img, d, t, T, th):
    text_c(d, (540, 330), "Exam in 5 minutes…", font(62, "bold"), WHITE)
    beat = 1 + 0.15 * abs(math.sin(t * 9))
    heart(d, 540, 640, 150 * beat, RED)
    if t > 1.2:
        g = pop(prog(t, 1.2, 0.5))
        text_c(d, (540, 1000), "Try one long sigh", font(int(70 * g) + 1, "bold"), th["accent"])


def s2(img, d, t, T, th):
    text_c(d, (540, 320), "1. In through the nose", font(58, "bold"), WHITE)
    k1 = ease(prog(t, 0.2, 1.2)) * 0.75
    k2 = ease(prog(t, 1.6, 0.6)) * 0.25
    lungs(d, 540, 760, k1 + k2)
    if t > 1.6:
        g = pop(prog(t, 1.6, 0.5))
        text_c(d, (540, 1110), "2. one more short sniff", font(int(54 * g) + 1, "bold"), th["accent"])


def s3(img, d, t, T, th):
    text_c(d, (540, 320), "3. Slowly out of the mouth", font(56, "bold"), WHITE)
    k = 1 - ease(prog(t, 0.2, 2.4))
    lungs(d, 540, 760, k)
    # exhale stream
    n = int(6 * (1 - k))
    for i in range(n):
        x = 580 + i * 65
        d.arc([x, 470, x + 60, 530], 180, 360, fill=AIR, width=7)
    text_c(d, (540, 1110), "long and full", font(52, "semi"), th["soft"])


def s4(img, d, t, T, th):
    text_c(d, (540, 320), "2023 Stanford study", font(62, "bold"), WHITE)
    g = pop(prog(t, 0.2, 0.5))
    text_c(d, (540, 470), "5 min a day", font(int(80 * g) + 1, "bold"), th["accent"])
    # 28 day calendar dots
    n = int(28 * ease(prog(t, 0.6, 1.4)))
    for i in range(n):
        c, r = i % 7, i // 7
        x, y = 300 + c * 80, 640 + r * 90
        d.ellipse([x - 28, y - 28, x + 28, y + 28], fill=CALM)
    text_c(d, (540, 1060), "for 1 month", font(56, "bold"), WHITE)


def bar(d, x, h, col, lab):
    d.rounded_rectangle([x - 90, 1000 - h, x + 90, 1000], 18, fill=col)
    text_c(d, (x, 1060), lab, font(42, "bold"), WHITE)


def s5(img, d, t, T, th):
    text_c(d, (540, 320), "Mood went up more", font(60, "bold"), WHITE)
    text_c(d, (540, 400), "than with meditation", font(48, "semi"), th["soft"])
    k = ease(prog(t, 0.3, 1.2))
    bar(d, 360, 230 * k, (170, 160, 230), "meditation")
    bar(d, 720, 380 * k, CALM, "sighing")
    if t > 1.6:
        g = pop(prog(t, 1.6, 0.5))
        text_c(d, (540, 1160), "and breathing slowed", font(int(54 * g) + 1, "bold"), th["accent"])
    text_c(d, (540, 470), "(illustration, not to scale)", font(30, "reg"), th["soft"])


def s6(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.5))
    text_c(d, (540, 360), "Two in,", font(int(84 * g) + 1, "bold"), AIR)
    text_c(d, (540, 470), "one long out", font(int(84 * g) + 1, "bold"), CALM)
    if t > 0.9:
        g2 = pop(prog(t, 0.9, 0.5))
        r = 160 * g2
        d.ellipse([540 - r, 800 - r, 540 + r, 800 + r], fill=th["accent"], outline=WHITE, width=8)
        text_c(d, (540, 800), "calm", font(int(70 * g2) + 1, "bold"), WHITE)
        text_c(d, (540, 1080), "your built-in calm button", font(int(52 * g2) + 1, "bold"), WHITE)


SCENES = [
    dict(say="Heart racing before a test? Try a breath that ends in a sigh.", draw=s1),
    dict(say="Breathe in through your nose. Then sneak in one more short sniff.", draw=s2),
    dict(say="Now breathe out slowly through your mouth.", draw=s3),
    dict(say="In a small twenty twenty-three Stanford study, adults did this daily for a month.",
         show="In a small 2023 Stanford study, adults did this daily for a month.", draw=s4),
    dict(say="Their mood lifted more than with meditation, and their breathing slowed.", draw=s5),
    dict(say="Two breaths in, one long breath out. Your built-in calm button.", draw=s6),
]

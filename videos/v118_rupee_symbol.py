import math
from engine import font, text_c, ease, pop, prog, clamp, W

SERIES = "money"
TITLE = "Where did the ₹ sign come from?"
WHITE, DARK = (255, 255, 255), (20, 30, 40)
SAFFRON, GREEN, NAVY = (255, 153, 51), (19, 136, 8), (30, 50, 140)


def s1(img, d, t, T, th):
    text_c(d, (540, 330), "Before 2010", font(80, "bold"), th["accent"])
    # price tags with no symbol of its own
    for i, (x, y, s) in enumerate(((300, 600, "Rs. 50"), (760, 680, "Rs. 120"), (420, 900, "Rs. 10"))):
        st = 0.3 + 0.35 * i
        if t > st:
            g = pop(prog(t, st, 0.5))
            d.rounded_rectangle([x - 170, y - 70, x + 170, y + 70], 25, fill=(245, 235, 200))
            d.ellipse([x - 150, y - 15, x - 120, y + 15], fill=th["bg1"])
            text_c(d, (x + 20, y), s, font(int(64 * g) + 1, "bold"), DARK)
    if t > 1.7:
        g = pop(prog(t, 1.7, 0.5))
        text_c(d, (540, 1100), "no symbol of its own", font(int(58 * g) + 1, "bold"), WHITE)


def s2(img, d, t, T, th):
    text_c(d, (540, 330), "Open contest", font(70, "bold"), WHITE)
    # pile of entry sheets
    n = int(clamp(t / 1.6) * 24)
    for i in range(n):
        x = 220 + (i * 97) % 640
        y = 520 + (i * 61) % 420
        a = (i * 37) % 20 - 10
        d.rounded_rectangle([x, y, x + 140, y + 180], 12, fill=(250, 250, 245), outline=(180, 180, 180), width=3)
        d.line([x + 25, y + 50 + a, x + 115, y + 50], fill=(170, 170, 180), width=6)
        d.line([x + 25, y + 90, x + 100, y + 90 - a], fill=(170, 170, 180), width=6)
    if t > 1.2:
        g = pop(prog(t, 1.2, 0.5))
        d.rounded_rectangle([200, 1030, 880, 1150], 40, fill=th["bg2"])
        text_c(d, (540, 1090), "thousands of designs", font(int(56 * g) + 1, "bold"), th["accent"])


def s3(img, d, t, T, th):
    text_c(d, (540, 330), "The winner", font(70, "bold"), WHITE)
    # trophy
    g = pop(prog(t, 0.1, 0.6))
    cx, cy = 540, 640
    s = g
    d.pieslice([cx - 150 * s, cy - 160 * s, cx + 150 * s, cy + 140 * s], 0, 180, fill=th["accent"])
    d.rectangle([cx - 150 * s, cy - 160 * s, cx + 150 * s, cy - 10 * s], fill=th["accent"])
    d.rectangle([cx - 25 * s, cy + 130 * s, cx + 25 * s, cy + 210 * s], fill=th["accent"])
    d.rounded_rectangle([cx - 110 * s, cy + 200 * s, cx + 110 * s, cy + 250 * s], 10, fill=th["accent"])
    if t > 0.8:
        g2 = pop(prog(t, 0.8, 0.5))
        text_c(d, (540, 1000), "Udaya Kumar", font(int(80 * g2) + 1, "bold"), WHITE)
        text_c(d, (540, 1100), "design postgraduate, IIT Bombay", font(int(46 * g2) + 1, "semi"), th["soft"])


def s4(img, d, t, T, th):
    text_c(d, (540, 330), "Two scripts, one sign", font(66, "bold"), WHITE)
    g = pop(prog(t, 0.1, 0.5))
    text_c(d, (250, 640), "र", font(int(230 * g) + 1, "bold"), WHITE)
    text_c(d, (250, 820), "Devanagari ra", font(40, "semi"), th["soft"])
    text_c(d, (540, 640), "+", font(110, "bold"), th["accent"])
    if t > 0.8:
        g2 = pop(prog(t, 0.8, 0.5))
        text_c(d, (830, 640), "R", font(int(230 * g2) + 1, "bold"), WHITE)
        text_c(d, (830, 820), "Roman R", font(40, "semi"), th["soft"])
    if t > 1.6:
        g3 = pop(prog(t, 1.6, 0.5))
        text_c(d, (540, 1040), "₹", font(int(230 * g3) + 1, "bold"), th["accent"])


def s5(img, d, t, T, th):
    text_c(d, (540, 330), "The two lines on top", font(66, "bold"), WHITE)
    text_c(d, (540, 680), "₹", font(400, "bold"), WHITE)
    if t > 0.5:
        k = ease(prog(t, 0.5, 0.5))
        d.rounded_rectangle([300, 520, 300 + 480 * k, 640], 20, outline=th["accent"], width=7)
    if t > 1.2:
        g = pop(prog(t, 1.2, 0.5))
        # mini tiranga
        x0, y0 = 210, 960
        d.rectangle([x0, y0, x0 + 210, y0 + 46], fill=SAFFRON)
        d.rectangle([x0, y0 + 46, x0 + 210, y0 + 92], fill=WHITE)
        d.rectangle([x0, y0 + 92, x0 + 210, y0 + 138], fill=GREEN)
        d.ellipse([x0 + 88, y0 + 52, x0 + 122, y0 + 86], outline=NAVY, width=4)
        text_c(d, (315, 1180), "national flag", font(int(44 * g) + 1, "bold"), th["accent"])
    if t > 2.0:
        g = pop(prog(t, 2.0, 0.5))
        text_c(d, (780, 1030), "=", font(int(200 * g) + 1, "bold"), WHITE)
        text_c(d, (780, 1180), "equals sign", font(int(44 * g) + 1, "bold"), th["accent"])


def s6(img, d, t, T, th):
    d.rounded_rectangle([90, 420, W - 90, 1150], 50, fill=(255, 255, 255, 30), outline=th["accent"], width=6)
    g = pop(prog(t, 0.1, 0.5))
    text_c(d, (540, 560), "Adopted 15 July 2010", font(int(56 * g) + 1, "bold"), th["soft"])
    if t > 0.9:
        g2 = pop(prog(t, 0.9, 0.5))
        text_c(d, (540, 760), "Every ₹ you write", font(int(70 * g2) + 1, "bold"), WHITE)
        text_c(d, (540, 870), "carries a tiny flag.", font(int(70 * g2) + 1, "bold"), th["accent"])


SCENES = [
    dict(say="Before twenty ten, the Indian rupee had no symbol of its own.",
         show="Before 2010, the Indian rupee had no symbol of its own.", draw=s1),
    dict(say="The Finance Ministry held an open contest. Thousands of designs came in.", draw=s2),
    dict(say="The winner: Udaya Kumar, a design postgraduate from I.I.T. Bombay.",
         show="The winner: Udaya Kumar, a design postgraduate from IIT Bombay.", draw=s3),
    dict(say="It blends Devanagari ra with the Roman capital R.", draw=s4),
    dict(say="The two lines on top: the national flag, and an equals sign.", draw=s5),
    dict(say="Adopted on fifteenth July, twenty ten. Every rupee sign you write carries a tiny flag.",
         show="Adopted on 15 July 2010. Every ₹ sign you write carries a tiny flag.", draw=s6),
]

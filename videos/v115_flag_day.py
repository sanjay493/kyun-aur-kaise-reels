import math
from engine import font, text_c, ease, pop, prog, clamp, W

SERIES = "india"
TITLE = "Why you get a tiny flag on 7 December"
WHITE, DARK = (255, 255, 255), (20, 30, 40)
RED, NAVY, SKY = (220, 50, 60), (30, 50, 140), (110, 180, 240)
SHIRT = (235, 235, 225)
GOLD = (255, 200, 80)


def mini_flag(d, x, y, col, s=1.0, wave=0.0):
    # pin + small waving paper flag
    d.line([x, y, x, y + 150 * s], fill=(200, 200, 210), width=max(3, int(6 * s)))
    d.ellipse([x - 9 * s, y - 9 * s, x + 9 * s, y + 9 * s], fill=GOLD)
    w, h = 120 * s, 80 * s
    pts = []
    for k in range(9):
        u = k / 8
        pts.append((x + w * u, y + 6 * s + 8 * s * math.sin(wave + u * 3)))
    for k in range(8, -1, -1):
        u = k / 8
        pts.append((x + w * u, y + 6 * s + h + 8 * s * math.sin(wave + u * 3)))
    d.polygon(pts, fill=col)


def s1(img, d, t, T, th):
    text_c(d, (540, 330), "7 December", font(90, "bold"), th["accent"])
    # shirt front with pocket
    d.rounded_rectangle([250, 480, 830, 1180], 60, fill=SHIRT)
    d.polygon([(450, 480), (540, 600), (630, 480)], fill=th["bg1"])
    d.rectangle([600, 720, 760, 870], outline=(190, 190, 180), width=6)
    k = ease(prog(t, 0.4, 0.8))
    mini_flag(d, 640, 1100 - 420 * k, RED, 0.9, t * 4)
    if t > 1.6:
        g = pop(prog(t, 1.6, 0.5))
        text_c(d, (380, 800), "Why?", font(int(90 * g) + 1, "bold"), th["accent"])


def s2(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.5))
    text_c(d, (540, 380), "ARMED FORCES", font(int(84 * g) + 1, "bold"), WHITE)
    text_c(d, (540, 480), "FLAG DAY", font(int(110 * g) + 1, "bold"), th["accent"])
    if t > 0.9:
        g2 = pop(prog(t, 0.9, 0.5))
        d.rounded_rectangle([290, 640, 790, 900], 40, fill=(255, 255, 255, 35), outline=th["accent"], width=5)
        text_c(d, (540, 715), "every year since", font(int(48 * g2) + 1, "semi"), WHITE)
        text_c(d, (540, 820), "1949", font(int(110 * g2) + 1, "bold"), th["accent"])
    for i, col in enumerate((RED, NAVY, SKY)):
        mini_flag(d, 300 + 200 * i, 990, col, 0.75, t * 4 + i)


def s3(img, d, t, T, th):
    text_c(d, (540, 330), "Three services", font(72, "bold"), WHITE)
    for i, col in enumerate((RED, NAVY, SKY)):
        st = 0.2 + 0.4 * i
        if t > st:
            g = pop(prog(t, st, 0.5))
            mini_flag(d, 175 + 290 * i, 520, col, 1.6 * g + 0.01, t * 4 + i)
    if t > 1.6:
        g = pop(prog(t, 1.6, 0.5))
        text_c(d, (540, 940), "Army  ·  Navy  ·  Air Force", font(int(58 * g) + 1, "bold"), th["accent"])


def s4(img, d, t, T, th):
    text_c(d, (540, 330), "A flag for a donation", font(66, "bold"), WHITE)
    # donation box
    d.rounded_rectangle([340, 640, 740, 1060], 30, fill=(200, 120, 50))
    d.rectangle([340, 640, 740, 700], fill=(170, 95, 35))
    d.rounded_rectangle([470, 660, 610, 680], 8, fill=DARK)
    text_c(d, (540, 840), "FLAG DAY", font(60, "bold"), WHITE)
    text_c(d, (540, 920), "FUND", font(60, "bold"), WHITE)
    k = prog(t, 0.3, 0.9)
    if k < 1:
        y = 420 + 240 * ease(k)
        d.rounded_rectangle([490, y, 590, y + 50], 10, fill=(120, 200, 130))
        text_c(d, (540, y + 25), "₹", font(40, "bold"), DARK)
    if t > 1.3:
        g = pop(prog(t, 1.3, 0.5))
        mini_flag(d, 800, 560, RED, 0.9 * g + 0.01, t * 4)


def s5(img, d, t, T, th):
    text_c(d, (540, 330), "Your rupees help", font(72, "bold"), WHITE)
    items = ["injured soldiers", "war widows", "ex-servicemen", "their families"]
    for i, s in enumerate(items):
        st = 0.2 + 0.45 * i
        if t > st:
            g = pop(prog(t, st, 0.5))
            y = 500 + 160 * i
            d.rounded_rectangle([170, y - 60, 910, y + 60], 30, fill=(255, 255, 255, 35))
            d.ellipse([200, y - 25, 250, y + 25], fill=th["accent"])
            d.text((280, y), s, font=font(int(56 * g) + 1, "bold"), fill=WHITE, anchor="lm")


def s6(img, d, t, T, th):
    d.rounded_rectangle([90, 420, W - 90, 1150], 50, fill=(255, 255, 255, 30), outline=th["accent"], width=6)
    mini_flag(d, 490, 470, RED, 0.9, t * 4)
    g = pop(prog(t, 0.1, 0.5))
    text_c(d, (540, 720), "The flag is tiny.", font(int(72 * g) + 1, "bold"), WHITE)
    if t > 0.9:
        g2 = pop(prog(t, 0.9, 0.5))
        text_c(d, (540, 870), "The thank-you", font(int(82 * g2) + 1, "bold"), th["accent"])
        text_c(d, (540, 980), "is big.", font(int(82 * g2) + 1, "bold"), th["accent"])


SCENES = [
    dict(say="On seventh December, someone may pin a tiny flag on your shirt. Why?",
         show="On 7 December, someone may pin a tiny flag on your shirt. Why?", draw=s1),
    dict(say="It's Armed Forces Flag Day, held every year since nineteen forty-nine.",
         show="It's Armed Forces Flag Day, held every year since 1949.", draw=s2),
    dict(say="Three colours, for our three services: Army, Navy and Air Force.", draw=s3),
    dict(say="You take a flag and give a donation to the Armed Forces Flag Day Fund.", draw=s4),
    dict(say="It helps injured soldiers, war widows, ex-servicemen and their families.", draw=s5),
    dict(say="The flag is tiny. The thank-you is big.", draw=s6),
]

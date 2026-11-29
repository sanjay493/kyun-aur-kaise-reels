import math
from engine import font, text_c, ease, pop, prog, clamp, W

SERIES = "teen"
TITLE = "60 minutes of moving, every day"
WHITE = (255, 255, 255)
GREY = (120, 110, 150)


def person(d, x, y, col, s=1.0, pose=0.0):
    """Simple stick figure; pose swings arms/legs."""
    r = 26 * s
    d.ellipse([x - r, y - r, x + r, y + r], fill=col)
    d.line([(x, y + r), (x, y + 110 * s)], fill=col, width=int(10 * s))
    a = math.sin(pose) * 0.6
    for sgn in (-1, 1):
        d.line([(x, y + 50 * s), (x + sgn * 55 * s * math.cos(a), y + 50 * s + 50 * s * math.sin(sgn * a))],
               fill=col, width=int(9 * s))
        d.line([(x, y + 110 * s), (x + sgn * 40 * s, y + 110 * s + 70 * s)], fill=col, width=int(10 * s))


def s1(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.5))
    text_c(d, (540, 380), "81%", font(int(170 * g) + 1, "bold"), th["accent"])
    text_c(d, (540, 520), "of adolescents worldwide", font(48, "semi"), WHITE)
    text_c(d, (540, 580), "don't move enough", font(48, "semi"), WHITE)
    k = ease(prog(t, 0.5, 1.2))
    for i in range(10):
        if k > i / 10:
            x = 130 + (i % 5) * 205
            y = 720 + (i // 5) * 230
            person(d, x, y, th["accent"] if i < 8 else WHITE, 0.8)
    if t > 1.8:
        text_c(d, (540, 1180), "about 8 in 10 (WHO)", font(44, "reg"), th["soft"])


def clock(d, cx, cy, r, k, th):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=WHITE, width=8)
    d.pieslice([cx - r + 14, cy - r + 14, cx + r - 14, cy + r - 14], -90, -90 + 360 * k, fill=th["accent"])
    text_c(d, (cx, cy), "60", font(110, "bold"), WHITE)
    text_c(d, (cx, cy + 90), "minutes", font(40, "semi"), WHITE)


def s2(img, d, t, T, th):
    text_c(d, (540, 340), "WHO: ages 5 to 17", font(62, "bold"), WHITE)
    clock(d, 540, 730, 260, ease(prog(t, 0.2, 1.5)), th)
    if t > 1.3:
        text_c(d, (540, 1100), "at least 60 min a day, on average", font(52, "bold"), th["accent"])


def s3(img, d, t, T, th):
    text_c(d, (540, 340), "Heart beating faster", font(62, "bold"), WHITE)
    labels = ["cycling", "dancing", "cricket"]
    for i, lab in enumerate(labels):
        st = 0.2 + i * 0.4
        if t > st:
            g = pop(prog(t, st, 0.4))
            x = 200 + i * 340
            person(d, x, 620, th["accent"], 1.2 * g + 0.01, t * 6 + i)
            text_c(d, (x, 920), lab, font(int(50 * g) + 1, "bold"), WHITE)
    # heart beat
    b = 1 + 0.12 * abs(math.sin(t * 5))
    hx, hy, hs = 540, 1060, 40 * b
    d.ellipse([hx - hs, hy - hs * 0.8, hx, hy + hs * 0.2], fill=(255, 90, 120))
    d.ellipse([hx, hy - hs * 0.8, hx + hs, hy + hs * 0.2], fill=(255, 90, 120))
    d.polygon([(hx - hs, hy - hs * 0.2), (hx + hs, hy - hs * 0.2), (hx, hy + hs * 1.1)], fill=(255, 90, 120))


def s4(img, d, t, T, th):
    text_c(d, (540, 340), "3 days a week, add:", font(62, "bold"), WHITE)
    days = ["M", "T", "W", "T", "F", "S", "S"]
    for i, dd in enumerate(days):
        x = 120 + i * 140
        on = i in (0, 2, 4) and t > 0.4 + i * 0.15
        d.rounded_rectangle([x - 55, 470, x + 55, 580], 20, fill=th["accent"] if on else (255, 255, 255, 40))
        text_c(d, (x, 525), dd, font(50, "bold"), (30, 20, 40) if on else WHITE)
    if t > 1.0:
        text_c(d, (540, 720), "vigorous activity", font(60, "bold"), th["accent"])
        text_c(d, (540, 800), "(running, fast games)", font(44, "reg"), th["soft"])
    if t > 1.5:
        text_c(d, (540, 960), "+ muscle and bone", font(60, "bold"), th["accent"])
        text_c(d, (540, 1040), "(skipping, push-ups, climbing)", font(44, "reg"), th["soft"])


def s5(img, d, t, T, th):
    text_c(d, (540, 340), "What it helps", font(66, "bold"), WHITE)
    items = ["muscles and bones", "self-esteem", "schoolwork"]
    for i, it in enumerate(items):
        st = 0.2 + i * 0.5
        if t > st:
            g = pop(prog(t, st, 0.4))
            y = 560 + i * 180
            d.rounded_rectangle([160, y - 65, 920, y + 65], 40, fill=(255, 255, 255, 35), outline=th["accent"], width=4)
            text_c(d, (540, y), it, font(int(58 * g) + 1, "bold"), WHITE)


def s6(img, d, t, T, th):
    d.rounded_rectangle([90, 330, W - 90, 1100], 50, fill=(255, 255, 255, 30), outline=th["accent"], width=6)
    g = pop(prog(t, 0.1, 0.45))
    text_c(d, (540, 560), "Move", font(int(90 * g) + 1, "bold"), WHITE)
    if t > 0.4:
        g2 = pop(prog(t, 0.4, 0.45))
        text_c(d, (540, 720), "60 minutes", font(int(100 * g2) + 1, "bold"), th["accent"])
        text_c(d, (540, 860), "a day", font(int(80 * g2) + 1, "bold"), WHITE)


SCENES = [
    dict(say="Eighty-one percent of teenagers around the world don't get enough physical activity.",
         show="81% of teenagers around the world don't get enough physical activity.", draw=s1),
    dict(say="The World Health Organization says ages five to seventeen need at least sixty minutes a day, on average.",
         show="The World Health Organization says ages 5 to 17 need at least 60 minutes a day, on average.", draw=s2),
    dict(say="Mostly the kind that gets your heart beating faster: cycling, dancing, cricket.", draw=s3),
    dict(say="On at least three days, add vigorous activity and muscle and bone strengthening.",
         show="On at least 3 days, add vigorous activity and muscle and bone strengthening.", draw=s4),
    dict(say="It helps muscles and bones, self-esteem, and even schoolwork.", draw=s5),
    dict(say="Move sixty minutes a day.", show="Move 60 minutes a day.", draw=s6),
]

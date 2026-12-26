import math
from engine import font, text_c, ease, pop, prog

SERIES = "maths"
TITLE = "Two classmates with the same birthday?"
WHITE, DARK = (255, 255, 255), (25, 30, 45)
SKIN, CYAN, PINK, GREEN = (240, 200, 160), (110, 200, 255), (255, 120, 170), (120, 220, 130)
# Probabilities computed exactly with 365 equally likely birthdays (leap day ignored):
# 23 people -> 50.7 %, 40 people -> 89.1 %; 40 x 39 / 2 = 780 pairs.


def person(d, x, y, col, s=1.0):
    d.ellipse([x - 22 * s, y - 52 * s, x + 22 * s, y - 8 * s], fill=SKIN)
    d.rounded_rectangle([x - 28 * s, y - 4 * s, x + 28 * s, y + 50 * s], int(20 * s), fill=col)


def tag(d, y, s, col, g=1.0, size=52):
    f = font(int(size * g) + 1)
    tw = d.textlength(s, font=f)
    d.rounded_rectangle([540 - tw / 2 - 40, y - 52, 540 + tw / 2 + 40, y + 52], 44, fill=col)
    text_c(d, (540, y), s, f, DARK)


def seat(i):  # 40 students in 5 rows of 8
    r, c = divmod(i, 8)
    return 155 + c * 110, 420 + r * 130


def classroom(d, t, hi=(), k=1.0):
    for i in range(40):
        g = pop(prog(t * k, i * 0.02, 0.3))
        if g > 0:
            x, y = seat(i)
            person(d, x, y, PINK if i in hi else CYAN, 0.9 * g)


def s1(img, d, t, T, th):
    text_c(d, (540, 310), "A class of 40", font(60), WHITE)
    classroom(d, t)
    if t > 1.4:
        tag(d, 1110, "Two with the same birthday?", th["accent"], pop(prog(t, 1.4, 0.4)), 48)


def calendar(d, cx, cy, s, txt):
    d.rounded_rectangle([cx - 150 * s, cy - 130 * s, cx + 150 * s, cy + 150 * s], int(26 * s), fill=WHITE)
    d.rounded_rectangle([cx - 150 * s, cy - 130 * s, cx + 150 * s, cy - 50 * s], int(26 * s), fill=(235, 80, 80))
    d.rectangle([cx - 150 * s, cy - 80 * s, cx + 150 * s, cy - 50 * s], fill=(235, 80, 80))
    text_c(d, (cx, cy + 50 * s), txt, font(int(90 * s) + 1), DARK)


def s2(img, d, t, T, th):
    calendar(d, 540, 560, pop(prog(t, 0.1, 0.5)), "365")
    text_c(d, (540, 820), "days in a year", font(52, "semi"), th["soft"])
    if t > 1.6:
        tag(d, 1000, "sounds unlikely…", th["accent"], pop(prog(t, 1.6, 0.4)), 52)


def s3(img, d, t, T, th):
    text_c(d, (540, 310), "Count pairs, not people", font(54), WHITE)
    xs = [(200 + i * 85, 580) for i in range(9)]
    k = ease(prog(t, 0.3, 2.2))
    n = int(k * 36)
    m = 0
    for a in range(9):
        for b in range(a + 1, 9):
            if m < n:
                (x1, y1), (x2, y2) = xs[a], xs[b]
                h = 30 + (b - a) * 22
                d.arc([x1, y1 - h, x2, y1 + h], 180, 360, fill=th["accent"], width=3)
            m += 1
    for x, y in xs:
        person(d, x, y + 60, CYAN, 0.8)
    if t > 1.0:
        g = pop(prog(t, 1.0, 0.4))
        text_c(d, (540, 790), "40 × 39 ÷ 2", font(int(80 * g) + 1, "sym"), WHITE)
    if t > 1.8:
        tag(d, 940, "= 780 pairs", th["accent"], pop(prog(t, 1.8, 0.4)), 64)
        text_c(d, (540, 1080), "each pair: one more chance", font(46, "semi"), th["soft"])


def meter(d, y, label, pct, k, th):
    text_c(d, (540, y - 70), label, font(52), WHITE)
    d.rounded_rectangle([140, y - 30, 940, y + 30], 30, fill=(60, 66, 130), outline=WHITE, width=3)
    w = 800 * pct / 100 * k
    if w > 30:
        d.rounded_rectangle([140, y - 30, 140 + w, y + 30], 30, fill=th["accent"])
    text_c(d, (540, y + 80), f"{pct * k:.1f}%", font(60, "sym"), th["accent"])
    d.line([(540, y - 40), (540, y + 40)], fill=WHITE, width=3)


def s4(img, d, t, T, th):
    meter(d, 480, "23 people", 50.7, ease(prog(t, 0.2, 1.2)), th)
    if t > 1.0:
        text_c(d, (540, 650), "better than 50–50", font(44, "semi"), th["soft"])
    if t > 2.0:
        meter(d, 880, "40 people", 89.1, ease(prog(t, 2.0, 1.2)), th)


def s5(img, d, t, T, th):
    classroom(d, 3.0, hi=(10, 29))
    if t > 0.4:
        g = pop(prog(t, 0.4, 0.4))
        for i in (10, 29):
            x, y = seat(i)
            d.ellipse([x - 48 * g, y - 70 * g, x + 48 * g, y + 60 * g], outline=th["accent"], width=6)
    if t > 1.2:
        tag(d, 1110, "not luck: maths", th["accent"], pop(prog(t, 1.2, 0.4)), 56)


SCENES = [
    dict(say="Your class has forty students. What are the chances two of them share a birthday?", draw=s1),
    dict(say="With three hundred sixty-five days, it sounds unlikely. It isn't.",
         show="With 365 days, it sounds unlikely. It isn't.", draw=s2),
    dict(say="Count pairs, not people. Forty students make seven hundred eighty pairs, and each could match.",
         show="Count pairs, not people. 40 students make 780 pairs, and each could match.", draw=s3),
    dict(say="With just twenty-three people, the chance is better than half. With forty, it's about eighty-nine percent.",
         show="With just 23 people, the chance is better than half. With 40, it's about 89%.", draw=s4),
    dict(say="So a shared birthday in your class isn't luck. It's maths.", draw=s5),
]

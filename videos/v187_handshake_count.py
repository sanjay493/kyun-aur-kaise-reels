import math
from engine import font, text_c, ease, pop, prog

SERIES = "maths"
TITLE = "10 friends, everyone shakes hands once: how many handshakes?"
WHITE, DARK = (255, 255, 255), (25, 30, 45)
SKIN, LINE, PINK, CYAN = (240, 190, 150), (170, 180, 230), (255, 130, 170), (110, 215, 255)
CX, CY, R = 540, 700, 300


def pos(i, n=10):
    a = math.radians(-90 + 360 * i / n)
    return CX + R * math.cos(a), CY + R * math.sin(a)


def person(d, x, y, col, s=1.0, label=None):
    d.ellipse([x - 26 * s, y - 62 * s, x + 26 * s, y - 10 * s], fill=SKIN)
    d.rounded_rectangle([x - 34 * s, y - 6 * s, x + 34 * s, y + 60 * s], int(24 * s), fill=col)
    if label:
        text_c(d, (x, y + 95 * s), label, font(int(36 * s) + 1), WHITE)


def tag(d, y, s, col, g=1.0, size=52):
    f = font(int(size * g) + 1)
    tw = d.textlength(s, font=f)
    d.rounded_rectangle([540 - tw / 2 - 40, y - 52, 540 + tw / 2 + 40, y + 52], 44, fill=col)
    text_c(d, (540, y), s, f, DARK)


def crowd(d, t, hi=None, k=1.0):
    for i in range(10):
        g = pop(prog(t * k, i * 0.08, 0.4))
        if g > 0:
            x, y = pos(i)
            person(d, x, y, PINK if i == hi else CYAN, 0.9 * g)


def s1(img, d, t, T, th):
    crowd(d, t)
    if t > 1.2:
        g = pop(prog(t, 1.2, 0.4))
        text_c(d, (CX, CY - 10), "?", font(int(200 * g) + 1), th["accent"])
        tag(d, 1140, "How many handshakes?", th["accent"], g, 50)


def s2(img, d, t, T, th):
    x0, y0 = pos(0)
    k = ease(prog(t, 0.2, 1.4))
    for i in range(1, 10):
        if k > (i - 1) / 9:
            x, y = pos(i)
            d.line([(x0, y0), (x, y)], fill=th["accent"], width=6)
    crowd(d, 10)
    person(d, x0, y0, PINK, 0.9)
    if t > 1.7:
        tag(d, 1140, "9 each × 10 = 90", th["accent"], pop(prog(t, 1.7, 0.4)), 54)


def s3(img, d, t, T, th):
    ax, bx, y = 300, 780, 640
    person(d, ax, y, PINK, 1.5, "Riya")
    person(d, bx, y, CYAN, 1.5, "Aman")
    k = ease(prog(t, 0.2, 0.6))
    d.line([(ax + 55, y + 20), (ax + 55 + (bx - ax - 110) * k, y + 20)], fill=th["accent"], width=10)
    if t > 1.0:
        g = pop(prog(t, 1.0, 0.4))
        d.rounded_rectangle([170, 360, 430, 450], 30, fill=PINK)
        text_c(d, (300, 405), "count 1", font(int(44 * g) + 1), DARK)
    if t > 1.6:
        g = pop(prog(t, 1.6, 0.4))
        d.rounded_rectangle([650, 360, 910, 450], 30, fill=CYAN)
        text_c(d, (780, 405), "count 2", font(int(44 * g) + 1), DARK)
    if t > 2.2:
        tag(d, 1060, "1 handshake, counted twice", (255, 120, 100), pop(prog(t, 2.2, 0.4)), 46)


def s4(img, d, t, T, th):
    pairs = [(i, j) for i in range(10) for j in range(i + 1, 10)]
    k = ease(prog(t, 0.1, 1.6))
    for n, (i, j) in enumerate(pairs):
        if k * len(pairs) > n:
            d.line([pos(i), pos(j)], fill=th["accent"] + (150,), width=3)
    crowd(d, 10)
    if t > 1.8:
        tag(d, 1140, "90 ÷ 2 = 45", th["accent"], pop(prog(t, 1.8, 0.4)), 60)


def s5(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.5))
    d.rounded_rectangle([140, 330, 940, 640], 40, fill=WHITE)
    text_c(d, (540, 400), "n people:", font(int(46 * g) + 1, "semi"), DARK)
    text_c(d, (540, 520), "n × (n − 1) ÷ 2", font(int(70 * g) + 1, "sym"), DARK)
    if t > 1.4:
        g2 = pop(prog(t, 1.4, 0.4))
        text_c(d, (540, 760), "Class of 40?", font(int(54 * g2) + 1), WHITE)
        text_c(d, (540, 870), "40 × 39 ÷ 2", font(int(60 * g2) + 1, "sym"), th["soft"])
    if t > 2.4:
        tag(d, 1030, "= 780 handshakes", th["accent"], pop(prog(t, 2.4, 0.4)), 56)


def s6(img, d, t, T, th):
    for i in range(10):
        g = pop(prog(t, i * 0.05, 0.4))
        if g > 0:
            person(d, 190 + (i % 5) * 175, 420 + (i // 5) * 220, CYAN if i % 3 else PINK, 0.9 * g)
    if t > 0.5:
        g = pop(prog(t, 0.5, 0.5))
        d.rounded_rectangle([90, 900, 990, 1140], 50, fill=th["accent"])
        text_c(d, (540, 975), "Count, then check", font(int(58 * g) + 1), DARK)
        text_c(d, (540, 1065), "for double counting.", font(int(58 * g) + 1), DARK)


SCENES = [
    dict(say="Ten friends. Everyone shakes hands with everyone else once. How many handshakes?",
         show="10 friends. Everyone shakes hands with everyone else once. How many handshakes?", draw=s1),
    dict(say="Each friend shakes nine hands. Ten times nine is ninety.",
         show="Each friend shakes 9 hands. 10 × 9 = 90.", draw=s2),
    dict(say="But Riya shaking Aman's hand got counted twice: once for Riya, once for Aman.", draw=s3),
    dict(say="So halve it. Ninety divided by two is forty-five handshakes.",
         show="So halve it. 90 ÷ 2 = 45 handshakes.", draw=s4),
    dict(say="For n people: n times n minus one, over two. A class of forty? Seven hundred eighty.",
         show="For n people: n × (n − 1) ÷ 2. A class of 40? 780.", draw=s5),
    dict(say="Count, then check for double counting.", draw=s6),
]

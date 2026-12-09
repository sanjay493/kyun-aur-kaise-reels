import math
from engine import font, text_c, ease, pop, prog, clamp, W

SERIES = "maths"
TITLE = "Is 7,928 a perfect square? Check the last digit"
WHITE, DARK = (255, 255, 255), (20, 30, 40)
RED, GREEN = (255, 95, 95), (110, 220, 130)
CARD = (255, 255, 255, 40)
SQUARES = [(1, 1), (2, 4), (3, 9), (4, 16), (5, 25), (6, 36), (7, 49), (8, 64), (9, 81), (10, 100)]


def number_last(d, xy, s, size, col_last, col=WHITE):
    f = font(size, "bold")
    a, b = s[:-1], s[-1]
    wa, wb = d.textlength(a, font=f), d.textlength(b, font=f)
    x0 = xy[0] - (wa + wb) / 2
    d.text((x0, xy[1]), a, font=f, fill=col, anchor="lm")
    d.text((x0 + wa, xy[1]), b, font=f, fill=col_last, anchor="lm")


def s1(img, d, t, T, th):
    text_c(d, (540, 340), "A perfect square?", font(66, "bold"), WHITE)
    g = pop(prog(t, 0.1, 0.5))
    text_c(d, (540, 700), "7,928", font(int(190 * g) + 1, "bold"), th["accent"])
    if t > 1.2:
        g2 = pop(prog(t, 1.2, 0.5))
        d.ellipse([440, 880, 640, 1080], outline=WHITE, width=8)
        text_c(d, (540, 980), "1 s", font(int(70 * g2) + 1, "bold"), WHITE)
        d.line([(540, 980 - 70), (540, 900)], fill=WHITE, width=6)


def s2(img, d, t, T, th):
    text_c(d, (540, 330), "Square 1 to 10", font(64, "bold"), WHITE)
    n = int(1 + 9 * ease(prog(t, 0.1, 1.6)))
    for i, (a, sq) in enumerate(SQUARES[:n]):
        col, row = i % 2, i // 2
        x, y = 300 + col * 480, 470 + row * 150
        d.rounded_rectangle([x - 210, y - 60, x + 210, y + 60], 24, fill=CARD)
        txt = f"{a}² = {sq}"
        f = font(60, "sym")
        w = d.textlength(txt, font=f)
        d.text((x - w / 2, y), txt[:-1], font=f, fill=WHITE, anchor="lm")
        d.text((x - w / 2 + d.textlength(txt[:-1], font=f), y), txt[-1], font=f, fill=th["accent"], anchor="lm")


def s3(img, d, t, T, th):
    text_c(d, (540, 340), "Squares end in only", font(62, "bold"), WHITE)
    for i, dig in enumerate("014569"):
        g = pop(prog(t, 0.2 + 0.2 * i, 0.4))
        x = 220 + (i % 3) * 320
        y = 600 + (i // 3) * 260
        r = 100 * g
        d.ellipse([x - r, y - r, x + r, y + r], fill=GREEN)
        text_c(d, (x, y), dig, font(int(110 * g) + 1, "bold"), DARK)
    if t > 1.6:
        text_c(d, (540, 1100), "only 6 possible endings", font(52, "semi"), th["soft"])


def s4(img, d, t, T, th):
    text_c(d, (540, 330), "Last digit in, last digit out", font(54, "bold"), WHITE)
    pairs = [(0, 0), (1, 1), (2, 4), (3, 9), (4, 6), (5, 5), (6, 6), (7, 9), (8, 4), (9, 1)]
    n = int(1 + 9 * ease(prog(t, 0.1, 1.6)))
    for i, (a, b) in enumerate(pairs[:n]):
        col, row = i // 5, i % 5
        x, y = 300 + col * 480, 470 + row * 140
        text_c(d, (x - 110, y), f"…{a}", font(64, "sym"), WHITE)
        text_c(d, (x, y), "→", font(56, "sym"), th["soft"])
        text_c(d, (x + 110, y), f"…{b}", font(64, "sym"), th["accent"])
    if t > 1.9:
        text_c(d, (540, 1160), "e.g. 23² = 529,  3 → 9", font(46, "sym"), th["soft"])


def s5(img, d, t, T, th):
    text_c(d, (540, 340), "Never ends in", font(66, "bold"), WHITE)
    for i, dig in enumerate("2378"):
        g = pop(prog(t, 0.2 + 0.25 * i, 0.4))
        x = 180 + i * 240
        y = 700
        r = 95 * g
        d.ellipse([x - r, y - r, x + r, y + r], fill=RED)
        text_c(d, (x, y), dig, font(int(110 * g) + 1, "bold"), WHITE)
    if t > 1.4:
        g = pop(prog(t, 1.4, 0.5))
        text_c(d, (540, 960), "not a perfect square", font(int(62 * g) + 1, "bold"), RED)


def s6(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.5))
    number_last(d, (540, 420), "7,928", int(150 * g) + 1, RED)
    if t > 0.7:
        g2 = pop(prog(t, 0.7, 0.5))
        text_c(d, (540, 590), "ends in 8: NOT a square", font(int(56 * g2) + 1, "bold"), RED)
    if t > 1.4:
        g3 = pop(prog(t, 1.4, 0.5))
        number_last(d, (540, 790), "7,929", int(120 * g3) + 1, GREEN)
        text_c(d, (540, 940), "ends in 9: maybe… check more", font(int(50 * g3) + 1, "bold"), GREEN)
    if t > 2.1:
        g4 = pop(prog(t, 2.1, 0.5))
        text_c(d, (540, 1110), "The last digit can say NO", font(int(54 * g4) + 1, "bold"), th["accent"])


SCENES = [
    dict(say="Is seven thousand nine hundred twenty-eight a perfect square? Answer in one second.",
         show="Is 7,928 a perfect square? Answer in one second.", draw=s1),
    dict(say="Square one to ten. Look at the last digits.",
         show="Square 1 to 10. Look at the last digits.", draw=s2),
    dict(say="They end only in zero, one, four, five, six or nine.",
         show="They end only in 0, 1, 4, 5, 6 or 9.", draw=s3),
    dict(say="The last digit of a square depends only on the last digit you square.", draw=s4),
    dict(say="So no square ends in two, three, seven or eight.",
         show="So no square ends in 2, 3, 7 or 8.", draw=s5),
    dict(say="Seven thousand nine hundred twenty-eight ends in eight. Not a square! The last digit can say no, never a sure yes.",
         show="7,928 ends in 8. Not a square! The last digit can say no, never a sure yes.", draw=s6),
]

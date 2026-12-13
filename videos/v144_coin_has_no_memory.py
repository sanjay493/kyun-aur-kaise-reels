import math
from engine import font, text_c, ease, pop, prog

SERIES = "maths"
TITLE = "Five heads in a row. Is tails due next?"
WHITE, DARK = (255, 255, 255), (30, 30, 50)
GOLD, GOLD2 = (245, 200, 80), (200, 150, 40)
SILVER, SILVER2 = (215, 220, 235), (150, 160, 185)
TAILS_COL = (120, 215, 255)


def coin(d, cx, cy, r, face="H", squash=1.0):
    """face 'H' (gold) or 'T' (silver); squash < 1 flattens it vertically to look like it's spinning"""
    c1, c2 = (GOLD, GOLD2) if face == "H" else (SILVER, SILVER2)
    ry = max(3, r * abs(squash))
    d.ellipse([cx - r, cy - ry, cx + r, cy + ry], fill=c2)
    d.ellipse([cx - r * 0.84, cy - ry * 0.84, cx + r * 0.84, cy + ry * 0.84], fill=c1)
    if abs(squash) > 0.45:
        text_c(d, (cx, cy + 2), face, font(int(r * 0.95 * abs(squash)) + 1), DARK)


def row_of_heads(d, t, y=560, start=0.2, gap=0.25, n=5, r=72):
    for i in range(n):
        g = pop(prog(t, start + gap * i, 0.4))
        if g > 0:
            coin(d, 160 + i * 190, y, r * g, "H")


def s1(img, d, t, T, th):
    text_c(d, (540, 330), "5 heads in a row...", font(72), WHITE)
    row_of_heads(d, t)
    if t > 1.6:
        g = pop(prog(t, 1.6, 0.5))
        d.ellipse([540 - 110 * g, 860 - 110 * g, 540 + 110 * g, 860 + 110 * g], outline=th["accent"], width=10)
        text_c(d, (540, 862), "?", font(int(120 * g) + 1), th["accent"])
        text_c(d, (540, 1060), "Tails is due?", font(int(64 * g) + 1), TAILS_COL)


def s2(img, d, t, T, th):
    text_c(d, (540, 330), "A coin has", font(76), WHITE)
    text_c(d, (540, 420), "no memory", font(76), th["accent"])
    coin(d, 460, 820, 180, "H")
    # empty thought bubble above it: nothing remembered
    g = pop(prog(t, 0.5, 0.5))
    if g > 0:
        for (x, y, r) in ((660, 660, 16), (710, 610, 24)):
            d.ellipse([x - r * g, y - r * g, x + r * g, y + r * g], fill=(255, 255, 255))
        d.rounded_rectangle([800 - 130 * g, 560 - 55 * g, 800 + 130 * g, 560 + 55 * g], 40, fill=(255, 255, 255))
        if g > 0.6:
            text_c(d, (800, 548), "...", font(60), DARK)
    text_c(d, (540, 1100), "It can't count past tosses", font(50, "semi"), th["soft"])


def s3(img, d, t, T, th):
    text_c(d, (540, 330), "Every toss", font(76), WHITE)
    # spinning coin in the middle
    sq = math.cos(t * 9)
    coin(d, 540, 560, 120, "H" if sq > 0 else "T", sq)
    for k, (x, face, lab, col) in enumerate(((300, "H", "Heads", GOLD), (780, "T", "Tails", TAILS_COL))):
        g = pop(prog(t, 0.4 + 0.3 * k, 0.5))
        if g > 0:
            coin(d, x, 860, 100 * g, face)
            text_c(d, (x, 1010), lab, font(int(52 * g) + 1), col)
            text_c(d, (x, 1090), "1/2", font(int(60 * g) + 1), WHITE)
    text_c(d, (540, 860), "or", font(50, "semi"), th["soft"])


def s4(img, d, t, T, th):
    text_c(d, (540, 330), "6th toss", font(76), WHITE)
    for i in range(5):
        coin(d, 130 + i * 130, 500, 52, "H")
    d.rounded_rectangle([775, 440, 935, 560], 30, outline=th["accent"], width=8)
    text_c(d, (855, 502), "?", font(80), th["accent"])
    g = pop(prog(t, 0.5, 0.6))
    if g > 0:
        f = font(int(96 * g) + 1)
        text_c(d, (540, 760), "P(tails)", f, TAILS_COL)
        text_c(d, (540, 900), "= 1/2", f, th["accent"])
    if t > 1.4:
        text_c(d, (540, 1070), "same as the 1st toss", font(int(52 * pop(prog(t, 1.4, 0.5))) + 1), WHITE)


def s5(img, d, t, T, th):
    text_c(d, (540, 330), "\"It's due!\"", font(78), WHITE)
    g = pop(prog(t, 0.2, 0.5))
    d.rounded_rectangle([140, 470, 940, 720], 40, fill=(255, 255, 255, 30), outline=th["accent"], width=6)
    text_c(d, (540, 545), "Gambler's", font(int(84 * g) + 1), th["accent"])
    text_c(d, (540, 650), "fallacy", font(int(84 * g) + 1), th["accent"])
    if t > 0.9:
        g2 = pop(prog(t, 0.9, 0.5))
        text_c(d, (540, 870), "fallacy = a mistake", font(int(54 * g2) + 1), th["soft"])
        text_c(d, (540, 950), "in reasoning", font(int(54 * g2) + 1), th["soft"])


def s6(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.5))
    text_c(d, (540, 340), "Every toss", font(int(80 * g) + 1), WHITE)
    text_c(d, (540, 440), "starts fresh", font(int(80 * g) + 1), th["accent"])
    # scoreboard crossed out
    d.rounded_rectangle([300, 580, 780, 860], 30, fill=(20, 25, 60), outline=WHITE, width=6)
    text_c(d, (540, 650), "SCORE", font(44, "semi"), th["soft"])
    text_c(d, (540, 760), "H 5 : T 0", font(70), WHITE)
    if t > 0.8:
        k = ease(prog(t, 0.8, 0.4))
        d.line([(280, 600), (280 + 520 * k, 600 + 240 * k)], fill=(255, 100, 100), width=14)
    sq = math.cos(t * 8)
    coin(d, 540, 1040, 95, "H" if sq > 0 else "T", sq)


SCENES = [
    dict(say="A coin lands heads five times in a row. Surely tails is due next?", draw=s1),
    dict(say="It feels that way, but a coin has no memory.", draw=s2),
    dict(say="Each toss of a fair coin has two equally likely outcomes.", draw=s3),
    dict(say="So the chance of tails on the sixth toss is still one half.",
         show="So the chance of tails on the sixth toss is still 1/2.", draw=s4),
    dict(say="Expecting a streak to break is called the gambler's fallacy.", draw=s5),
    dict(say="The coin never keeps score. Every toss starts fresh.", draw=s6),
]

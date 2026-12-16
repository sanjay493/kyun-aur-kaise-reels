from engine import font, text_c, ease, pop, prog

SERIES = "maths"
TITLE = "Add 1 to 100 in your head"
WHITE, DARK = (255, 255, 255), (30, 30, 50)
BLUE = (120, 215, 255)

ROW1 = ["1", "2", "3", "…", "98", "99", "100"]
ROW2 = ["100", "99", "98", "…", "3", "2", "1"]
XS = [150, 280, 410, 540, 670, 800, 930]


def s1(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.5))
    text_c(d, (540, 380), "1 + 2 + 3 + … + 100", font(int(76 * g) + 1), WHITE)
    text_c(d, (540, 500), "= ?", font(int(90 * g) + 1), th["accent"])
    if t > 1.0:
        g2 = pop(prog(t, 1.0, 0.5))
        # head with thought bubble
        d.ellipse([370, 680, 710, 1020], outline=th["soft"], width=10)
        text_c(d, (540, 850), "no", font(int(54 * g2) + 1), th["soft"])
        text_c(d, (540, 920), "calculator", font(int(44 * g2) + 1, "semi"), th["soft"])


def s2(img, d, t, T, th):
    text_c(d, (540, 340), "Gauss, age 10", font(76), th["accent"])
    g = pop(prog(t, 0.3, 0.5))
    # simple boy with slate
    cx = 540
    d.ellipse([cx - 90 * g, 520 - 90 * g, cx + 90 * g, 520 + 90 * g], fill=(235, 190, 150))
    d.rounded_rectangle([cx - 140, 640, cx + 140, 900], 40, fill=(80, 120, 200))
    if t > 0.9:
        g2 = pop(prog(t, 0.9, 0.5))
        d.rounded_rectangle([cx - 230, 760, cx + 230, 1010], 20, fill=(40, 50, 45), outline=(150, 110, 70), width=12)
        text_c(d, (cx, 885), "5050", font(int(90 * g2) + 1), WHITE)
    text_c(d, (540, 1120), "story from your NCERT Class 10 book", font(34, "reg"), th["soft"])


def rows(d, t, th, show2=True, k2=1.0):
    for i, (a, x) in enumerate(zip(ROW1, XS)):
        text_c(d, (x, 560), a, font(56), WHITE)
    if show2:
        for i, (b, x) in enumerate(zip(ROW2, XS)):
            g = pop(prog(k2 * 7 - i * 0.6, 0, 1))
            if g > 0:
                text_c(d, (x, 680), b, font(int(56 * g) + 1), BLUE)


def s3(img, d, t, T, th):
    text_c(d, (540, 340), "Forwards...", font(68), WHITE)
    rows(d, t, th, show2=t > 1.0, k2=prog(t, 1.0, 1.2))
    if t > 1.0:
        text_c(d, (540, 430), "...and backwards", font(int(60 * pop(prog(t, 1.0, 0.5))) + 1), BLUE)


def s4(img, d, t, T, th):
    text_c(d, (540, 340), "Add each pair", font(72), WHITE)
    rows(d, t, th)
    for i, x in enumerate(XS):
        if i == 3:
            continue
        g = pop(prog(t, 0.3 + 0.25 * i, 0.4))
        if g > 0:
            d.rounded_rectangle([x - 58, 520, x + 58, 720], 24, outline=th["accent"], width=5)
            text_c(d, (x, 800), "101", font(int(44 * g) + 1), th["accent"])
    if t > 2.2:
        g = pop(prog(t, 2.2, 0.5))
        text_c(d, (540, 960), "every pair = 101", font(int(66 * g) + 1), th["accent"])


def s5(img, d, t, T, th):
    text_c(d, (540, 340), "100 pairs", font(72), WHITE)
    g = pop(prog(t, 0.2, 0.5))
    text_c(d, (540, 520), "100 × 101 = 10100", font(int(70 * g) + 1), WHITE)
    if t > 1.2:
        g2 = pop(prog(t, 1.2, 0.5))
        text_c(d, (540, 680), "every number twice", font(int(54 * g2) + 1, "semi"), th["soft"])
    if t > 2.0:
        g3 = pop(prog(t, 2.0, 0.5))
        text_c(d, (540, 850), "10100 ÷ 2", font(int(80 * g3) + 1), th["accent"])


def s6(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.5))
    text_c(d, (540, 440), "5050", font(int(170 * g) + 1), th["accent"])
    if t > 0.8:
        g2 = pop(prog(t, 0.8, 0.5))
        text_c(d, (540, 700), "Pair the ends,", font(int(64 * g2) + 1), WHITE)
        text_c(d, (540, 800), "long sums get short", font(int(64 * g2) + 1), WHITE)
        text_c(d, (540, 960), "S = n ÷ 2 × (first + last)", font(int(44 * g2) + 1, "semi"), th["soft"])


SCENES = [
    dict(say="Add all the numbers from one to one hundred, in your head.",
         show="Add all the numbers from 1 to 100, in your head.", draw=s1),
    dict(say="A ten-year-old, Gauss, answered almost at once. His trick:",
         show="A 10-year-old, Gauss, answered almost at once. His trick:", draw=s2),
    dict(say="Write them forwards, then backwards underneath.", draw=s3),
    dict(say="Add each pair: one plus one hundred, two plus ninety-nine. Every pair makes one hundred one.",
         show="Add each pair: 1 + 100, 2 + 99. Every pair makes 101.", draw=s4),
    dict(say="One hundred pairs make ten thousand one hundred. But that's every number twice, so halve it.",
         show="100 pairs make 10,100. But that's every number twice, so halve it.", draw=s5),
    dict(say="Five thousand fifty. Pair the ends, and long sums get short.",
         show="5050. Pair the ends, and long sums get short.", draw=s6),
]

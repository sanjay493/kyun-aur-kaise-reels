from engine import font, text_c, ease, pop, prog

SERIES = "maths"
TITLE = "Average ₹400, yet 4 of 5 get less"
WHITE, DARK = (255, 255, 255), (25, 25, 45)
RED, GREEN = (255, 110, 110), (120, 220, 140)
AMOUNTS = [100, 100, 150, 150, 1500]
XS = [190, 365, 540, 715, 890]


def kid(d, cx, cy, s=1.0, col=(235, 190, 150), shirt=(110, 170, 255)):
    d.rounded_rectangle([cx - 45 * s, cy + 30 * s, cx + 45 * s, cy + 130 * s], int(30 * s), fill=shirt)
    d.ellipse([cx - 40 * s, cy - 50 * s, cx + 40 * s, cy + 30 * s], fill=col)
    d.ellipse([cx - 18 * s, cy - 18 * s, cx - 8 * s, cy - 8 * s], fill=DARK)
    d.ellipse([cx + 8 * s, cy - 18 * s, cx + 18 * s, cy - 8 * s], fill=DARK)


def bars(d, th, k=1.0, base=1120, scale=0.42, show_mean=False, mean_k=1.0, hi=None):
    for i, (a, x) in enumerate(zip(AMOUNTS, XS)):
        h = max(4, a * scale * k)
        col = th["accent"] if hi == i else (th["accent"] if a == 1500 else (150, 190, 255))
        d.rounded_rectangle([x - 55, base - h, x + 55, base], 14, fill=col)
        text_c(d, (x, base - h - 40), f"₹{a:,}", font(40, "semi"), WHITE)
    if show_mean:
        y = base - 400 * scale
        d.line([(110, y), (110 + 860 * mean_k, y)], fill=RED, width=8)
        if mean_k > 0.95:
            d.rounded_rectangle([120, y - 75, 380, y - 20], 20, fill=RED)
            text_c(d, (250, y - 47), "mean ₹400", font(34, "semi"), WHITE)


def s1(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.5))
    for i, x in enumerate(XS):
        kid(d, x, 450, 1.0 * g + 0.01, shirt=[(110, 170, 255), (255, 160, 90), (150, 220, 150),
                                              (230, 140, 220), (255, 210, 90)][i])
    if t > 0.6:
        g2 = pop(prog(t, 0.6, 0.5))
        d.rounded_rectangle([170, 680, 910, 840], 40, fill=WHITE)
        text_c(d, (540, 760), "Average: ₹400", font(int(70 * g2) + 1), DARK)
    if t > 2.0:
        g3 = pop(prog(t, 2.0, 0.5))
        text_c(d, (540, 960), "4 of 5 get LESS", font(int(80 * g3) + 1), RED)
        text_c(d, (540, 1080), "?!", font(int(80 * g3) + 1), th["accent"])


def s2(img, d, t, T, th):
    text_c(d, (540, 340), "Their pocket money", font(62), WHITE)
    bars(d, th, ease(prog(t, 0.2, 1.8)), base=1150, scale=0.44)


def s3(img, d, t, T, th):
    text_c(d, (540, 340), "Mean", font(72), th["accent"])
    g = pop(prog(t, 0.1, 0.5))
    text_c(d, (540, 470), "100 + 100 + 150 + 150 + 1500", font(int(46 * g) + 1, "sym"), WHITE)
    if t > 0.8:
        g2 = pop(prog(t, 0.8, 0.5))
        text_c(d, (540, 580), "= 2000", font(int(62 * g2) + 1, "sym"), WHITE)
    if t > 1.6:
        g3 = pop(prog(t, 1.6, 0.5))
        d.rounded_rectangle([210, 700, 870, 880], 40, fill=WHITE)
        text_c(d, (540, 790), "2000 ÷ 5 = ₹400", font(int(64 * g3) + 1, "sym"), DARK)


def s4(img, d, t, T, th):
    text_c(d, (540, 340), "One huge value", font(66), WHITE)
    bars(d, th, base=1150, scale=0.44, show_mean=True, mean_k=ease(prog(t, 0.2, 0.8)))
    if t > 1.0:
        g = pop(prog(t, 1.0, 0.5))
        d.rounded_rectangle([150, 470, 530, 550], 30, fill=th["accent"])
        text_c(d, (340, 510), "OUTLIER", font(int(52 * g) + 1), DARK)


def s5(img, d, t, T, th):
    text_c(d, (540, 340), "Median = the middle", font(64), th["accent"])
    g = pop(prog(t, 0.1, 0.4))
    for i, (a, x) in enumerate(zip(AMOUNTS, XS)):
        mid = i == 2
        k = ease(prog(t, 0.8, 0.6))
        y = 620
        col = th["accent"] if (mid and k > 0.5) else (90, 100, 160)
        r = 70 + (20 * k if mid else 0)
        d.ellipse([x - r, y - r, x + r, y + r], fill=col)
        text_c(d, (x, y), f"{a}", font(int((40 if a < 1000 else 34) * g) + 1, "semi"),
               DARK if (mid and k > 0.5) else WHITE)
    if t > 0.8:
        k = ease(prog(t, 0.8, 0.6))
        d.polygon([(540, 760), (515, 800), (565, 800)], fill=th["accent"])
    if t > 1.4:
        g2 = pop(prog(t, 1.4, 0.5))
        d.rounded_rectangle([250, 880, 830, 1050], 40, fill=WHITE)
        text_c(d, (540, 965), "median ₹150", font(int(66 * g2) + 1), DARK)


def s6(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.5))
    text_c(d, (540, 420), "One extreme value?", font(int(66 * g) + 1), WHITE)
    if t > 0.7:
        g2 = pop(prog(t, 0.7, 0.5))
        d.rounded_rectangle([140, 560, 940, 760], 40, fill=th["accent"])
        text_c(d, (540, 625), "The middle tells", font(int(58 * g2) + 1), DARK)
        text_c(d, (540, 700), "the real story", font(int(58 * g2) + 1), DARK)
    if t > 1.4:
        g3 = pop(prog(t, 1.4, 0.5))
        text_c(d, (330, 900), "mean ₹400", font(int(48 * g3) + 1, "semi"), RED)
        text_c(d, (750, 900), "median ₹150", font(int(48 * g3) + 1, "semi"), GREEN)


SCENES = [
    dict(say="Five friends average four hundred rupees in pocket money. But four of them get less!",
         show="Five friends average ₹400 in pocket money. But four of them get less!", draw=s1),
    dict(say="Their money: one hundred, one hundred, one fifty, one fifty, and fifteen hundred.",
         show="Their money: ₹100, ₹100, ₹150, ₹150 and ₹1,500.", draw=s2),
    dict(say="Total two thousand, shared by five: four hundred. That's the mean.",
         show="Total ₹2,000, shared by five: ₹400. That's the mean.", draw=s3),
    dict(say="One huge value pulled it up: an outlier.", draw=s4),
    dict(say="Line them up and pick the middle: one fifty. That's the median.",
         show="Line them up and pick the middle: ₹150. That's the median.", draw=s5),
    dict(say="When one value is extreme, the middle tells the real story.", draw=s6),
]

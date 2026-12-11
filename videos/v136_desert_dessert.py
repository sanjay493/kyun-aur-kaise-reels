import math
from engine import font, text_c, ease, pop, prog, clamp, W

SERIES = "english"
TITLE = "Desert or dessert? One S or two?"
WHITE, DARK = (255, 255, 255), (20, 30, 40)
SAND = (235, 190, 110)
SAND2 = (210, 160, 85)
JAMUN = (150, 60, 30)
SYRUP = (240, 170, 60)
PINK = (255, 150, 180)


def dunes(d, y=980, w=1.0):
    d.ellipse([140, y - 120, 640, y + 200], fill=SAND)
    d.ellipse([440, y - 80, 960, y + 220], fill=SAND2)
    d.rectangle([140, y + 60, 960, y + 160], fill=SAND2)


def sun(d, cx, cy, r=70):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 220, 90))


def camel(d, cx, cy, s=1.0):
    c = (150, 100, 50)
    d.ellipse([cx - 90 * s, cy - 40 * s, cx + 90 * s, cy + 40 * s], fill=c)          # body
    d.ellipse([cx - 60 * s, cy - 90 * s, cx + 10 * s, cy - 10 * s], fill=c)          # hump
    d.line([(cx + 80 * s, cy - 10 * s), (cx + 120 * s, cy - 90 * s)], fill=c, width=int(22 * s))  # neck
    d.ellipse([cx + 100 * s, cy - 120 * s, cx + 160 * s, cy - 80 * s], fill=c)      # head
    for dx in (-60, -30, 40, 70):
        d.line([(cx + dx * s, cy + 20 * s), (cx + dx * s, cy + 110 * s)], fill=c, width=int(14 * s))


def bowl(d, cx, cy, s=1.0, n=3):
    d.chord([cx - 170 * s, cy - 90 * s, cx + 170 * s, cy + 140 * s], 0, 180, fill=(240, 240, 250), outline=WHITE)
    d.rectangle([cx - 170 * s, cy + 20 * s, cx + 170 * s, cy + 30 * s], fill=SYRUP)
    for i in range(n):
        x = cx + (i - (n - 1) / 2) * 95 * s
        d.ellipse([x - 48 * s, cy - 55 * s, x + 48 * s, cy + 40 * s], fill=JAMUN)
        d.ellipse([x - 25 * s, cy - 40 * s, x - 5 * s, cy - 22 * s], fill=(200, 110, 70))


def word_ss(d, xy, word, size, hi, base=WHITE):
    """Draw a word, colouring the letters at indices in `hi`."""
    f = font(size, "bold")
    w = d.textlength(word, font=f)
    x = xy[0] - w / 2
    for i, ch in enumerate(word):
        d.text((x, xy[1]), ch, font=f, fill=hi[1] if i in hi[0] else base, anchor="lm")
        x += d.textlength(ch, font=f)


def s1(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.5))
    camel(d, 300, 560, 0.9 * g + 0.01)
    bowl(d, 790, 560, 0.8 * g + 0.01, 2)
    word_ss(d, (300, 760), "desert", 70, ({2}, th["accent"]))
    word_ss(d, (790, 760), "dessert", 70, ({2, 3}, th["accent"]))
    if t > 1.2:
        g2 = pop(prog(t, 1.2, 0.5))
        text_c(d, (540, 1000), "Why the extra S?", font(int(76 * g2) + 1, "bold"), th["accent"])


def s2(img, d, t, T, th):
    word_ss(d, (540, 340), "desert", 110, ({2}, th["accent"]))
    text_c(d, (540, 450), "one S", font(56, "bold"), th["soft"])
    sun(d, 800, 600)
    dunes(d, 900)
    camel(d, 420, 830, 0.8)
    if t > 0.8:
        g = pop(prog(t, 0.8, 0.5))
        text_c(d, (540, 1150), "dry, sandy land: the Thar", font(int(52 * g) + 1, "bold"), WHITE)


def s3(img, d, t, T, th):
    word_ss(d, (540, 340), "dessert", 110, ({2, 3}, th["accent"]))
    text_c(d, (540, 450), "two S's", font(56, "bold"), th["soft"])
    bowl(d, 540, 750, 1.2 * pop(prog(t, 0.2, 0.6)) + 0.01)
    if t > 0.8:
        g = pop(prog(t, 0.8, 0.5))
        text_c(d, (540, 1050), "sweet dish after a meal", font(int(56 * g) + 1, "bold"), WHITE)
        text_c(d, (540, 1140), "gulab jamun, kheer, ice cream", font(int(44 * g) + 1, "semi"), th["soft"])


def s4(img, d, t, T, th):
    text_c(d, (540, 330), "Memory trick", font(64, "bold"), WHITE)
    g = pop(prog(t, 0.2, 0.6))
    word_ss(d, (540, 560), "deSSert", int(130 * g) + 1, ({2, 3}, PINK))
    if t > 0.9:
        g2 = pop(prog(t, 0.9, 0.5))
        word_ss(d, (540, 790), "Sweet", int(110 * g2) + 1, ({0}, PINK))
        word_ss(d, (540, 930), "Stuff", int(110 * g2) + 1, ({0}, PINK))
    if t > 1.8:
        text_c(d, (540, 1110), "two S's = sweet stuff", font(54, "bold"), th["accent"])


def s5(img, d, t, T, th):
    text_c(d, (540, 330), "Use both", font(64, "bold"), WHITE)
    g = pop(prog(t, 0.2, 0.5))
    d.rounded_rectangle([110, 470, 970, 1010], 30, fill=(255, 255, 255, 40))
    lines = [("After a day in the", None), ("desert,", (SAND, {2})), ("we had kheer", None), ("for", None), ("dessert.", (PINK, {2, 3}))]
    rows = [["After a day in the"], ["desert,", "we had"], ["kheer for"], ["dessert."]]
    y = 560
    k = int(1 + 3 * ease(prog(t, 0.2, 1.6)))
    for r, row in enumerate(rows[:k]):
        f = font(66, "bold")
        txt = " ".join(row)
        if row[0] == "desert,":
            w = d.textlength(txt, font=f)
            x = 540 - w / 2
            word_ss(d, (x + d.textlength("desert,", font=f) / 2, y), "desert,", 66, ({2}, th["accent"]), SAND)
            d.text((x + d.textlength("desert, ", font=f), y), "we had", font=f, fill=WHITE, anchor="lm")
        elif row[0] == "dessert.":
            word_ss(d, (540, y), "dessert.", 66, ({2, 3}, th["accent"]), PINK)
        else:
            text_c(d, (540, y), txt, f, WHITE)
        y += 125


def small_dunes(d, cx, cy, s=1.0):
    d.ellipse([cx - 170 * s, cy - 70 * s, cx + 30 * s, cy + 70 * s], fill=SAND)
    d.ellipse([cx - 40 * s, cy - 50 * s, cx + 170 * s, cy + 70 * s], fill=SAND2)
    d.rectangle([cx - 170 * s, cy, cx + 170 * s, cy + 70 * s], fill=SAND2)


def s6(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.5))
    sun(d, 360, 480, 45 * g + 1)
    small_dunes(d, 300, 620, g + 0.01)
    text_c(d, (300, 820), "One S", font(int(70 * g) + 1, "bold"), SAND)
    text_c(d, (300, 910), "for sand", font(int(56 * g) + 1, "bold"), WHITE)
    if t > 0.9:
        g2 = pop(prog(t, 0.9, 0.5))
        bowl(d, 790, 600, 0.6 * g2 + 0.01, 2)
        text_c(d, (790, 820), "Two S's", font(int(70 * g2) + 1, "bold"), PINK)
        text_c(d, (790, 910), "sweet stuff", font(int(56 * g2) + 1, "bold"), WHITE)


SCENES = [
    dict(say="Camels live in the desert. Gulab jamun is a dessert. Why the extra S?", draw=s1),
    dict(say="Desert, with one S, is dry, sandy land, like the Thar.", draw=s2),
    dict(say="Dessert, with two S's, is the sweet dish after a meal.", draw=s3),
    dict(say="Here's the trick. The two S's stand for sweet stuff.", draw=s4),
    dict(say="Try it. After a day in the desert, we had kheer for dessert.", draw=s5),
    dict(say="One S for sand. Two S's for sweet stuff.", draw=s6),
]

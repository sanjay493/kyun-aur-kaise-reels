from engine import font, text_c, ease, pop, prog, clamp, W

SERIES = "money"
TITLE = "When will your money double? The Rule of 72"
WHITE, DARK = (255, 255, 255), (20, 30, 40)
COIN, COIN_EDGE = (250, 196, 70), (200, 140, 30)
GREEN = (120, 230, 140)


def coin(d, cx, cy, r=46):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=COIN, outline=COIN_EDGE, width=5)
    text_c(d, (cx, cy), "₹", font(int(r * 1.1), "bold"), (150, 100, 20))


def stack(d, cx, base, n, r=46):
    for i in range(n):
        coin(d, cx, base - i * 22, r)


def s1(img, d, t, T, th):
    text_c(d, (540, 330), "8% a year", font(70, "bold"), th["accent"])
    stack(d, 320, 800, 5)
    text_c(d, (320, 900), "today", font(44, "semi"), th["soft"])
    if t > 0.8:
        g = pop(prog(t, 0.8, 0.5))
        n = max(1, int(10 * g))
        stack(d, 760, 800, n)
        text_c(d, (760, 900), "double?", font(44, "semi"), th["soft"])
    if t > 1.5:
        g2 = pop(prog(t, 1.5, 0.5))
        text_c(d, (540, 1060), "When?", font(int(80 * g2) + 1, "bold"), WHITE)


def s2(img, d, t, T, th):
    text_c(d, (540, 330), "Divide 72 by the rate", font(62, "bold"), WHITE)
    g = pop(prog(t, 0.2, 0.5))
    text_c(d, (540, 620), "72 ÷ 8 = 9", font(int(130 * g) + 1, "bold"), th["accent"])
    if t > 1.2:
        g2 = pop(prog(t, 1.2, 0.5))
        text_c(d, (540, 820), "about 9 years", font(int(72 * g2) + 1, "bold"), WHITE)


def s3(img, d, t, T, th):
    text_c(d, (540, 330), "Check it", font(66, "bold"), WHITE)
    vals = [100, 108, 117, 126, 136, 147, 159, 171, 185, 200]
    x0, y0, bw = 140, 1000, 72
    k = ease(prog(t, 0.2, 2.0))
    shown = int(k * 10)
    for i in range(shown):
        h = vals[i] * 2.6
        col = GREEN if i == 9 else COIN
        d.rounded_rectangle([x0 + i * 82, y0 - h, x0 + i * 82 + bw, y0], 10, fill=col)
        text_c(d, (x0 + i * 82 + bw / 2, y0 + 40), str(i), font(34, "semi"), th["soft"])
    text_c(d, (540, 1100), "years", font(36, "reg"), th["soft"])
    text_c(d, (x0 + bw / 2, y0 - 290), "₹100", font(44, "bold"), WHITE)
    if shown >= 10:
        text_c(d, (x0 + 9 * 82 + bw / 2 - 40, y0 - 560), "≈ ₹200", font(48, "bold"), GREEN)


def s4(img, d, t, T, th):
    text_c(d, (540, 330), "Other rates", font(64, "bold"), WHITE)
    rows = [("6%", "72 ÷ 6 = 12 years", 0.2), ("12%", "72 ÷ 12 = 6 years", 1.0)]
    for i, (r, txt, st) in enumerate(rows):
        if t > st:
            g = pop(prog(t, st, 0.4))
            y = 600 + i * 240
            d.rounded_rectangle([100, y - 85, 980, y + 85], 35, fill=(255, 255, 255, 35))
            text_c(d, (220, y), r, font(int(70 * g) + 1, "bold"), th["accent"])
            text_c(d, (630, y), txt, font(int(54 * g) + 1, "bold"), WHITE)


def s5(img, d, t, T, th):
    text_c(d, (540, 330), "The fine print", font(64, "bold"), WHITE)
    items = [("✓", "compound interest", GREEN, 0.2), ("≈", "an estimate, not exact", th["accent"], 1.0)]
    for i, (m, txt, col, st) in enumerate(items):
        if t > st:
            g = pop(prog(t, st, 0.4))
            y = 600 + i * 220
            text_c(d, (190, y), m, font(int(90 * g) + 1, "sym"), col)
            d.text((270, y), txt, font=font(int(56 * g) + 1, "bold"), fill=WHITE, anchor="lm")


def s6(img, d, t, T, th):
    d.rounded_rectangle([90, 400, W - 90, 1080], 50, fill=(255, 255, 255, 30), outline=th["accent"], width=6)
    g = pop(prog(t, 0.1, 0.5))
    text_c(d, (540, 560), "Rule of 72", font(int(100 * g) + 1, "bold"), th["accent"])
    if t > 0.7:
        g2 = pop(prog(t, 0.7, 0.5))
        text_c(d, (540, 760), "72 ÷ rate", font(int(80 * g2) + 1, "bold"), WHITE)
        text_c(d, (540, 880), "= years to double", font(int(60 * g2) + 1, "semi"), th["soft"])


SCENES = [
    dict(say="Your money grows at eight percent a year. When will it double?",
         show="Your money grows at 8% a year. When will it double?", draw=s1),
    dict(say="Divide seventy-two by the rate. Seventy-two divided by eight is nine: about nine years.",
         show="Divide 72 by the rate. 72 ÷ 8 = 9: about 9 years.", draw=s2),
    dict(say="Check: one hundred rupees grows to almost two hundred in nine years.",
         show="Check: ₹100 grows to almost ₹200 in 9 years.", draw=s3),
    dict(say="At six percent? Twelve years. At twelve percent? Just six.",
         show="At 6%? 12 years. At 12%? Just 6.", draw=s4),
    dict(say="It works for compound interest, and it's an estimate, not exact.", draw=s5),
    dict(say="Rule of seventy-two: divide, and see when your money doubles.",
         show="Rule of 72: divide, and see when your money doubles.", draw=s6),
]

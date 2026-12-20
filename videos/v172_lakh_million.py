from engine import font, text_c, ease, pop, prog

SERIES = "maths"
TITLE = "₹100 crore or ₹1 billion? Same number"
WHITE, DARK = (255, 255, 255), (25, 30, 45)
CYAN, GREEN, PINK = (110, 215, 255), (130, 230, 140), (255, 140, 180)

INDIAN = "1,00,00,00,000"      # 100 crore
INTL = "1,000,000,000"         # 1 billion


def digits_row(d, s, y, size, col, comma_col, k=1.0):
    f = font(size, "sym")
    total = d.textlength(s, font=f)
    x = 540 - total / 2
    for ch in s:
        w = d.textlength(ch, font=f)
        if ch == ",":
            if k > 0:
                d.text((x + w / 2, y), ch, font=f, fill=comma_col, anchor="mm")
        else:
            d.text((x + w / 2, y), ch, font=f, fill=col, anchor="mm")
        x += w


def tag(d, y, s, col, g=1.0, size=52):
    f = font(int(size * g) + 1)
    tw = d.textlength(s, font=f)
    d.rounded_rectangle([540 - tw / 2 - 40, y - 52, 540 + tw / 2 + 40, y + 52], 40, fill=col)
    text_c(d, (540, y), s, f, DARK)


def s1(img, d, t, T, th):
    g1 = pop(prog(t, 0.2, 0.5))
    d.rounded_rectangle([140, 380, 940, 560], 40, fill=(255, 255, 255, 40), outline=th["accent"], width=5)
    text_c(d, (540, 430), "Film earns", font(40, "semi"), th["soft"])
    text_c(d, (540, 500), "₹100 crore", font(int(64 * g1) + 1, "sym"), th["accent"])
    if t > 1.2:
        g2 = pop(prog(t, 1.2, 0.5))
        d.rounded_rectangle([140, 640, 940, 820], 40, fill=(255, 255, 255, 40), outline=CYAN, width=5)
        text_c(d, (540, 690), "Foreign website", font(40, "semi"), th["soft"])
        text_c(d, (540, 760), "₹1 billion", font(int(64 * g2) + 1, "sym"), CYAN)
    if t > 2.2:
        g3 = pop(prog(t, 2.2, 0.5))
        text_c(d, (540, 990), "Who's right?", font(int(80 * g3) + 1), WHITE)


def s2(img, d, t, T, th):
    text_c(d, (540, 340), "Both!", font(80), th["accent"])
    digits_row(d, INDIAN, 600, 82, WHITE, th["accent"], ease(prog(t, 0.4, 0.4)))
    digits_row(d, INTL, 820, 82, WHITE, CYAN, ease(prog(t, 0.9, 0.4)))
    if t > 1.5:
        g = pop(prog(t, 1.5, 0.5))
        tag(d, 1060, "same number, different commas", WHITE, g, 44)


def groups(d, y, parts, labels, cols, k):
    f = font(76, "sym")
    s = ",".join(parts)
    total = d.textlength(s, font=f)
    x = 540 - total / 2
    for i, p in enumerate(parts):
        w = d.textlength(p, font=f)
        gi = ease(prog(k, 0.15 * i, 0.3))
        d.text((x, y), p, font=f, fill=WHITE, anchor="lm")
        if gi > 0:
            d.line([(x + 4, y + 60), (x + 4 + (w - 8) * gi, y + 60)], fill=cols[i], width=10)
        if gi >= 1 and labels[i]:
            text_c(d, (x + w / 2, y + 110), labels[i], font(30, "semi"), cols[i])
        x += w
        if i < len(parts) - 1:
            d.text((x, y), ",", font=f, fill=th_accent[0], anchor="lm")
            x += d.textlength(",", font=f)


th_accent = [WHITE]


def s3(img, d, t, T, th):
    th_accent[0] = th["accent"]
    text_c(d, (540, 340), "Indian system", font(58), th["accent"])
    text_c(d, (540, 420), "3, then 2, 2, 2…", font(46, "sym"), th["soft"])
    parts = ["1", "00", "00", "00", "000"]
    labels = ["", "crore", "", "lakh", "thousand"]
    cols = [WHITE, th["accent"], PINK, GREEN, CYAN]
    groups(d, 700, parts, ["", "", "", "", ""], cols, t)
    # labels placed under the right groups, spaced so they never collide
    f = font(76, "sym")
    xs, x = [], 540 - d.textlength(",".join(parts), font=f) / 2
    for i, p in enumerate(parts):
        w = d.textlength(p, font=f)
        xs.append(x + w / 2)
        x += w + d.textlength(",", font=f)
    if t > 1.0:
        g = pop(prog(t, 1.0, 0.5))
        for i, lab in ((4, "ones"), (3, "thousand"), (2, "lakh"), (1, "crore")):
            text_c(d, (xs[i], 830 + (60 if i % 2 else 0)), lab, font(int(36 * g) + 1, "semi"), cols[i])
    if t > 2.0:
        tag(d, 1080, "100 crore", th["accent"], pop(prog(t, 2.0, 0.5)))


def s4(img, d, t, T, th):
    th_accent[0] = CYAN
    text_c(d, (540, 340), "International system", font(58), CYAN)
    text_c(d, (540, 420), "3, 3, 3…", font(46, "sym"), th["soft"])
    parts = ["1", "000", "000", "000"]
    cols = [th["accent"], PINK, GREEN, CYAN]
    groups(d, 700, parts, ["", "", "", ""], cols, t)
    f = font(76, "sym")
    xs, x = [], 540 - d.textlength(",".join(parts), font=f) / 2
    for i, p in enumerate(parts):
        w = d.textlength(p, font=f)
        xs.append(x + w / 2)
        x += w + d.textlength(",", font=f)
    if t > 1.0:
        g = pop(prog(t, 1.0, 0.5))
        for i, lab in ((3, "ones"), (2, "thousand"), (1, "million"), (0, "billion")):
            text_c(d, (xs[i], 830 + (60 if i % 2 == 0 else 0)), lab, font(int(36 * g) + 1, "semi"), cols[i])
    if t > 2.0:
        tag(d, 1080, "1 billion", CYAN, pop(prog(t, 2.0, 0.5)))


def s5(img, d, t, T, th):
    rows = [("10 lakh", "1 million", "10,00,000", "1,000,000"),
            ("1 crore", "10 million", "1,00,00,000", "10,000,000")]
    for i, (a, b, na, nb) in enumerate(rows):
        g = pop(prog(t, 0.3 + 1.0 * i, 0.5))
        y = 480 + i * 330
        d.rounded_rectangle([110, y - 110, 970, y + 130], 40, fill=(255, 255, 255, 35),
                            outline=th["accent"], width=5)
        text_c(d, (300, y - 30), a, font(int(58 * g) + 1), th["accent"])
        text_c(d, (540, y - 30), "=", font(int(58 * g) + 1, "sym"), WHITE)
        text_c(d, (790, y - 30), b, font(int(58 * g) + 1), CYAN)
        text_c(d, (300, y + 60), na, font(int(36 * g) + 1, "sym"), th["soft"])
        text_c(d, (790, y + 60), nb, font(int(36 * g) + 1, "sym"), th["soft"])


def s6(img, d, t, T, th):
    text_c(d, (540, 340), "100 crore = 1 billion", font(56, "sym"), WHITE)
    s = "1000000000"
    f = font(96, "sym")
    total = d.textlength(s, font=f)
    x = 540 - total / 2
    for i, ch in enumerate(s):
        w = d.textlength(ch, font=f)
        col = WHITE
        if i > 0:
            g = prog(t, 0.3 + 0.18 * (i - 1), 0.2)
            if g > 0:
                col = th["accent"]
                text_c(d, (x + w / 2, 720), str(i), font(34, "semi"), th["accent"])
        d.text((x + w / 2, 620), ch, font=f, fill=col, anchor="mm")
        x += w
    if t > 2.0:
        g = pop(prog(t, 2.0, 0.5))
        text_c(d, (540, 830), "9 zeroes", font(int(56 * g) + 1), th["accent"])
    if t > 2.6:
        tag(d, 1060, "count the zeroes", WHITE, pop(prog(t, 2.6, 0.5)), 56)


SCENES = [
    dict(say="A film earns a hundred crore rupees. A foreign website says one billion. Who's right?",
         show="A film earns ₹100 crore. A foreign website says ₹1 billion. Who's right?", draw=s1),
    dict(say="Both. Same number, commas in different places.", draw=s2),
    dict(say="India groups digits as three, then two, two, two: thousand, lakh, crore.",
         show="India groups digits as 3, then 2, 2, 2: thousand, lakh, crore.", draw=s3),
    dict(say="The international system groups in threes: thousand, million, billion.", draw=s4),
    dict(say="So ten lakh equals one million, and one crore equals ten million.",
         show="So 10 lakh = 1 million, and 1 crore = 10 million.", draw=s5),
    dict(say="A hundred crore? Nine zeroes, one billion. Count the zeroes, not the commas.",
         show="100 crore? Nine zeroes, 1 billion. Count the zeroes, not the commas.", draw=s6),
]

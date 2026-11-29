from engine import font, text_c, ease, pop, prog, clamp, W

SERIES = "english"
TITLE = "Stationary or stationery?"
WHITE = (255, 255, 255)
PAPER, INK = (250, 244, 228), (40, 40, 60)
RED, GREEN = (255, 110, 110), (140, 230, 140)
BUS = (250, 190, 50)


def school_list(d, word, ok, k=1.0):
    d.rounded_rectangle([200, 430, 880, 1000], 30, fill=PAPER)
    text_c(d, (540, 500), "School list", font(52, "bold"), INK)
    d.line([(260, 545), (820, 545)], fill=(200, 190, 170), width=3)
    rows = ["1. Notebooks (6)", "2. Geometry box", "3. Buy " + word]
    for i, r in enumerate(rows):
        if k > i / 3:
            d.text((260, 600 + i * 110), r, font=font(48, "semi"), fill=INK)
    if ok is not None and k >= 1:
        f = font(48, "semi")
        x0 = 260 + d.textlength("3. Buy ", font=f)
        x1 = 260 + d.textlength("3. Buy " + word, font=f)
        col = GREEN if ok else RED
        d.rounded_rectangle([x0 - 8, 815, x1 + 8, 885], 14, outline=col, width=6)
        text_c(d, (540, 940), "correct" if ok else "wrong word!", font(46, "bold"), col)


def bus(d, x, y):
    d.rounded_rectangle([x, y, x + 420, y + 190], 30, fill=BUS)
    for i in range(4):
        d.rounded_rectangle([x + 25 + i * 95, y + 30, x + 100 + i * 95, y + 95], 10, fill=(170, 220, 250))
    for wx in (x + 90, x + 330):
        d.ellipse([wx - 45, y + 150, wx + 45, y + 240], fill=(40, 40, 50))
        d.ellipse([wx - 18, y + 177, wx + 18, y + 213], fill=(160, 160, 170))
    text_c(d, (x + 210, y + 130), "SCHOOL BUS", font(36, "bold"), INK)


def two(d, y, a, b, f, th):
    wa, wb = d.textlength(a, font=f), d.textlength(b, font=f)
    x = 540 - (wa + wb) / 2
    d.text((x, y), a, font=f, fill=WHITE, anchor="lm")
    d.text((x + wa, y), b, font=f, fill=th["accent"], anchor="lm")


def s1(img, d, t, T, th):
    text_c(d, (540, 340), "Spot the mistake", font(66, "bold"), th["accent"])
    school_list(d, "stationary", False if t > 1.6 else None, ease(prog(t, 0.1, 1.2)))


def s2(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.5))
    two(d, 340, "station", "ary", font(int(80 * g) + 1, "bold"), th)
    text_c(d, (540, 450), "= not moving", font(60, "semi"), WHITE)
    bus(d, 330, 700)
    if t > 1.2:
        g2 = pop(prog(t, 1.2, 0.5))
        d.rounded_rectangle([340, 1030, 740, 1110], 40, fill=th["accent"])
        text_c(d, (540, 1070), "STOPPED", font(int(48 * g2) + 1, "bold"), INK)


def s3(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.5))
    two(d, 340, "station", "ery", font(int(80 * g) + 1, "bold"), th)
    text_c(d, (540, 450), "= paper, envelopes, pens", font(54, "semi"), WHITE)
    k = ease(prog(t, 0.4, 0.8))
    # envelope
    if k > 0:
        d.rectangle([160, 640, 460, 840], fill=PAPER)
        d.line([(160, 640), (310, 750), (460, 640)], fill=(180, 170, 150), width=6)
    # sheets of paper
    if k > 0.4:
        for i in range(3):
            d.rectangle([540 + i * 18, 600 + i * 18, 740 + i * 18, 860 + i * 18], fill=PAPER, outline=(190, 180, 160), width=3)
    # pens
    if k > 0.8:
        for i, col in enumerate(((80, 120, 230), (230, 80, 80))):
            x = 830 + i * 60
            d.rounded_rectangle([x, 600, x + 30, 880], 12, fill=col)
            d.polygon([(x, 880), (x + 30, 880), (x + 15, 920)], fill=(235, 210, 170))
    if t > 1.4:
        text_c(d, (540, 1060), "the stationery shop", font(56, "bold"), th["accent"])


def s4(img, d, t, T, th):
    text_c(d, (540, 340), "The trick", font(70, "bold"), th["accent"])
    f = font(84, "bold")
    words = [("pap", "er", 0.2), ("lett", "er", 0.6), ("station", "ery", 1.0)]
    for i, (a, b, st) in enumerate(words):
        if t > st:
            g = pop(prog(t, st, 0.4))
            ff = font(int(84 * g) + 1, "bold")
            y = 560 + i * 170
            wa = d.textlength(a, font=ff); wb = d.textlength(b, font=ff)
            x = 540 - (wa + wb) / 2
            d.text((x, y), a, font=ff, fill=WHITE, anchor="lm")
            d.text((x + wa, y), b, font=ff, fill=th["accent"], anchor="lm")
    if t > 1.6:
        text_c(d, (540, 1100), "all have E R", font(60, "bold"), WHITE)


def s5(img, d, t, T, th):
    text_c(d, (540, 340), "Fixed!", font(70, "bold"), GREEN)
    school_list(d, "stationery", True, 1.0)
    if t > 1.0:
        g = pop(prog(t, 1.0, 0.5))
        text_c(d, (540, 1110), "The bus? Stationary.", font(int(56 * g) + 1, "bold"), th["accent"])


def s6(img, d, t, T, th):
    d.rounded_rectangle([90, 330, W - 90, 1100], 50, fill=(255, 255, 255, 30), outline=th["accent"], width=6)
    g = pop(prog(t, 0.1, 0.45))
    f = font(int(90 * g) + 1, "bold")
    two(d, 560, "pap", "er", f, th)
    if t > 0.6:
        g2 = pop(prog(t, 0.6, 0.45))
        f2 = font(int(90 * g2) + 1, "bold")
        two(d, 740, "station", "ery", f2, th)
        text_c(d, (540, 900), "(not moving: stationary)", font(int(48 * g2) + 1, "semi"), th["soft"])


SCENES = [
    dict(say="Your school list says: buy stationary. Can you spot the mistake?", draw=s1),
    dict(say="Stationary, with an A, means not moving. A parked bus is stationary.", draw=s2),
    dict(say="Stationery, with an E, is paper, envelopes and pens. What you buy at the stationery shop.", draw=s3),
    dict(say="The trick: stationery has E, R, just like paper and letter.",
         show="The trick: stationery has ER, just like paper and letter.", draw=s4),
    dict(say="So the list should say: buy stationery. The bus? Stationary.", draw=s5),
    dict(say="Paper has E R. So does stationery.", show="Paper has ER. So does stationery.", draw=s6),
]

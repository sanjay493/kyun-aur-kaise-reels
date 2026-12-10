from engine import font, text_c, ease, pop, prog

SERIES = "india"
TITLE = "The Indian woman who changed 'all men' to 'all human beings'"
WHITE, DARK, PAPER = (255, 255, 255), (30, 35, 50), (252, 246, 228)
RED, GREEN = (215, 50, 50), (20, 130, 70)
SKIN = (200, 145, 105)


def paper(d, y0=430, y1=1080):
    d.rounded_rectangle([130, y0, 950, y1], 24, fill=PAPER)
    d.rectangle([130, y0 + 60, 950, y0 + 70], fill=(70, 130, 200))


def woman(d, cx, cy, s=1.0, saree=(225, 120, 50)):
    d.ellipse([cx + 40 * s, cy - 70 * s, cx + 130 * s, cy + 20 * s], fill=(35, 28, 28))  # bun
    d.rounded_rectangle([cx - 150 * s, cy + 110 * s, cx + 150 * s, cy + 420 * s], int(70 * s), fill=(250, 240, 225))
    d.polygon([(cx - 130 * s, cy + 130 * s), (cx - 20 * s, cy + 110 * s), (cx + 150 * s, cy + 420 * s),
               (cx - 150 * s, cy + 420 * s)], fill=saree)
    d.rectangle([cx - 28 * s, cy + 70 * s, cx + 28 * s, cy + 130 * s], fill=SKIN)
    d.ellipse([cx - 100 * s, cy - 105 * s, cx + 100 * s, cy + 100 * s], fill=SKIN)
    d.chord([cx - 106 * s, cy - 118 * s, cx + 106 * s, cy + 60 * s], 180, 360, fill=(35, 28, 28))
    d.ellipse([cx - 8 * s, cy - 18 * s, cx + 8 * s, cy - 2 * s], fill=RED)
    for x in (-38, 38):
        d.ellipse([cx + (x - 10) * s, cy + 5 * s, cx + (x + 10) * s, cy + 27 * s], fill=DARK)
    d.arc([cx - 40 * s, cy + 25 * s, cx + 40 * s, cy + 75 * s], 20, 160, fill=(120, 40, 50), width=int(7 * s))


def s1(img, d, t, T, th):
    text_c(d, (540, 340), "Who changed this line?", font(64), WHITE)
    paper(d)
    text_c(d, (540, 620), "All", font(100), DARK)
    if t > 0.5:
        g = pop(prog(t, 0.5, 0.5))
        text_c(d, (540, 800), "men", font(int(150 * g) + 1), RED)
        d.rounded_rectangle([340, 690, 740, 910], 30, outline=RED, width=8)
    text_c(d, (540, 1000), "…?", font(70), DARK)


def s2(img, d, t, T, th):
    text_c(d, (540, 340), "After World War II", font(66), WHITE)
    cx, cy, r = 540, 680, 210
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(70, 130, 200))
    for k in (0.35, 0.75):
        d.ellipse([cx - r * k, cy - r, cx + r * k, cy + r], outline=WHITE, width=6)
    for k in (-0.5, 0, 0.5):
        w = r * (1 - k * k) ** 0.5
        d.line([(cx - w, cy + r * k), (cx + w, cy + r * k)], fill=WHITE, width=6)
    if t > 0.9:
        g = pop(prog(t, 0.9, 0.5))
        text_c(d, (540, 990), "United Nations", font(int(66 * g) + 1), th["accent"])
        text_c(d, (540, 1090), "rights for everyone", font(int(56 * g) + 1), WHITE)


def s3(img, d, t, T, th):
    text_c(d, (540, 340), "An early draft", font(66), WHITE)
    paper(d)
    text_c(d, (540, 610), "All men", font(110), RED)
    text_c(d, (540, 770), "are born free", font(74), DARK)
    text_c(d, (540, 880), "and equal", font(74), DARK)
    if t > 1.0:
        k = ease(prog(t, 1.0, 0.6))
        d.line([(300, 690), (300 + 480 * k, 690)], fill=RED, width=10)


def s4(img, d, t, T, th):
    text_c(d, (540, 340), "Hansa Mehta", font(80), th["accent"])
    text_c(d, (540, 430), "India's delegate", font(52, "semi"), WHITE)
    woman(d, 330, 650, 1.15)
    x0 = 590
    d.rounded_rectangle([x0, 620, 1000, 900], 24, fill=PAPER)
    text_c(d, (795, 760), "men", font(110), DARK)
    if t > 1.2:
        k = ease(prog(t, 1.2, 0.5))
        d.line([(650, 770), (650 + 290 * k, 770)], fill=RED, width=14)


def s5(img, d, t, T, th):
    text_c(d, (540, 340), "The final words", font(66), WHITE)
    paper(d)
    g = pop(prog(t, 0.2, 0.5))
    text_c(d, (540, 600), "All", font(90), DARK)
    text_c(d, (540, 720), "human beings", font(int(96 * g) + 1), GREEN)
    text_c(d, (540, 860), "are born free", font(70), DARK)
    text_c(d, (540, 960), "and equal", font(70), DARK)


def s6(img, d, t, T, th):
    text_c(d, (540, 340), "Human Rights Day", font(72), th["accent"])
    d.rounded_rectangle([300, 450, 780, 950], 40, fill=PAPER)
    d.rounded_rectangle([300, 450, 780, 580], 40, fill=RED)
    d.rectangle([300, 530, 780, 580], fill=RED)
    text_c(d, (540, 516), "DECEMBER", font(60), WHITE)
    g = pop(prog(t, 0.1, 0.5))
    text_c(d, (540, 770), "10", font(int(230 * g) + 1), DARK)
    if t > 1.0:
        text_c(d, (540, 1060), "adopted in 1948", font(58), WHITE)


def s7(img, d, t, T, th):
    text_c(d, (540, 340), "Choose words that", font(64), WHITE)
    g = pop(prog(t, 0.3, 0.5))
    text_c(d, (540, 450), "include everyone", font(int(84 * g) + 1), th["accent"])
    cols = [(240, 110, 90), (90, 170, 240), (250, 200, 80), (120, 210, 140), (200, 140, 230)]
    tones = [(200, 145, 105), (235, 190, 150), (150, 100, 70), (215, 165, 125), (120, 80, 60)]
    for i in range(5):
        g2 = pop(prog(t, 0.2 + 0.15 * i, 0.4))
        x = 180 + i * 180
        y = 820 + (1 - g2) * 60
        d.rounded_rectangle([x - 78, y + 70, x + 78, y + 320], 60, fill=cols[i])
        if i % 2 == 0:  # long hair
            d.rounded_rectangle([x - 78, y - 60, x + 78, y + 120], 50, fill=(35, 28, 28))
        d.ellipse([x - 68, y - 68, x + 68, y + 68], fill=tones[i])
        d.chord([x - 72, y - 78, x + 72, y + 40], 180, 360, fill=(35, 28, 28))
        for ex in (-24, 24):
            d.ellipse([x + ex - 8, y + 2, x + ex + 8, y + 18], fill=DARK)
        d.arc([x - 28, y + 12, x + 28, y + 48], 20, 160, fill=DARK, width=5)


SCENES = [
    dict(say="A world-famous promise almost began with, all men. Who changed it?",
         show="A world-famous promise almost began with \"All men\". Who changed it?", draw=s1),
    dict(say="After World War Two, the United Nations began writing a declaration of human rights.",
         show="After World War II, the United Nations began writing a declaration of human rights.", draw=s2),
    dict(say="A draft said, all men are born free and equal.",
         show="A draft said, \"All men are born free and equal.\"", draw=s3),
    dict(say="India's delegate, Hunsa Mehta, is widely credited with changing that.",
         show="India's delegate, Hansa Mehta, is widely credited with changing that.", draw=s4),
    dict(say="It became, all human beings.", show="It became, \"All human beings.\"", draw=s5),
    dict(say="It was adopted on the tenth of December, nineteen forty-eight. So today is Human Rights Day.",
         show="It was adopted on 10 December 1948. So 10 December is Human Rights Day.", draw=s6),
    dict(say="Choose words that leave nobody out.", draw=s7),
]
SCENES[5]["say"] = "It was adopted on ten December, nineteen forty-eight. So ten December is Human Rights Day."

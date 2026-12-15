from engine import font, text_c, ease, pop, prog

SERIES = "study"
TITLE = "Want to remember a word? Draw it"
WHITE, DARK = (255, 255, 255), (30, 30, 45)
PAPER, LINE = (250, 248, 240), (200, 215, 235)
RED, GREEN, BROWN = (225, 60, 60), (90, 180, 90), (120, 80, 40)
PEN = (40, 60, 140)


def paper(d, x0, y0, x1, y1, lines=True):
    d.rounded_rectangle([x0, y0, x1, y1], 24, fill=PAPER)
    if lines:
        for y in range(y0 + 60, y1 - 20, 50):
            d.line([(x0 + 20, y), (x1 - 20, y)], fill=LINE, width=3)


def apple(d, cx, cy, s=1.0, k=1.0):
    """sketchy apple drawn progressively (k 0..1)"""
    r = 90 * s
    if k > 0:
        d.arc([cx - r, cy - r * 0.9, cx + r, cy + r], 0, int(360 * min(1, k * 1.5)), fill=RED, width=int(10 * s))
    if k > 0.6:
        d.line([(cx, cy - r * 0.85), (cx + 10 * s, cy - r * 1.3)], fill=BROWN, width=int(9 * s))
    if k > 0.8:
        d.ellipse([cx + 14 * s, cy - r * 1.35, cx + 60 * s, cy - r * 1.1], fill=GREEN)


def s1(img, d, t, T, th):
    text_c(d, (540, 330), "New words to learn?", font(70), WHITE)
    g = pop(prog(t, 0.3, 0.5))
    paper(d, 140, 440, 520, 980)
    text_c(d, (330, 520), "write", font(int(52 * g) + 1, "semi"), PEN)
    for i in range(4):
        text_c(d, (330, 610 + i * 85), "apple", font(int(46 * g) + 1, "reg"), PEN)
    paper(d, 560, 440, 940, 980, lines=False)
    text_c(d, (750, 520), "draw", font(int(52 * g) + 1, "semi"), PEN)
    apple(d, 750, 730, 1.3, ease(prog(t, 0.8, 1.6)))
    if t > 2.4:
        text_c(d, (750, 1060), "try this!", font(int(54 * pop(prog(t, 2.4, 0.5))) + 1), th["accent"])


def s2(img, d, t, T, th):
    text_c(d, (540, 330), "University of Waterloo", font(58), WHITE)
    text_c(d, (540, 410), "Canada", font(48, "semi"), th["soft"])
    words = ["apple", "chair", "kite", "shoe"]
    for i, w in enumerate(words):
        g = pop(prog(t, 0.4 + 0.3 * i, 0.4))
        x, y = 300 + (i % 2) * 480, 600 + (i // 2) * 220
        d.rounded_rectangle([x - 190, y - 70, x + 190, y + 70], 30, fill=WHITE)
        text_c(d, (x, y), w, font(int(60 * g) + 1), DARK)
    text_c(d, (540, 1090), "simple words", font(48, "semi"), th["soft"])


def s3(img, d, t, T, th):
    text_c(d, (540, 330), "Each word:", font(70), WHITE)
    paper(d, 120, 440, 520, 980)
    k = prog(t, 0.2, 2.0)
    n = int(1 + k * 6)
    for i in range(n):
        text_c(d, (320, 500 + i * 70), "apple", font(44, "reg"), PEN)
    text_c(d, (320, 1050), "write it out", font(46, "semi"), WHITE)
    paper(d, 560, 440, 960, 980, lines=False)
    apple(d, 760, 720, 1.4, ease(prog(t, 0.2, 1.6)))
    text_c(d, (760, 1050), "or draw it", font(46, "semi"), WHITE)


def s4(img, d, t, T, th):
    text_c(d, (540, 330), "Words recalled later", font(64), WHITE)
    base = 1060
    gw = ease(prog(t, 0.3, 0.8))
    gd = ease(prog(t, 0.8, 1.0))
    d.rounded_rectangle([230, base - 220 * gw - 1, 450, base], 20, fill=(150, 170, 210))
    d.rounded_rectangle([630, base - 470 * gd - 1, 850, base], 20, fill=th["accent"])
    d.line([(160, base), (920, base)], fill=WHITE, width=6)
    text_c(d, (340, base + 50), "written", font(46, "semi"), WHITE)
    text_c(d, (740, base + 50), "drawn", font(46, "semi"), WHITE)
    if t > 2.0:
        g = pop(prog(t, 2.0, 0.5))
        text_c(d, (540, 470), "often 2× or more", font(int(64 * g) + 1, "sym"), th["accent"])
    text_c(d, (540, 1170), "illustration", font(28, "reg"), th["soft"])


def s5(img, d, t, T, th):
    text_c(d, (540, 330), "Messy is fine", font(76), WHITE)
    paper(d, 190, 450, 890, 960, lines=False)
    # very rough stick-figure apple and kite
    apple(d, 380, 700, 1.0, 1.0)
    d.polygon([(720, 560), (800, 680), (720, 800), (640, 680)], outline=PEN, width=8)
    d.line([(720, 800), (690, 880), (740, 920)], fill=PEN, width=5)
    if t > 1.0:
        g = pop(prog(t, 1.0, 0.5))
        text_c(d, (540, 1060), "art skill didn't matter", font(int(54 * g) + 1, "semi"), th["accent"])


def s6(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.5))
    d.rounded_rectangle([140, 520, 940, 800], 50, fill=th["accent"])
    text_c(d, (540, 610), "Draw it", font(int(90 * g) + 1), DARK)
    text_c(d, (540, 720), "to remember it", font(int(64 * g) + 1, "semi"), DARK)
    apple(d, 540, 960, 0.9, ease(prog(t, 0.6, 1.2)))


SCENES = [
    dict(say="Trying to remember new words? Don't just write them. Draw them.", draw=s1),
    dict(say="Researchers in Canada gave students simple words, like apple.", draw=s2),
    dict(say="For each word, students either drew it, or wrote it out again and again.", draw=s3),
    dict(say="Later, they often recalled more than twice as many drawn words as written ones.", draw=s4),
    dict(say="Even quick, messy drawings worked. Art skill didn't matter.", draw=s5),
    dict(say="So next time, draw it to remember it.", draw=s6),
]

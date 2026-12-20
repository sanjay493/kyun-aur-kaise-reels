from engine import font, text_c, ease, pop, prog

SERIES = "teen"
TITLE = "Nervous? Talk to yourself by name"
WHITE, DARK = (255, 255, 255), (25, 30, 45)
RED, GREEN, CYAN = (255, 120, 120), (130, 230, 140), (110, 215, 255)
SKIN, HAIR = (225, 170, 130), (40, 28, 28)


def head(d, cx, cy, r=110, smile=0.0, col=(250, 250, 255)):
    d.rounded_rectangle([cx - r * 1.2, cy + r * 0.8, cx + r * 1.2, cy + r * 2.4], int(r * 0.6), fill=col)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=SKIN)
    d.chord([cx - r - 6, cy - r - 14, cx + r + 6, cy + r * 0.5], 180, 360, fill=HAIR)
    for ex in (-0.35, 0.35):
        x = cx + ex * r
        d.ellipse([x - 10, cy - 6, x + 10, cy + 14], fill=(30, 30, 30))
    if smile > 0.5:
        d.arc([cx - 35, cy + 15, cx + 35, cy + 60], 20, 160, fill=(120, 40, 50), width=7)
    else:
        d.arc([cx - 30, cy + 40, cx + 30, cy + 75], 200, 340, fill=(120, 40, 50), width=7)


def bubble(d, x0, y0, x1, y1, tail, fill):
    d.rounded_rectangle([x0, y0, x1, y1], 40, fill=fill)
    tx, ty = tail
    d.polygon([(tx - 25, y1 - 5), (tx + 25, y1 - 5), (tx - 10, y1 + 50)], fill=fill)


def s1(img, d, t, T, th):
    text_c(d, (540, 330), "Speech tomorrow", font(52), th["soft"])
    head(d, 540, 800, 110)
    g = pop(prog(t, 0.3, 0.5))
    if g > 0:
        bubble(d, 170, 430, 910, 620, (480, 620), WHITE)
        text_c(d, (540, 525), "“I'll mess up…”", font(int(60 * g) + 1), DARK)
    if t > 1.6:
        g2 = pop(prog(t, 1.6, 0.5))
        d.rounded_rectangle([200, 1100, 880, 1190], 40, fill=th["accent"])
        text_c(d, (540, 1145), "change one word", font(int(48 * g2) + 1), DARK)


def s2(img, d, t, T, th):
    head(d, 540, 850, 100, smile=1.0 if t > 0.9 else 0.0)
    bubble(d, 110, 360, 970, 700, (480, 700), WHITE)
    k = ease(prog(t, 0.4, 0.5))
    if k < 1:
        text_c(d, (540, 450), "“I'll mess up”", font(56), DARK)
        d.line([(300, 450), (300 + 480 * k, 450)], fill=RED, width=10)
    else:
        g = pop(prog(t, 0.9, 0.5))
        text_c(d, (540, 470), "“Riya, you've", font(int(58 * g) + 1), DARK)
        text_c(d, (540, 550), "practised this.", font(int(58 * g) + 1), DARK)
        text_c(d, (540, 630), "You can do it.”", font(int(52 * g) + 1), (40, 140, 80))
    if t > 0.9:
        d.rounded_rectangle([280, 1120, 800, 1195], 36, fill=th["accent"])
        text_c(d, (540, 1157), "“I” → your name", font(44, "sym"), DARK)


def s3(img, d, t, T, th):
    text_c(d, (540, 320), "Before a speech…", font(52), WHITE)
    # stage + mic + speaker
    d.rectangle([140, 920, 940, 960], fill=(120, 80, 60))
    head(d, 540, 660, 95, smile=1.0)
    d.line([(690, 920), (690, 720)], fill=(200, 200, 210), width=8)
    d.ellipse([668, 690, 712, 740], fill=(60, 60, 70))
    # nerves meter going down
    k = ease(prog(t, 0.6, 1.4))
    text_c(d, (540, 1020), "nerves", font(40, "semi"), th["soft"])
    d.rounded_rectangle([240, 1060, 840, 1110], 25, fill=(255, 255, 255, 40))
    w = int(600 * (0.85 - 0.45 * k))
    d.rounded_rectangle([240, 1060, 240 + w, 1110], 25, fill=RED if k < 0.5 else GREEN)
    if k >= 1:
        text_c(d, (540, 1170), "felt calmer", font(44), GREEN)


def s4(img, d, t, T, th):
    text_c(d, (540, 330), "Judges' ratings", font(52), WHITE)
    for i in range(3):
        x = 240 + i * 300
        head(d, x, 760, 70, smile=1.0, col=(200, 210, 240))
        g = pop(prog(t, 0.3 + 0.35 * i, 0.5))
        if g > 0:
            d.rounded_rectangle([x - 80, 500 - 60 * g, x + 80, 640 - 60 * g], 16, fill=WHITE)
            text_c(d, (x, 570 - 60 * g), "better", font(int(36 * g) + 1), (40, 140, 80))
            d.line([(x, 640 - 60 * g), (x, 700)], fill=WHITE, width=6)
    if t > 1.6:
        g = pop(prog(t, 1.6, 0.5))
        d.rounded_rectangle([180, 1050, 900, 1150], 40, fill=th["accent"])
        text_c(d, (540, 1100), "speeches rated better", font(int(48 * g) + 1), DARK)


def s5(img, d, t, T, th):
    head(d, 300, 700, 95)
    head(d, 780, 700, 95, smile=1.0)
    text_c(d, (300, 1000), "you", font(44, "semi"), WHITE)
    text_c(d, (780, 1000), "a friend", font(44, "semi"), WHITE)
    k = ease(prog(t, 0.3, 0.8))
    if k > 0:
        xa, xb = 420, 420 + 240 * k
        d.line([(xa, 560), (xb, 560)], fill=th["accent"], width=8)
        d.polygon([(xb, 545), (xb + 26, 560), (xb, 575)], fill=th["accent"])
        d.polygon([(xa, 545), (xa - 26, 560), (xa, 575)], fill=th["accent"])
    if t > 1.0:
        g = pop(prog(t, 1.0, 0.5))
        text_c(d, (540, 470), "a little distance", font(int(48 * g) + 1), th["accent"])
    text_c(d, (540, 340), "Using your name…", font(52), WHITE)
    if t > 1.8:
        g2 = pop(prog(t, 1.8, 0.5))
        d.rounded_rectangle([160, 1060, 920, 1160], 40, fill=WHITE)
        text_c(d, (540, 1110), "like advising a friend", font(int(48 * g2) + 1), DARK)


def s6(img, d, t, T, th):
    g = pop(prog(t, 0.2, 0.5))
    d.rounded_rectangle([140, 460, 940, 630], 40, fill=th["accent"])
    text_c(d, (540, 545), "Talk to yourself", font(int(58 * g) + 1), DARK)
    if t > 0.9:
        g2 = pop(prog(t, 0.9, 0.5))
        d.rounded_rectangle([140, 690, 940, 860], 40, fill=WHITE)
        text_c(d, (540, 775), "like a friend, by name", font(int(54 * g2) + 1), DARK)


SCENES = [
    dict(say="Big speech tomorrow, and your head says, I'll mess up? Change one word.",
         show="Big speech tomorrow, and your head says, “I'll mess up”? Change one word.", draw=s1),
    dict(say="Swap I for your own name. Riya, you've practised this. You can do it.",
         show="Swap “I” for your own name. “Riya, you've practised this. You can do it.”", draw=s2),
    dict(say="In University of Michigan studies, people who did this before a speech felt calmer.", draw=s3),
    dict(say="And judges rated their speeches better.", draw=s4),
    dict(say="Your name creates a little distance, like giving advice to a friend.", draw=s5),
    dict(say="Nervous? Talk to yourself like a friend, by name.", draw=s6),
]

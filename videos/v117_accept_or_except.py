import math
from engine import font, text_c, ease, pop, prog, clamp, W

SERIES = "english"
TITLE = "Accept or except?"
WHITE, DARK = (255, 255, 255), (20, 30, 40)
BOARD, CHALK = (30, 70, 55), (240, 240, 230)
RED, GREEN = (255, 95, 95), (110, 220, 130)


def board(d):
    d.rounded_rectangle([80, 430, 1000, 900], 30, fill=BOARD, outline=(150, 100, 60), width=16)


def s1(img, d, t, T, th):
    text_c(d, (540, 330), "Spot the mistake", font(70, "bold"), WHITE)
    board(d)
    text_c(d, (540, 560), "Everyone accept Ravi", font(64, "bold"), CHALK)
    text_c(d, (540, 660), "submitted homework.", font(64, "bold"), CHALK)
    if t > 1.2:
        g = ease(prog(t, 1.2, 0.5))
        # circle around "accept"
        f = font(64, "bold")
        x0 = 540 - d.textlength("Everyone accept Ravi", font=f) / 2 + d.textlength("Everyone ", font=f)
        x1 = x0 + d.textlength("accept", font=f)
        d.ellipse([x0 - 20 - 10 * g, 515, x1 + 20 + 10 * g, 610], outline=RED, width=7)
        text_c(d, (540, 790), "?", font(int(90 * pop(prog(t, 1.2, 0.5))) + 1, "bold"), RED)


def card(d, x, y, word, col, lines, g):
    w = 380
    d.rounded_rectangle([x - w, y - 30, x + w, y + 380], 40, fill=(255, 255, 255, 35), outline=col, width=6)
    text_c(d, (x, y + 70), word, font(int(100 * g) + 1, "bold"), col)
    for i, s in enumerate(lines):
        text_c(d, (x, y + 190 + 75 * i), s, font(52, "semi"), WHITE)


def s2(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.5))
    card(d, 540, 450, "ACCEPT", GREEN, ["to take willingly"], g)
    if t > 1.2:
        g2 = pop(prog(t, 1.2, 0.5))
        text_c(d, (540, 960), "accept a gift", font(int(58 * g2) + 1, "bold"), th["accent"])
    if t > 2.0:
        g3 = pop(prog(t, 2.0, 0.5))
        text_c(d, (540, 1060), "accept an apology", font(int(58 * g3) + 1, "bold"), th["accent"])


def s3(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.5))
    card(d, 540, 450, "EXCEPT", RED, ["not including"], g)
    # row of kids, one left out
    for i in range(5):
        x = 260 + 140 * i
        out = i == 4
        dy = -40 * ease(prog(t, 1.0, 0.6)) if not out else 0
        col = (160, 160, 170) if out else th["accent"]
        d.ellipse([x - 35, 960 + dy, x + 35, 1030 + dy], fill=col)
        d.rounded_rectangle([x - 45, 1035 + dy, x + 45, 1120 + dy], 20, fill=col)
    if t > 1.4:
        text_c(d, (820, 1160), "Ravi", font(44, "bold"), WHITE)


def s4(img, d, t, T, th):
    text_c(d, (540, 330), "The trick: EX", font(76, "bold"), th["accent"])
    words = [("EXcept", 0.2), ("EXit", 0.7), ("EXclude", 1.2)]
    for i, (w, st) in enumerate(words):
        if t > st:
            g = pop(prog(t, st, 0.5))
            y = 520 + 150 * i
            d.rounded_rectangle([230, y - 60, 850, y + 60], 30, fill=(255, 255, 255, 35))
            text_c(d, (540, y), w, font(int(80 * g) + 1, "bold"), WHITE)
    if t > 1.9:
        g = pop(prog(t, 1.9, 0.5))
        text_c(d, (540, 1050), "leave something OUT", font(int(60 * g) + 1, "bold"), RED)


def s5(img, d, t, T, th):
    text_c(d, (540, 330), "Fixed!", font(76, "bold"), GREEN)
    board(d)
    text_c(d, (540, 560), "Everyone except Ravi", font(64, "bold"), CHALK)
    text_c(d, (540, 660), "submitted homework.", font(64, "bold"), CHALK)
    if t > 0.8:
        g = pop(prog(t, 0.8, 0.5))
        text_c(d, (540, 1020), "✓", font(int(140 * g) + 1, "sym"), GREEN)


def s6(img, d, t, T, th):
    d.rounded_rectangle([90, 420, W - 90, 1150], 50, fill=(255, 255, 255, 30), outline=th["accent"], width=6)
    g = pop(prog(t, 0.1, 0.5))
    text_c(d, (540, 580), "Take it in:", font(int(66 * g) + 1, "bold"), WHITE)
    text_c(d, (540, 690), "ACCEPT", font(int(96 * g) + 1, "bold"), GREEN)
    if t > 1.0:
        g2 = pop(prog(t, 1.0, 0.5))
        text_c(d, (540, 870), "Leave it out:", font(int(66 * g2) + 1, "bold"), WHITE)
        text_c(d, (540, 980), "EXCEPT", font(int(96 * g2) + 1, "bold"), RED)


SCENES = [
    dict(say="Your notebook says: everyone accept Ravi submitted homework. Can you spot the mistake?", draw=s1),
    dict(say="Accept, with an A, is a verb: to take something willingly. Accept a gift. Accept an apology.", draw=s2),
    dict(say="Except, with E. X., means not including. Everyone except Ravi.",
         show="Except, with EX, means not including. Everyone except Ravi.", draw=s3),
    dict(say="The trick: E. X., like exit and exclude. Except leaves something out.",
         show="The trick: EX, like exit and exclude. Except leaves something out.", draw=s4),
    dict(say="So the line should say: everyone except Ravi.", draw=s5),
    dict(say="Take it in: accept. Leave it out: except.", draw=s6),
]

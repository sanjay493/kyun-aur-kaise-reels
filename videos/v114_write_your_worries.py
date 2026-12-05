import math
from engine import font, text_c, ease, pop, prog, clamp, W

SERIES = "study"
TITLE = "Exam nerves? Write your worries down"
WHITE, DARK = (255, 255, 255), (20, 30, 40)
PAPER, INK = (250, 246, 232), (40, 60, 120)
WORRY = (255, 140, 140)
RED, GREEN = (255, 95, 95), (90, 210, 120)


def head(d, cx, cy, s=1.0, col=(240, 190, 150)):
    d.ellipse([cx - 150 * s, cy - 150 * s, cx + 150 * s, cy + 150 * s], fill=col)
    d.chord([cx - 155 * s, cy - 165 * s, cx + 155 * s, cy + 70 * s], 180, 360, fill=(35, 25, 25))
    for ex in (-50, 50):
        d.ellipse([cx + (ex - 14) * s, cy + 10 * s, cx + (ex + 14) * s, cy + 40 * s], fill=(30, 30, 30))
    d.arc([cx - 40 * s, cy + 70 * s, cx + 40 * s, cy + 110 * s], 200, 340, fill=(120, 40, 50), width=int(7 * s))


def cloud(d, cx, cy, txt, col, size=40):
    f = font(size, "semi")
    w = d.textlength(txt, font=f)
    d.rounded_rectangle([cx - w / 2 - 28, cy - 42, cx + w / 2 + 28, cy + 42], 40, fill=col)
    text_c(d, (cx, cy), txt, f, DARK)


WORRIES = [("What if I forget?", 300, 500), ("Everyone's ready", 780, 560),
           ("I'll fail", 260, 1000), ("Too much syllabus", 790, 1040)]


def s1(img, d, t, T, th):
    text_c(d, (540, 320), "Exam in 10 minutes...", font(60, "bold"), WHITE)
    shake = 6 * math.sin(t * 30) * (1 - ease(prog(t, 2.5, 0.5)))
    head(d, 540 + shake, 780, 0.9)
    for i, (w, x, y) in enumerate(WORRIES):
        if t > 0.3 + i * 0.35:
            g = pop(prog(t, 0.3 + i * 0.35, 0.4))
            cloud(d, x, y + 6 * math.sin(t * 3 + i), w, WORRY, int(38 * g) + 1)
    if t > 2.0:
        g = pop(prog(t, 2.0, 0.5))
        text_c(d, (540, 1150), "Write them down", font(int(66 * g) + 1, "bold"), th["accent"])


def s2(img, d, t, T, th):
    text_c(d, (540, 320), "Working memory", font(64, "bold"), th["accent"])
    text_c(d, (540, 400), "= your mental notepad", font(48, "semi"), WHITE)
    # notepad with slots
    d.rounded_rectangle([240, 480, 840, 1130], 30, fill=PAPER)
    for i in range(5):
        y = 560 + i * 115
        filled = t > 0.5 + i * 0.3 and i < 3
        if filled:
            d.rounded_rectangle([290, y - 40, 790, y + 40], 20, fill=WORRY)
            text_c(d, (540, y), "worry", font(42, "bold"), DARK)
        else:
            d.line([(290, y + 30), (790, y + 30)], fill=(190, 190, 200), width=3)
    if t > 1.8:
        g = pop(prog(t, 1.8, 0.5))
        text_c(d, (540, 1015), "little space left", font(int(46 * g) + 1, "bold"), INK)
        text_c(d, (540, 1075), "for the questions", font(int(46 * g) + 1, "bold"), INK)


def page(d, x, y, k, th):
    d.rounded_rectangle([x - 260, y - 300, x + 260, y + 300], 20, fill=PAPER)
    text_c(d, (x, y - 240), "My worries", font(44, "bold"), INK)
    lines = ["What if I forget...", "I'm scared of maths", "Everyone seems ready", "If I fail..."]
    n = k * len(lines)
    for i, ln in enumerate(lines):
        if n > i:
            frac = clamp(n - i)
            f = font(38, "semi")
            shown = ln[:max(1, int(len(ln) * frac))]
            d.text((x - 220, y - 150 + i * 90), shown, font=f, fill=INK, anchor="lm")


def s3(img, d, t, T, th):
    text_c(d, (540, 320), "A 2011 study", font(62, "bold"), WHITE)
    text_c(d, (540, 400), "10 minutes, just before a maths test", font(42, "semi"), th["soft"])
    page(d, 540, 800, ease(prog(t, 0.3, 2.5)), th)
    # pencil
    k = ease(prog(t, 0.3, 2.5))
    px, py = 380 + 300 * ((t * 1.2) % 1), 650 + 360 * k
    d.polygon([(px, py), (px + 20, py - 20), (px + 120, py - 120), (px + 100, py - 140), (px, py)], fill=(255, 200, 60))


def s4(img, d, t, T, th):
    text_c(d, (540, 320), "They did better", font(64, "bold"), th["accent"])
    text_c(d, (540, 400), "change in maths accuracy under pressure", font(38, "semi"), WHITE)
    for i, (lab, val, col, up, st) in enumerate((("wrote", "+5%", GREEN, True, 0.3),
                                                 ("didn't write", "-12%", (150, 160, 190), False, 0.9))):
        g = pop(prog(t, st, 0.5))
        if g <= 0:
            continue
        x = 300 + i * 480
        y0 = 720
        if up:
            d.polygon([(x, y0 - 170 * g), (x - 90 * g, y0 - 40 * g), (x + 90 * g, y0 - 40 * g)], fill=col)
            d.rectangle([x - 40 * g, y0 - 45 * g, x + 40 * g, y0 + 90 * g], fill=col)
        else:
            d.polygon([(x, y0 + 170 * g), (x - 90 * g, y0 + 40 * g), (x + 90 * g, y0 + 40 * g)], fill=col)
            d.rectangle([x - 40 * g, y0 - 90 * g, x + 40 * g, y0 + 45 * g], fill=col)
        text_c(d, (x, 980), val, font(int(90 * g) + 1, "bold"), col)
        text_c(d, (x, 1080), lab, font(44, "bold"), WHITE)


def grade(d, x, y, g_txt, lab, col, g):
    r = 140 * g
    d.ellipse([x - r, y - r, x + r, y + r], fill=col)
    text_c(d, (x, y), g_txt, font(int(110 * g) + 1, "bold"), DARK)
    text_c(d, (x, y + 210), lab, font(40, "semi"), WHITE)


def s5(img, d, t, T, th):
    text_c(d, (540, 320), "Anxious students,", font(58, "bold"), WHITE)
    text_c(d, (540, 400), "school biology final", font(50, "semi"), th["soft"])
    g1 = pop(prog(t, 0.3, 0.5))
    if g1 > 0:
        grade(d, 300, 720, "B+", "wrote", GREEN, g1)
    g2 = pop(prog(t, 3.0, 0.5))
    if g2 > 0:
        grade(d, 780, 720, "B-", "didn't write", (150, 160, 190), g2)


def s6(img, d, t, T, th):
    d.rounded_rectangle([90, 420, W - 90, 1100], 50, fill=(255, 255, 255, 30), outline=th["accent"], width=6)
    g = pop(prog(t, 0.1, 0.5))
    text_c(d, (540, 560), "Put your worries", font(int(66 * g) + 1, "bold"), WHITE)
    text_c(d, (540, 660), "on paper,", font(int(66 * g) + 1, "bold"), th["accent"])
    if t > 0.9:
        g2 = pop(prog(t, 0.9, 0.5))
        text_c(d, (540, 820), "not in your head.", font(int(66 * g2) + 1, "bold"), WHITE)


SCENES = [
    dict(say="Exam in ten minutes, head full of worries? Write them down.",
         show="Exam in 10 minutes, head full of worries? Write them down.", draw=s1),
    dict(say="Worry fills your working memory, the mental notepad you need for questions.", draw=s2),
    dict(say="In a twenty eleven study, students wrote their worries for ten minutes before a maths test.",
         show="In a 2011 study, students wrote their worries for 10 minutes before a maths test.", draw=s3),
    dict(say="They did better than non-writers.", draw=s4),
    dict(say="In a school biology final, anxious students who wrote averaged B plus. Those who didn't: B minus.",
         show="In a school biology final, anxious students who wrote averaged B+. Those who didn't: B−.", draw=s5),
    dict(say="Put your worries on paper, not in your head.", draw=s6),
]

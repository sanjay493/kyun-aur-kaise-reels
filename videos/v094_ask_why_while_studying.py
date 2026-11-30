from engine import font, text_c, ease, pop, prog, clamp, W

SERIES = "study"
TITLE = "The one-word study trick: ask why"
WHITE, DARK = (255, 255, 255), (20, 30, 40)
PAGE, HIL = (250, 246, 232), (255, 235, 90)
GREEN, RED = (150, 235, 140), (255, 120, 120)


def book(d, hl=0.0):
    d.rounded_rectangle([150, 400, 930, 760], 30, fill=PAGE)
    for i in range(3):
        d.line([(210, 470 + i * 50), (870, 470 + i * 50)], fill=(200, 195, 180), width=6)
    if hl > 0:
        d.rectangle([200, 600, 200 + 680 * hl, 680], fill=HIL)
    text_c(d, (540, 640), "Plants need sunlight.", font(54, "bold"), DARK)


def s1(img, d, t, T, th):
    text_c(d, (540, 330), "Your book says...", font(60, "bold"), WHITE)
    book(d, ease(prog(t, 0.4, 0.6)) if t < 1.4 else 0)
    if t > 1.4:
        g = pop(prog(t, 1.4, 0.5))
        text_c(d, (540, 940), "Ask: WHY?", font(int(100 * g) + 1, "bold"), th["accent"])


def s2(img, d, t, T, th):
    text_c(d, (540, 330), "Answer in your own words", font(54, "bold"), WHITE)
    book(d)
    if t > 0.4:
        g = pop(prog(t, 0.4, 0.5))
        d.rounded_rectangle([180, 840, 900, 1060], 50, fill=th["accent"])
        text_c(d, (540, 905), "To make their food:", font(int(48 * g) + 1, "bold"), DARK)
        text_c(d, (540, 985), "photosynthesis", font(int(56 * g) + 1, "bold"), DARK)
        d.polygon([(320, 840), (380, 840), (340, 790)], fill=th["accent"])


def s3(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.5))
    text_c(d, (540, 520), "Elaborative", font(int(84 * g) + 1, "bold"), WHITE)
    text_c(d, (540, 630), "interrogation", font(int(84 * g) + 1, "bold"), WHITE)
    if t > 0.8:
        g2 = pop(prog(t, 0.8, 0.5))
        text_c(d, (540, 820), "= explaining WHY", font(int(64 * g2) + 1, "bold"), th["accent"])
        text_c(d, (540, 910), "a fact is true", font(int(64 * g2) + 1, "bold"), th["accent"])


def bar(d, y, lab, val, col, k):
    text_c(d, (170, y - 55), lab, font(44, "semi"), WHITE, anchor="lm")
    d.rounded_rectangle([170, y - 20, 910, y + 30], 25, fill=(255, 255, 255, 40))
    d.rounded_rectangle([170, y - 20, 170 + max(50, 740 * val * k), y + 30], 25, fill=col)


def s4(img, d, t, T, th):
    text_c(d, (540, 330), "Big review of study methods", font(52, "bold"), WHITE)
    text_c(d, (540, 395), "(Dunlosky et al., 2013)", font(36, "reg"), th["soft"])
    k = ease(prog(t, 0.3, 1.0))
    bar(d, 560, "Asking why: moderate", 0.66, th["accent"], k)
    bar(d, 760, "Highlighting: low", 0.33, RED, k)
    bar(d, 960, "Rereading: low", 0.33, RED, k)


def s5(img, d, t, T, th):
    text_c(d, (540, 340), "Can't answer?", font(66, "bold"), WHITE)
    g = pop(prog(t, 0.2, 0.5))
    text_c(d, (540, 600), "?", font(int(240 * g) + 1, "bold"), th["accent"])
    if t > 0.9:
        g2 = pop(prog(t, 0.9, 0.5))
        text_c(d, (540, 900), "Check the book.", font(int(70 * g2) + 1, "bold"), GREEN)


def s6(img, d, t, T, th):
    d.rounded_rectangle([90, 330, W - 90, 1100], 50, fill=(255, 255, 255, 30), outline=th["accent"], width=6)
    g = pop(prog(t, 0.1, 0.45))
    text_c(d, (540, 580), "Don't just read it.", font(int(70 * g) + 1, "bold"), WHITE)
    if t > 0.6:
        g2 = pop(prog(t, 0.6, 0.45))
        text_c(d, (540, 780), "Ask: why?", font(int(100 * g2) + 1, "bold"), th["accent"])


SCENES = [
    dict(say="Your book says: plants need sunlight. Don't just underline it. Ask: why?", draw=s1),
    dict(say="Then answer in your own words: to make their food, by photosynthesis.", draw=s2),
    dict(say="Researchers call this elaborative interrogation: explaining why a fact is true.", draw=s3),
    dict(say="A big review of study methods rated it moderately useful, ahead of highlighting and rereading.",
         draw=s4),
    dict(say="Stuck on the answer? That's your cue to check the book.", draw=s5),
    dict(say="Don't just read it. Ask: why?", draw=s6),
]

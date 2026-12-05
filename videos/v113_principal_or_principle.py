import math
from engine import font, text_c, ease, pop, prog, clamp, W

SERIES = "english"
TITLE = "Principal or principle?"
WHITE, DARK = (255, 255, 255), (20, 30, 40)
PAL, RULE = (120, 210, 255), (255, 150, 120)
RED, GREEN = (255, 95, 95), (90, 210, 120)


def word(d, x, y, stem, tail, col, size=96):
    f = font(size, "bold")
    w1 = d.textlength(stem, font=f)
    w2 = d.textlength(tail, font=f)
    x0 = x - (w1 + w2) / 2
    d.text((x0, y), stem, font=f, fill=WHITE, anchor="lm")
    d.text((x0 + w1, y), tail, font=f, fill=col, anchor="lm")


def badge(d, cx, cy, ok, g):
    r = 48 * g
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=GREEN if ok else RED)
    text_c(d, (cx, cy), "✓" if ok else "✗", font(int(60 * g) + 1, "sym"), WHITE)


def s1(img, d, t, T, th):
    text_c(d, (540, 330), "Your school's head is the...", font(56, "bold"), WHITE)
    word(d, 450, 600, "princip", "al", PAL)
    word(d, 450, 820, "princip", "le", RULE)
    if t > 1.4:
        g = pop(prog(t, 1.4, 0.4))
        badge(d, 870, 600, True, g)
        badge(d, 870, 820, False, g)
    if t > 1.8:
        g = pop(prog(t, 1.8, 0.5))
        text_c(d, (540, 1060), "Only one is right", font(int(64 * g) + 1, "bold"), th["accent"])


def person(d, cx, cy, col):
    d.ellipse([cx - 70, cy - 200, cx + 70, cy - 60], fill=(240, 190, 150))
    d.rounded_rectangle([cx - 110, cy - 50, cx + 110, cy + 180], 50, fill=col)
    d.polygon([(cx - 20, cy - 50), (cx, cy + 30), (cx + 20, cy - 50)], fill=WHITE)


def s2(img, d, t, T, th):
    word(d, 540, 330, "princip", "AL", PAL, 90)
    person(d, 300, 700, (60, 90, 150))
    text_c(d, (300, 930), "head of school", font(42, "semi"), WHITE)
    if t > 1.2:
        g = pop(prog(t, 1.2, 0.5))
        text_c(d, (740, 560), "also means", font(int(44 * g) + 1, "semi"), th["soft"])
        text_c(d, (740, 640), "MAIN", font(int(84 * g) + 1, "bold"), PAL)
        text_c(d, (740, 760), "the principal", font(int(44 * g) + 1, "semi"), WHITE)
        text_c(d, (740, 820), "reason", font(int(44 * g) + 1, "semi"), WHITE)


def s3(img, d, t, T, th):
    word(d, 540, 330, "princip", "LE", RULE, 90)
    g = pop(prog(t, 0.2, 0.5))
    d.rounded_rectangle([170, 450, 910, 680], 30, fill=(255, 255, 255, 30), outline=RULE, width=4)
    text_c(d, (540, 520), "a rule or a belief", font(int(56 * g) + 1, "bold"), RULE)
    text_c(d, (540, 610), "(a noun only)", font(int(40 * g) + 1, "semi"), th["soft"])
    if t > 0.9:
        g2 = pop(prog(t, 0.9, 0.5))
        text_c(d, (540, 800), "the principle of honesty", font(int(50 * g2) + 1, "semi"), WHITE)
    if t > 1.6:
        g3 = pop(prog(t, 1.6, 0.5))
        text_c(d, (540, 920), "Archimedes' principle", font(int(50 * g3) + 1, "semi"), WHITE)


def s4(img, d, t, T, th):
    text_c(d, (540, 330), "Memory trick", font(62, "bold"), th["accent"])
    person(d, 330, 760, (60, 90, 150))
    person(d, 750, 760, (200, 110, 60))
    # handshake / smile line
    g = pop(prog(t, 0.4, 0.5))
    if g > 0:
        d.line([(440, 800), (640, 800)], fill=th["accent"], width=12)
    if t > 0.8:
        g2 = pop(prog(t, 0.8, 0.5))
        f = font(int(76 * g2) + 1, "bold")
        word(d, 540, 1060, "The princi", "PAL", PAL, int(76 * g2) + 1)
        text_c(d, (540, 1150), "is your pal", font(int(56 * g2) + 1, "bold"), WHITE)


def s5(img, d, t, T, th):
    text_c(d, (540, 330), "And a rule...", font(62, "bold"), th["accent"])
    g = pop(prog(t, 0.3, 0.5))
    word(d, 540, 600, "princip", "LE", RULE, int(100 * g) + 1)
    if t > 0.9:
        g2 = pop(prog(t, 0.9, 0.5))
        word(d, 540, 800, "ru", "LE", RULE, int(100 * g2) + 1)
    if t > 1.6:
        g3 = pop(prog(t, 1.6, 0.5))
        text_c(d, (540, 1020), "both end in L-E", font(int(60 * g3) + 1, "bold"), WHITE)


def s6(img, d, t, T, th):
    d.rounded_rectangle([90, 420, W - 90, 1100], 50, fill=(255, 255, 255, 30), outline=th["accent"], width=6)
    g = pop(prog(t, 0.1, 0.5))
    text_c(d, (540, 540), "A person:", font(int(54 * g) + 1, "semi"), th["soft"])
    word(d, 540, 640, "princip", "AL", PAL, int(90 * g) + 1)
    if t > 0.9:
        g2 = pop(prog(t, 0.9, 0.5))
        text_c(d, (540, 820), "A rule:", font(int(54 * g2) + 1, "semi"), th["soft"])
        word(d, 540, 920, "princip", "LE", RULE, int(90 * g2) + 1)


SCENES = [
    dict(say="Is your school's head the principal or the principle?", draw=s1),
    dict(say="Principal, ending in A. L., is the head of a school, or the main thing: the principal reason.",
         show="Principal, ending in -al, is the head of a school, or the main thing: the principal reason.", draw=s2),
    dict(say="Principle, ending in L. E., is a rule or belief: the principle of honesty.",
         show="Principle, ending in -le, is a rule or belief: the principle of honesty.", draw=s3),
    dict(say="Memory trick: the principal is your pal.", draw=s4),
    dict(say="And a principle, like a rule, ends in L. E.", show="And a principle, like a rule, ends in -le.",
         draw=s5),
    dict(say="A person is a principal. A rule is a principle.", draw=s6),
]

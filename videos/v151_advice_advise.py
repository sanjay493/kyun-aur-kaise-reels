from engine import font, text_c, ease, pop, prog

SERIES = "english"
TITLE = "Advice or advise? C for the thing, S for the doing"
WHITE, DARK = (255, 255, 255), (30, 25, 40)
GOOD, BAD = (120, 225, 150), (255, 105, 105)
NOUN, VERB = (120, 200, 255), (255, 210, 110)
ICE = (200, 235, 255)


def card(d, cx, cy, w, h, word, col, fsize=96):
    d.rounded_rectangle([cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2], 34, fill=(255, 255, 255), outline=col,
                        width=8)
    if word:
        text_c(d, (cx, cy), word, font(fsize), DARK)


def tag(d, cx, cy, label, col, g):
    d.rounded_rectangle([cx - 150, cy - 36, cx + 150, cy + 36], 36, fill=col)
    text_c(d, (cx, cy), label, font(int(44 * g) + 1), DARK)


def s1(img, d, t, T, th):
    text_c(d, (540, 330), "Which one?", font(76), WHITE)
    g1, g2 = pop(prog(t, 0.2, 0.5)), pop(prog(t, 0.7, 0.5))
    if g1 > 0:
        card(d, 540, 560, 560 * g1 + 1, 180 * g1 + 1, "advice" if g1 > 0.6 else "", WHITE)
    if g2 > 0:
        card(d, 540, 820, 560 * g2 + 1, 180 * g2 + 1, "advise" if g2 > 0.6 else "", WHITE)
    if t > 1.4:
        g = pop(prog(t, 1.4, 0.5))
        text_c(d, (540, 1040), "one letter apart", font(int(56 * g) + 1, "semi"), th["accent"])


def s2(img, d, t, T, th):
    text_c(d, (540, 320), "with a C", font(64), th["soft"])
    card(d, 540, 500, 520, 170, "advice", NOUN)
    tag(d, 540, 640, "NOUN", NOUN, pop(prog(t, 0.4, 0.5)))
    if t > 1.0:
        g = pop(prog(t, 1.0, 0.5))
        text_c(d, (540, 770), "the thing you get", font(int(56 * g) + 1, "semi"), WHITE)
    if t > 1.8:
        g = pop(prog(t, 1.8, 0.5))
        d.rounded_rectangle([90, 880, 990, 1080], 30, fill=(255, 255, 255))
        text_c(d, (540, 945), "My teacher gave me", font(int(50 * g) + 1, "semi"), DARK)
        text_c(d, (540, 1015), "good advice.", font(int(50 * g) + 1, "semi"), (40, 110, 200))


def s3(img, d, t, T, th):
    text_c(d, (540, 320), "with an S", font(64), th["soft"])
    card(d, 540, 500, 520, 170, "advise", VERB)
    tag(d, 540, 640, "VERB", VERB, pop(prog(t, 0.4, 0.5)))
    if t > 1.0:
        g = pop(prog(t, 1.0, 0.5))
        text_c(d, (540, 770), "the action", font(int(56 * g) + 1, "semi"), WHITE)
    if t > 1.8:
        g = pop(prog(t, 1.8, 0.5))
        d.rounded_rectangle([90, 880, 990, 1080], 30, fill=(255, 255, 255))
        text_c(d, (540, 945), "She advised me", font(int(50 * g) + 1, "semi"), DARK)
        text_c(d, (540, 1015), "to start early.", font(int(50 * g) + 1, "semi"), (190, 120, 0))


def ice_cube(d, cx, cy, s):
    w = 70 * s
    d.rounded_rectangle([cx - w, cy - w, cx + w, cy + w], int(18 * s), fill=ICE, outline=WHITE, width=5)
    d.line([(cx - w * 0.5, cy - w * 0.6), (cx - w * 0.1, cy - w * 0.6)], fill=WHITE, width=8)


def s4(img, d, t, T, th):
    text_c(d, (540, 320), "Listen to the end", font(66), WHITE)
    g = pop(prog(t, 0.2, 0.5))
    text_c(d, (330, 520), "adv-ICE", font(int(80 * g) + 1), NOUN)
    ice_cube(d, 780, 520, g + 0.01)
    text_c(d, (540, 640), "rhymes with ice  /s/", font(int(48 * g) + 1, "semi"), th["soft"])
    if t > 1.6:
        g2 = pop(prog(t, 1.6, 0.5))
        text_c(d, (540, 830), "adv-ISE", font(int(80 * g2) + 1), VERB)
        text_c(d, (540, 950), "ends in a Z sound  /z/", font(int(48 * g2) + 1, "semi"), th["soft"])
        text_c(d, (540, 1040), "like advertise", font(int(48 * g2) + 1, "semi"), th["soft"])


def s5(img, d, t, T, th):
    text_c(d, (540, 330), "No plural!", font(76), WHITE)
    g = pop(prog(t, 0.2, 0.5))
    d.rounded_rectangle([170, 460, 910, 620], 30, fill=(255, 255, 255))
    text_c(d, (540, 540), "advices", font(int(84 * g) + 1), BAD)
    if g > 0.6:
        d.line([(230, 545), (850, 535)], fill=BAD, width=14)
    if t > 1.0:
        g2 = pop(prog(t, 1.0, 0.5))
        text_c(d, (540, 760), "some advice", font(int(72 * g2) + 1), GOOD)
        text_c(d, (540, 870), "a piece of advice", font(int(64 * g2) + 1), GOOD)


def s6(img, d, t, T, th):
    g1, g2 = pop(prog(t, 0.1, 0.5)), pop(prog(t, 0.8, 0.5))
    d.rounded_rectangle([90, 420, 990, 640], 40, fill=(255, 255, 255), outline=NOUN, width=8)
    text_c(d, (540, 490), "C = the thing", font(int(70 * g1) + 1), DARK)
    text_c(d, (540, 580), "advice", font(int(54 * g1) + 1, "semi"), (40, 110, 200))
    d.rounded_rectangle([90, 700, 990, 920], 40, fill=(255, 255, 255), outline=VERB, width=8)
    text_c(d, (540, 770), "S = the doing", font(int(70 * g2) + 1), DARK)
    text_c(d, (540, 860), "advise", font(int(54 * g2) + 1, "semi"), (190, 120, 0))


SCENES = [
    dict(say="Advice or advise? One letter changes the word, and the sound.", draw=s1),
    dict(say="Advice, with a C, is a noun: the thing you get. My teacher gave me good advice.", draw=s2),
    dict(say="Advise, with an S, is the verb: the action. She advised me to start early.", draw=s3),
    dict(say="Advice rhymes with ice. Advise ends with a zee sound, like advertise.",
         show="Advice rhymes with ice. Advise ends with a Z sound, like advertise.", draw=s4),
    dict(say="And never say advices. Say some advice.", draw=s5),
    dict(say="C for the thing, S for the doing.", draw=s6),
]

import math
from engine import font, text_c, ease, pop, prog

SERIES = "english"
TITLE = "Breath or breathe? The extra E is the action"
WHITE, DARK = (255, 255, 255), (30, 25, 40)
GOOD, BAD = (120, 225, 150), (255, 105, 105)
NOUN, VERB = (120, 200, 255), (255, 210, 110)


def card(d, cx, cy, w, h, word, col, fsize=96, fill=(255, 255, 255, 235)):
    d.rounded_rectangle([cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2], 34, fill=fill, outline=col, width=8)
    text_c(d, (cx, cy), word, font(fsize), DARK)


def puff(d, x, y, k):
    """little cloud of breath drifting right; k = 0..1 progress (opaque pale colours: alpha on the
    transparent stage layer would come out grey)"""
    for j in range(3):
        r = (26 + 16 * j) * (0.4 + 0.6 * k)
        cx = x + 70 * j * k + 30 * j
        c = int(250 - 18 * j)
        d.ellipse([cx - r, y - r - 10 * j, cx + r, y + r - 10 * j], fill=(c, c + 3 if c < 252 else 255, 255))


def face(d, cx, cy, r=120):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(240, 190, 150))
    d.chord([cx - r - 4, cy - r - 14, cx + r + 4, cy + r * 0.5], 180, 360, fill=(40, 30, 30))
    for ex in (-42, 42):
        d.ellipse([cx + ex - 12, cy - 6, cx + ex + 12, cy + 18], fill=(30, 30, 30))
    d.ellipse([cx + 52, cy + 44, cx + 84, cy + 76], fill=(120, 40, 50))  # "o" mouth, blowing


def s1(img, d, t, T, th):
    text_c(d, (540, 330), "Which is right?", font(76), WHITE)
    g1, g2 = pop(prog(t, 0.2, 0.5)), pop(prog(t, 0.8, 0.5))
    text_c(d, (540, 520), "Take a deep...", font(64, "semi"), th["soft"])
    if g1 > 0:
        card(d, 540, 700, 520 * g1 + 1, 170 * g1 + 1, "breath" if g1 > 0.6 else "", WHITE)
    if g2 > 0:
        card(d, 540, 940, 520 * g2 + 1, 170 * g2 + 1, "breathe" if g2 > 0.6 else "", WHITE)
    if t > 1.5:
        text_c(d, (540, 1110), "?", font(int(110 * pop(prog(t, 1.5, 0.5))) + 1), th["accent"])


def s2(img, d, t, T, th):
    text_c(d, (540, 320), "NO final E", font(64), th["soft"])
    card(d, 540, 500, 520, 170, "breath", NOUN)
    g = pop(prog(t, 0.4, 0.5))
    d.rounded_rectangle([390, 620, 690, 690], 35, fill=NOUN)
    text_c(d, (540, 655), "NOUN", font(int(44 * g) + 1), DARK)
    # air going out of a mouth
    face(d, 380, 920, 110)
    for i in range(2):
        k = ((t * 0.6 + i * 0.5) % 1.0)
        puff(d, 520, 960 - 40 * i, k)
    text_c(d, (760, 1110), "the air itself", font(54, "semi"), WHITE)


def s3(img, d, t, T, th):
    text_c(d, (540, 320), "WITH a final E", font(64), th["soft"])
    card(d, 540, 500, 560, 170, "breathe", VERB)
    g = pop(prog(t, 0.4, 0.5))
    d.rounded_rectangle([390, 620, 690, 690], 35, fill=VERB)
    text_c(d, (540, 655), "VERB", font(int(44 * g) + 1), DARK)
    # breathing in and out: arrows swap direction
    face(d, 360, 920, 120)
    inward = math.sin(t * 2.4) > 0
    y = 960
    col = NOUN if inward else VERB
    if inward:
        d.line([(760, y), (520, y)], fill=col, width=16)
        d.polygon([(500, y), (545, y - 30), (545, y + 30)], fill=col)
    else:
        d.line([(500, y), (740, y)], fill=col, width=16)
        d.polygon([(770, y), (725, y - 30), (725, y + 30)], fill=col)
    text_c(d, (680, 880), "in" if inward else "out", font(56), col)
    text_c(d, (540, 1120), "what you do", font(54, "semi"), WHITE)


def s4(img, d, t, T, th):
    text_c(d, (540, 320), "Hear the difference", font(66), WHITE)
    g1, g2 = pop(prog(t, 0.2, 0.5)), pop(prog(t, 1.2, 0.5))
    if g1 > 0:
        card(d, 300, 560, 380 * g1 + 1, 150 * g1 + 1, "breath" if g1 > 0.6 else "", NOUN, 76)
        text_c(d, (300, 720), "short e", font(46, "semi"), NOUN)
        text_c(d, (300, 800), "like bread", font(52), WHITE)
    if g2 > 0:
        card(d, 780, 560, 400 * g2 + 1, 150 * g2 + 1, "breathe" if g2 > 0.6 else "", VERB, 76)
        text_c(d, (780, 720), "long ee", font(46, "semi"), VERB)
        text_c(d, (780, 800), "like breeze", font(52), WHITE)
    if g1 > 0.6:
        text_c(d, (300, 980), "BRETH", font(70), NOUN)
    if g2 > 0.6:
        text_c(d, (780, 980), "BREETHE", font(70), VERB)
    d.line([(540, 480), (540, 1100)], fill=(150, 120, 120), width=4)


def s5(img, d, t, T, th):
    text_c(d, (540, 320), "Cold morning", font(70), WHITE)
    face(d, 330, 760, 120)
    k = prog(t, 0.3, 1.6)
    puff(d, 470, 800, ease(k))
    g1, g2 = pop(prog(t, 0.4, 0.5)), pop(prog(t, 1.4, 0.5))
    if g1 > 0:
        text_c(d, (540, 1000), "You breathe out...", font(int(56 * g1) + 1), VERB)
    if g2 > 0:
        text_c(d, (540, 1090), "...and see your breath", font(int(56 * g2) + 1), NOUN)


def s6(img, d, t, T, th):
    text_c(d, (540, 320), "Extra E = action", font(76), th["accent"])
    pairs = [("breath", "breathe"), ("bath", "bathe"), ("cloth", "clothe")]
    for i, (a, b) in enumerate(pairs):
        g = pop(prog(t, 0.3 + 0.5 * i, 0.5))
        if g <= 0:
            continue
        y = 520 + i * 190
        card(d, 300, y, 360 * g + 1, 130 * g + 1, a if g > 0.6 else "", NOUN, 64)
        card(d, 780, y, 380 * g + 1, 130 * g + 1, b if g > 0.6 else "", VERB, 64)
        text_c(d, (540, y), "→", font(64, "sym"), WHITE)
    text_c(d, (300, 1110), "thing", font(48, "semi"), NOUN)
    text_c(d, (780, 1110), "action", font(48, "semi"), VERB)


SCENES = [
    dict(say="Take a deep breath, or a deep breathe? Which is right?", draw=s1),
    dict(say="Breath, with no E, is a noun: the air itself.",
         show="'Breath', with no E, is a noun: the air itself.", draw=s2),
    dict(say="Breathe, with an E, is a verb: what you do.",
         show="'Breathe', with an E, is a verb: what you do.", draw=s3),
    dict(say="Breath has the short E of bread. Breathe has the long E of breeze.",
         show="'Breath' has the short E of bread. 'Breathe' has the long E of breeze.", draw=s4),
    dict(say="On a cold morning, you breathe out and see your breath.", draw=s5),
    dict(say="Same with bath and bathe, cloth and clothe. The extra E is the action.", draw=s6),
]

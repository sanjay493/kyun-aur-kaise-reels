from engine import font, text_c, ease, pop, prog

SERIES = "english"
TITLE = "Quiet or quite? Count the beats"
WHITE, DARK = (255, 255, 255), (30, 25, 40)
GOOD, BAD = (120, 225, 150), (255, 105, 105)
QUIET, QUITE = (120, 200, 255), (255, 210, 110)


def card(d, cx, cy, w, h, word, col, fsize=96):
    d.rounded_rectangle([cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2], 34, fill=WHITE, outline=col, width=8)
    if word:
        text_c(d, (cx, cy), word, font(fsize), DARK)


def beats(d, cx, cy, n, col, g):
    for i in range(n):
        x = cx + (i - (n - 1) / 2) * 110
        r = 38 * g
        d.ellipse([x - r, cy - r, x + r, cy + r], fill=col)


def s1(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.5))
    d.rounded_rectangle([90, 380, 990, 620], 36, fill=WHITE)
    text_c(d, (540, 450), "The library is", font(int(56 * g) + 1, "semi"), DARK)
    text_c(d, (540, 540), "quite quiet.", font(int(76 * g) + 1), DARK)
    if t > 1.2:
        g2 = pop(prog(t, 1.2, 0.5))
        text_c(d, (540, 760), "Which one means", font(int(60 * g2) + 1), WHITE)
        text_c(d, (540, 850), "silent?", font(int(80 * g2) + 1), th["accent"])
    if t > 2.0:
        g3 = pop(prog(t, 2.0, 0.5))
        text_c(d, (540, 1010), "quiet  ·  quite", font(int(64 * g3) + 1, "semi"), th["soft"])


def s2(img, d, t, T, th):
    card(d, 540, 460, 560, 180, "quiet", QUIET)
    text_c(d, (540, 600), "Q-U-I-E-T", font(46, "semi"), th["soft"])
    if t > 0.6:
        g = pop(prog(t, 0.6, 0.5))
        text_c(d, (540, 720), "= silent, little noise", font(int(56 * g) + 1, "semi"), WHITE)
    if t > 1.4:
        g = pop(prog(t, 1.4, 0.5))
        d.rounded_rectangle([140, 830, 940, 990], 30, fill=WHITE)
        text_c(d, (540, 910), "a quiet classroom", font(int(56 * g) + 1, "semi"), (40, 110, 200))


def s3(img, d, t, T, th):
    card(d, 540, 460, 560, 180, "quite", QUITE)
    text_c(d, (540, 600), "Q-U-I-T-E", font(46, "semi"), th["soft"])
    if t > 0.6:
        g = pop(prog(t, 0.6, 0.5))
        text_c(d, (540, 720), "= very, or completely", font(int(56 * g) + 1, "semi"), WHITE)
    if t > 1.4:
        g = pop(prog(t, 1.4, 0.5))
        d.rounded_rectangle([140, 830, 940, 990], 30, fill=WHITE)
        text_c(d, (540, 910), "I'm quite sure.", font(int(56 * g) + 1, "semi"), (190, 120, 0))


def s4(img, d, t, T, th):
    text_c(d, (540, 330), "Count the beats", font(66), WHITE)
    g = pop(prog(t, 0.2, 0.5))
    text_c(d, (540, 470), "qui · et", font(int(84 * g) + 1), QUIET)
    beats(d, 540, 590, 2, QUIET, g)
    text_c(d, (540, 690), "2 beats, like di · et", font(int(48 * g) + 1, "semi"), th["soft"])
    if t > 1.4:
        g2 = pop(prog(t, 1.4, 0.5))
        text_c(d, (540, 850), "quite", font(int(84 * g2) + 1), QUITE)
        beats(d, 540, 970, 1, QUITE, g2)
        text_c(d, (540, 1070), "1 beat, rhymes with bite", font(int(48 * g2) + 1, "semi"), th["soft"])


def s5(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.5))
    d.rounded_rectangle([90, 420, 990, 640], 40, fill=WHITE, outline=QUIET, width=8)
    text_c(d, (540, 490), "2 beats = silence", font(int(66 * g) + 1), DARK)
    text_c(d, (540, 580), "quiet", font(int(54 * g) + 1, "semi"), (40, 110, 200))
    g2 = pop(prog(t, 0.8, 0.5))
    d.rounded_rectangle([90, 700, 990, 920], 40, fill=WHITE, outline=QUITE, width=8)
    text_c(d, (540, 770), "1 beat = very", font(int(66 * g2) + 1), DARK)
    text_c(d, (540, 860), "quite", font(int(54 * g2) + 1, "semi"), (190, 120, 0))
    if t > 1.6:
        g3 = pop(prog(t, 1.6, 0.5))
        text_c(d, (540, 1060), "quite quiet = very silent", font(int(50 * g3) + 1, "semi"), GOOD)


SCENES = [
    dict(say="The library is quite quiet. Which of those two words means silent?", draw=s1),
    dict(say="Quiet, ending in E, T, means silent, with little noise: a quiet classroom.",
         show="Quiet, ending in -ET, means silent, with little noise: a quiet classroom.", draw=s2),
    dict(say="Quite, ending in T, E, means very, or completely: I'm quite sure.",
         show="Quite, ending in -TE, means very, or completely: I'm quite sure.", draw=s3),
    dict(say="Say them slowly. Quiet has two beats, like diet. Quite has one, and rhymes with bite.", draw=s4),
    dict(say="Two beats for silence, one beat for very.", draw=s5),
]

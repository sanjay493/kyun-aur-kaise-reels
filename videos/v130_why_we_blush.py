import math
from engine import font, text_c, ease, pop, prog, clamp, W

SERIES = "teen"
TITLE = "Why a blush can work in your favour"
WHITE, DARK = (255, 255, 255), (20, 30, 40)
SKIN = (196, 140, 100)
BLUSH = (225, 70, 90)
GREEN, RED = (110, 220, 130), (255, 95, 95)
CARD = (255, 255, 255, 40)


def face(d, cx, cy, s=1.0, blush=0.0, mood="oops"):
    r = 170 * s
    d.ellipse([cx - r, cy - r * 1.1, cx + r, cy + r * 1.1], fill=SKIN)
    d.chord([cx - r * 1.02, cy - r * 1.18, cx + r * 1.02, cy + r * 0.2], 180, 360, fill=(40, 30, 30))
    if blush > 0:
        a = int(170 * blush)
        for side in (-1, 1):
            x = cx + side * r * 0.55
            d.ellipse([x - 55 * s, cy + 15 * s, x + 55 * s, cy + 75 * s], fill=BLUSH + (a,))
    for side in (-1, 1):
        x = cx + side * r * 0.4
        d.ellipse([x - 14 * s, cy - 40 * s, x + 14 * s, cy - 10 * s], fill=DARK)
    if mood == "oops":
        d.arc([cx - 50 * s, cy + 60 * s, cx + 50 * s, cy + 120 * s], 200, 340, fill=DARK, width=int(8 * s))
    else:
        d.arc([cx - 55 * s, cy + 40 * s, cx + 55 * s, cy + 110 * s], 20, 160, fill=DARK, width=int(8 * s))


def s1(img, d, t, T, th):
    text_c(d, (540, 340), "Oops! Face goes red?", font(64, "bold"), WHITE)
    b = ease(prog(t, 0.5, 1.2))
    face(d, 540, 720, 1.2, b)
    if t > 1.6:
        g = pop(prog(t, 1.6, 0.5))
        text_c(d, (540, 1100), "that may help you", font(int(62 * g) + 1, "bold"), th["accent"])


def s2(img, d, t, T, th):
    text_c(d, (540, 340), "What is a blush?", font(64, "bold"), WHITE)
    # blood vessel widening: two lines spreading apart, red flow inside
    k = ease(prog(t, 0.3, 1.2))
    half = 30 + 50 * k
    y0 = 700
    d.rectangle([140, y0 - half, 940, y0 + half], fill=BLUSH + (int(120 + 100 * k),))
    d.line([(140, y0 - half), (940, y0 - half)], fill=WHITE, width=10)
    d.line([(140, y0 + half), (940, y0 + half)], fill=WHITE, width=10)
    for i in range(6):
        x = 160 + ((t * 260 + i * 140) % 760)
        d.ellipse([x - 22, y0 - 16, x + 22, y0 + 16], fill=(255, 210, 215))
    text_c(d, (540, 520), "blood vessel in your cheek", font(46, "semi"), th["soft"])
    if t > 1.3:
        g = pop(prog(t, 1.3, 0.5))
        text_c(d, (540, 920), "widens", font(int(70 * g) + 1, "bold"), WHITE)
        text_c(d, (540, 1030), "more blood flows in", font(int(56 * g) + 1, "bold"), BLUSH)


def s3(img, d, t, T, th):
    text_c(d, (540, 340), "Automatic = honest", font(64, "bold"), WHITE)
    face(d, 540, 720, 1.0, 1.0)
    if t > 0.8:
        g = pop(prog(t, 0.8, 0.5))
        text_c(d, (540, 1060), "can't fake it", font(int(60 * g) + 1, "bold"), th["accent"])


def s4(img, d, t, T, th):
    text_c(d, (540, 340), "A 2011 study", font(66, "bold"), WHITE)
    text_c(d, (540, 420), "a money game", font(50, "semi"), th["soft"])
    # two players, coins going only to one side
    for x, lab in ((290, "player"), (790, "opponent")):
        d.rounded_rectangle([x - 170, 520, x + 170, 880], 30, fill=CARD, outline=WHITE, width=4)
        text_c(d, (x, 920), lab, font(44, "semi"), WHITE)
    face(d, 290, 690, 0.6, 0.0, "smile")
    face(d, 790, 690, 0.6, 0.0, "smile")
    k = ease(prog(t, 0.6, 1.0))
    for i in range(3):
        x = 460 + (180 + 60 * i) * k
        d.ellipse([x - 26, 980 - 26, x + 26, 980 + 26], fill=(250, 200, 70))
    if t > 1.5:
        g = pop(prog(t, 1.5, 0.5))
        text_c(d, (540, 1100), "opponent acts selfishly", font(int(54 * g) + 1, "bold"), RED)


def s5(img, d, t, T, th):
    text_c(d, (540, 340), "Same mistake, two photos", font(58, "bold"), WHITE)
    face(d, 290, 690, 0.75, 0.0)
    face(d, 790, 690, 0.75, 1.0)
    text_c(d, (290, 900), "no blush", font(46, "semi"), th["soft"])
    text_c(d, (790, 900), "blush", font(46, "semi"), th["soft"])
    if t > 0.9:
        g = pop(prog(t, 0.9, 0.5))
        text_c(d, (790, 1010), "trusted more", font(int(52 * g) + 1, "bold"), GREEN)
        text_c(d, (790, 1090), "judged less harshly", font(int(40 * g) + 1, "bold"), GREEN)


def s6(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.5))
    text_c(d, (540, 340), "A blush says:", font(int(66 * g) + 1, "bold"), WHITE)
    face(d, 540, 680, 1.0, 1.0, "smile")
    if t > 0.8:
        g2 = pop(prog(t, 0.8, 0.5))
        text_c(d, (540, 970), "\"I know I messed up,", font(int(58 * g2) + 1, "bold"), th["accent"])
        text_c(d, (540, 1060), "and I care.\"", font(int(58 * g2) + 1, "bold"), th["accent"])


SCENES = [
    dict(say="Messed up and your face went red? That blush may help you.", draw=s1),
    dict(say="Blushing: blood vessels in your cheeks widen, and more blood rushes in.", draw=s2),
    dict(say="It's automatic, so it's honest.", draw=s3),
    dict(say="In a twenty eleven study, players saw an opponent act selfishly in a money game.",
         show="In a 2011 study, players saw an opponent act selfishly in a money game.", draw=s4),
    dict(say="If her photo showed a blush, they trusted her more and judged her less harshly.", draw=s5),
    dict(say="A blush says, I know I messed up, and I care.", draw=s6),
]

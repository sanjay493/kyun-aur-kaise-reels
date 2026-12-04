import math
from engine import font, text_c, ease, pop, prog, clamp, W

SERIES = "study"
TITLE = "\"I'll study tomorrow\"? Make an if-then plan"
WHITE, DARK = (255, 255, 255), (20, 30, 40)
PAPER, GREY = (245, 245, 250), (120, 130, 145)
GREEN, RED, CLOCK = (90, 210, 120), (255, 95, 95), (255, 220, 120)


def clock(d, cx, cy, r, hour, minute=0):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=PAPER, outline=WHITE, width=6)
    for k in range(12):
        a = math.radians(k * 30 - 90)
        d.line([(cx + math.cos(a) * r * 0.82, cy + math.sin(a) * r * 0.82),
                (cx + math.cos(a) * r * 0.92, cy + math.sin(a) * r * 0.92)], fill=DARK, width=5)
    ah = math.radians((hour % 12) * 30 + minute * 0.5 - 90)
    am = math.radians(minute * 6 - 90)
    d.line([(cx, cy), (cx + math.cos(ah) * r * 0.5, cy + math.sin(ah) * r * 0.5)], fill=DARK, width=12)
    d.line([(cx, cy), (cx + math.cos(am) * r * 0.75, cy + math.sin(am) * r * 0.75)], fill=DARK, width=7)
    d.ellipse([cx - 12, cy - 12, cx + 12, cy + 12], fill=DARK)


def s1(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.5))
    d.rounded_rectangle([140, 420, 940, 620], 50, fill=WHITE)
    d.polygon([(300, 620), (340, 700), (400, 620)], fill=WHITE)
    text_c(d, (540, 520), "“I'll study tomorrow.”", font(int(62 * g) + 1, "bold"), DARK)
    if t > 1.0:
        g2 = pop(prog(t, 1.0, 0.5))
        for i, lab in enumerate(("Mon", "Tue", "Wed")):
            x = 250 + i * 290
            d.rounded_rectangle([x - 110, 780, x + 110, 960], 24, fill=(255, 255, 255, 40), outline=WHITE,
                                width=3)
            text_c(d, (x, 830), lab, font(int(44 * g2) + 1, "bold"), WHITE)
            text_c(d, (x, 905), "tomorrow", font(int(32 * g2) + 1, "semi"), th["soft"])
        text_c(d, (540, 1060), "Sound familiar?", font(int(60 * g2) + 1, "bold"), th["accent"])


def s2(img, d, t, T, th):
    text_c(d, (540, 320), "Make an IF-THEN plan", font(66, "bold"), th["accent"])
    g = pop(prog(t, 0.4, 0.5))
    if g > 0:
        d.rounded_rectangle([90, 430, 990, 650], 40, fill=(255, 255, 255, 35), outline=th["soft"], width=4)
        text_c(d, (190, 540), "IF", font(int(70 * g) + 1, "bold"), th["accent"])
        text_c(d, (590, 510), "it's 5 p.m.", font(int(56 * g) + 1, "bold"), WHITE)
        text_c(d, (590, 585), "and I'm home", font(int(48 * g) + 1, "semi"), th["soft"])
    g2 = pop(prog(t, 1.8, 0.5))
    if g2 > 0:
        d.rounded_rectangle([90, 700, 990, 920], 40, fill=th["accent"])
        text_c(d, (220, 810), "THEN", font(int(60 * g2) + 1, "bold"), DARK)
        text_c(d, (620, 780), "I open my", font(int(52 * g2) + 1, "bold"), DARK)
        text_c(d, (620, 850), "maths book", font(int(52 * g2) + 1, "bold"), DARK)
    if t > 2.6:
        clock(d, 540, 1060, int(90 * pop(prog(t, 2.6, 0.5))) + 1, 5)


def s3(img, d, t, T, th):
    text_c(d, (540, 320), "A review of", font(56, "semi"), WHITE)
    n = int(round(94 * ease(prog(t, 0.1, 0.7))))
    text_c(d, (540, 450), f"{n} studies", font(110, "bold"), th["accent"])
    text_c(d, (540, 570), "all kinds of goals", font(46, "semi"), th["soft"])
    if t > 1.6:
        g = pop(prog(t, 1.6, 0.5))
        # target with arrow hitting it
        r = 110 * g
        for f, col in ((1.0, WHITE), (0.66, RED), (0.33, WHITE)):
            d.ellipse([540 - r * f, 760 - r * f, 540 + r * f, 760 + r * f], fill=col)
        if g > 0.5:
            d.line([(760, 640), (560, 750)], fill=GREEN, width=12)
            d.polygon([(545, 758), (585, 720), (595, 765)], fill=GREEN)
    if t > 2.4:
        g2 = pop(prog(t, 2.4, 0.5))
        text_c(d, (540, 920), "reached goals more often", font(int(54 * g2) + 1, "bold"), WHITE)
        text_c(d, (540, 1000), "(a medium-to-large effect)", font(int(40 * g2) + 1, "semi"), th["soft"])


def s4(img, d, t, T, th):
    text_c(d, (540, 320), "Why does it work?", font(66, "bold"), WHITE)
    g = pop(prog(t, 0.3, 0.5))
    if g > 0:
        d.rounded_rectangle([110, 440, 510, 640], 36, fill=(255, 255, 255, 35), outline=th["soft"], width=4)
        text_c(d, (310, 540), "WHEN", font(int(64 * g) + 1, "bold"), th["accent"])
    g2 = pop(prog(t, 0.7, 0.5))
    if g2 > 0:
        d.rounded_rectangle([570, 440, 970, 640], 36, fill=(255, 255, 255, 35), outline=th["soft"], width=4)
        text_c(d, (770, 540), "WHERE", font(int(64 * g2) + 1, "bold"), th["accent"])
    if t > 1.2:
        g3 = pop(prog(t, 1.2, 0.5))
        text_c(d, (540, 720), "decided in advance", font(int(52 * g3) + 1, "bold"), WHITE)
    if t > 2.0:
        g4 = pop(prog(t, 2.0, 0.5))
        r = 120 * g4
        d.ellipse([540 - r, 900 - r, 540 + r, 900 + r], outline=th["accent"], width=10)
        d.ellipse([540 - r * 0.55, 900 - r * 0.55, 540 + r * 0.55, 900 + r * 0.55], outline=th["accent"],
                  width=10)
        d.ellipse([540 - r * 0.15, 900 - r * 0.15, 540 + r * 0.15, 900 + r * 0.15], fill=th["accent"])
        text_c(d, (840, 900), "= your cue", font(int(48 * g4) + 1, "bold"), WHITE)


def s5(img, d, t, T, th):
    d.rounded_rectangle([90, 420, W - 90, 1080], 50, fill=(255, 255, 255, 30), outline=th["accent"], width=6)
    g = pop(prog(t, 0.1, 0.5))
    text_c(d, (540, 600), "Don't just plan WHAT.", font(int(64 * g) + 1, "bold"), WHITE)
    if t > 0.8:
        g2 = pop(prog(t, 0.8, 0.5))
        text_c(d, (540, 760), "Plan", font(int(70 * g2) + 1, "bold"), WHITE)
        text_c(d, (540, 880), "WHEN & WHERE", font(int(90 * g2) + 1, "bold"), th["accent"])


SCENES = [
    dict(say="I'll study tomorrow. Sound familiar?", draw=s1),
    dict(say="Make an if-then plan instead. If it's five p.m. and I'm home, then I open my maths book.",
         show="Make an if-then plan instead. If it's 5 p.m. and I'm home, then I open my maths book.", draw=s2),
    dict(say="A review of ninety-four studies, on all kinds of goals, found that if-then plans helped people "
             "reach them more often.",
         show="A review of 94 studies, on all kinds of goals, found that if-then plans helped people "
              "reach them more often.", draw=s3),
    dict(say="Why? You decide when and where in advance, so the moment itself becomes your cue.", draw=s4),
    dict(say="Don't just plan what. Plan when and where.", draw=s5),
]

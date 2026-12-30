import math
from engine import font, text_c, ease, pop, prog

SERIES = "study"
TITLE = "Tired eyes after an online class? Try 20-20-20"
WHITE, DARK = (255, 255, 255), (25, 30, 45)
SCREEN, FRAME, IRIS, LID, TREE, TRUNK, SKY = ((120, 200, 255), (60, 70, 90), (90, 60, 40), (240, 190, 150),
                                              (80, 170, 90), (120, 80, 50), (170, 215, 250))
# American Academy of Ophthalmology: screens can reduce blink rate by a third to a half; 20-20-20 rule.
# 20 feet = 6.1 m, so "about six metres".


def tag(d, y, s, col, g=1.0, size=50, kind="bold"):
    f = font(int(size * g) + 1, kind)
    tw = d.textlength(s, font=f)
    d.rounded_rectangle([540 - tw / 2 - 40, y - 50, 540 + tw / 2 + 40, y + 50], 40, fill=col)
    text_c(d, (540, y), s, f, DARK)


def eye(d, cx, cy, openness=1.0, dry=0.0, w=150):
    h = 80 * openness
    d.ellipse([cx - w, cy - h, cx + w, cy + h], fill=WHITE, outline=LID, width=8)
    if openness > 0.15:
        r = min(60, h)
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=IRIS)
        d.ellipse([cx - r / 2.4, cy - r / 2.4, cx + r / 2.4, cy + r / 2.4], fill=DARK)
    for k in range(int(4 * dry)):  # red lines for dryness
        a = -0.6 + k * 0.4
        d.line([(cx - w * 0.9, cy + 10 * k - 15), (cx - w * 0.55, cy + 10 * k - 15 + 20 * a)], fill=(230, 80, 80),
               width=4)


def laptop(d, cx, cy, s=1.0):
    d.rounded_rectangle([cx - 230 * s, cy - 160 * s, cx + 230 * s, cy + 110 * s], 18, fill=FRAME)
    d.rectangle([cx - 205 * s, cy - 138 * s, cx + 205 * s, cy + 88 * s], fill=SCREEN)
    d.polygon([(cx - 290 * s, cy + 150 * s), (cx + 290 * s, cy + 150 * s), (cx + 240 * s, cy + 112 * s),
               (cx - 240 * s, cy + 112 * s)], fill=FRAME)


def tree(d, cx, by, s=1.0):
    d.rectangle([cx - 18 * s, by - 120 * s, cx + 18 * s, by], fill=TRUNK)
    d.ellipse([cx - 110 * s, by - 330 * s, cx + 110 * s, by - 100 * s], fill=TREE)


def s1(img, d, t, T, th):
    laptop(d, 540, 520, 1.0)
    text_c(d, (540, 495), "online class", font(44, "semi"), DARK)
    o = 0.55 + 0.1 * math.sin(t * 3)
    eye(d, 380, 920, o, ease(prog(t, 0.6, 1.0)), 120)
    eye(d, 700, 920, o, ease(prog(t, 0.6, 1.0)), 120)


def s2(img, d, t, T, th):
    # blink counters: normal vs screen
    text_c(d, (290, 340), "normal", font(46, "semi"), WHITE)
    text_c(d, (790, 340), "on a screen", font(46, "semi"), WHITE)
    blink_a = abs(math.sin(t * 2.2)) > 0.93
    blink_b = abs(math.sin(t * 1.1)) > 0.97
    eye(d, 290, 520, 0.1 if blink_a else 1.0, 0, 130)
    eye(d, 790, 520, 0.1 if blink_b else 1.0, 0, 130)
    if t > 1.0:
        tag(d, 800, "⅓ to ½ fewer blinks", th["accent"], pop(prog(t, 1.0, 0.4)), 54, "sym")
    if t > 1.8:
        text_c(d, (540, 950), "American Academy of Ophthalmology", font(36, "semi"), th["soft"])


def s3(img, d, t, T, th):
    eye(d, 540, 640, 1.0, ease(prog(t, 0.2, 0.8)), 200)
    if t > 0.6:
        tag(d, 920, "fewer blinks = drier eyes", th["accent"], pop(prog(t, 0.6, 0.4)), 50)


def s4(img, d, t, T, th):
    items = [("20", "minutes", T * 0.3), ("20", "feet away (≈ 6 m)", T * 0.5), ("20", "seconds", T * 0.82)]
    for k, (n, s, st) in enumerate(items):
        if t > st:
            g = pop(prog(t, st, 0.4))
            y = 420 + k * 220
            d.rounded_rectangle([110, y - 85, 970, y + 85], 42, fill=(255, 255, 255, 40))
            d.ellipse([140, y - 70, 280, y + 70], fill=th["accent"])
            text_c(d, (210, y), n, font(int(70 * g) + 1), DARK)
            d.text((320, y), s, font=font(int(52 * g) + 1, "semi" if k == 1 else "bold"), fill=WHITE, anchor="lm")


def s5(img, d, t, T, th):
    # window with a tree, a gaze line from the desk
    d.rounded_rectangle([560, 330, 980, 800], 20, fill=SKY, outline=WHITE, width=10)
    d.line([(770, 330), (770, 800)], fill=WHITE, width=8)
    tree(d, 840, 790, 1.2)
    laptop(d, 260, 900, 0.6)
    k = ease(prog(t, 0.3, 1.0))
    d.line([(300, 760), (300 + 480 * k, 760 - 180 * k)], fill=th["accent"], width=8)
    if t > 1.3:
        tag(d, 1120, "look far away", th["accent"], pop(prog(t, 1.3, 0.4)), 52)


def s6(img, d, t, T, th):
    g = pop(prog(t, 0.2, 0.4))
    text_c(d, (540, 560), "20 · 20 · 20", font(int(130 * g) + 1), th["accent"])
    if t > 0.8:
        text_c(d, (540, 760), "minutes · feet · seconds", font(int(50 * pop(prog(t, 0.8, 0.4))) + 1, "semi"), WHITE)


SCENES = [
    dict(say="Eyes tired and dry after an online class?", draw=s1),
    dict(say="Staring at a screen, we blink less, by a third to a half, says the American Academy of "
             "Ophthalmology.", draw=s2),
    dict(say="Fewer blinks mean drier eyes.", draw=s3),
    dict(say="Try the twenty-twenty-twenty rule. Every twenty minutes, look at something twenty feet away, "
             "about six metres, for twenty seconds.",
         show="Try the 20-20-20 rule. Every 20 minutes, look at something 20 feet away, about 6 metres, "
              "for 20 seconds.", draw=s4),
    dict(say="A tree outside the window works well.", draw=s5),
    dict(say="Twenty minutes, twenty feet, twenty seconds: give your eyes a far view.",
         show="20 minutes, 20 feet, 20 seconds: give your eyes a far view.", draw=s6),
]

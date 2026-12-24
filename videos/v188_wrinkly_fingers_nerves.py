import math
from engine import font, text_c, ease, pop, prog

SERIES = "science"
TITLE = "Wrinkly fingers after a bath? It's your nerves"
WHITE, DARK = (255, 255, 255), (25, 30, 45)
SKIN, SKIN2, BLOOD = (240, 190, 150), (205, 150, 115), (220, 60, 70)
WATER, GREY, RED = (90, 170, 240), (150, 160, 180), (255, 110, 100)


def tag(d, y, s, col, g=1.0, size=50, x=540):
    f = font(int(size * g) + 1)
    tw = d.textlength(s, font=f)
    d.rounded_rectangle([x - tw / 2 - 36, y - 50, x + tw / 2 + 36, y + 50], 40, fill=col)
    text_c(d, (x, y), s, f, DARK)


def finger(d, cx, top, w=170, h=520, wr=0.0):
    d.rounded_rectangle([cx - w / 2, top, cx + w / 2, top + h], int(w / 2), fill=SKIN)
    d.rounded_rectangle([cx - w / 2 + 30, top + 25, cx + w / 2 - 30, top + 120], 30, fill=(250, 215, 190))
    if wr > 0:
        for k in range(6):
            y = top + 150 + k * 40
            pts = [(cx - w / 2 + 18 + i * 10, y + 9 * wr * math.sin(i * 1.3 + k)) for i in range(int((w - 36) / 10) + 1)]
            d.line(pts, fill=SKIN2, width=5)


def s1(img, d, t, T, th):
    d.rounded_rectangle([160, 820, 920, 1180], 50, fill=WATER + (170,))
    wr = ease(prog(t, 0.8, 1.4))
    finger(d, 540, 330, wr=wr)
    d.rounded_rectangle([160, 820, 920, 1180], 50, fill=WATER + (110,))
    if t > 1.8:
        tag(d, 1100, "water soaking in?", WHITE, pop(prog(t, 1.8, 0.4)), 50)


def s2(img, d, t, T, th):
    finger(d, 320, 330, 160, 470, wr=1.0)
    finger(d, 760, 330, 160, 470, wr=0.0)
    g = pop(prog(t, 0.4, 0.4))
    tag(d, 900, "nerve OK", th["accent"], g, 44, 320)
    if t > 1.0:
        tag(d, 900, "nerve damaged", RED, pop(prog(t, 1.0, 0.4)), 40, 760)
    if t > 1.6:
        g2 = pop(prog(t, 1.6, 0.4))
        text_c(d, (320, 1040), "wrinkles", font(int(46 * g2) + 1), WHITE)
        text_c(d, (760, 1040), "stays smooth", font(int(46 * g2) + 1), WHITE)


def s3(img, d, t, T, th):
    text_c(d, (540, 330), "Inside your fingertip", font(50), WHITE)
    k = ease(prog(t, 0.6, 1.4))
    # skin surface dips over the shrinking vessel
    pts = [(120, 460)]
    for x in range(120, 961, 10):
        dip = 70 * k * math.exp(-((x - 540) / 110) ** 2)
        pts.append((x, 460 + dip))
    pts += [(960, 900), (120, 900)]
    d.polygon(pts, fill=SKIN)
    r = 90 - 45 * k
    d.ellipse([540 - r * 1.6, 700 - r, 540 + r * 1.6, 700 + r], fill=BLOOD)
    text_c(d, (540, 950), "blood vessel narrows", font(46), th["accent"])
    if t > 2.0:
        tag(d, 1100, "skin pulled into folds", th["accent"], pop(prog(t, 2.0, 0.4)), 48)


def s4(img, d, t, T, th):
    d.rounded_rectangle([140, 700, 600, 1000], 40, fill=WATER + (170,))
    finger(d, 370, 380, 130, 420, wr=1.0)
    d.rounded_rectangle([140, 700, 600, 1000], 40, fill=WATER + (110,))
    g = pop(prog(t, 0.4, 0.5))
    if g > 0:
        d.rounded_rectangle([640, 400, 960, 820], 30, fill=WHITE)
        text_c(d, (800, 470), "Soak test", font(int(42 * g) + 1), DARK)
        for i, lab in enumerate(["Wrinkles?", "Nerve", "working"]):
            text_c(d, (800, 560 + i * 60), lab, font(int(36 * g) + 1, "semi"), DARK)
        if t > 1.2:
            text_c(d, (800, 760), "✓", font(int(70 * pop(prog(t, 1.2, 0.4))) + 1, "sym"), (40, 170, 90))
    if t > 1.6:
        tag(d, 1110, "used by doctors", th["accent"], pop(prog(t, 1.6, 0.4)), 50)


def s5(img, d, t, T, th):
    text_c(d, (540, 330), "Why wrinkle?", font(60), WHITE)
    for i, c in enumerate([(70, 150, 230), (240, 120, 160), (120, 210, 140)]):
        x = 380 + i * 160
        d.ellipse([x - 45, 420, x + 45, 510], fill=c, outline=WHITE, width=4)
    g = pop(prog(t, 0.5, 0.4))
    if g > 0:
        d.rounded_rectangle([110, 600, 520, 900], 30, fill=WHITE)
        text_c(d, (315, 660), "Study 1", font(int(42 * g) + 1), DARK)
        text_c(d, (315, 740), "better grip on", font(int(34 * g) + 1, "semi"), DARK)
        text_c(d, (315, 790), "wet marbles", font(int(34 * g) + 1, "semi"), DARK)
    if t > 1.4:
        g = pop(prog(t, 1.4, 0.4))
        d.rounded_rectangle([560, 600, 970, 900], 30, fill=WHITE)
        text_c(d, (765, 660), "Study 2", font(int(42 * g) + 1), DARK)
        text_c(d, (765, 740), "no difference", font(int(34 * g) + 1, "semi"), DARK)
        text_c(d, (765, 790), "found", font(int(34 * g) + 1, "semi"), DARK)
    if t > 2.2:
        tag(d, 1060, "still being studied", th["accent"], pop(prog(t, 2.2, 0.4)), 48)


def s6(img, d, t, T, th):
    finger(d, 540, 300, 150, 440, wr=1.0)
    if t > 0.5:
        g = pop(prog(t, 0.5, 0.5))
        d.rounded_rectangle([110, 880, 970, 1130], 50, fill=th["accent"])
        text_c(d, (540, 955), "Wrinkly fingers?", font(int(58 * g) + 1), DARK)
        text_c(d, (540, 1050), "Your nerves are working.", font(int(54 * g) + 1), DARK)


SCENES = [
    dict(say="After a long bath, your fingertips go wrinkly. Is water just soaking in?", draw=s1),
    dict(say="No. It's your nerves. Fingers with damaged nerves don't wrinkle.", draw=s2),
    dict(say="Nerves make tiny blood vessels under the skin narrow, pulling the skin into folds.", draw=s3),
    dict(say="Doctors even use a soak test to check nerves in an injured hand.", draw=s4),
    dict(say="Why wrinkle? One study said better grip on wet things. Another found no difference.", draw=s5),
    dict(say="Wrinkly fingers? Your nerves are working.", draw=s6),
]

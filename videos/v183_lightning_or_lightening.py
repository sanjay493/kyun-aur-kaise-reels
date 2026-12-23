import math
from engine import font, text_c, ease, pop, prog

SERIES = "english"
TITLE = "Lightning or lightening?"
WHITE, DARK = (255, 255, 255), (25, 30, 45)
CYAN, YELLOW, GREY = (110, 215, 255), (255, 235, 120), (150, 160, 180)


def word(d, cx, y, parts, size):
    """parts: list of (text, colour); drawn centred as one word."""
    f = font(size)
    w = sum(d.textlength(s, font=f) for s, _ in parts)
    x = cx - w / 2
    for s, c in parts:
        d.text((x, y), s, font=f, fill=c, anchor="lm")
        x += d.textlength(s, font=f)


def cloud(d, cx, cy, s, col=(120, 130, 155)):
    for dx, dy, r in [(-0.9, 0.1, 0.55), (-0.3, -0.25, 0.7), (0.4, -0.15, 0.65), (0.95, 0.15, 0.5)]:
        d.ellipse([cx + (dx - r) * s, cy + (dy - r) * s, cx + (dx + r) * s, cy + (dy + r) * s], fill=col)
    d.rounded_rectangle([cx - 1.3 * s, cy, cx + 1.3 * s, cy + 0.6 * s], int(0.3 * s), fill=col)


def bolt(d, x, y, s, col=YELLOW):
    pts = [(0, 0), (0.55, 0), (0.25, 0.75), (0.7, 0.75), (-0.1, 1.9), (0.12, 1.0), (-0.3, 1.0)]
    d.polygon([(x + px * s, y + py * s) for px, py in pts], fill=col)


def bag(d, cx, base, h, col):
    w = 220
    d.rounded_rectangle([cx - w / 2, base - h, cx + w / 2, base], 40, fill=col)
    d.arc([cx - 60, base - h - 70, cx + 60, base - h + 40], 180, 360, fill=col, width=18)
    d.rounded_rectangle([cx - 70, base - h * 0.55, cx + 70, base - h * 0.2], 18, fill=(255, 255, 255, 60))


def lamp(d, cx, base, on):
    """a light bulb hanging from a cord; base = bottom of the bulb's screw cap"""
    cy = base - 150
    d.line([(cx, base - 330), (cx, cy - 70)], fill=GREY, width=6)
    if on > 0:
        for k in range(4, 0, -1):
            r = 70 + 45 * k * on
            d.ellipse([cx - r, cy + 20 - r, cx + r, cy + 20 + r], fill=(255, 230, 150, int(28 * on)))
    d.rounded_rectangle([cx - 34, cy - 75, cx + 34, cy - 30], 8, fill=GREY)
    d.ellipse([cx - 70, cy - 40, cx + 70, cy + 100], fill=(255, 225, 120) if on > 0.5 else (110, 105, 100))


def s1(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.45))
    word(d, 540, 470, [("lightning", WHITE)], int(110 * g) + 1)
    if t > 0.9:
        g2 = pop(prog(t, 0.9, 0.45))
        word(d, 540, 680, [("light", WHITE), ("e", th["accent"]), ("ning", WHITE)], int(110 * g2) + 1)
    if t > 1.6:
        g3 = pop(prog(t, 1.6, 0.4))
        d.rounded_rectangle([230, 900, 850, 1020], 50, fill=th["accent"])
        text_c(d, (540, 960), "one letter: e", font(int(60 * g3) + 1), DARK)


def s2(img, d, t, T, th):
    cloud(d, 540, 420, 150)
    flash = 1 if (t * 2.2) % 1 < 0.55 else 0
    if t > 0.3 and flash:
        bolt(d, 520, 520, 170)
    word(d, 540, 960, [("lightning", WHITE)], 96)
    if t > 1.2:
        g = pop(prog(t, 1.2, 0.4))
        d.rounded_rectangle([250, 1060, 830, 1160], 40, fill=CYAN)
        text_c(d, (540, 1110), "no e = the flash", font(int(50 * g) + 1), DARK)


def s3(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.45))
    word(d, 540, 400, [("light", WHITE), ("e", th["accent"]), ("ning", WHITE)], int(100 * g) + 1)
    k = ease(prog(t, 0.6, 0.6))
    if k > 0:
        text_c(d, (540, 560), "from the verb", font(44, "semi"), th["soft"])
        text_c(d, (540, 660), "lighten", font(int(90 * k) + 1), th["accent"])
    if t > 1.4:
        g2 = pop(prog(t, 1.4, 0.4))
        d.rounded_rectangle([170, 820, 910, 940], 44, fill=th["accent"])
        text_c(d, (540, 880), "= making lighter", font(int(58 * g2) + 1), DARK)
        text_c(d, (540, 1040), "less heavy  •  less dark", font(44, "semi"), WHITE)


def s4(img, d, t, T, th):
    # left: a heavy bag becomes lighter; right: a dark corner gets a lamp
    k = ease(prog(t, 0.4, 1.0))
    h = 330 - 120 * k
    bag(d, 290, 900, h, (90, 150, 220))
    if k < 0.9:
        for i in range(3):
            d.rounded_rectangle([200 + i * 60, 900 - h - 120 - 30 * i, 250 + i * 60, 900 - h - 40 - 30 * i], 8,
                                fill=(230, 120, 90))
    text_c(d, (290, 990), "a heavy bag", font(40, "semi"), WHITE)
    on = ease(prog(t, 1.2, 0.5))
    d.rounded_rectangle([590, 520, 990, 960], 30, fill=(15, 15, 25, int(200 * (1 - on * 0.7))))
    lamp(d, 790, 900, on)
    text_c(d, (790, 990), "a dark room", font(40, "semi"), WHITE)
    word(d, 540, 400, [("light", WHITE), ("e", th["accent"]), ("ning", WHITE)], 80)
    if t > 1.8:
        g = pop(prog(t, 1.8, 0.4))
        d.rounded_rectangle([200, 1070, 880, 1170], 40, fill=WHITE)
        text_c(d, (540, 1120), "lightening the mood ☺", font(int(46 * g) + 1, "sym"), DARK)


def s5(img, d, t, T, th):
    cloud(d, 300, 450, 90)
    if t > 0.3 and (t * 2.5) % 1 < 0.5:
        bolt(d, 285, 520, 100)
    text_c(d, (300, 820), "storm?", font(58), WHITE)
    word(d, 300, 920, [("lightning", CYAN)], 62)
    if t > 1.0:
        g = pop(prog(t, 1.0, 0.4))
        lamp(d, 780, 720, 1)
        text_c(d, (780, 820), "lighter?", font(int(58 * g) + 1), WHITE)
        word(d, 780, 920, [("light", WHITE), ("e", th["accent"]), ("ning", WHITE)], int(62 * g) + 1)
    d.line([(540, 380), (540, 980)], fill=(255, 255, 255, 70), width=4)


def s6(img, d, t, T, th):
    cloud(d, 540, 430, 120)
    if (t * 3) % 1 < 0.5:
        bolt(d, 525, 510, 130)
    g = pop(prog(t, 0.3, 0.5))
    d.rounded_rectangle([110, 860, 970, 1110], 50, fill=th["accent"])
    text_c(d, (540, 935), "Lightning is too fast", font(int(54 * g) + 1), DARK)
    text_c(d, (540, 1030), "to wait for an e!", font(int(54 * g) + 1), DARK)


SCENES = [
    dict(say="Lightning or lightening? One little letter E changes the whole meaning.",
         show="Lightning or lightening? One little letter “e” changes the whole meaning.", draw=s1),
    dict(say="Lightning, with no E, is the bright flash in a thunderstorm.",
         show="Lightning, with no “e”, is the bright flash in a thunderstorm.", draw=s2),
    dict(say="Lightening, with an E, comes from the verb lighten. It means making something lighter.",
         show="Lightening, with an “e”, comes from the verb lighten. It means making something lighter.", draw=s3),
    dict(say="Lightening a heavy school bag. Lightening a dark room with a lamp. Even lightening the mood with a joke.",
         draw=s4),
    dict(say="Storm? Lightning. Making lighter? Lightening.", draw=s5),
    dict(say="Remember: lightning is too fast to wait for an E.",
         show="Remember: lightning is too fast to wait for an “e”.", draw=s6),
]

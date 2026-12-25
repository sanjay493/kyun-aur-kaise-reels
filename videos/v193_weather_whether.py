import math
from engine import font, text_c, ease, pop, prog

SERIES = "english"
TITLE = "Weather or whether?"
WHITE, DARK = (255, 255, 255), (25, 30, 45)
SUN, CLOUD, RAIN, SKY = (255, 210, 80), (235, 240, 250), (120, 190, 255), (90, 170, 230)


def tag(d, y, s, col, g=1.0, size=50):
    f = font(int(size * g) + 1)
    tw = d.textlength(s, font=f)
    d.rounded_rectangle([540 - tw / 2 - 40, y - 50, 540 + tw / 2 + 40, y + 50], 40, fill=col)
    text_c(d, (540, y), s, f, DARK)


def cloud(d, cx, cy, s=1.0):
    for ox, oy, r in ((-60, 10, 55), (0, -20, 70), (65, 10, 55)):
        d.ellipse([cx + (ox - r) * s, cy + (oy - r) * s, cx + (ox + r) * s, cy + (oy + r) * s], fill=CLOUD)
    d.rounded_rectangle([cx - 115 * s, cy, cx + 115 * s, cy + 60 * s], 30 * s, fill=CLOUD)


def sun(d, cx, cy, r, t=0.0):
    for a in range(0, 360, 45):
        q = math.radians(a + t * 30)
        d.line([(cx + (r + 15) * math.cos(q), cy + (r + 15) * math.sin(q)),
                (cx + (r + 45) * math.cos(q), cy + (r + 45) * math.sin(q))], fill=SUN, width=10)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=SUN)


def word(d, cx, cy, s, hl, size, col=WHITE, hcol=None):
    """Draw a word with the letters at positions hl highlighted."""
    f = font(size)
    x = cx - d.textlength(s, font=f) / 2
    for i, ch in enumerate(s):
        d.text((x, cy), ch, font=f, fill=(hcol if i in hl else col), anchor="lm")
        x += d.textlength(ch, font=f)


def s1(img, d, t, T, th):
    g1 = pop(prog(t, 0.1, 0.4))
    word(d, 540, 420, "weather", (), int(110 * g1) + 1)
    if t > 0.7:
        g2 = pop(prog(t, 0.7, 0.4))
        word(d, 540, 600, "whether", (), int(110 * g2) + 1)
    if t > 1.4:
        g = pop(prog(t, 1.4, 0.4))
        text_c(d, (540, 790), "sound the same…", font(int(50 * g) + 1, "semi"), th["soft"])
        tag(d, 930, "different meanings!", th["accent"], g, 52)


def s2(img, d, t, T, th):
    sun(d, 760, 440, 80, t)
    cloud(d, 420, 470, 1.1)
    for i in range(8):
        x = 330 + i * 24
        y = 560 + ((t * 500 + i * 70) % 160)
        d.line([(x, y), (x - 6, y + 28)], fill=RAIN, width=6)
    word(d, 540, 850, "weather", (1, 2), 110, WHITE, th["accent"])
    if t > 1.0:
        tag(d, 1060, "rain, sun, wind, heat", th["accent"], pop(prog(t, 1.0, 0.4)), 48)


def s3(img, d, t, T, th):
    word(d, 540, 360, "whether", (0, 1), 110, WHITE, th["accent"])
    g = pop(prog(t, 0.6, 0.4))
    for i, lab in enumerate(("this", "that")):
        x = 330 + 420 * i
        d.rounded_rectangle([x - 150, 560, x + 150, 720], 40, fill=WHITE)
        text_c(d, (x, 640), lab, font(int(60 * g) + 1), th["bg1"])
    text_c(d, (540, 640), "or", font(52), th["soft"])
    if t > 1.2:
        tag(d, 900, "a choice between options", th["accent"], pop(prog(t, 1.2, 0.4)), 48)


def s4(img, d, t, T, th):
    cloud(d, 300, 420, 0.8)
    # umbrella
    k = pop(prog(t, 0.8, 0.5))
    d.pieslice([640, 330, 900, 590], 180, 360, fill=th["accent"])
    d.line([(770, 460), (770, 600)], fill=WHITE, width=10)
    d.arc([740, 580, 780, 620], 0, 180, fill=WHITE, width=10)
    d.rounded_rectangle([110, 700, 970, 820], 30, fill=WHITE)
    f = font(46, "semi")
    parts = [("Check the ", DARK), ("weather", th["bg1"]), (",", DARK)]
    x = 150
    for s, c in parts:
        d.text((x, 760), s, font=f, fill=c, anchor="lm"); x += d.textlength(s, font=f)
    if t > 1.0:
        d.rounded_rectangle([110, 860, 970, 980], 30, fill=WHITE)
        parts = [("then decide ", DARK), ("whether", th["bg1"]), (" to carry", DARK)]
        x = 150
        for s, c in parts:
            d.text((x, 920), s, font=f, fill=c, anchor="lm"); x += d.textlength(s, font=f)
        d.rounded_rectangle([110, 1020, 970, 1140], 30, fill=WHITE)
        d.text((150, 1080), "an umbrella.", font=f, fill=DARK, anchor="lm")


def s5(img, d, t, T, th):
    word(d, 540, 380, "weather", (1, 2), 100, WHITE, th["accent"])
    text_c(d, (540, 500), "EA → like EArth", font(52, "sym"), th["soft"])
    if t > 1.2:
        g = pop(prog(t, 1.2, 0.4))
        word(d, 540, 720, "whether", (1, 4), int(100 * g) + 1, WHITE, th["accent"])
        text_c(d, (540, 840), "two H's → two choices", font(int(52 * g) + 1, "sym"), th["soft"])


def s6(img, d, t, T, th):
    sun(d, 300, 470, 70, t)
    cloud(d, 300, 520, 0.7)
    text_c(d, (300, 700), "Sky?", font(56), th["soft"])
    word(d, 300, 800, "weather", (1, 2), 72, WHITE, th["accent"])
    g = pop(prog(t, 0.5, 0.4))
    d.rounded_rectangle([640, 400, 760, 520], 24, fill=WHITE)
    d.rounded_rectangle([800, 400, 920, 520], 24, fill=WHITE)
    text_c(d, (720, 460), "A", font(int(60 * g) + 1), th["bg1"])
    text_c(d, (860, 460), "B", font(int(60 * g) + 1), th["bg1"])
    text_c(d, (780, 700), "Choice?", font(56), th["soft"])
    word(d, 780, 800, "whether", (0, 1), 72, WHITE, th["accent"])


SCENES = [
    dict(say="Weather or whether? They sound almost the same, but mean very different things.", draw=s1),
    dict(say="Weather, with E.A., is what's outside: rain, sun, wind and temperature.",
         show="Weather, with EA, is what's outside: rain, sun, wind and temperature.", draw=s2),
    dict(say="Whether, with W.H., is about choices: this or that.",
         show="Whether, with WH, is about choices: this or that.", draw=s3),
    dict(say="Check the weather, then decide whether to carry an umbrella.", draw=s4),
    dict(say="Weather has E.A., like Earth. Whether has two H's, for two choices.",
         show="Weather has EA, like Earth. Whether has two H's, for two choices.", draw=s5),
    dict(say="Sky? Weather. Choice? Whether.", draw=s6),
]

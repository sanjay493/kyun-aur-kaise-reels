import math
from engine import font, text_c, ease, pop, prog

SERIES = "teen"
TITLE = "Why your friends seem to have more friends than you"
WHITE, DARK = (255, 255, 255), (35, 25, 45)
YOU = (120, 210, 255)
POP = (255, 205, 90)
DOT = (235, 215, 235)


def node(d, x, y, r, col, label="", fs=34):
    d.ellipse([x - r, y - r, x + r, y + r], fill=col, outline=WHITE, width=4)
    if label:
        text_c(d, (x, y), label, font(fs), DARK)


# a small network: YOU (0) - Aman (1), YOU - Riya (2); Riya is popular
POS = {"you": (300, 860), "aman": (200, 600), "riya": (580, 690)}
RIYA_FRIENDS = [(820, 470), (880, 640), (860, 820), (760, 990), (560, 1010), (430, 520), (650, 450)]
AMAN_FRIENDS = [(130, 440)]


def network(d, t, th, show_counts=False, glow_riya=False):
    rx, ry = POS["riya"]
    for k, (x, y) in enumerate(RIYA_FRIENDS):
        d.line([(rx, ry), (x, y)], fill=(255, 255, 255, 110), width=5)
    ax, ay = POS["aman"]
    for (x, y) in AMAN_FRIENDS:
        d.line([(ax, ay), (x, y)], fill=(255, 255, 255, 110), width=5)
    ux, uy = POS["you"]
    d.line([(ux, uy), (ax, ay)], fill=YOU, width=8)
    d.line([(ux, uy), (rx, ry)], fill=YOU, width=8)
    for (x, y) in RIYA_FRIENDS + AMAN_FRIENDS:
        node(d, x, y, 30, DOT)
    if glow_riya:
        r = 95 + 10 * math.sin(t * 6)
        d.ellipse([rx - r, ry - r, rx + r, ry + r], outline=POP, width=8)
    node(d, rx, ry, 70, POP, "Riya", 32)
    node(d, ax, ay, 60, DOT, "Aman", 30)
    node(d, ux, uy, 70, YOU, "You", 36)
    if show_counts:
        for (x, y, n) in ((rx + 10, ry + 105, "8"), (ax, ay + 95, "2"), (ux, uy + 105, "2")):
            d.rounded_rectangle([x - 40, y - 30, x + 40, y + 30], 20, fill=(255, 255, 255))
            text_c(d, (x, y), n, font(40), DARK)


def s1(img, d, t, T, th):
    text_c(d, (540, 330), "They all seem", font(68), WHITE)
    text_c(d, (540, 410), "more popular?", font(68), th["accent"])
    g = ease(prog(t, 0.2, 0.8))
    ux, uy = 540, 860
    node(d, ux, uy, 80, YOU, "You", 40)
    for k in range(3):
        a = math.radians(-90 + k * 120)
        fx, fy = ux + 230 * math.cos(a) * g, uy + 230 * math.sin(a) * g
        d.line([(ux, uy), (fx, fy)], fill=YOU, width=6)
        for j in range(4):  # each friend has lots of friends
            b = a + math.radians(-60 + j * 40)
            ox, oy = fx + 120 * math.cos(b) * g, fy + 120 * math.sin(b) * g
            d.line([(fx, fy), (ox, oy)], fill=(255, 255, 255, 110), width=4)
            node(d, ox, oy, 20 * g + 1, DOT)
        node(d, fx, fy, 50, POP)
    node(d, ux, uy, 80, YOU, "You", 40)


def s2(img, d, t, T, th):
    text_c(d, (540, 330), "Scott Feld, 1991", font(68), WHITE)
    text_c(d, (540, 405), "sociologist", font(46, "semi"), th["soft"])
    g = pop(prog(t, 0.3, 0.5))
    d.rounded_rectangle([110, 520, 970, 900], 40, fill=(255, 255, 255, 235))
    if g > 0:
        f = font(int(56 * g) + 1)
        text_c(d, (540, 600), "Most people have", f, DARK)
        text_c(d, (540, 680), "FEWER friends", font(int(64 * g) + 1), (200, 60, 120))
        text_c(d, (540, 760), "than their friends do,", f, DARK)
        text_c(d, (540, 840), "on average", font(int(46 * g) + 1, "semi"), (110, 90, 120))
    text_c(d, (540, 1040), "\"Why Your Friends Have", font(40, "semi"), th["soft"])
    text_c(d, (540, 1095), "More Friends Than You Do\"", font(40, "semi"), th["soft"])


def s3(img, d, t, T, th):
    text_c(d, (540, 330), "Popular people show up", font(60), WHITE)
    text_c(d, (540, 400), "in MANY friend lists", font(60), th["accent"])
    cx, cy = 540, 820
    n = 9
    shown = int(n * prog(t, 0.3, 1.6) + 0.999)
    for k in range(shown):
        a = math.radians(-90 + k * 360 / n)
        x, y = cx + 270 * math.cos(a), cy + 270 * math.sin(a)
        d.line([(cx, cy), (x, y)], fill=POP, width=6)
        node(d, x, y, 38, DOT)
    node(d, cx, cy, 90, POP, "Riya", 40)


def s4(img, d, t, T, th):
    text_c(d, (540, 330), "Your 2 friends", font(68), WHITE)
    network(d, t, th, show_counts=t > 0.4, glow_riya=True)
    g = pop(prog(t, 1.2, 0.5))
    if g > 0:
        d.rounded_rectangle([560, 1060, 1010, 1180], 30, fill=(255, 255, 255, 235))
        text_c(d, (785, 1100), "Their average:", font(int(36 * g) + 1, "semi"), DARK)
        text_c(d, (785, 1148), "(8 + 2) / 2 = 5", font(int(40 * g) + 1), (200, 60, 120))
        text_c(d, (300, 1110), "You: 2", font(int(52 * g) + 1), YOU)


def s5(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.5))
    text_c(d, (540, 360), "It's maths,", font(int(84 * g) + 1), WHITE)
    text_c(d, (540, 460), "not a flaw in you", font(int(72 * g) + 1), th["accent"])
    # bar chart: you vs your friends' average
    base = 1030
    for k, (x, val, lab, col) in enumerate(((360, 2, "You", YOU), (720, 5, "Friends' avg", POP))):
        h = 80 * val * ease(prog(t, 0.4 + 0.4 * k, 0.6))
        d.rounded_rectangle([x - 90, base - h, x + 90, base], 18, fill=col)
        if h > 40:
            text_c(d, (x, base - h - 40), str(val), font(56), WHITE)
        text_c(d, (x, base + 40), lab, font(40, "semi"), WHITE)
    text_c(d, (540, 1150), "one popular friend lifts the average", font(42, "semi"), th["soft"])


SCENES = [
    dict(say="Ever feel your friends have more friends than you do? You're not imagining it.", draw=s1),
    dict(say="In 1991, sociologist Scott Feld showed that most people have fewer friends than their friends do, on average.",
         draw=s2),
    dict(say="The reason: popular people appear in many friend lists.", draw=s3),
    dict(say="So your friend list likely includes someone popular, who pulls the average up.", draw=s4),
    dict(say="Feeling less popular is often maths, not a flaw in you.", draw=s5),
]

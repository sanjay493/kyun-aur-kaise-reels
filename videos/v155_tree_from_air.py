import math
from engine import font, text_c, ease, pop, prog

SERIES = "science"
TITLE = "Where does a tree get all its wood?"
WHITE, DARK = (255, 255, 255), (25, 35, 30)
BARK, LEAF, LEAF2 = (125, 85, 50), (70, 170, 80), (110, 200, 100)
SOIL, POT = (110, 75, 45), (200, 110, 70)
SKY = (150, 210, 255)
SUN = (255, 210, 70)


def tree(d, cx, by, s=1.0):
    """simple tree, trunk bottom at (cx, by)"""
    if s < 0.02:
        return
    tw, th_ = 40 * s, 260 * s
    d.rectangle([cx - tw, by - th_, cx + tw, by], fill=BARK)
    for dx, dy, r in ((0, -330, 150), (-120, -260, 110), (120, -260, 110), (-60, -400, 110), (70, -400, 110)):
        d.ellipse([cx + dx * s - r * s, by + dy * s - r * s, cx + dx * s + r * s, by + dy * s + r * s],
                  fill=LEAF if (dx + dy) % 3 else LEAF2)


def pot(d, cx, by, s=1.0):
    w, h = 170 * s, 170 * s
    d.polygon([(cx - w, by - h), (cx + w, by - h), (cx + w * 0.75, by), (cx - w * 0.75, by)], fill=POT)
    d.rectangle([cx - w - 10 * s, by - h - 30 * s, cx + w + 10 * s, by - h], fill=POT)
    d.rectangle([cx - w + 10 * s, by - h - 26 * s, cx + w - 10 * s, by - h - 4 * s], fill=SOIL)


def s1(img, d, t, T, th):
    text_c(d, (540, 330), "All this wood...", font(70), WHITE)
    g = ease(prog(t, 0.1, 0.9))
    d.rectangle([60, 1100, 1020, 1160], fill=SOIL)
    tree(d, 540, 1100, 0.3 + 0.75 * g)
    if t > 1.2:
        text_c(d, (540, 430), "from where?", font(int(62 * pop(prog(t, 1.2, 0.5))) + 1), th["accent"])


def s2(img, d, t, T, th):
    text_c(d, (540, 330), "Van Helmont's pot", font(70), WHITE)
    text_c(d, (540, 410), "an experiment from the 1600s", font(40, "semi"), th["soft"])
    g = pop(prog(t, 0.2, 0.5))
    pot(d, 380, 1060, g + 0.01)
    tree(d, 380, 860, 0.35 * g)
    # weighing scale for soil
    if t > 0.9:
        g2 = pop(prog(t, 0.9, 0.5))
        x = 780
        d.rounded_rectangle([x - 150, 900, x + 150, 1060], 24, fill=WHITE)
        d.rounded_rectangle([x - 110, 930, x + 110, 1000], 14, fill=(225, 235, 245))
        text_c(d, (x, 965), "soil", font(int(46 * g2) + 1), DARK)
        text_c(d, (x, 1030), "weighed", font(int(34 * g2) + 1, "semi"), DARK)
        text_c(d, (x, 820), "willow", font(int(44 * g2) + 1, "semi"), LEAF2)
        text_c(d, (x, 870), "weighed too", font(int(34 * g2) + 1, "semi"), th["soft"])


def s3(img, d, t, T, th):
    text_c(d, (540, 330), "5 years later", font(72), th["accent"])
    k = ease(prog(t, 0.2, 1.4))
    pot(d, 300, 1100, 0.8)
    tree(d, 300, 940, 0.25 + 0.75 * k)
    # comparison panel
    x = 790
    if t > 0.8:
        g = pop(prog(t, 0.8, 0.5))
        d.rounded_rectangle([x - 200, 500, x + 200, 700], 30, fill=(255, 255, 255, 30), outline=LEAF2, width=5)
        text_c(d, (x, 560), "tree", font(int(46 * g) + 1, "semi"), WHITE)
        text_c(d, (x, 640), "30+ times", font(int(54 * g) + 1), LEAF2)
    if t > 1.6:
        g = pop(prog(t, 1.6, 0.5))
        d.rounded_rectangle([x - 200, 760, x + 200, 960], 30, fill=(255, 255, 255, 30), outline=th["soft"], width=5)
        text_c(d, (x, 820), "soil", font(int(46 * g) + 1, "semi"), WHITE)
        text_c(d, (x, 900), "almost same", font(int(46 * g) + 1), th["soft"])
    text_c(d, (540, 1170), "heavier, by weight", font(32, "reg"), th["soft"])


def s4(img, d, t, T, th):
    text_c(d, (540, 330), "From the air!", font(80), th["accent"])
    tree(d, 540, 1120, 1.0)
    # air particles drifting into the leaves
    for i in range(14):
        a = i * 2 * math.pi / 14
        ph = (t * 0.6 + i * 0.37) % 1.0
        r = 420 * (1 - ph) + 120 * ph
        x, y = 540 + r * math.cos(a), 790 + r * math.sin(a) * 0.7
        if 430 < y < 1120:
            d.ellipse([x - 16, y - 16, x + 16, y + 16], fill=(255, 255, 255, 160))


def s5(img, d, t, T, th):
    text_c(d, (540, 320), "Photosynthesis", font(70), WHITE)
    items = [("carbon dioxide", SKY, 450), ("+ water", (120, 190, 255), 540), ("+ sunlight", SUN, 630)]
    for i, (lab, col, y) in enumerate(items):
        g = pop(prog(t, 0.2 + 0.35 * i, 0.45))
        text_c(d, (540, y), lab, font(int(56 * g) + 1), col)
    if t > 1.4:
        k = ease(prog(t, 1.4, 0.4))
        d.line([(540, 690), (540, 690 + 90 * k)], fill=WHITE, width=10)
        if k > 0.9:
            d.polygon([(540, 800), (510, 765), (570, 765)], fill=WHITE)
    if t > 1.8:
        g = pop(prog(t, 1.8, 0.5))
        text_c(d, (540, 870), "sugar", font(int(70 * g) + 1), th["accent"])
    if t > 2.4:
        g = pop(prog(t, 2.4, 0.5))
        d.rounded_rectangle([340, 960, 740, 1110], 30, fill=BARK)
        for j in range(3):
            d.arc([400 + j * 40, 990 + j * 10, 680 - j * 40, 1080 - j * 10], 0, 360, fill=(160, 115, 70), width=6)
        text_c(d, (540, 1150), "wood", font(int(52 * g) + 1, "semi"), WHITE)


def s6(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.5))
    text_c(d, (540, 380), "Wood is built", font(int(74 * g) + 1), WHITE)
    text_c(d, (540, 480), "mostly from air", font(int(80 * g) + 1), th["accent"])
    tree(d, 540, 1150, 0.95)
    for i in range(8):
        ph = (t * 0.5 + i / 8) % 1.0
        x = 200 + i * 95
        y = 1100 - 500 * ph
        if y > 560:
            text_c(d, (x, y), "CO₂", font(30, "sym"), (255, 255, 255, int(200 * (1 - ph))))


SCENES = [
    dict(say="Where does a giant tree get its wood? Not from the soil.", draw=s1),
    dict(say="Long ago, van Helmont grew a willow in a pot of weighed soil.", draw=s2),
    dict(say="Five years on, the tree was over thirty times heavier. The soil? Barely changed.", draw=s3),
    dict(say="So where did the wood come from? The air.", draw=s4),
    dict(say="Leaves take in carbon dioxide. With sunlight and water, they turn it into sugar, then wood.",
         draw=s5),
    dict(say="Wood is built mostly from air.", draw=s6),
]

import math
from engine import font, text_c, ease, pop, prog

SERIES = "study"
TITLE = "Stuck for ideas? Go for a walk"
WHITE, DARK = (255, 255, 255), (20, 30, 40)
BULB, PAPER = (255, 220, 90), (245, 245, 235)
SKIN, PANTS = (225, 175, 135), (60, 70, 110)


def walker(d, x, y, t, s=1.0, walking=True, col=(110, 215, 255)):
    """Stick-style figure; feet at y."""
    sw = math.sin(t * 7) if walking else 0
    hip = (x, y - 170 * s)
    for k in (-1, 1):
        fx = x + k * sw * 45 * s
        d.line([hip, (fx, y)], fill=PANTS, width=int(20 * s))
    sh = (x, y - 300 * s)
    d.line([hip, sh], fill=col, width=int(44 * s))
    for k in (-1, 1):
        hx = x - k * sw * 40 * s
        d.line([(x, y - 290 * s), (hx, y - 190 * s)], fill=col, width=int(16 * s))
    d.ellipse([x - 42 * s, y - 390 * s, x + 42 * s, y - 306 * s], fill=SKIN)
    d.chord([x - 44 * s, y - 394 * s, x + 44 * s, y - 330 * s], 180, 360, fill=(40, 30, 30))


def bulb(d, x, y, r, on=1.0):
    col = tuple(int(120 + (c - 120) * on) for c in BULB)
    if on > 0.5:
        d.ellipse([x - r * 1.5, y - r * 1.5, x + r * 1.5, y + r * 1.5], fill=BULB + (50,))
    d.ellipse([x - r, y - r, x + r, y + r], fill=col)
    d.rectangle([x - r * 0.4, y + r * 0.8, x + r * 0.4, y + r * 1.3], fill=(160, 160, 170))


def s1(img, d, t, T, th):
    text_c(d, (540, 340), "Essay due. No ideas.", font(68), WHITE)
    d.rounded_rectangle([300, 480, 780, 900], 20, fill=PAPER)
    for i in range(6):
        d.line([(340, 540 + i * 60), (740, 540 + i * 60)], fill=(200, 210, 230), width=3)
    text_c(d, (540, 540), "My Essay", font(40), DARK)
    if (t * 2) % 1 < 0.5:
        d.line([(350, 590), (350, 630)], fill=DARK, width=5)
    if t > 1.3:
        g = pop(prog(t, 1.3, 0.5))
        text_c(d, (540, 1060), "Stand up. Take a walk.", font(int(60 * g) + 1), th["accent"])


def s2(img, d, t, T, th):
    text_c(d, (540, 340), "2014 Stanford study", font(66), WHITE)
    g = pop(prog(t, 0.2, 0.5))
    # a brick with question marks: "uses for an everyday object"
    d.rounded_rectangle([540 - 170 * g, 580 - 80 * g, 540 + 170 * g, 580 + 80 * g], 12, fill=(200, 90, 70))
    for i in range(3):
        if t > 0.7 + 0.4 * i:
            g2 = pop(prog(t, 0.7 + 0.4 * i, 0.4))
            text_c(d, (230 + i * 310, 790), ("doorstop", "paperweight", "bookend")[i], font(int(36 * g2) + 1, "semi"), th["soft"])
    text_c(d, (540, 950), "new uses for", font(58), WHITE)
    text_c(d, (540, 1030), "everyday objects", font(58), th["accent"])


def s3(img, d, t, T, th):
    text_c(d, (540, 340), "Walking vs sitting", font(68), WHITE)
    k = ease(prog(t, 0.3, 1.6))
    for x, h, lab in ((360, 300, "sitting"), (720, 480, "walking")):
        hh = h * k
        d.rounded_rectangle([x - 100, 1000 - hh, x + 100, 1000], 20, fill=th["accent"] if lab == "walking" else (150, 160, 200))
        text_c(d, (x, 1060), lab, font(46, "semi"), WHITE)
    if t > 1.6:
        g = pop(prog(t, 1.6, 0.5))
        text_c(d, (720, 470), "+60%", font(int(80 * g) + 1), th["accent"])
    text_c(d, (540, 1140), "average, in one experiment", font(36, "reg"), th["soft"])


def s4(img, d, t, T, th):
    text_c(d, (540, 340), "Even facing a blank wall", font(64), WHITE)
    d.rectangle([780, 450, 960, 1120], fill=(230, 230, 240))
    # treadmill
    d.rounded_rectangle([240, 1040, 720, 1090], 25, fill=(60, 60, 70))
    off = (t * 200) % 60
    for i in range(9):
        x = 260 + ((i * 60 + off) % 440)
        d.line([(x, 1050), (x, 1080)], fill=(110, 110, 120), width=4)
    d.line([(690, 1040), (720, 760)], fill=(60, 60, 70), width=14)
    walker(d, 470, 1040, t, 1.2)
    for i in range(3):
        if t > 0.6 + 0.5 * i:
            bulb(d, 330 + i * 140, 460, 32, 1)


def s5(img, d, t, T, th):
    text_c(d, (540, 330), "But one right answer?", font(66), WHITE)
    d.rounded_rectangle([200, 470, 880, 740], 30, fill=(255, 255, 255, 30))
    text_c(d, (540, 560), "7 × 8 = ?", font(80), WHITE)
    text_c(d, (540, 670), "focused tasks", font(46, "semi"), th["soft"])
    if t > 0.8:
        g = pop(prog(t, 0.8, 0.5))
        text_c(d, (540, 900), "walking didn't help", font(int(62 * g) + 1), th["accent"])
        text_c(d, (540, 990), "sit down for these", font(int(48 * g) + 1, "semi"), WHITE)


def s6(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.5))
    walker(d, 330, 1000, t, 1.1)
    bulb(d, 330, 470, 50 * g, 1)
    text_c(d, (330, 1080), "Walk to find", font(int(54 * g) + 1), th["accent"])
    if t > 0.9:
        g2 = pop(prog(t, 0.9, 0.5))
        d.rounded_rectangle([620, 760, 940, 1000], 20, fill=PAPER)
        for i in range(4):
            d.line([(650, 800 + i * 45), (650 + 240 * g2, 800 + i * 45)], fill=(90, 100, 130), width=6)
        text_c(d, (780, 1080), "Sit to finish", font(int(54 * g2) + 1), WHITE)


SCENES = [
    dict(say="Stuck for ideas for your essay? Stand up and take a walk.", draw=s1),
    dict(say="In a twenty fourteen Stanford study, people thought up new uses for everyday objects.",
         show="In a 2014 Stanford study, people thought up new uses for everyday objects.", draw=s2),
    dict(say="In one experiment, their creative output was about sixty percent higher while walking than sitting.",
         show="In one experiment, their creative output was about 60% higher while walking than sitting.", draw=s3),
    dict(say="Even walking on a treadmill facing a blank wall worked.", draw=s4),
    dict(say="But for focused tasks with one right answer, walking didn't help.", draw=s5),
    dict(say="Walk to find ideas. Sit to finish them.", draw=s6),
]

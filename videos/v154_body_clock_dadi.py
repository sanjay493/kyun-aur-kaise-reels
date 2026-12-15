import math
from engine import font, text_c, ease, pop, prog

SERIES = "family"
TITLE = "Why Dadi is up before sunrise and you're not"
WHITE, DARK = (255, 255, 255), (30, 25, 40)
SKIN, SKIN2 = (232, 180, 140), (205, 150, 115)
HAIR, GREY = (40, 30, 30), (225, 225, 230)
SUN, MOON = (255, 200, 70), (235, 235, 210)
TEEN, OLD = (120, 200, 255), (255, 176, 90)


def head(d, cx, cy, r, hair, eyes_open=True, bun=False):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=SKIN)
    d.chord([cx - r - 4, cy - r - 10, cx + r + 4, cy + r * 0.4], 180, 360, fill=hair)
    if bun:
        d.ellipse([cx - r * 0.35, cy - r * 1.45, cx + r * 0.35, cy - r * 0.8], fill=hair)
    for ex in (-0.38, 0.38):
        x = cx + ex * r
        if eyes_open:
            d.ellipse([x - r * 0.1, cy - r * 0.02, x + r * 0.1, cy + r * 0.2], fill=DARK)
        else:
            d.arc([x - r * 0.14, cy - r * 0.05, x + r * 0.14, cy + r * 0.2], 0, 180, fill=DARK, width=6)
    d.arc([cx - r * 0.3, cy + r * 0.2, cx + r * 0.3, cy + r * 0.6], 20, 160, fill=(150, 60, 60), width=6)


def clock(d, cx, cy, r, hour, col):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=WHITE, outline=col, width=10)
    for h in range(12):
        a = h / 12 * 2 * math.pi
        d.line([(cx + 0.82 * r * math.sin(a), cy - 0.82 * r * math.cos(a)),
                (cx + 0.92 * r * math.sin(a), cy - 0.92 * r * math.cos(a))], fill=DARK, width=5)
    a = (hour % 12) / 12 * 2 * math.pi
    d.line([(cx, cy), (cx + 0.5 * r * math.sin(a), cy - 0.5 * r * math.cos(a))], fill=DARK, width=10)
    a2 = (hour % 1) * 2 * math.pi
    d.line([(cx, cy), (cx + 0.75 * r * math.sin(a2), cy - 0.75 * r * math.cos(a2))], fill=DARK, width=6)
    d.ellipse([cx - 10, cy - 10, cx + 10, cy + 10], fill=col)


def s1(img, d, t, T, th):
    # Dadi awake with a rising sun; teen asleep under a blanket
    k = ease(prog(t, 0.2, 1.5))
    sy = 620 - 160 * k
    d.ellipse([140, sy - 60, 260, sy + 60], fill=SUN)
    d.rectangle([90, 620, 500, 640], fill=(255, 220, 160))
    head(d, 300, 820, 100, GREY, True, bun=True)
    d.rounded_rectangle([200, 920, 400, 1120], 40, fill=OLD)
    text_c(d, (300, 1160), "Dadi", font(44), WHITE)
    # teen in bed
    d.rounded_rectangle([560, 860, 1000, 1040], 30, fill=(90, 110, 170))
    head(d, 620, 840, 80, HAIR, False)
    for i in range(3):
        z = pop(prog(t, 0.5 + 0.5 * i, 0.4))
        text_c(d, (740 + 50 * i, 720 - 60 * i), "z", font(int((40 + 14 * i) * z) + 1), WHITE)
    text_c(d, (780, 1160), "you", font(44), WHITE)
    text_c(d, (540, 340), "Same house, different mornings", font(52), th["accent"])


def s2(img, d, t, T, th):
    text_c(d, (540, 330), "Your inner body clock", font(66), WHITE)
    clock(d, 540, 720, 260, 7 + t * 0.8, th["accent"])
    if t > 1.2:
        text_c(d, (540, 1080), "it shifts as you grow", font(int(54 * pop(prog(t, 1.2, 0.5))) + 1, "semi"),
               th["soft"])


def timeline(d, y, start_frac, end_frac, col, label):
    x0, x1 = 120, 960
    d.rounded_rectangle([x0, y - 14, x1, y + 14], 14, fill=(255, 255, 255))
    xa, xb = x0 + (x1 - x0) * start_frac, x0 + (x1 - x0) * end_frac
    d.rounded_rectangle([xa, y - 26, xb, y + 26], 26, fill=col)
    text_c(d, ((xa + xb) / 2, y), label, font(38), DARK)


def axis(d, y):
    for frac, lab in ((0.0, "6 pm"), (1 / 3, "midnight"), (2 / 3, "6 am"), (1.0, "noon")):
        text_c(d, (120 + 840 * frac, y), lab, font(32, "reg"), WHITE)


def s3(img, d, t, T, th):
    text_c(d, (540, 330), "Teen years", font(72), TEEN)
    text_c(d, (540, 420), "puberty pushes it later", font(52, "semi"), WHITE)
    k = ease(prog(t, 0.6, 1.4))
    # illustrative sleep window sliding later
    timeline(d, 700, 0.25 + 0.12 * k, 0.70 + 0.12 * k, TEEN, "sleep")
    axis(d, 780)
    text_c(d, (540, 920), "sleepy late, wake late", font(54, "semi"), th["soft"])
    text_c(d, (540, 1150), "illustration, not exact times", font(28, "reg"), th["soft"])


def s4(img, d, t, T, th):
    text_c(d, (540, 330), "After about 60", font(72), OLD)
    text_c(d, (540, 420), "it shifts earlier", font(52, "semi"), WHITE)
    k = ease(prog(t, 0.6, 1.4))
    timeline(d, 700, 0.25 - 0.06 * k, 0.70 - 0.06 * k, OLD, "sleep")
    axis(d, 780)
    text_c(d, (540, 920), "sleepy early, awake early", font(54, "semi"), th["soft"])
    text_c(d, (540, 1150), "illustration, not exact times", font(28, "reg"), th["soft"])


def s5(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.5))
    text_c(d, (540, 340), "Not lazy. Not strange.", font(int(66 * g) + 1), WHITE)
    clock(d, 330, 700, 160, 9 + t * 0.5, TEEN)
    clock(d, 750, 700, 160, 5 + t * 0.5, OLD)
    text_c(d, (330, 920), "you", font(48), TEEN)
    text_c(d, (750, 920), "Dadi", font(48), OLD)
    if t > 1.2:
        text_c(d, (540, 1060), "clocks tick differently", font(int(54 * pop(prog(t, 1.2, 0.5))) + 1, "semi"),
               th["soft"])


def s6(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.5))
    d.rounded_rectangle([120, 540, 960, 820], 50, fill=th["accent"])
    text_c(d, (540, 630), "Same home,", font(int(76 * g) + 1), DARK)
    text_c(d, (540, 730), "different body clocks", font(int(60 * g) + 1, "semi"), DARK)


SCENES = [
    dict(say="Why is Dadi up before sunrise, while you want to sleep till nine?", draw=s1),
    dict(say="Your body has an inner clock, and it shifts as you grow.", draw=s2),
    dict(say="In the teen years, puberty pushes it later. You feel sleepy late, and wake late.", draw=s3),
    dict(say="After about sixty, it shifts earlier: sleepy early, awake early.",
         show="After about 60, it shifts earlier: sleepy early, awake early.",
         draw=s4),
    dict(say="Neither of you is lazy or strange. Your clocks just tick differently.", draw=s5),
    dict(say="Same home, different body clocks.", draw=s6),
]

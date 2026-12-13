import math
from engine import font, text_c, ease, pop, prog

SERIES = "family"
TITLE = "One number for your grandparents: Elderline 14567"
WHITE, DARK = (255, 255, 255), (35, 30, 40)
GREEN = (120, 220, 150)


def grandparent(d, cx, cy, s=1.0, female=False):
    skin, hair = (225, 175, 140), (225, 225, 230)
    r = 80 * s
    d.rounded_rectangle([cx - 105 * s, cy + 65 * s, cx + 105 * s, cy + 240 * s], 55 * s,
                        fill=(200, 120, 150) if female else (150, 170, 210))
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=skin)
    if female:
        d.chord([cx - r - 6 * s, cy - r - 10 * s, cx + r + 6 * s, cy + r * 0.4], 180, 360, fill=hair)
        d.ellipse([cx - 30 * s, cy - r - 40 * s, cx + 30 * s, cy - r + 10 * s], fill=hair)  # bun
        d.ellipse([cx - 6 * s, cy - 30 * s, cx + 6 * s, cy - 18 * s], fill=(220, 60, 70))  # bindi
    else:
        d.chord([cx - r - 4 * s, cy - r - 4 * s, cx + r + 4 * s, cy + r * 0.2], 200, 340, fill=hair)
        d.arc([cx - 40 * s, cy + 20 * s, cx + 40 * s, cy + 60 * s], 200, 340, fill=hair, width=int(8 * s))  # moustache
    for ex in (-28, 28):  # glasses
        d.ellipse([cx + ex * s - 20 * s, cy - 14 * s, cx + ex * s + 20 * s, cy + 22 * s], outline=(60, 60, 70), width=int(5 * s))
        d.ellipse([cx + ex * s - 6 * s, cy - 2 * s, cx + ex * s + 6 * s, cy + 10 * s], fill=(30, 30, 30))
    d.line([(cx - 8 * s, cy + 2 * s), (cx + 8 * s, cy + 2 * s)], fill=(60, 60, 70), width=int(4 * s))
    d.arc([cx - 22 * s, cy + 30 * s, cx + 22 * s, cy + 56 * s], 20, 160, fill=(120, 50, 60), width=int(5 * s))


def phone(d, cx, cy, w=300, h=520, num=""):
    d.rounded_rectangle([cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2], 40, fill=(30, 35, 50), outline=WHITE, width=6)
    d.rounded_rectangle([cx - w / 2 + 18, cy - h / 2 + 50, cx + w / 2 - 18, cy + h / 2 - 40], 18, fill=(245, 248, 252))
    if num:
        text_c(d, (cx, cy - 40), num, font(70), DARK)
        d.ellipse([cx - 45, cy + 80, cx + 45, cy + 170], fill=GREEN)
        # handset icon
        d.arc([cx - 25, cy + 100, cx + 25, cy + 150], 30, 150, fill=WHITE, width=12)


def s1(img, d, t, T, th):
    text_c(d, (540, 330), "Who can they call?", font(72), WHITE)
    grandparent(d, 360, 620, 1.1, female=True)
    grandparent(d, 720, 620, 1.1)
    items = [("Pension problem?", 0.5), ("Feeling lonely?", 1.4)]
    for i, (txt, st) in enumerate(items):
        g = pop(prog(t, st, 0.5))
        if g > 0:
            y = 990 + i * 100
            d.rounded_rectangle([250, y - 42, 830, y + 42], 40, fill=(255, 255, 255, 40))
            text_c(d, (540, y), txt, font(int(52 * g) + 1), th["accent"])


def s2(img, d, t, T, th):
    text_c(d, (540, 330), "Toll-free helpline", font(70), WHITE)
    g = pop(prog(t, 0.2, 0.6))
    if g > 0.35:  # too small to draw the screen before that
        phone(d, 540, 720, 340 * g, 580 * g, "14567" if g > 0.8 else "")
    text_c(d, (540, 1100), "for senior citizens", font(56, "semi"), th["soft"])


def s3(img, d, t, T, th):
    text_c(d, (540, 330), "Elderline", font(84), th["accent"])
    text_c(d, (540, 420), "guides them on", font(52, "semi"), th["soft"])
    rows = ["Pensions", "Govt schemes", "Legal issues", "Health care"]
    for i, r in enumerate(rows):
        g = pop(prog(t, 0.3 + 0.45 * i, 0.45))
        if g <= 0:
            continue
        y = 560 + i * 150
        d.rounded_rectangle([230, y - 55, 850, y + 55], 30, fill=(255, 255, 255, 235))
        d.ellipse([260, y - 30, 320, y + 30], fill=th["accent"])
        d.line([(275, y), (288, y + 14), (308, y - 12)], fill=DARK, width=7)
        text_c(d, (570, y), r, font(int(56 * g) + 1), DARK)


def s4(img, d, t, T, th):
    text_c(d, (540, 330), "It listens too", font(74), WHITE)
    grandparent(d, 300, 640, 1.0, female=True)
    # speech bubble with heart
    g = pop(prog(t, 0.3, 0.5))
    if g > 0:
        d.rounded_rectangle([520, 470, 900, 690], 50, fill=(255, 255, 255))
        d.polygon([(560, 680), (520, 750), (620, 685)], fill=(255, 255, 255))
        hx, hy, hr = 710, 580, 46 * g
        d.ellipse([hx - hr * 1.6, hy - hr, hx, hy + hr * 0.4], fill=(240, 90, 110))
        d.ellipse([hx, hy - hr, hx + hr * 1.6, hy + hr * 0.4], fill=(240, 90, 110))
        d.polygon([(hx - hr * 1.55, hy - hr * 0.1), (hx + hr * 1.55, hy - hr * 0.1), (hx, hy + hr * 1.4)], fill=(240, 90, 110))
    if t > 1.2:
        g2 = pop(prog(t, 1.2, 0.5))
        d.rounded_rectangle([150, 960, 930, 1130], 40, fill=(255, 255, 255, 40), outline=th["accent"], width=5)
        text_c(d, (540, 1010), "Abuse or neglect?", font(int(52 * g2) + 1), th["accent"])
        text_c(d, (540, 1085), "it can arrange help", font(int(50 * g2) + 1), WHITE)


def s5(img, d, t, T, th):
    text_c(d, (540, 330), "Every day", font(80), WHITE)
    # clock face
    cx, cy, r = 540, 720, 230
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 255, 255), outline=th["accent"], width=12)
    for k in range(12):
        a = math.radians(k * 30)
        d.line([(cx + (r - 30) * math.sin(a), cy - (r - 30) * math.cos(a)),
                (cx + (r - 10) * math.sin(a), cy - (r - 10) * math.cos(a))], fill=DARK, width=6)
    sweep = ease(prog(t, 0.2, 1.6))
    ah = math.radians(240 + 360 * sweep)  # hour hand from 8 round to 8
    d.line([(cx, cy), (cx + 120 * math.sin(ah), cy - 120 * math.cos(ah))], fill=DARK, width=14)
    d.line([(cx, cy), (cx, cy - 180)], fill=DARK, width=8)
    d.ellipse([cx - 16, cy - 16, cx + 16, cy + 16], fill=th["accent"])
    text_c(d, (540, 1060), "8 a.m. to 8 p.m.", font(70), th["accent"])


def s6(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.5))
    text_c(d, (540, 340), "One number", font(int(84 * g) + 1), WHITE)
    phone(d, 540, 700, 300, 480, "14567")
    grandparent(d, 210, 800, 0.75, female=True)
    grandparent(d, 870, 800, 0.75)
    if t > 1.0:
        g2 = pop(prog(t, 1.0, 0.5))
        text_c(d, (540, 1110), "No one manages alone", font(int(58 * g2) + 1), th["accent"])


SCENES = [
    dict(say="Who can your grandparents call about a pension problem, or loneliness?", draw=s1),
    dict(say="India has a toll-free helpline for senior citizens: one four five six seven.",
         show="India has a toll-free helpline for senior citizens: 14567.", draw=s2),
    dict(say="Elderline guides them on pensions, schemes, legal issues and health care.", draw=s3),
    dict(say="It listens too, and in cases of abuse or neglect, it can arrange help.", draw=s4),
    dict(say="It's open every day, eight a.m. to eight p.m.",
         show="It's open every day, 8 a.m. to 8 p.m.", draw=s5),
    dict(say="One number, so no grandparent has to manage alone.", draw=s6),
]

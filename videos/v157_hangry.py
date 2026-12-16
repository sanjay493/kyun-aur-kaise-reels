import math
from engine import font, text_c, ease, pop, prog

SERIES = "teen"
TITLE = "Snapping before dinner? You might be hangry"
WHITE, DARK = (255, 255, 255), (35, 25, 45)
SKIN, RED, PLATE = (235, 190, 150), (240, 90, 90), (245, 245, 240)


def face(d, cx, cy, r, mood=0.0, col=SKIN):
    """mood 1 = cross, 0 = neutral, -1 = happy"""
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col)
    ey = cy - r * 0.15
    for sx in (-1, 1):
        d.ellipse([cx + sx * r * 0.35 - r * 0.08, ey - r * 0.08, cx + sx * r * 0.35 + r * 0.08, ey + r * 0.08],
                  fill=DARK)
        if mood > 0.2:  # angry brows
            d.line([(cx + sx * r * 0.18, ey - r * 0.18), (cx + sx * r * 0.52, ey - r * 0.32)], fill=DARK,
                   width=max(3, int(r * 0.07)))
    my = cy + r * 0.4
    if mood > 0.2:
        d.arc([cx - r * 0.3, my - r * 0.05, cx + r * 0.3, my + r * 0.35], 200, 340, fill=DARK, width=max(3, int(r * 0.07)))
    elif mood < -0.2:
        d.arc([cx - r * 0.35, my - r * 0.35, cx + r * 0.35, my + r * 0.1], 20, 160, fill=DARK, width=max(3, int(r * 0.07)))
    else:
        d.line([(cx - r * 0.25, my), (cx + r * 0.25, my)], fill=DARK, width=max(3, int(r * 0.07)))


def clock(d, cx, cy, r, th):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=WHITE)
    d.line([(cx, cy), (cx, cy - r * 0.7)], fill=DARK, width=8)
    d.line([(cx, cy), (cx + r * 0.5, cy + r * 0.2)], fill=DARK, width=8)


def s1(img, d, t, T, th):
    text_c(d, (540, 330), "Just before dinner...", font(66), WHITE)
    clock(d, 880, 480, 80, th)
    g = pop(prog(t, 0.2, 0.5))
    face(d, 340, 760, 150 * g + 1, 1.0)
    face(d, 760, 800, 110 * g + 1, 0.0, (220, 175, 135))
    if t > 0.9:
        g2 = pop(prog(t, 0.9, 0.4))
        d.rounded_rectangle([170, 960, 520, 1080], 30, fill=WHITE)
        text_c(d, (345, 1020), "Leave me alone!", font(int(36 * g2) + 1), DARK)


def s2(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.5))
    text_c(d, (540, 420), "HUNGRY", font(int(90 * g) + 1), WHITE)
    if t > 0.5:
        text_c(d, (540, 540), "+", font(int(80 * pop(prog(t, 0.5, 0.4))) + 1), th["soft"])
    if t > 0.8:
        text_c(d, (540, 660), "ANGRY", font(int(90 * pop(prog(t, 0.8, 0.5))) + 1), RED)
    if t > 1.4:
        k = ease(prog(t, 1.4, 0.5))
        d.line([(300, 750), (300 + 480 * k, 750)], fill=th["accent"], width=8)
        if k > 0.9:
            text_c(d, (540, 880), "= HANGRY", font(int(100 * pop(prog(t, 1.8, 0.5))) + 1), th["accent"])


def s3(img, d, t, T, th):
    text_c(d, (540, 330), "The study", font(72), WHITE)
    # phone
    g = pop(prog(t, 0.2, 0.5))
    d.rounded_rectangle([370, 430, 710, 1020], 40, fill=(30, 30, 40), outline=WHITE, width=6)
    d.rounded_rectangle([395, 470, 685, 980], 20, fill=(245, 240, 250))
    text_c(d, (540, 530), "How hungry?", font(int(36 * g) + 1, "semi"), DARK)
    k = ease(prog(t, 0.6, 1.0))
    d.rounded_rectangle([420, 580, 660, 610], 14, fill=(220, 210, 230))
    d.rounded_rectangle([420, 580, 420 + 240 * k, 610], 14, fill=th["accent"])
    text_c(d, (540, 680), "How do you feel?", font(int(32 * g) + 1, "semi"), DARK)
    for i, m in enumerate((-1, 0, 1)):
        face(d, 450 + i * 90, 770, 34, m)
    for i, (lab, y) in enumerate((("64 adults", 1070), ("5 times a day · 3 weeks", 1140))):
        if t > 1.2 + 0.4 * i:
            text_c(d, (540, y), lab, font(int(46 * pop(prog(t, 1.2 + 0.4 * i, 0.4))) + 1, "semi"), th["soft"])


def s4(img, d, t, T, th):
    text_c(d, (540, 330), "Hungrier meant...", font(70), WHITE)
    rows = [("more irritable", RED, "▲"), ("more angry", RED, "▲"), ("less cheerful", (150, 200, 255), "▼")]
    for i, (lab, col, arr) in enumerate(rows):
        g = pop(prog(t, 0.3 + 0.45 * i, 0.45))
        y = 540 + i * 170
        if g > 0:
            d.rounded_rectangle([170, y - 65, 910, y + 65], 30, fill=(255, 255, 255, 30))
            text_c(d, (270, y), arr, font(int(60 * g) + 1, "sym"), col)
            text_c(d, (600, y), lab, font(int(58 * g) + 1), WHITE)


def s5(img, d, t, T, th):
    text_c(d, (540, 330), "Before an argument", font(66), WHITE)
    g = pop(prog(t, 0.2, 0.5))
    d.rounded_rectangle([180, 440, 900, 620], 40, fill=WHITE)
    text_c(d, (540, 530), "Am I just hungry?", font(int(60 * g) + 1), DARK)
    if t > 1.0:
        g2 = pop(prog(t, 1.0, 0.5))
        # plate with roti
        d.ellipse([360, 720, 720, 900], fill=PLATE)
        d.ellipse([430, 745, 650, 875], fill=(225, 180, 110))
        d.ellipse([480, 780, 520, 810], fill=(190, 140, 80))
        text_c(d, (540, 1000), "eat first, then talk", font(int(56 * g2) + 1), th["accent"])


def s6(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.5))
    m = 1.0 - 2.0 * ease(prog(t, 0.8, 0.6))
    face(d, 540, 700, 190 * g + 1, m)
    text_c(d, (540, 380), "Not them?", font(int(72 * g) + 1), WHITE)
    if t > 0.9:
        text_c(d, (540, 1020), "Maybe an empty stomach", font(int(56 * pop(prog(t, 0.9, 0.5))) + 1),
               th["accent"])


SCENES = [
    dict(say="Snapping at your sibling just before dinner? You might be hangry.", draw=s1),
    dict(say="Hungry plus angry. A study suggests it's real.", draw=s2),
    dict(say="Sixty-four adults logged their hunger and mood on their phones, five times a day, for three weeks.",
         show="64 adults logged their hunger and mood on their phones, 5 times a day, for 3 weeks.", draw=s3),
    dict(say="When they were hungrier, they felt more irritable, angrier, and less cheerful.", draw=s4),
    dict(say="So before an argument, ask: am I just hungry? Eat first, then talk.", draw=s5),
    dict(say="Sometimes the problem isn't them. It's an empty stomach.", draw=s6),
]

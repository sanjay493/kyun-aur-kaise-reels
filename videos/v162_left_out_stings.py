import math
from engine import font, text_c, ease, pop, prog

SERIES = "teen"
TITLE = "Left out? Why it stings"
WHITE, DARK = (255, 255, 255), (35, 25, 45)
SKIN = [(235, 190, 150), (200, 150, 110), (225, 175, 135)]
BALL = (255, 210, 80)
P = [(280, 540), (800, 540), (540, 880)]  # two players on top, "you" at the bottom


def person(d, cx, cy, r, col, mood=0.0, outline=None):
    """mood -1 sad, 0 neutral, 1 happy"""
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col, outline=outline, width=6 if outline else 0)
    for sx in (-1, 1):
        d.ellipse([cx + sx * r * 0.35 - r * 0.09, cy - r * 0.25, cx + sx * r * 0.35 + r * 0.09, cy - r * 0.07],
                  fill=DARK)
    my, w = cy + r * 0.38, max(3, int(r * 0.08))
    if mood > 0.2:
        d.arc([cx - r * 0.35, my - r * 0.35, cx + r * 0.35, my + r * 0.12], 20, 160, fill=DARK, width=w)
    elif mood < -0.2:
        d.arc([cx - r * 0.3, my - r * 0.02, cx + r * 0.3, my + r * 0.38], 200, 340, fill=DARK, width=w)
    else:
        d.line([(cx - r * 0.25, my), (cx + r * 0.25, my)], fill=DARK, width=w)


def ball_pos(seq, t, period=0.7):
    n = int(t / period)
    f = ease((t % period) / period)
    a, b = seq[n % len(seq)], seq[(n + 1) % len(seq)]
    (x1, y1), (x2, y2) = P[a], P[b]
    return x1 + (x2 - x1) * f, y1 + (y2 - y1) * f - 120 * math.sin(math.pi * f)


def game(d, t, th, seq, you_mood=0.0, label=True):
    for i, (x, y) in enumerate(P):
        person(d, x, y, 80, SKIN[i], you_mood if i == 2 else 0.6, outline=th["accent"] if i == 2 else None)
    if label:
        text_c(d, (P[2][0], P[2][1] + 130), "you", font(44, "semi"), th["accent"])
    bx, by = ball_pos(seq, t)
    d.ellipse([bx - 28, by - 28, bx + 28, by + 28], fill=BALL)


def s1(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.5))
    # phone with a group plan the viewer isn't in
    d.rounded_rectangle([300, 330, 780, 1000], 46, fill=(25, 25, 35), outline=WHITE, width=6)
    d.rounded_rectangle([322, 380, 758, 960], 24, fill=(245, 240, 250))
    msgs = [("Movie on Sunday? 🍿", 1), ("Yes!! 4 pm", 0), ("Booked for 3", 1)]
    for i, (m, side) in enumerate(msgs):
        if t > 0.2 + 0.4 * i:
            y = 450 + i * 120
            x0 = 350 if side else 450
            d.rounded_rectangle([x0, y - 40, x0 + 280, y + 40], 24, fill=(220, 210, 240) if side else (200, 235, 210))
            text_c(d, (x0 + 140, y), m.replace(" 🍿", ""), font(30, "semi"), DARK)
    if t > 1.5:
        g2 = pop(prog(t, 1.5, 0.5))
        person(d, 540, 1100, 70 * g2 + 1, SKIN[2], -1)
        text_c(d, (780, 1110), "ouch", font(int(52 * g2) + 1), th["accent"])


def s2(img, d, t, T, th):
    text_c(d, (540, 340), "A simple online game", font(62), WHITE)
    game(d, t, th, [0, 2, 1, 2, 0, 1, 2], you_mood=0.6)


def s3(img, d, t, T, th):
    text_c(d, (540, 340), "Then the passes stop", font(62), WHITE)
    mood = 0.6 - 1.6 * ease(prog(t, 1.0, 1.2))
    game(d, t, th, [0, 1], you_mood=mood)
    if t > 1.6:
        g = pop(prog(t, 1.6, 0.5))
        text_c(d, (540, 1150), "within seconds: left out", font(int(52 * g) + 1, "semi"), th["accent"])


def s4(img, d, t, T, th):
    text_c(d, (540, 340), "Even if they're computers", font(58), WHITE)
    for i in (0, 1):
        x, y = P[i]
        d.rounded_rectangle([x - 90, y - 80, x + 90, y + 60], 20, fill=(180, 190, 210))
        d.rounded_rectangle([x - 70, y - 62, x + 70, y + 40], 12, fill=(40, 60, 90))
        text_c(d, (x, y - 10), "BOT", font(40), (120, 230, 255))
    person(d, P[2][0], P[2][1], 80, SKIN[2], -1, outline=th["accent"])
    bx, by = ball_pos([0, 1], t)
    d.ellipse([bx - 28, by - 28, bx + 28, by + 28], fill=BALL)
    if t > 1.2:
        g = pop(prog(t, 1.2, 0.5))
        text_c(d, (540, 1150), "it still hurts", font(int(56 * g) + 1), th["accent"])


def s5(img, d, t, T, th):
    text_c(d, (540, 340), "Brain scans", font(70), WHITE)
    cx, cy = 540, 700
    d.ellipse([cx - 260, cy - 200, cx + 260, cy + 200], fill=(240, 170, 190))
    for i in range(5):
        d.arc([cx - 220 + i * 70, cy - 150, cx - 120 + i * 70, cy - 40], 180, 360, fill=(210, 130, 155), width=8)
        d.arc([cx - 200 + i * 70, cy + 20, cx - 100 + i * 70, cy + 130], 0, 180, fill=(210, 130, 155), width=8)
    d.line([(cx, cy - 200), (cx, cy + 200)], fill=(210, 130, 155), width=8)
    if t > 0.6:
        k = 0.5 + 0.5 * math.sin((t - 0.6) * 8)
        r = 50 + 25 * k
        d.ellipse([cx - 40 - r, cy - 60 - r, cx - 40 + r, cy - 60 + r], fill=(255, 90, 90))
    if t > 1.0:
        g = pop(prog(t, 1.0, 0.5))
        d.rounded_rectangle([170, 970, 910, 1110], 40, fill=WHITE)
        text_c(d, (540, 1040), "an area linked to pain", font(int(50 * g) + 1, "semi"), DARK)


def s6(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.5))
    text_c(d, (540, 400), "That sting is normal", font(int(70 * g) + 1), WHITE)
    if t > 0.9:
        g2 = pop(prog(t, 0.9, 0.5))
        for i, x in enumerate((360, 540, 720)):
            person(d, x, 700, 85 * g2 + 1, SKIN[i], 1.0, outline=th["accent"] if i == 1 else None)
        d.rounded_rectangle([170, 880, 910, 1040], 40, fill=th["accent"])
        text_c(d, (540, 935), "find the people", font(int(50 * g2) + 1), DARK)
        text_c(d, (540, 995), "who include you", font(int(50 * g2) + 1), DARK)


SCENES = [
    dict(say="Left out of a group plan? If it stings, there's a reason.", draw=s1),
    dict(say="In a simple online game, three players toss a ball.", draw=s2),
    dict(say="Then two stop passing to the third. Within seconds, that player feels left out.", draw=s3),
    dict(say="Even when told the others were only a computer, it still hurt.", draw=s4),
    dict(say="In brain scans, a region linked to pain became more active.", draw=s5),
    dict(say="That sting is normal. Spend time with people who include you.", draw=s6),
]

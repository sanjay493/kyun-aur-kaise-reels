import math
from engine import font, text_c, ease, pop, prog

SERIES = "study"
TITLE = "Woke up from a nap feeling worse?"
WHITE, DARK = (255, 255, 255), (25, 30, 45)
GREEN, RED, FOG = (130, 230, 140), (255, 110, 100), (200, 205, 220)
SKIN, HAIR = (225, 170, 130), (40, 28, 28)

# Sleep-depth curve for the graph: light sleep first, then deeper (illustration, not data).
X0, X1, Y0 = 170, 950, 470          # graph left, right, top (awake line)
DEPTH = 380                          # pixel depth of the deepest level
MINS = 60                            # graph spans 60 minutes


def depth_at(m):
    if m < 8:
        return 0.15 * m / 8
    if m < 20:
        return 0.15 + 0.25 * (m - 8) / 12
    if m < 32:
        return 0.4 + 0.6 * (m - 20) / 12
    return 1.0


def mx(m): return X0 + (X1 - X0) * m / MINS


def graph(d, th, upto=MINS, mark20=False, deep=False):
    d.line([(X0, Y0 - 20), (X0, Y0 + DEPTH + 30)], fill=WHITE, width=5)
    d.line([(X0, Y0 + DEPTH + 30), (X1 + 20, Y0 + DEPTH + 30)], fill=WHITE, width=5)
    text_c(d, (X0 - 15, Y0), "awake", font(30, "semi"), th["soft"], anchor="rm")
    text_c(d, (X0 - 15, Y0 + DEPTH), "deep", font(30, "semi"), th["soft"], anchor="rm")
    for m in (0, 20, 40, 60):
        text_c(d, (mx(m), Y0 + DEPTH + 70), f"{m} min", font(30, "semi"), th["soft"])
    text_c(d, (X1 + 20, Y0 + DEPTH + 115), "simplified picture", font(26, "reg"), th["soft"], anchor="rm")
    if deep:
        d.rectangle([mx(30), Y0 + DEPTH * 0.72, X1, Y0 + DEPTH + 25], fill=(120, 110, 200, 70))
        text_c(d, (mx(46), Y0 + DEPTH * 0.86), "deep sleep", font(36), WHITE)
    pts = [(mx(m), Y0 + DEPTH * depth_at(m)) for m in [i * 0.5 for i in range(int(upto * 2) + 1)]]
    if len(pts) > 1:
        d.line(pts, fill=th["accent"], width=10, joint="curve")
    if mark20:
        x = mx(20)
        for y in range(Y0 - 30, Y0 + DEPTH + 30, 30):
            d.line([(x, y), (x, y + 15)], fill=GREEN, width=5)


def head(d, cx, cy, r, foggy=0.0, eyes="open"):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=SKIN)
    d.chord([cx - r - 5, cy - r - 12, cx + r + 5, cy + r * 0.5], 180, 360, fill=HAIR)
    for ex in (-0.36, 0.36):
        x = cx + ex * r
        if eyes == "half":
            d.chord([x - 16, cy - 6, x + 16, cy + 26], 0, 180, fill=DARK)
        else:
            d.ellipse([x - 13, cy - 6, x + 13, cy + 20], fill=DARK)
    if eyes == "half":
        d.line([(cx - 30, cy + r * 0.55), (cx + 30, cy + r * 0.5)], fill=(120, 40, 50), width=7)
    else:
        d.chord([cx - 34, cy + r * 0.2, cx + 34, cy + r * 0.7], 0, 180, fill=(120, 40, 50))
    if foggy > 0:
        a = int(170 * foggy)
        for i, (dx, dy, rr) in enumerate([(-0.9, -1.1, 0.55), (-0.2, -1.35, 0.65), (0.6, -1.15, 0.55),
                                          (1.05, -0.7, 0.45), (-1.1, -0.6, 0.45)]):
            wob = 6 * math.sin(i * 1.7)
            d.ellipse([cx + (dx - rr) * r + wob, cy + (dy - rr) * r, cx + (dx + rr) * r + wob, cy + (dy + rr) * r],
                      fill=FOG + (a,))


def clock(d, cx, cy, r, t, ring=False):
    sh = 6 * math.sin(t * 40) if ring else 0
    cx += sh
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=WHITE, outline=(200, 205, 220), width=8)
    for a in (-130, -50):
        rad = math.radians(a)
        bx, by = cx + r * 0.95 * math.cos(rad), cy + r * 0.95 * math.sin(rad)
        d.ellipse([bx - r * 0.3, by - r * 0.3, bx + r * 0.3, by + r * 0.3], fill=(230, 90, 90))
    d.line([(cx, cy), (cx, cy - r * 0.6)], fill=DARK, width=8)
    d.line([(cx, cy), (cx + r * 0.45, cy + r * 0.1)], fill=DARK, width=8)


def s1(img, d, t, T, th):
    # bed with a sleepy, foggy student
    d.rounded_rectangle([150, 830, 930, 940], 30, fill=(120, 140, 200))
    d.rounded_rectangle([170, 760, 420, 850], 40, fill=WHITE)
    head(d, 540, 600, 130, foggy=ease(prog(t, 0.6, 0.8)), eyes="half")
    text_c(d, (540, 360), "After a long nap...", font(52), WHITE)
    if t > 1.4:
        g = pop(prog(t, 1.4, 0.4))
        d.rounded_rectangle([250, 1030, 830, 1140], 44, fill=th["accent"])
        text_c(d, (540, 1085), "feeling worse?", font(int(58 * g) + 1), DARK)


def s2(img, d, t, T, th):
    text_c(d, (540, 330), "Sleep comes in stages", font(52), WHITE)
    graph(d, th, upto=MINS * ease(prog(t, 0.2, 2.0)), deep=t > 1.6)
    if t > 1.0:
        text_c(d, (mx(20), Y0 - 60), "~20 min", font(36), GREEN)
        x = mx(20)
        for y in range(Y0 - 30, Y0 + DEPTH + 30, 30):
            d.line([(x, y), (x, y + 15)], fill=GREEN, width=5)


def s3(img, d, t, T, th):
    graph(d, th, deep=True)
    x, y = mx(48), Y0 + DEPTH
    g = pop(prog(t, 0.3, 0.4))
    d.ellipse([x - 26 * g, y - 26 * g, x + 26 * g, y + 26 * g], fill=RED)
    if t > 0.6:
        clock(d, x, Y0 - 40, 60, t, ring=True)
    if t > 1.2:
        head(d, 330, 1080, 80, foggy=ease(prog(t, 1.2, 0.6)), eyes="half")
        text_c(d, (690, 1060), "foggy and slow", font(int(52 * pop(prog(t, 1.2, 0.4))) + 1), FOG)


def s4(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.5))
    d.rounded_rectangle([170, 340, 910, 470], 50, fill=th["accent"])
    text_c(d, (540, 405), "sleep inertia", font(int(72 * g) + 1), DARK)
    head(d, 540, 760, 120, foggy=1 - ease(prog(t, 0.9, 2.0)), eyes="half" if t < 2.2 else "open")
    if t > 1.0:
        text_c(d, (540, 1020), "usually fades in", font(44, "semi"), th["soft"])
        text_c(d, (540, 1100), "30 to 60 minutes", font(int(62 * pop(prog(t, 1.0, 0.4))) + 1), WHITE)


def s5(img, d, t, T, th):
    graph(d, th, upto=20, mark20=True, deep=True)
    x, y = mx(20), Y0 + DEPTH * depth_at(20)
    g = pop(prog(t, 0.2, 0.4))
    d.ellipse([x - 24 * g, y - 24 * g, x + 24 * g, y + 24 * g], fill=GREEN)
    clock(d, x, Y0 - 50, 55, t, ring=t > 0.8)
    if t > 1.2:
        g2 = pop(prog(t, 1.2, 0.4))
        d.rounded_rectangle([200, 1030, 880, 1150], 44, fill=GREEN)
        text_c(d, (540, 1090), "about 20 min + alarm", font(int(52 * g2) + 1), DARK)


def s6(img, d, t, T, th):
    head(d, 540, 560, 140, eyes="open")
    for i in range(6):
        a = math.radians(i * 60 + t * 40)
        r = 210 + 10 * math.sin(t * 5 + i)
        x, y = 540 + r * math.cos(a), 560 + r * math.sin(a)
        d.line([(x - 16, y), (x + 16, y)], fill=th["accent"], width=8)
        d.line([(x, y - 16), (x, y + 16)], fill=th["accent"], width=8)
    if t > 0.5:
        g = pop(prog(t, 0.5, 0.5))
        d.rounded_rectangle([170, 900, 910, 1040], 50, fill=th["accent"])
        text_c(d, (540, 970), "Nap short, wake sharp", font(int(60 * g) + 1), DARK)


SCENES = [
    dict(say="Ever woken up from a long nap feeling worse than before?", draw=s1),
    dict(say="Sleep comes in stages. After about twenty minutes, you can slide into deep sleep.",
         show="Sleep comes in stages. After about 20 minutes, you can slide into deep sleep.", draw=s2),
    dict(say="Wake up in the middle of deep sleep, and your brain feels foggy and slow.", draw=s3),
    dict(say="Scientists call it sleep inertia. It usually fades in thirty to sixty minutes.",
         show="Scientists call it sleep inertia. It usually fades in 30 to 60 minutes.", draw=s4),
    dict(say="So keep a daytime nap to about twenty minutes, and set an alarm.",
         show="So keep a daytime nap to about 20 minutes, and set an alarm.", draw=s5),
    dict(say="Nap short, wake sharp.", draw=s6),
]

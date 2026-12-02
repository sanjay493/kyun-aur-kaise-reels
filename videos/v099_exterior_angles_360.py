import math
from engine import font, text_c, ease, pop, prog, clamp, W

SERIES = "maths"
TITLE = "Why a polygon's exterior angles add up to 360°"
WHITE = (255, 255, 255)
PATH = (110, 215, 255)
WEDGE = [(255, 120, 120), (255, 190, 80), (130, 220, 140), (120, 180, 255), (210, 140, 255)]

# an irregular (convex) five-sided park, walked in this order
P = [(300, 1000), (790, 1030), (880, 700), (560, 500), (220, 690)]
N = len(P)


def heading(i):
    a, b = P[i], P[(i + 1) % N]
    return math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))


H = [heading(i) for i in range(N)]


def turn(i):
    """exterior angle at vertex i+1: from heading i to heading i+1 (PIL angles, clockwise on screen)."""
    h0, h1 = H[i], H[(i + 1) % N]
    dlt = (h1 - h0 + 540) % 360 - 180
    return h0, dlt


def park(d, col=PATH, width=10):
    d.line(P + [P[0]], fill=col, width=width, joint="curve")
    for p in P:
        d.ellipse([p[0] - 12, p[1] - 12, p[0] + 12, p[1] + 12], fill=WHITE)


def wedge(d, cx, cy, i, r=95, alpha=230):
    h0, dlt = turn(i)
    a0, a1 = (h0, h0 + dlt) if dlt > 0 else (h0 + dlt, h0)
    c = WEDGE[i]
    d.pieslice([cx - r, cy - r, cx + r, cy + r], a0, a1, fill=c + (alpha,), outline=WHITE, width=3)


def ext_line(d, i, k=1.0):
    """dashed extension of side i beyond its end vertex."""
    a, b = P[i], P[(i + 1) % N]
    h = math.radians(H[i])
    L = 140 * k
    for s in range(0, int(L), 24):
        x0, y0 = b[0] + math.cos(h) * s, b[1] + math.sin(h) * s
        x1, y1 = b[0] + math.cos(h) * min(s + 12, L), b[1] + math.sin(h) * min(s + 12, L)
        d.line([(x0, y0), (x1, y1)], fill=WHITE, width=5)


def walker(d, x, y, hdg, col):
    d.ellipse([x - 26, y - 26, x + 26, y + 26], fill=col, outline=WHITE, width=4)
    h = math.radians(hdg)
    tip = (x + math.cos(h) * 62, y + math.sin(h) * 62)
    l = (x + math.cos(h + 2.5) * 30, y + math.sin(h + 2.5) * 30)
    r = (x + math.cos(h - 2.5) * 30, y + math.sin(h - 2.5) * 30)
    d.polygon([tip, l, r], fill=col)


def s1(img, d, t, T, th):
    text_c(d, (540, 330), "Walk around the park", font(64, "bold"), WHITE)
    park(d)
    # walker goes round once
    k = ease(prog(t, 0.2, 3.0))
    lens = [math.dist(P[i], P[(i + 1) % N]) for i in range(N)]
    s = k * sum(lens)
    i = 0
    while i < N - 1 and s > lens[i]:
        s -= lens[i]; i += 1
    a, b = P[i], P[(i + 1) % N]
    f = clamp(s / lens[i])
    walker(d, a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f, H[i], th["accent"])
    if t > 1.6:
        g = pop(prog(t, 1.6, 0.5))
        text_c(d, (540, 1150), "How much did you turn?", font(int(58 * g) + 1, "bold"), th["accent"])


def s2(img, d, t, T, th):
    text_c(d, (540, 330), "Each turn = an exterior angle", font(54, "bold"), WHITE)
    park(d)
    for j in range(N):
        st = 0.2 + j * 0.35
        if t > st:
            k = ease(prog(t, st, 0.35))
            ext_line(d, j, k)
            v = P[(j + 1) % N]
            wedge(d, v[0], v[1], j, r=int(95 * k) + 1)
    if t > 2.2:
        g = pop(prog(t, 2.2, 0.4))
        text_c(d, (540, 1160), "5 corners, 5 turns", font(int(52 * g) + 1, "bold"), th["accent"])


def s3(img, d, t, T, th):
    text_c(d, (540, 330), "Put all the turns together", font(56, "bold"), WHITE)
    cx, cy = 540, 770
    k = ease(prog(t, 0.2, 1.4))
    for j in range(N):
        v = P[(j + 1) % N]
        x, y = v[0] + (cx - v[0]) * k, v[1] + (cy - v[1]) * k
        wedge(d, x, y, j, r=int(95 + 165 * k))
    if t > 1.7:
        g = pop(prog(t, 1.7, 0.5))
        d.ellipse([cx - 262, cy - 262, cx + 262, cy + 262], outline=WHITE, width=6)
        text_c(d, (540, 1120), "one full turn = 360°", font(int(66 * g) + 1, "bold"), th["accent"])


def regular(d, cx, cy, n, r, rot, col):
    pts = [(cx + r * math.cos(rot + 2 * math.pi * m / n), cy + r * math.sin(rot + 2 * math.pi * m / n)) for m in range(n)]
    d.polygon(pts, outline=col, width=8)
    return pts


def s4(img, d, t, T, th):
    text_c(d, (540, 330), "Check it", font(66, "bold"), WHITE)
    regular(d, 290, 680, 4, 170, math.pi / 4, PATH)
    if t > 0.3:
        g = pop(prog(t, 0.3, 0.5))
        text_c(d, (290, 680), "90°", font(int(60 * g) + 1, "bold"), WHITE)
        text_c(d, (290, 930), "4 × 90°", font(int(58 * g) + 1, "bold"), th["accent"])
    regular(d, 790, 680, 6, 175, 0, PATH)
    if t > 1.2:
        g = pop(prog(t, 1.2, 0.5))
        text_c(d, (790, 680), "60°", font(int(60 * g) + 1, "bold"), WHITE)
        text_c(d, (790, 930), "6 × 60°", font(int(58 * g) + 1, "bold"), th["accent"])
    if t > 2.0:
        g = pop(prog(t, 2.0, 0.5))
        text_c(d, (540, 1100), "both = 360°", font(int(74 * g) + 1, "bold"), WHITE)


def s5(img, d, t, T, th):
    d.rounded_rectangle([90, 400, W - 90, 1100], 50, fill=(255, 255, 255, 30), outline=th["accent"], width=6)
    g = pop(prog(t, 0.1, 0.5))
    text_c(d, (540, 540), "Any polygon", font(int(80 * g) + 1, "bold"), WHITE)
    text_c(d, (540, 640), "exterior angles add up to", font(int(52 * g) + 1, "semi"), th["soft"])
    if t > 0.7:
        g2 = pop(prog(t, 0.7, 0.5))
        text_c(d, (540, 830), "360°", font(int(170 * g2) + 1, "bold"), th["accent"])
        text_c(d, (540, 1000), "one full turn", font(int(52 * g2) + 1, "semi"), WHITE)


SCENES = [
    dict(say="Walk around a park with straight sides. Back at the start, how much did you turn?", draw=s1),
    dict(say="At each corner you turn: that's the exterior angle.", draw=s2),
    dict(say="Back at the start, you face the same way: one full turn, three hundred sixty degrees.",
         show="Back at the start, you face the same way: one full turn, 360°.", draw=s3),
    dict(say="Square: four turns of ninety. Regular hexagon: six turns of sixty. Both make three hundred sixty.",
         show="Square: 4 turns of 90°. Regular hexagon: 6 turns of 60°. Both make 360°.", draw=s4),
    dict(say="Any number of sides: the turns always add up to three hundred sixty.",
         show="Any number of sides: the turns always add up to 360°.", draw=s5),
]

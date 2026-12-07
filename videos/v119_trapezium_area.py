import math
from engine import font, text_c, ease, pop, prog, clamp, W

SERIES = "maths"
TITLE = "Why a trapezium's area is ½ (a + b) × h"
WHITE = (255, 255, 255)
FILL, COPY = (110, 200, 255), (255, 150, 120)

# trapezium: bottom b = 420 px, top a = 240 px, height h = 300 px, top-left offset 60 px
X0, Y0, Y1 = 180, 470, 770
A, B, OFF = 240, 420, 60
TRAP = [(X0, Y1), (X0 + B, Y1), (X0 + OFF + A, Y0), (X0 + OFF, Y0)]
C = (sum(p[0] for p in TRAP) / 4, sum(p[1] for p in TRAP) / 4)  # vertex average: rotation centre
M = (X0 + (B + OFF + A) / 2, (Y0 + Y1) / 2)  # midpoint of the right slanted side
DROP = (0, 380)  # where the copy first appears (below the original)
FINAL = (2 * (M[0] - C[0]), 2 * (M[1] - C[1]))  # shift that puts the turned copy beside the original


def copy_pts(ang, shift):
    ca, sa = math.cos(ang), math.sin(ang)
    out = []
    for x, y in TRAP:
        dx, dy = x - C[0], y - C[1]
        out.append((C[0] + dx * ca - dy * sa + shift[0], C[1] + dx * sa + dy * ca + shift[1]))
    return out


def trap(d, pts=TRAP, fill=FILL):
    d.polygon(pts, fill=fill)
    d.polygon(pts, outline=WHITE, width=5)


def labels(d, th, h=True):
    f = font(52, "bold")
    text_c(d, (X0 + OFF + A / 2, Y0 - 45), "a", f, th["accent"])
    text_c(d, (X0 + B / 2, Y1 + 45), "b", f, th["accent"])
    if h:
        x = X0 + OFF + 30
        for y in range(Y0, Y1, 26):
            d.line([(x, y), (x, min(y + 14, Y1))], fill=WHITE, width=4)
        text_c(d, (x + 35, (Y0 + Y1) / 2), "h", f, th["accent"])


def s1(img, d, t, T, th):
    text_c(d, (540, 340), "Area of a trapezium", font(66, "bold"), WHITE)
    trap(d)
    labels(d, th)
    if t > 0.8:
        g = pop(prog(t, 0.8, 0.5))
        text_c(d, (540, 960), "½ (a + b) × h", font(int(96 * g) + 1, "bold"), th["accent"])
    if t > 1.6:
        g = pop(prog(t, 1.6, 0.4))
        text_c(d, (540, 1100), "but WHY?", font(int(70 * g) + 1, "bold"), WHITE)


def s2(img, d, t, T, th):
    text_c(d, (540, 340), "A trapezium", font(66, "bold"), WHITE)
    trap(d)
    if t > 0.3:
        labels(d, th, h=t > 1.2)
    if t > 0.8:
        g = pop(prog(t, 0.8, 0.5))
        text_c(d, (540, 960), "a and b are parallel", font(int(58 * g) + 1, "bold"), WHITE)


def s3(img, d, t, T, th):
    text_c(d, (540, 340), "Copy it, turn it over", font(64, "bold"), WHITE)
    trap(d)
    labels(d, th, h=False)
    k = ease(prog(t, 0.6, 1.2))
    trap(d, copy_pts(math.pi * k, DROP), COPY)


def s4(img, d, t, T, th):
    text_c(d, (540, 340), "Slide it alongside", font(66, "bold"), WHITE)
    trap(d)
    k = ease(prog(t, 0.2, 1.2))
    sh = (DROP[0] + (FINAL[0] - DROP[0]) * k, DROP[1] + (FINAL[1] - DROP[1]) * k)
    trap(d, copy_pts(math.pi, sh), COPY)
    if k >= 1:
        par = [(X0, Y1), (X0 + A + B, Y1), (X0 + A + B + OFF, Y0), (X0 + OFF, Y0)]
        d.polygon(par, outline=th["accent"], width=8)
        g = pop(prog(t, 1.5, 0.5))
        text_c(d, (540, 1000), "a parallelogram!", font(int(70 * g) + 1, "bold"), th["accent"])


def whole(d, th):
    trap(d)
    trap(d, copy_pts(math.pi, FINAL), COPY)
    f = font(50, "bold")
    text_c(d, (X0 + B / 2, Y1 + 45), "b", f, WHITE)
    text_c(d, (X0 + B + A / 2, Y1 + 45), "a", f, WHITE)


def s5(img, d, t, T, th):
    text_c(d, (540, 340), "Base and height", font(66, "bold"), WHITE)
    whole(d, th)
    if t > 0.5:
        g = ease(prog(t, 0.5, 0.6))
        y = Y1 + 100
        d.line([(X0, y), (X0 + (A + B) * g, y)], fill=th["accent"], width=6)
        text_c(d, (X0 + (A + B) / 2, y + 55), "a + b", font(56, "bold"), th["accent"])
    if t > 1.3:
        x = X0 + A + B + OFF + 40
        d.line([(x, Y0), (x, Y1)], fill=th["accent"], width=6)
        text_c(d, (x + 45, (Y0 + Y1) / 2), "h", font(56, "bold"), th["accent"])


def s6(img, d, t, T, th):
    text_c(d, (540, 340), "Area", font(66, "bold"), WHITE)
    whole(d, th)
    g = pop(prog(t, 0.2, 0.5))
    text_c(d, (540, 930), "both = (a + b) × h", font(int(66 * g) + 1, "bold"), WHITE)
    if t > 1.3:
        g2 = pop(prog(t, 1.3, 0.5))
        text_c(d, (540, 1070), "one = ½ (a + b) × h", font(int(72 * g2) + 1, "bold"), th["accent"])


def s7(img, d, t, T, th):
    d.rounded_rectangle([90, 420, W - 90, 1150], 50, fill=(255, 255, 255, 30), outline=th["accent"], width=6)
    g = pop(prog(t, 0.1, 0.5))
    text_c(d, (540, 560), "2 trapeziums", font(int(76 * g) + 1, "bold"), WHITE)
    text_c(d, (540, 660), "= 1 parallelogram", font(int(66 * g) + 1, "bold"), WHITE)
    if t > 1.0:
        g2 = pop(prog(t, 1.0, 0.5))
        text_c(d, (540, 850), "so take half", font(int(70 * g2) + 1, "bold"), th["accent"])
        text_c(d, (540, 980), "½ (a + b) × h", font(int(90 * g2) + 1, "bold"), th["accent"])


SCENES = [
    dict(say="Why is a trapezium's area half of a plus b, times h?",
         show="Why is a trapezium's area half of (a + b) × h?", draw=s1),
    dict(say="A trapezium: parallel sides a and b, height h.", draw=s2),
    dict(say="Make a copy and turn it upside down.", draw=s3),
    dict(say="Slide it alongside. Together, a parallelogram!", draw=s4),
    dict(say="Base: a plus b. Height: still h.", show="Base: a + b. Height: still h.", draw=s5),
    dict(say="Area: a plus b, times h. One trapezium is half of that.",
         show="Area: (a + b) × h. One trapezium is half of that.", draw=s6),
    dict(say="Two trapeziums make one parallelogram. So take half.", draw=s7),
]

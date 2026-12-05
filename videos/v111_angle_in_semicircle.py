import math
from engine import font, text_c, ease, pop, prog, clamp, W

SERIES = "maths"
TITLE = "Why the angle in a semicircle is always 90°"
WHITE, DARK = (255, 255, 255), (20, 30, 40)
CIRC, DIAM = (150, 190, 255), (255, 255, 255)
CA, CB = (255, 120, 150), (110, 220, 200)

CX, CY, R = 540, 760, 320
A = (CX - R, CY)
B = (CX + R, CY)


def on_circle(deg):
    a = math.radians(deg)
    return (CX + R * math.cos(a), CY - R * math.sin(a))


def right_mark(d, c, p, q, col, size=40):
    ux, uy = p[0] - c[0], p[1] - c[1]
    vx, vy = q[0] - c[0], q[1] - c[1]
    lu, lv = math.hypot(ux, uy), math.hypot(vx, vy)
    ux, uy, vx, vy = ux / lu * size, uy / lu * size, vx / lu * size, vy / lu * size
    pts = [(c[0] + ux, c[1] + uy), (c[0] + ux + vx, c[1] + uy + vy), (c[0] + vx, c[1] + vy)]
    d.line(pts, fill=col, width=6)


def base(d, th, k=1.0, dlabel=True):
    d.arc([CX - R, CY - R, CX + R, CY + R], 180, 360, fill=CIRC, width=8)
    d.arc([CX - R, CY - R, CX + R, CY + R], 0, 180, fill=(150, 190, 255, 90), width=5)
    d.line([A, B], fill=DIAM, width=8)
    for p, lab, dx in ((A, "A", -45), (B, "B", 45)):
        d.ellipse([p[0] - 12, p[1] - 12, p[0] + 12, p[1] + 12], fill=WHITE)
        text_c(d, (p[0] + dx, p[1] + 10), lab, font(46, "bold"), WHITE)
    if dlabel:
        text_c(d, (CX, CY + 50), "diameter", font(38, "semi"), th["soft"])


def triangle(d, th, deg, mark=True, label=True):
    C = on_circle(deg)
    d.line([A, C, B], fill=th["accent"], width=8, joint="curve")
    d.ellipse([C[0] - 14, C[1] - 14, C[0] + 14, C[1] + 14], fill=th["accent"])
    if label:
        text_c(d, (C[0] + 0.15 * (C[0] - CX), C[1] - 50), "C", font(46, "bold"), th["accent"])
    if mark:
        right_mark(d, C, A, B, WHITE)
    return C


def s1(img, d, t, T, th):
    text_c(d, (540, 320), "Any point on the circle", font(60, "bold"), WHITE)
    base(d, th)
    k = ease(prog(t, 0.3, 0.8))
    if k > 0:
        triangle(d, th, 180 - 115 * k + 0.001, mark=t > 1.3)
    if t > 1.3:
        g = pop(prog(t, 1.3, 0.5))
        text_c(d, (540, 1150), "always 90°", font(int(84 * g) + 1, "bold"), th["accent"])


def s2(img, d, t, T, th):
    text_c(d, (540, 320), "Move it anywhere...", font(62, "bold"), WHITE)
    base(d, th)
    deg = 90 + 65 * math.sin(t * 1.3)
    triangle(d, th, deg)
    if t < 1.6:
        text_c(d, (540, 1150), "still 90°", font(84, "bold"), th["accent"])
    else:
        g = pop(prog(t, 1.6, 0.5))
        text_c(d, (540, 1150), "still 90°. Why?", font(int(78 * g) + 1, "bold"), th["accent"])


O = (CX, CY)


def s3(img, d, t, T, th):
    text_c(d, (540, 320), "Join C to the centre O", font(60, "bold"), WHITE)
    base(d, th, dlabel=False)
    C = triangle(d, th, 120, mark=False)
    k = ease(prog(t, 0.2, 0.7))
    end = (O[0] + (C[0] - O[0]) * k, O[1] + (C[1] - O[1]) * k)
    d.line([O, end], fill=WHITE, width=6)
    d.ellipse([O[0] - 11, O[1] - 11, O[0] + 11, O[1] + 11], fill=WHITE)
    text_c(d, (O[0] + 5, O[1] + 100), "O", font(46, "bold"), WHITE)
    if t > 1.0:
        g = pop(prog(t, 1.0, 0.5))
        f = font(int(40 * g) + 1, "bold")
        text_c(d, ((A[0] + O[0]) / 2, O[1] - 30), "r", f, th["accent"])
        text_c(d, ((B[0] + O[0]) / 2, O[1] - 30), "r", f, th["accent"])
        text_c(d, ((C[0] + O[0]) / 2 + 30, (C[1] + O[1]) / 2 + 10), "r", f, th["accent"])
        text_c(d, (540, 1150), "OA = OB = OC", font(int(70 * g) + 1, "bold"), th["accent"])


def bis(c, p, q, dist):
    u = (p[0] - c[0], p[1] - c[1]); v = (q[0] - c[0], q[1] - c[1])
    lu, lv = math.hypot(*u), math.hypot(*v)
    w = (u[0] / lu + v[0] / lv, u[1] / lu + v[1] / lv)
    lw = math.hypot(*w)
    return (c[0] + w[0] / lw * dist, c[1] + w[1] / lw * dist)


def s4(img, d, t, T, th):
    text_c(d, (540, 320), "Two isosceles triangles", font(58, "bold"), WHITE)
    C = on_circle(120)
    g = ease(prog(t, 0.1, 0.5))
    d.polygon([A, O, C], fill=CA + (int(90 * g),))
    d.polygon([O, B, C], fill=CB + (int(90 * g),))
    base(d, th, dlabel=False)
    triangle(d, th, 120, mark=False, label=False)
    d.line([O, C], fill=WHITE, width=6)
    if t > 0.6:
        g2 = pop(prog(t, 0.6, 0.5))
        f = font(int(52 * g2) + 1, "bold")
        text_c(d, (A[0] + 85, A[1] - 28), "a", f, CA)
        text_c(d, bis(C, A, O, 95), "a", f, CA)
        text_c(d, (B[0] - 85, B[1] - 28), "b", f, CB)
        text_c(d, bis(C, O, B, 125), "b", f, CB)
    if t > 1.3:
        g3 = pop(prog(t, 1.3, 0.5))
        text_c(d, (540, 1150), "equal sides, equal angles", font(int(54 * g3) + 1, "bold"), th["accent"])


def s5(img, d, t, T, th):
    text_c(d, (540, 320), "Angles of triangle ABC", font(58, "bold"), WHITE)
    lines = [("a + b + (a + b) = 180°", WHITE, 0.2),
             ("2a + 2b = 180°", WHITE, 0.9),
             ("a + b = 90°", th["accent"], 1.6)]
    for i, (s, col, st) in enumerate(lines):
        if t > st:
            g = pop(prog(t, st, 0.5))
            text_c(d, (540, 560 + i * 190), s, font(int((86 if i == 2 else 66) * g) + 1, "bold"), col)
    if t > 2.2:
        g = pop(prog(t, 2.2, 0.5))
        d.rounded_rectangle([200, 1040, 880, 1150], 30, fill=(255, 255, 255, 35), outline=th["accent"], width=4)
        text_c(d, (540, 1095), "angle C = a + b = 90°", font(int(50 * g) + 1, "bold"), WHITE)


def s6(img, d, t, T, th):
    d.rounded_rectangle([90, 400, W - 90, 1120], 50, fill=(255, 255, 255, 30), outline=th["accent"], width=6)
    g = pop(prog(t, 0.1, 0.5))
    text_c(d, (540, 520), "Angle in a semicircle", font(int(62 * g) + 1, "bold"), WHITE)
    text_c(d, (540, 610), "= 90°", font(int(90 * g) + 1, "bold"), th["accent"])
    # small diagram
    cx, cy, r = 540, 960, 190
    d.arc([cx - r, cy - r, cx + r, cy + r], 180, 360, fill=CIRC, width=6)
    a, b = (cx - r, cy), (cx + r, cy)
    ang = math.radians(90 + 50 * math.sin(t * 1.5))
    c = (cx + r * math.cos(ang), cy - r * math.sin(ang))
    d.line([a, b], fill=WHITE, width=6)
    d.line([a, c, b], fill=th["accent"], width=6, joint="curve")
    right_mark(d, c, a, b, WHITE, 28)


SCENES = [
    dict(say="Join any point on a circle to both ends of a diameter: the angle is always ninety degrees.",
         show="Join any point on a circle to both ends of a diameter: the angle is always 90°.", draw=s1),
    dict(say="Move the point. Still ninety. Why?", show="Move the point. Still 90°. Why?", draw=s2),
    dict(say="Join it to the centre: three equal radii.", draw=s3),
    dict(say="That makes two isosceles triangles: angles a, a and b, b.", draw=s4),
    dict(say="So two a plus two b is one hundred eighty, and a plus b is ninety.",
         show="So 2a + 2b = 180°, and a + b = 90°.", draw=s5),
    dict(say="An angle in a semicircle is always a right angle.", draw=s6),
]

import math
from engine import font, text_c, ease, pop, prog, clamp, W

SERIES = "maths"
TITLE = "Area of a rhombus: why half of d1 × d2?"
WHITE, DARK = (255, 255, 255), (20, 30, 40)
KITE = (255, 110, 90)
KITE2 = (255, 170, 60)
BOX = (120, 200, 255)
CX, CY = 540, 720
HW, HH = 240, 320   # half diagonals (horizontal, vertical) in px


def pts(cx=CX, cy=CY, s=1.0):
    return [(cx, cy - HH * s), (cx + HW * s, cy), (cx, cy + HH * s), (cx - HW * s, cy)]


def rhombus(d, s=1.0, fill=KITE, cx=CX, cy=CY):
    d.polygon(pts(cx, cy, s), fill=fill, outline=WHITE, width=5)


def diagonals(d, k=1.0, col=WHITE):
    d.line([(CX - HW * k, CY), (CX + HW * k, CY)], fill=col, width=5)
    d.line([(CX, CY - HH * k), (CX, CY + HH * k)], fill=col, width=5)


def box(d, k=1.0):
    k = clamp(k)
    if k <= 0:
        return
    x0, y0, x1, y1 = CX - HW, CY - HH, CX + HW, CY + HH
    d.rectangle([x0, y0, x1, y1], outline=BOX, width=6)


def s1(img, d, t, T, th):
    text_c(d, (540, 320), "How much paper?", font(66, "bold"), WHITE)
    g = pop(prog(t, 0.1, 0.6))
    sway = 10 * math.sin(t * 2.5)
    rhombus(d, 0.85 * g + 0.01, cx=CX + sway, cy=CY - 20)
    # kite tail and string
    if g > 0.5:
        x, y = CX + sway, CY - 20 + HH * 0.85
        d.line([(x, y), (x - 30, y + 90), (x + 10, y + 160)], fill=KITE2, width=6)
        d.line([(CX + sway + HW * 0.85, CY - 20), (980, 1180)], fill=(230, 230, 230), width=2)
    if t > 1.3:
        g2 = pop(prog(t, 1.3, 0.5))
        text_c(d, (540, 1150), "measure 2 lines only", font(int(54 * g2) + 1, "bold"), th["accent"])


def s2(img, d, t, T, th):
    text_c(d, (540, 300), "Diagonals = sides of a box", font(56, "bold"), WHITE)
    rhombus(d)
    diagonals(d, ease(prog(t, 0.1, 0.8)), th["accent"])
    if t > 1.0:
        box(d, prog(t, 1.0, 0.4))
        g = pop(prog(t, 1.2, 0.5))
        text_c(d, (540, 1085), "d1", font(int(56 * g) + 1, "bold"), BOX)
        text_c(d, (CX + HW + 70, CY), "d2", font(int(56 * g) + 1, "bold"), BOX)
        d.line([(CX - HW, 1050), (CX + HW, 1050)], fill=BOX, width=4)
        d.line([(CX + HW + 30, CY - HH), (CX + HW + 30, CY + HH)], fill=BOX, width=4)


def s3(img, d, t, T, th):
    text_c(d, (540, 300), "4 right triangles inside", font(58, "bold"), WHITE)
    box(d)
    P = pts()
    cols = [KITE, (255, 140, 110), KITE, (255, 140, 110)]
    n = int(1 + 3 * ease(prog(t, 0.1, 1.2)))
    for i in range(n):
        a, b = P[i], P[(i + 1) % 4]
        d.polygon([a, b, (CX, CY)], fill=cols[i], outline=WHITE, width=4)
    d.rectangle([CX, CY - 28, CX + 28, CY], outline=WHITE, width=3)
    text_c(d, (540, 1140), "inside = rhombus", font(48, "semi"), th["soft"])


def s4(img, d, t, T, th):
    text_c(d, (540, 300), "4 matching triangles outside", font(52, "bold"), WHITE)
    box(d)
    P = pts()
    corners = [(CX + HW, CY - HH), (CX + HW, CY + HH), (CX - HW, CY + HH), (CX - HW, CY - HH)]
    rhombus(d)
    diagonals(d)
    n = int(1 + 3 * ease(prog(t, 0.1, 1.2)))
    for i in range(n):
        a, b = P[i], P[(i + 1) % 4]
        d.polygon([a, corners[i], b], fill=(120, 200, 255, 140), outline=WHITE, width=4)
    if t > 1.5:
        g = pop(prog(t, 1.5, 0.5))
        text_c(d, (540, 1140), "inside = outside", font(int(56 * g) + 1, "bold"), th["accent"])


def s5(img, d, t, T, th):
    text_c(d, (540, 300), "Rhombus = half the box", font(58, "bold"), WHITE)
    d.rectangle([CX - HW * 0.8, 400, CX + HW * 0.8, 400 + 2 * HH * 0.8], fill=(120, 200, 255, 90), outline=BOX, width=6)
    rhombus(d, 0.8, cx=CX, cy=400 + HH * 0.8)
    g = pop(prog(t, 0.3, 0.6))
    if g > 0.05:
        d.rounded_rectangle([170, 980, 910, 1150], 30, fill=(255, 255, 255, 40))
    text_c(d, (540, 1065), "Area = ½ × d1 × d2", font(int(74 * g) + 1, "sym"), th["accent"])


def s6(img, d, t, T, th):
    text_c(d, (540, 310), "Patang diagonals:", font(60, "bold"), WHITE)
    text_c(d, (540, 400), "30 cm and 40 cm", font(60, "bold"), th["soft"])
    rhombus(d, 0.55, cx=540, cy=640)
    if t > 0.5:
        g = pop(prog(t, 0.5, 0.5))
        text_c(d, (540, 900), "½ × 30 × 40", font(int(64 * g) + 1, "sym"), WHITE)
    if t > 1.2:
        g2 = pop(prog(t, 1.2, 0.5))
        text_c(d, (540, 1020), "= 600 cm²", font(int(84 * g2) + 1, "sym"), th["accent"])
    if t > 2.0:
        g3 = pop(prog(t, 2.0, 0.5))
        text_c(d, (540, 1150), "A rhombus is half its box", font(int(50 * g3) + 1, "bold"), WHITE)


SCENES = [
    dict(say="How much paper does a diamond-shaped patang need? Measure two lines.", draw=s1),
    dict(say="Its diagonals. Draw a box around the kite with them as sides.", draw=s2),
    dict(say="The diagonals cut the rhombus into four right triangles.", draw=s3),
    dict(say="The corners hold four matching triangles. Inside equals outside.", draw=s4),
    dict(say="So the rhombus is half the box. Area equals half of d one times d two.",
         show="So the rhombus is half the box. Area = ½ × d1 × d2.", draw=s5),
    dict(say="Diagonals of thirty and forty centimetres? Six hundred square centimetres. Half its box.",
         show="Diagonals of 30 cm and 40 cm? 600 cm². Half its box.", draw=s6),
]

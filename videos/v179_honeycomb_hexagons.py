import math
from engine import font, text_c, ease, pop, prog

SERIES = "maths"
TITLE = "Why honeycomb cells are hexagons"
WHITE, DARK = (255, 255, 255), (25, 30, 45)
HONEY, WAX, RED = (255, 190, 40), (250, 225, 150), (255, 110, 90)
TRI, SQ, HEX = (110, 215, 255), (255, 140, 180), (255, 205, 60)


def tag(d, y, s, col, g=1.0, size=50, x=540):
    f = font(int(size * g) + 1)
    tw = d.textlength(s, font=f)
    d.rounded_rectangle([x - tw / 2 - 40, y - 50, x + tw / 2 + 40, y + 50], 40, fill=col)
    text_c(d, (x, y), s, f, DARK)


def hex_pts(cx, cy, r, rot=0.0):
    return [(cx + r * math.cos(math.radians(60 * i + 30 + rot)), cy + r * math.sin(math.radians(60 * i + 30 + rot)))
            for i in range(6)]


def hex_grid(d, cx, cy, r, rows, cols, k=1.0, fill=HONEY, outline=WAX, width=8):
    w = math.sqrt(3) * r
    n = 0
    for j in range(rows):
        for i in range(cols):
            x = cx + (i - (cols - 1) / 2) * w + (w / 2 if j % 2 else 0) - w / 4
            y = cy + (j - (rows - 1) / 2) * r * 1.5
            n += 1
            g = ease(prog(k * rows * cols, n - 1, 1.5))
            if g > 0:
                d.polygon(hex_pts(x, y, r * g * 0.98), fill=fill, outline=outline, width=width)


def bee(d, x, y, t, s=1.0):
    flap = 0.6 + 0.4 * math.sin(t * 40)
    d.ellipse([x - 30 * s, y - 50 * s * flap, x + 10 * s, y - 5 * s], fill=(235, 245, 255, 200))
    d.ellipse([x - 5 * s, y - 45 * s * flap, x + 35 * s, y - 5 * s], fill=(235, 245, 255, 200))
    d.ellipse([x - 45 * s, y - 25 * s, x + 45 * s, y + 25 * s], fill=(255, 200, 40))
    for k in (-15, 10):
        d.rectangle([x + k * s, y - 24 * s, x + (k + 10) * s, y + 24 * s], fill=(40, 30, 20))
    d.ellipse([x + 32 * s, y - 18 * s, x + 66 * s, y + 18 * s], fill=(40, 30, 20))


def s1(img, d, t, T, th):
    hex_grid(d, 540, 760, 80, 5, 5, prog(t, 0.0, 2.0))
    bx = 300 + 480 * ((t * 0.25) % 1)
    bee(d, bx, 340 + 20 * math.sin(t * 3), t, 1.3)
    if t > 1.2:
        tag(d, 1140, "6 sides. Why?", th["accent"], pop(prog(t, 1.2, 0.4)), 56)


def s2(img, d, t, T, th):
    r = 110
    g = pop(prog(t, 0.1, 0.5))
    for j in range(3):
        for i in range(4):
            x, y = 540 + (i - 1.5) * 2 * r, 520 + j * 2 * r
            if r * g > 12:
                d.ellipse([x - r * g + 4, y - r * g + 4, x + r * g - 4, y + r * g - 4], fill=WAX, outline=HONEY,
                          width=6)
    if t > 0.9:
        k = pop(prog(t, 0.9, 0.4))
        for j in range(2):
            for i in range(3):
                x, y = 540 + (i - 1) * 2 * r, 520 + r + j * 2 * r
                q = 22 * k
                d.polygon([(x, y - q * 1.6), (x + q * 1.6, y), (x, y + q * 1.6), (x - q * 1.6, y)], fill=RED)
        tag(d, 1120, "gaps = wasted space", RED, k, 50)


def tri_tiles(d, cx, cy, s, k):
    h = s * math.sqrt(3) / 2
    n = 0
    for j in range(2):
        for i in range(5):
            x0 = cx - 1.5 * s + i * s / 2
            y0 = cy - h + j * h
            up = (i + j) % 2 == 0
            n += 1
            if prog(k * 10, n - 1, 1) <= 0:
                continue
            if up:
                pts = [(x0, y0 + h), (x0 + s / 2, y0), (x0 + s, y0 + h)]
            else:
                pts = [(x0, y0), (x0 + s, y0), (x0 + s / 2, y0 + h)]
            d.polygon(pts, fill=TRI, outline=DARK, width=4)


def s3(img, d, t, T, th):
    text_c(d, (540, 330), "fit with NO gaps", font(56), WHITE)
    tri_tiles(d, 260, 560, 110, prog(t, 0.3, 0.9))
    text_c(d, (260, 760), "triangles", font(40, "semi"), TRI)
    if t > 1.2:
        k = prog(t, 1.2, 0.6)
        for j in range(2):
            for i in range(2):
                if ease(prog(k * 4, j * 2 + i, 1)) > 0:
                    x, y = 450 + i * 90, 470 + j * 90
                    d.rectangle([x, y, x + 90, y + 90], fill=SQ, outline=DARK, width=4)
        text_c(d, (540, 760), "squares", font(40, "semi"), SQ)
    if t > 2.2:
        hex_grid(d, 850, 555, 62, 3, 2, prog(t, 2.2, 0.8), fill=HEX, outline=DARK, width=4)
        text_c(d, (850, 760), "hexagons", font(40, "semi"), HEX)
    if t > 3.0:
        tag(d, 1020, "only these 3 regular shapes", WHITE, pop(prog(t, 3.0, 0.4)), 46)


def s4(img, d, t, T, th):
    text_c(d, (540, 320), "each holds 100 cm²", font(54), WHITE)
    text_c(d, (540, 395), "wall needed:", font(44, "semi"), th["soft"])
    rows = [("triangle", TRI, "≈ 46 cm", 0.3), ("square", SQ, "40 cm", 1.8), ("hexagon", HEX, "≈ 37 cm", 3.1)]
    for n, (name, col, val, t0) in enumerate(rows):
        y = 520 + n * 230
        g = pop(prog(t, t0 - 0.2, 0.4))
        if g <= 0:
            continue
        x = 220
        if name == "triangle":
            s = 150 * g
            d.polygon([(x - s / 2, y + s * 0.43), (x, y - s * 0.43), (x + s / 2, y + s * 0.43)], outline=col, width=10)
        elif name == "square":
            s = 120 * g
            d.rectangle([x - s / 2, y - s / 2, x + s / 2, y + s / 2], outline=col, width=10)
        else:
            d.polygon(hex_pts(x, y, 72 * g, 30), outline=col, width=10)
        text_c(d, (400, y), name, font(44, "semi"), col, anchor="lm")
        text_c(d, (950, y), val, font(58, "sym"), col if name != "hexagon" else th["accent"], anchor="rm")
    if t > 4.6:
        text_c(d, (540, 1150), "(rounded)", font(34, "reg"), th["soft"])


def s5(img, d, t, T, th):
    hex_grid(d, 540, 640, 105, 4, 4, 1.0, fill=(255, 190, 40, 220), outline=WAX, width=10)
    g = pop(prog(t, 0.3, 0.5))
    tag(d, 1080, "less wall = less wax", th["accent"], g, 58)


def s6(img, d, t, T, th):
    text_c(d, (540, 340), "Thomas Hales proved it", font(56), th["accent"])
    hex_grid(d, 540, 720, 80, 4, 6, prog(t, 0.2, 1.8), fill=(255, 205, 60, 170), outline=WHITE, width=6)
    if t > 2.0:
        tag(d, 1100, "hexagons use the least wall", WHITE, pop(prog(t, 2.0, 0.4)), 48)


SCENES = [
    dict(say="Why are honeycomb cells six-sided?", draw=s1),
    dict(say="Circles would leave gaps.", draw=s2),
    dict(say="Only three regular shapes fit with no gaps: triangles, squares and hexagons.", draw=s3),
    dict(say="Give each the same area. The triangle needs about forty-six centimetres of wall, the square forty, "
             "the hexagon only about thirty-seven.",
         show="Give each the same area. The triangle needs about 46 cm of wall, the square 40, "
              "the hexagon only about 37.", draw=s4),
    dict(say="Less wall means less wax.", draw=s5),
    dict(say="Mathematician Thomas Hales proved it: no way of splitting a flat surface into equal areas uses less "
             "wall than hexagons.", draw=s6),
]

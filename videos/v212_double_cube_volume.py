from engine import font, text_c, ease, pop, prog

SERIES = "maths"
TITLE = "Double a cube's side: twice the volume?"
WHITE, DARK = (255, 255, 255), (25, 30, 45)
TOP, LEFT, RIGHT, EDGE = (255, 250, 235), (235, 225, 200), (210, 198, 170), (150, 130, 100)
# NCERT Class 8 Mensuration: volume of a cube = l x l x l. Arithmetic on screen is our own.


def tag(d, y, s, col, g=1.0, size=50):
    f = font(int(size * g) + 1)
    tw = d.textlength(s, font=f)
    d.rounded_rectangle([540 - tw / 2 - 40, y - 50, 540 + tw / 2 + 40, y + 50], 40, fill=col)
    text_c(d, (540, y), s, f, DARK)


def unit(d, x, y, a, hi=None):
    """Isometric unit cube with its bottom-front corner at (x, y), edge length a (pixels)."""
    c, s = 0.866 * a, 0.5 * a
    top = [(x, y - a), (x + c, y - a - s), (x, y - a - 2 * s), (x - c, y - a - s)]
    left = [(x, y), (x, y - a), (x - c, y - a - s), (x - c, y - s)]
    right = [(x, y), (x + c, y - s), (x + c, y - a - s), (x, y - a)]
    for poly, col in ((left, LEFT), (right, RIGHT), (top, TOP)):
        d.polygon(poly, fill=hi or col, outline=EDGE)
        d.line(poly + [poly[0]], fill=EDGE, width=3)


def cube(d, x, y, n, a, show=None):
    """n x n x n block of unit cubes; show = number of small cubes drawn (painter's order)."""
    c, s = 0.866 * a, 0.5 * a
    order = []
    for k in range(n):            # height
        for i in range(n - 1, -1, -1):      # depth (back first)
            for j in range(n - 1, -1, -1):
                order.append((i, j, k))
    order.sort(key=lambda p: (p[2], -(p[0] + p[1])))
    m = len(order) if show is None else show
    for (i, j, k) in order[:m]:
        px = x + (j - i) * c
        py = y - (i + j) * s - k * a
        unit(d, px, py, a)


def s1(img, d, t, T, th):
    g = pop(prog(t, 0.2, 0.4))
    cube(d, 260, 1000, 1, 140 * g + 1)
    text_c(d, (260, 1070), "small", font(44, "semi"), th["soft"])
    if t > 0.9:
        k = pop(prog(t, 0.9, 0.5))
        cube(d, 760, 1000, 1, 280 * k + 1)
        text_c(d, (760, 1070), "sides × 2", font(44, "semi"), th["soft"])
    if t > 1.7:
        text_c(d, (540, 340), "twice the paneer?", font(int(60 * pop(prog(t, 1.7, 0.4))) + 1), th["accent"])


def s2(img, d, t, T, th):
    cube(d, 540, 800, 1, 230)
    text_c(d, (250, 570), "1 cm", font(44, "semi"), WHITE)
    if t > 0.8:
        g = pop(prog(t, 0.8, 0.4))
        tag(d, 1020, "1 × 1 × 1 = 1 cm³", th["accent"], g, 56)


def s3(img, d, t, T, th):
    # the 1 cm cube (115 px) grows to a 2 cm cube (230 px)
    g = ease(prog(t, 0.2, 1.0))
    cube(d, 540, 950, 1, 115 + 115 * g)
    text_c(d, (540, 330), "side: 1 cm → 2 cm", font(56, "sym"), th["accent"])
    if t > 1.2:
        text_c(d, (250, 720), "2 cm", font(44, "semi"), WHITE)


def s4(img, d, t, T, th):
    cube(d, 540, 820, 2, 115)
    f = font(56)
    if t > 0.3:
        text_c(d, (540, 920), "length × breadth × height", font(42, "semi"), th["soft"])
    if t > 0.9:
        tag(d, 1060, "2 × 2 × 2 = 8 cm³", th["accent"], pop(prog(t, 0.9, 0.4)), 56)


def s5(img, d, t, T, th):
    n = min(8, int(prog(t, 0.2, 1.6) * 8) + (1 if t > 0.2 else 0))
    cube(d, 540, 900, 2, 115, show=n)
    text_c(d, (540, 330), f"{n} small cube{'s' if n != 1 else ''}", font(64), th["accent"])
    if t > 2.0:
        tag(d, 1060, "8, not 2!", th["accent"], pop(prog(t, 2.0, 0.4)), 60)


def s6(img, d, t, T, th):
    g = pop(prog(t, 0.2, 0.4))
    text_c(d, (540, 430), "side × 2", font(int(90 * g) + 1), WHITE)
    if t > 0.6:
        text_c(d, (540, 560), "↓", font(80, "sym"), th["soft"])
    if t > 0.9:
        k = pop(prog(t, 0.9, 0.4))
        text_c(d, (540, 700), "volume × 8", font(int(110 * k) + 1), th["accent"])
    if t > 1.5:
        text_c(d, (540, 880), "2 × 2 × 2 = 8", font(int(56 * pop(prog(t, 1.5, 0.4))) + 1, "semi"), th["soft"])


SCENES = [
    dict(say="Double each side of a paneer cube. Do you get twice the paneer?", draw=s1),
    dict(say="A cube with one centimetre sides has a volume of one cubic centimetre.",
         show="A cube with 1 cm sides has a volume of 1 cubic centimetre.", draw=s2),
    dict(say="Now double the side to two centimetres.", show="Now double the side to 2 cm.", draw=s3),
    dict(say="Volume is length times breadth times height: two times two times two, eight cubic centimetres.",
         show="Volume is length × breadth × height: 2 × 2 × 2 = 8 cubic centimetres.", draw=s4),
    dict(say="Eight small cubes fit inside the big one, not two.",
         show="8 small cubes fit inside the big one, not 2.", draw=s5),
    dict(say="Double the side, and the volume becomes eight times.", draw=s6),
]

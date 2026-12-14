import math
from engine import font, text_c, ease, pop, prog

SERIES = "maths"
TITLE = "One big pizza or two medium ones?"
WHITE, DARK = (255, 255, 255), (30, 30, 50)
CRUST, CHEESE, SAUCE, TOP = (215, 150, 70), (250, 215, 110), (215, 80, 50), (110, 170, 70)
TAILS_COL = (120, 215, 255)

PX = 22  # pixels per inch of diameter in drawings


def pizza(d, cx, cy, r):
    if r < 2:
        return
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=CRUST)
    d.ellipse([cx - r * 0.86, cy - r * 0.86, cx + r * 0.86, cy + r * 0.86], fill=CHEESE)
    for k in range(7):
        a = k * 2 * math.pi / 7 + 0.4
        rr = r * (0.5 if k % 2 else 0.3)
        x, y = cx + rr * math.cos(a), cy + rr * math.sin(a)
        s = r * 0.1
        d.ellipse([x - s, y - s, x + s, y + s], fill=SAUCE if k % 2 else TOP)


def s1(img, d, t, T, th):
    text_c(d, (540, 330), "Which is more pizza?", font(70), WHITE)
    g = pop(prog(t, 0.2, 0.5))
    pizza(d, 280, 700, 6 * PX * 1.4 * g)
    text_c(d, (280, 960), "one 12-inch", font(50, "semi"), th["accent"])
    g2 = pop(prog(t, 0.7, 0.5))
    pizza(d, 800, 600, 4 * PX * 1.4 * g2)
    pizza(d, 800, 830, 4 * PX * 1.4 * g2)
    text_c(d, (800, 1000), "two 8-inch", font(50, "semi"), TAILS_COL)
    if t > 1.3:
        text_c(d, (540, 700), "or", font(56, "semi"), th["soft"])


def s2(img, d, t, T, th):
    text_c(d, (540, 330), "Two sounds like more...", font(66), WHITE)
    g = pop(prog(t, 0.6, 0.6))
    d.rounded_rectangle([200, 520, 880, 820], 40, fill=(255, 255, 255, 25), outline=th["accent"], width=6)
    text_c(d, (540, 610), "Area of a circle", font(int(52 * g) + 1, "semi"), th["soft"])
    text_c(d, (540, 720), "= π r²", font(int(100 * g) + 1), th["accent"])
    if t > 1.4:
        text_c(d, (540, 960), "r = radius = half the width", font(int(48 * pop(prog(t, 1.4, 0.5))) + 1, "semi"), WHITE)


def s3(img, d, t, T, th):
    text_c(d, (540, 330), "12-inch pizza", font(72), th["accent"])
    r = 6 * PX * 1.6
    pizza(d, 540, 680, r)
    k = ease(prog(t, 0.3, 0.6))
    d.line([(540, 680), (540 + r * k, 680)], fill=WHITE, width=8)
    if k > 0.9:
        text_c(d, (540 + r / 2, 640), "r = 6", font(48), DARK)
    if t > 1.2:
        g = pop(prog(t, 1.2, 0.5))
        text_c(d, (540, 1050), "π × 6 × 6 = π × 36", font(int(70 * g) + 1), WHITE)


def s4(img, d, t, T, th):
    text_c(d, (540, 330), "two 8-inch pizzas", font(72), TAILS_COL)
    r = 4 * PX * 1.6
    for i, x in enumerate((320, 760)):
        g = pop(prog(t, 0.1 + 0.3 * i, 0.5))
        pizza(d, x, 620, r * g)
        if g > 0.9:
            d.line([(x, 620), (x + r, 620)], fill=WHITE, width=7)
            text_c(d, (x + r / 2, 585), "r = 4", font(40), DARK)
    if t > 0.9:
        g = pop(prog(t, 0.9, 0.5))
        text_c(d, (540, 880), "each: π × 16", font(int(64 * g) + 1), WHITE)
    if t > 1.7:
        g = pop(prog(t, 1.7, 0.5))
        text_c(d, (540, 1020), "both: π × 32", font(int(72 * g) + 1), TAILS_COL)


def s5(img, d, t, T, th):
    text_c(d, (540, 330), "36 beats 32", font(80), WHITE)
    # bars
    k = ease(prog(t, 0.2, 0.8))
    base = 1050
    for x, val, col, lab in ((340, 36, th["accent"], "one 12-inch"), (740, 32, TAILS_COL, "two 8-inch")):
        h = val * 11 * k
        d.rounded_rectangle([x - 110, base - h, x + 110, base], 20, fill=col)
        text_c(d, (x, base - h - 50), f"π × {val}", font(52), WHITE)
        text_c(d, (x, base + 50), lab, font(42, "semi"), th["soft"])
    if t > 1.2:
        g = pop(prog(t, 1.2, 0.5))
        text_c(d, (540, 440), "the big pizza wins", font(int(58 * g) + 1, "semi"), th["accent"])


def s6(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.5))
    text_c(d, (540, 340), "Double the width", font(int(72 * g) + 1), WHITE)
    text_c(d, (540, 430), "= 4 × the pizza", font(int(76 * g) + 1), th["accent"])
    r = 120
    pizza(d, 260, 760, r / 2)
    text_c(d, (260, 900), "1", font(60), WHITE)
    d.line([(380, 760), (470, 760)], fill=th["soft"], width=10)
    d.polygon([(500, 760), (465, 735), (465, 785)], fill=th["soft"])
    k = ease(prog(t, 0.6, 0.8))
    pizza(d, 740, 760, r * (0.5 + 0.5 * k))
    if k > 0.95:
        d.line([(740 - r, 760), (740 + r, 760)], fill=DARK, width=5)
        d.line([(740, 760 - r), (740, 760 + r)], fill=DARK, width=5)
        text_c(d, (740, 960), "4", font(60), th["accent"])


SCENES = [
    dict(say="One twelve-inch pizza, or two eight-inch pizzas? Which is more pizza?",
         show="One 12-inch pizza, or two 8-inch pizzas? Which is more pizza?", draw=s1),
    dict(say="Two sounds like more. But a pizza's area is pi r squared.",
         show="Two sounds like more. But a pizza's area is πr².", draw=s2),
    dict(say="The twelve-inch pizza has radius six. Area: pi times thirty-six.",
         show="The 12-inch pizza has radius 6. Area: π×36.", draw=s3),
    dict(say="Each eight-inch has radius four: pi times sixteen. Two of them: pi times thirty-two.",
         show="Each 8-inch has radius 4: π×16. Two of them: π×32.", draw=s4),
    dict(say="Thirty-six beats thirty-two. The one big pizza wins.",
         show="36 beats 32. The one big pizza wins.", draw=s5),
    dict(say="Double the width, and you get four times the pizza.", draw=s6),
]

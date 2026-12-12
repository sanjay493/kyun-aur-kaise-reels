import math
from engine import font, text_c, ease, pop, prog

SERIES = "science"
TITLE = "Why does a candle flame always point up?"
WHITE, DARK = (255, 255, 255), (20, 30, 40)
WAX, WICK = (245, 235, 215), (40, 30, 30)
HOT, COOL = (255, 140, 80), (120, 190, 255)


def flame(d, x, y, h, flick=0.0, w=None):
    """Teardrop flame whose base sits at (x, y), pointing straight up."""
    w = w or h * 0.42
    top = y - h
    sway = 6 * math.sin(flick * 11)
    pts = []
    for i in range(41):
        a = i / 40 * 2 * math.pi
        # base is round, top is pointed
        py = -math.cos(a)
        k = (1 - py) / 2  # 0 at top, 1 at bottom
        px = math.sin(a) * w * (k ** 0.7)
        yy = top + (y - top) * k
        pts.append((x + px + sway * (1 - k), yy))
    d.polygon(pts, fill=(255, 200, 60))
    inner = [(x + (px - x) * 0.55 + sway * 0.3, y - (y - py) * 0.6) for px, py in pts]
    d.polygon(inner, fill=(255, 245, 190))
    d.ellipse([x - w * 0.35, y - w * 0.55, x + w * 0.35, y + w * 0.05], fill=(90, 140, 255, 200))


def candle(d, x, y, angle=0.0, h=300, t=0.0):
    """Candle whose top-centre is at (x, y), body tilted by angle (radians); flame always points up."""
    ca, sa = math.cos(angle), math.sin(angle)
    w = 60
    corners = [(-w, 0), (w, 0), (w, h), (-w, h)]
    pts = [(x + cx * ca - cy * sa, y + cx * sa + cy * ca) for cx, cy in corners]
    d.polygon(pts, fill=WAX, outline=(210, 195, 170))
    wx, wy = x + 0 * ca - (-28) * sa, y + 0 * sa + (-28) * ca
    d.line([(x, y), (wx, wy)], fill=WICK, width=8)
    flame(d, wx, wy + 6, 170, t)


def arrow_up(d, x, y, L, col, a=255):
    d.line([(x, y), (x, y - L)], fill=col + (a,), width=10)
    d.polygon([(x - 18, y - L + 4), (x + 18, y - L + 4), (x, y - L - 26)], fill=col + (a,))


def s1(img, d, t, T, th):
    text_c(d, (540, 340), "Tilt the candle…", font(70), WHITE)
    ang = 0.45 * ease(prog(t, 0.4, 1.2)) * math.sin(min(t, 2.6) * 1.2 + 0.3)
    candle(d, 540, 720, ang, 380, t)
    if t > 1.4:
        g = pop(prog(t, 1.4, 0.5))
        text_c(d, (540, 1150), "the flame still points up", font(int(56 * g) + 1), th["accent"])


def s2(img, d, t, T, th):
    text_c(d, (540, 340), "Hot air is lighter", font(70), WHITE)
    candle(d, 540, 820, 0, 330, t)
    for i in range(5):
        ph = ((t * 0.7 + i * 0.2) % 1.0)
        for sx in (-90, 0, 90):
            y = 600 - 140 * ph
            arrow_up(d, 540 + sx + (i % 2) * 20, y, 60, HOT, int(255 * (1 - ph)))
    text_c(d, (540, 1180), "so it rises", font(58), th["accent"])


def s3(img, d, t, T, th):
    text_c(d, (540, 340), "Fresh air flows in below", font(64), WHITE)
    candle(d, 540, 720, 0, 380, t)
    for sgn in (-1, 1):
        for i in range(3):
            ph = ((t * 0.6 + i * 0.33) % 1.0)
            x = 540 + sgn * (420 - 300 * ph)
            y = 760 + 40 * i
            d.line([(x, y), (x - sgn * 70, y)], fill=COOL, width=9)
            d.polygon([(x - sgn * 70, y - 16), (x - sgn * 70, y + 16), (x - sgn * 98, y)], fill=COOL)
    text_c(d, (540, 1160), "with fresh oxygen", font(58), COOL)


def s4(img, d, t, T, th):
    text_c(d, (540, 340), "Pulled into a teardrop", font(66), WHITE)
    k = ease(prog(t, 0.2, 1.4))
    # flame grows from round to tall
    h = 200 + 260 * k
    flame(d, 540, 960, h, t, w=110)
    d.line([(540, 960), (540, 1010)], fill=WICK, width=10)
    d.rectangle([470, 1005, 610, 1180], fill=WAX)
    for i in range(3):
        ph = ((t * 0.8 + i * 0.33) % 1.0)
        arrow_up(d, 360 + i * 0, 1000 - 380 * ph, 60, HOT, int(200 * (1 - ph)))
        arrow_up(d, 720, 1000 - 380 * ((ph + 0.5) % 1), 60, HOT, int(200 * (1 - (ph + 0.5) % 1)))


def s5(img, d, t, T, th):
    text_c(d, (540, 340), "On the space station", font(66), WHITE)
    d.rounded_rectangle([90, 430, 990, 1180], 40, fill=(10, 14, 40))
    for x, y in ((150, 480), (930, 520), (200, 1100), (880, 1120), (500, 470), (300, 760), (820, 800)):
        d.ellipse([x - 4, y - 4, x + 4, y + 4], fill=WHITE)
    g = pop(prog(t, 0.4, 0.7))
    r = 120 * g
    cx, cy = 540, 770
    d.ellipse([cx - r * 1.3, cy - r * 1.3, cx + r * 1.3, cy + r * 1.3], fill=(70, 120, 255, 70))
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(80, 140, 255, 220))
    d.ellipse([cx - r * 0.55, cy - r * 0.55, cx + r * 0.55, cy + r * 0.55], fill=(160, 200, 255, 230))
    d.line([(cx, cy + r * 0.3), (cx, cy + 190)], fill=WICK, width=8)
    d.rectangle([cx - 45, cy + 185, cx + 45, cy + 250], fill=WAX)
    text_c(d, (540, 1120), "a round, blue flame", font(58), COOL)


def s6(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.5))
    text_c(d, (540, 360), "Rising hot air", font(int(80 * g) + 1), th["accent"])
    text_c(d, (540, 460), "shapes the flame", font(int(70 * g) + 1), WHITE)
    candle(d, 540, 820, 0, 330, t)
    for i in range(3):
        ph = ((t * 0.7 + i * 0.33) % 1.0)
        arrow_up(d, 400, 800 - 180 * ph, 60, HOT, int(255 * (1 - ph)))
        arrow_up(d, 680, 800 - 180 * ph, 60, HOT, int(255 * (1 - ph)))


SCENES = [
    dict(say="Tilt a candle. Why does its flame still point up?", draw=s1),
    dict(say="The flame heats the air around it. Hot air is lighter, so it rises.", draw=s2),
    dict(say="Cool air flows in below, bringing fresh oxygen.", draw=s3),
    dict(say="That rising stream pulls the flame into a teardrop shape.", draw=s4),
    dict(say="On the space station, hot air doesn't rise. There, a flame is a round, blue ball.", draw=s5),
    dict(say="A flame points up because hot air rises.", draw=s6),
]

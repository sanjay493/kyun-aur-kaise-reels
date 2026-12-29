import math
from engine import font, text_c, ease, pop, prog

SERIES = "science"
TITLE = "Why do your ears pop on a ghat road?"
WHITE, DARK = (255, 255, 255), (25, 30, 45)
HILL, HILL2, ROAD, BUS, SKIN, DRUM, AIR, TUBE = ((60, 140, 90), (40, 110, 75), (90, 90, 100), (240, 170, 60),
                                                 (240, 190, 150), (255, 150, 120), (140, 200, 255), (255, 210, 120))


def tag(d, y, s, col, g=1.0, size=50):
    f = font(int(size * g) + 1)
    tw = d.textlength(s, font=f)
    d.rounded_rectangle([540 - tw / 2 - 40, y - 50, 540 + tw / 2 + 40, y + 50], 40, fill=col)
    text_c(d, (540, y), s, f, DARK)


def dots(d, x0, y0, x1, y1, n, t, col=AIR, r=9):
    """n air particles drifting inside a box (fewer dots = lower pressure)."""
    for i in range(n):
        fx = (0.5 + i * 0.7548777 + 0.04 * math.sin(t * 1.7 + i)) % 1
        fy = (0.5 + i * 0.5698403 + 0.04 * math.cos(t * 1.3 + i * 2)) % 1
        x, y = x0 + r + fx * (x1 - x0 - 2 * r), y0 + r + fy * (y1 - y0 - 2 * r)
        d.ellipse([x - r, y - r, x + r, y + r], fill=col)


def ear(d, bulge, open_=0.0, inner_n=26, t=0.0):
    """Cross-section: outside air | eardrum | middle ear, with the tube going down."""
    # middle-ear chamber
    d.rounded_rectangle([560, 430, 860, 790], 50, outline=WHITE, width=6)
    dots(d, 570, 440, 850, 780, inner_n, t)
    # eardrum, bulging outward (to the left) by `bulge`
    b = 60 * bulge
    d.arc([530 - b, 430, 590 + b, 790], 90, 270, fill=DRUM, width=12) if b > 4 else \
        d.line([(560, 430), (560, 790)], fill=DRUM, width=12)
    # Eustachian tube, opening by open_
    w = 10 + 26 * open_
    d.polygon([(760 - w, 790), (760 + w, 790), (700 + w, 1080), (700 - w, 1080)], fill=TUBE)
    text_c(d, (300, 380), "outside", font(40, "semi"), WHITE)
    text_c(d, (710, 380), "middle ear", font(40, "semi"), WHITE)


def s1(img, d, t, T, th):
    # hills with a winding ghat road and a bus climbing
    d.polygon([(0, 1150), (300, 520), (620, 1150)], fill=HILL2)
    d.polygon([(260, 1150), (680, 400), (1080, 1000), (1080, 1150)], fill=HILL)
    pts = [(120, 1130), (560, 1020), (380, 880), (760, 760), (560, 620), (700, 470)]
    d.line(pts, fill=ROAD, width=22, joint="curve")
    k = ease(prog(t, 0.1, 2.2)) * (len(pts) - 1)
    i = min(int(k), len(pts) - 2)
    f = k - i
    x = pts[i][0] + (pts[i + 1][0] - pts[i][0]) * f
    y = pts[i][1] + (pts[i + 1][1] - pts[i][1]) * f
    d.rounded_rectangle([x - 50, y - 40, x + 50, y + 10], 12, fill=BUS)
    if t > 1.4:
        g = pop(prog(t, 1.4, 0.4))
        text_c(d, (850, 330), "ears blocked?", font(int(46 * g) + 1, "semi"), WHITE)


def s2(img, d, t, T, th):
    k = ease(prog(t, 0.3, 1.4))
    text_c(d, (290, 330), "low down", font(42, "semi"), WHITE)
    text_c(d, (790, 330), "up the hill", font(42, "semi"), WHITE)
    d.rounded_rectangle([120, 400, 460, 900], 40, outline=WHITE, width=6)
    dots(d, 130, 410, 450, 890, 40, t)
    d.rounded_rectangle([620, 400, 960, 900], 40, outline=WHITE, width=6)
    dots(d, 630, 410, 950, 890, int(40 - 22 * k), t)
    if t > 1.6:
        tag(d, 1060, "less air pressure outside", th["accent"], pop(prog(t, 1.6, 0.4)), 46)


def s3(img, d, t, T, th):
    bulge = ease(prog(t, 0.3, 1.0))
    dots(d, 130, 440, 520, 780, 12, t)
    ear(d, bulge, 0.0, 30, t)
    if t > 1.1:
        a = pop(prog(t, 1.1, 0.4))
        text_c(d, (420, 610), "←", font(int(110 * a) + 1, "sym"), DRUM)
    if t > 1.6:
        tag(d, 1150, "eardrum pushed out", th["accent"], pop(prog(t, 1.6, 0.4)), 48)


def s4(img, d, t, T, th):
    dots(d, 130, 440, 520, 780, 12, t)
    ear(d, 1.0, 0.0, 30, t)
    glow = pop(prog(t, 0.4, 0.5))
    if glow > 0:
        d.polygon([(735, 800), (785, 800), (725, 1080), (675, 1080)], outline=th["accent"], width=int(6 * glow) + 1)
        text_c(d, (330, 960), "Eustachian tube", font(int(48 * glow) + 1), th["accent"])
        text_c(d, (330, 1030), "to the back of the nose", font(int(34 * glow) + 1, "semi"), WHITE)


def s5(img, d, t, T, th):
    o = pop(prog(t, 0.5, 0.4))
    eq = ease(prog(t, 0.8, 1.0))
    dots(d, 130, 440, 520, 780, 12, t)
    ear(d, 1.0 - eq, o, int(30 - 18 * eq), t)
    # air escaping down the tube
    if 0.6 < t < 2.2:
        for j in range(4):
            yy = 820 + ((t * 400 + j * 70) % 260)
            xx = 760 - (yy - 790) * 60 / 290
            d.ellipse([xx - 9, yy - 9, xx + 9, yy + 9], fill=AIR)
    if t > 0.2:
        g = pop(prog(t, 0.2, 0.4))
        text_c(d, (300, 900), "swallow / yawn", font(int(46 * g) + 1, "semi"), WHITE)
    if t > 1.8:
        g = pop(prog(t, 1.8, 0.3))
        text_c(d, (300, 1040), "POP!", font(int(110 * g) + 1), th["accent"])


def s6(img, d, t, T, th):
    items = [("swallow", 0.2), ("yawn", 0.6), ("chew gum", 1.0)]
    for i, (s, st) in enumerate(items):
        if t > st:
            g = pop(prog(t, st, 0.4))
            y = 420 + i * 170
            d.rounded_rectangle([250, y - 60, 830, y + 60], 34, fill=WHITE)
            text_c(d, (540, y), s, font(int(56 * g) + 1), th["bg1"])
    if t > 1.6:
        tag(d, 1010, "hill roads & flights", th["accent"], pop(prog(t, 1.6, 0.4)), 50)


SCENES = [
    dict(say="Going up a ghat road, why do your ears feel blocked?", draw=s1),
    dict(say="As you climb, the air pressure outside drops.", draw=s2),
    dict(say="The air behind your eardrum is still at higher pressure, pushing it out.", draw=s3),
    dict(say="A thin tube, the Eustachian tube, joins your middle ear to the back of your nose.", draw=s4),
    dict(say="Swallow or yawn, and it opens. Air escapes, the pressures match: pop!", draw=s5),
    dict(say="On hill roads and flights, swallow, yawn or chew gum.", draw=s6),
]

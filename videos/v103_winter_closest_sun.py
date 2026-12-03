import math
from engine import font, text_c, ease, pop, prog, clamp, W

SERIES = "science"
TITLE = "Why is it cold when Earth is closest to the Sun?"
WHITE, DARK = (255, 255, 255), (20, 30, 40)
SUN, BLUE, GREEN = (255, 200, 60), (70, 140, 230), (90, 200, 120)
RED, GREY = (255, 95, 95), (150, 160, 175)


def sun(d, cx, cy, r, t=0.0):
    for i in range(12):
        a = i * math.pi / 6 + t * 0.6
        d.line([(cx + math.cos(a) * (r + 12), cy + math.sin(a) * (r + 12)),
                (cx + math.cos(a) * (r + 45), cy + math.sin(a) * (r + 45))], fill=SUN, width=8)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=SUN)


def earth(d, cx, cy, r, tilt_deg=23.5, show_india=False):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=BLUE, outline=WHITE, width=4)
    d.ellipse([cx - r * 0.5, cy - r * 0.6, cx + r * 0.1, cy - r * 0.05], fill=GREEN)
    d.ellipse([cx + r * 0.05, cy + r * 0.1, cx + r * 0.55, cy + r * 0.6], fill=GREEN)
    a = math.radians(tilt_deg)
    dx, dy = math.sin(a) * (r + 40), math.cos(a) * (r + 40)
    d.line([(cx - dx, cy + dy), (cx + dx, cy - dy)], fill=WHITE, width=5)
    if show_india:
        ix, iy = cx + r * 0.05, cy - r * 0.35
        d.ellipse([ix - 12, iy - 12, ix + 12, iy + 12], fill=(255, 150, 50), outline=WHITE, width=3)


def s1(img, d, t, T, th):
    sun(d, 260, 640, 110, t)
    # orbit ellipse
    d.ellipse([140, 470, 1000, 810], outline=(255, 255, 255, 90), width=3)
    g = pop(prog(t, 0.3, 0.5))
    earth(d, 700, 640, int(55 * g) + 1)
    if t > 1.0:
        g2 = pop(prog(t, 1.0, 0.5))
        text_c(d, (540, 330), "Early January", font(int(64 * g2) + 1, "bold"), th["accent"])
        text_c(d, (540, 420), "Earth is closest to the Sun", font(int(44 * g2) + 1, "semi"), WHITE)
    if t > 2.0:
        g3 = pop(prog(t, 2.0, 0.5))
        text_c(d, (540, 1000), "So why so cold?", font(int(72 * g3) + 1, "bold"), WHITE)


def s2(img, d, t, T, th):
    text_c(d, (540, 330), "Distance?", font(80, "bold"), WHITE)
    g = pop(prog(t, 0.4, 0.5))
    if g > 0:
        r = 90 * g
        d.ellipse([540 - r, 640 - r, 540 + r, 640 + r], fill=RED)
        text_c(d, (540, 640), "✗", font(int(110 * g) + 1, "sym"), WHITE)
    if t > 1.2:
        g2 = pop(prog(t, 1.2, 0.5))
        text_c(d, (540, 880), "Not the reason", font(int(66 * g2) + 1, "bold"), th["accent"])
        text_c(d, (540, 970), "for winter", font(int(54 * g2) + 1, "semi"), WHITE)


def s3(img, d, t, T, th):
    text_c(d, (540, 320), "The real reason: TILT", font(64, "bold"), th["accent"])
    sun(d, 180, 700, 80, t)
    k = ease(prog(t, 0.2, 1.2))
    earth(d, 700, 700, 150, tilt_deg=23.5 * k, show_india=t > 1.4)
    if t > 1.4:
        text_c(d, (700, 960), "Axis tilted ~23.5°", font(46, "semi"), WHITE)
        text_c(d, (712, 500), "India", font(40, "bold"), (255, 170, 80))


def s4(img, d, t, T, th):
    text_c(d, (540, 320), "In December", font(64, "bold"), WHITE)
    text_c(d, (540, 400), "the north tilts AWAY", font(50, "semi"), th["soft"])
    # Earth on right, sun on left; north pole tilts away (to the right)
    sun(d, 170, 720, 80, t)
    earth(d, 680, 720, 150, tilt_deg=23.5, show_india=True)
    # slanted rays hitting north
    n = int(4 * clamp(prog(t, 0.6, 1.2)))
    for i in range(n):
        y = 560 + i * 35
        d.line([(280, y + 60), (600, y)], fill=SUN, width=6)
    if t > 1.8:
        g = pop(prog(t, 1.8, 0.5))
        text_c(d, (540, 1000), "Slanting rays = less heat", font(int(52 * g) + 1, "bold"), th["accent"])
        text_c(d, (540, 1090), "Winter in India", font(int(46 * g) + 1, "semi"), WHITE)


def s5(img, d, t, T, th):
    text_c(d, (540, 330), "Same day, other half", font(62, "bold"), WHITE)
    g = pop(prog(t, 0.3, 0.5))
    if g > 0:
        d.rounded_rectangle([110, 470, 520, 900], 40, fill=(40, 70, 130))
        text_c(d, (315, 560), "NORTH", font(int(46 * g) + 1, "bold"), WHITE)
        text_c(d, (315, 640), "India", font(int(40 * g) + 1, "semi"), th["soft"])
        text_c(d, (315, 770), "Winter", font(int(62 * g) + 1, "bold"), (140, 200, 255))
    g2 = pop(prog(t, 0.9, 0.5))
    if g2 > 0:
        d.rounded_rectangle([560, 470, 970, 900], 40, fill=(150, 90, 30))
        text_c(d, (765, 560), "SOUTH", font(int(46 * g2) + 1, "bold"), WHITE)
        text_c(d, (765, 640), "Australia", font(int(40 * g2) + 1, "semi"), (255, 220, 180))
        text_c(d, (765, 770), "Summer", font(int(62 * g2) + 1, "bold"), SUN)


def s6(img, d, t, T, th):
    d.rounded_rectangle([90, 420, W - 90, 1080], 50, fill=(255, 255, 255, 30), outline=th["accent"], width=6)
    g = pop(prog(t, 0.1, 0.5))
    text_c(d, (540, 600), "Seasons come from", font(int(62 * g) + 1, "bold"), WHITE)
    if t > 0.5:
        g2 = pop(prog(t, 0.5, 0.5))
        text_c(d, (540, 740), "the TILT,", font(int(96 * g2) + 1, "bold"), th["accent"])
    if t > 1.1:
        g3 = pop(prog(t, 1.1, 0.5))
        text_c(d, (540, 890), "not the distance.", font(int(66 * g3) + 1, "bold"), WHITE)


SCENES = [
    dict(say="Earth is closest to the Sun in early January. So why is it winter in India?", draw=s1),
    dict(say="Distance doesn't cause the seasons.", draw=s2),
    dict(say="The real reason is tilt. Earth's axis leans about twenty-three and a half degrees.",
         show="The real reason is tilt. Earth's axis leans about 23.5 degrees.", draw=s3),
    dict(say="In December, our northern half tilts away. Sunlight arrives at a slant, so we get less.",
         draw=s4),
    dict(say="Meanwhile, the southern half tilts towards the Sun. Australia has summer.", draw=s5),
    dict(say="Seasons come from the tilt, not the distance.", draw=s6),
]

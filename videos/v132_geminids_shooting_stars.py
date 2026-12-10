import math, random
from engine import font, text_c, ease, pop, prog

SERIES = "science"
TITLE = "Will stars really fall this weekend? The Geminid meteor shower"
WHITE, DARK = (255, 255, 255), (20, 30, 40)
ROCK, SUN, EARTH = (170, 150, 130), (255, 200, 60), (70, 140, 230)
RND = random.Random(4)
STARS = [(RND.randint(80, 1000), RND.randint(430, 1150), RND.randint(2, 6)) for _ in range(60)]
BITS = [(RND.uniform(-1, 1), RND.uniform(0, 1), RND.randint(4, 9)) for _ in range(90)]


def sky(d, y0=420, y1=1180):
    d.rounded_rectangle([60, y0, 1020, y1], 40, fill=(8, 12, 36))
    for x, y, r in STARS:
        if y0 + 20 < y < y1 - 20:
            d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, 190))


def streak(d, x, y, L=200, a=1.0):
    n = 24
    for i in range(n):
        k = i / n
        px, py = x + L * k, y - L * 0.6 * k
        r = 10 * (1 - k) + 1
        d.ellipse([px - r, py - r, px + r, py + r], fill=(255, 240, 190, int(255 * (1 - k) * a)))


def showers(d, t, n=5):
    for i in range(n):
        ph = ((t + 0.4 + i * 0.47) % 1.9) / 1.0
        if ph < 1:
            x0, y0 = 480 + (i * 173) % 400, 600 + (i * 61) % 150
            streak(d, x0 - 260 * ph, y0 + 160 * ph, 190, 1 - 0.5 * ph)


def s1(img, d, t, T, th):
    text_c(d, (540, 340), "Will stars fall?", font(72), WHITE)
    sky(d)
    showers(d, t)
    d.polygon([(60, 1180), (60, 1080), (260, 1010), (480, 1090), (700, 1020), (1020, 1100), (1020, 1180)],
              fill=(18, 40, 34))
    g = pop(prog(t, 0.5, 0.5))
    d.rounded_rectangle([240, 450, 840, 560], 50, fill=th["accent"])
    text_c(d, (540, 505), "13–14 December", font(int(58 * g) + 1), DARK)


def s2(img, d, t, T, th):
    text_c(d, (540, 340), "Not stars at all", font(68), WHITE)
    g = pop(prog(t, 0.2, 0.5))
    for x, y, r in ((300, 640, 60), (540, 570, 40), (760, 680, 80), (420, 800, 34), (640, 840, 50), (260, 880, 26), (840, 880, 24)):
        rr = r * g
        pts = [(x + rr * (1, .8, .95, .75, 1, .9, .8, 1)[i] * math.cos(i * math.pi / 4), y + rr * (1, .8, .95, .75, 1, .9, .8, 1)[i] * math.sin(i * math.pi / 4 + 0.2)) for i in range(8)]
        d.polygon(pts, fill=ROCK)
        d.ellipse([x - rr * .4, y - rr * .4, x - rr * .05, y - rr * .05], fill=(130, 112, 96))
    text_c(d, (540, 1060), "tiny bits of rock and dust", font(58), th["accent"])


CX, CY, RX, RY = 560, 760, 400, 250


def orbit(a):
    ca, sa = math.cos(a), math.sin(a)
    return CX + RX * ca, CY + RY * sa


def trail(d, upto=1.0):
    for off, k, r in BITS:
        if k > upto:
            continue
        x, y = orbit(k * 2 * math.pi)
        o = off * 16
        d.ellipse([x + o - r, y + o - r, x + o + r, y + o + r], fill=ROCK + (220,))


def s3(img, d, t, T, th):
    text_c(d, (540, 340), "A trail of crumbs", font(66), WHITE)
    k = ease(prog(t, 0.2, 2.4))
    trail(d, k)
    d.ellipse([730 - 75, CY - 75, 730 + 75, CY + 75], fill=SUN)
    text_c(d, (730, CY), "Sun", font(44), DARK)
    x, y = orbit(k * 2 * math.pi * 0.8)
    d.ellipse([x - 46, y - 38, x + 46, y + 38], fill=(200, 178, 150))
    d.ellipse([x - 20, y - 18, x, y], fill=(150, 130, 110))
    text_c(d, (540, 1120), "asteroid Phaethon", font(58), th["accent"])


def s4(img, d, t, T, th):
    text_c(d, (540, 340), "Every December", font(70), th["accent"])
    for off, k, r in BITS:
        x, y = 160 + k * 780, 1080 - k * 560 + off * 60
        d.ellipse([x - r, y - r, x + r, y + r], fill=ROCK)
    k = ease(prog(t, 0.1, 2.6))
    x, y = 230 + 330 * k, 560 + 240 * k
    d.ellipse([x - 120, y - 120, x + 120, y + 120], fill=(120, 190, 255, 60))
    d.ellipse([x - 100, y - 100, x + 100, y + 100], fill=EARTH)
    d.polygon([(x - 40, y - 60), (x + 40, y - 50), (x + 20, y + 10), (x, y + 60), (x - 25, y)], fill=(90, 190, 110))
    text_c(d, (540, 1140), "Earth crosses the trail", font(56), WHITE)


def s5(img, d, t, T, th):
    text_c(d, (540, 340), "Hitting our air at", font(64), WHITE)
    sky(d, 560, 1180)
    g = pop(prog(t, 0.3, 0.5))
    text_c(d, (540, 470), "about 34 km per second", font(int(68 * g) + 1), th["accent"])
    d.polygon([(60, 1180)] + [(x, 1180 - 110 * math.sin(math.pi * (x - 60) / 960)) for x in range(60, 1021, 20)], fill=(120, 190, 255, 90))
    ph = min(1, (t % 2.0) / 1.5)
    streak(d, 760 - 420 * ph, 740 + 260 * ph, 230)


def s6(img, d, t, T, th):
    text_c(d, (540, 340), "Geminid meteor shower", font(64), th["accent"])
    sky(d)
    showers(d, t, 6)
    if t > 1.2:
        g = pop(prog(t, 1.2, 0.5))
        text_c(d, (540, 960), "A shooting star", font(int(64 * g) + 1), WHITE)
        text_c(d, (540, 1060), "is glowing space dust", font(int(64 * g) + 1), WHITE)


SCENES = [
    dict(say="Around thirteen December, will stars fall from the sky?",
         show="Around 13 December, will stars fall from the sky?", draw=s1),
    dict(say="Those streaks aren't stars. They're tiny bits of rock and dust.", draw=s2),
    dict(say="An asteroid called Fay-uh-thon left a trail of them around the Sun.",
         show="An asteroid called Phaethon left a trail of them around the Sun.", draw=s3),
    dict(say="Every December, Earth passes through that trail.", draw=s4),
    dict(say="The bits hit our air at about thirty-four kilometres per second, and burn up in a flash.",
         show="The bits hit our air at about 34 kilometres per second, and burn up in a flash.", draw=s5),
    dict(say="It's the Geminid meteor shower. A shooting star is just space dust, glowing goodbye.", draw=s6),
]

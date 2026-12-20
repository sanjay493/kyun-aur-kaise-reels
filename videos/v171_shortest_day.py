import math
from engine import font, text_c, ease, pop, prog

SERIES = "india"
TITLE = "Why India's shortest day comes in December"
WHITE, DARK = (255, 255, 255), (25, 30, 45)
SUN, SEA, LAND = (255, 214, 90), (60, 130, 210), (110, 190, 120)
NIGHT = (30, 35, 70)

# Day lengths on 21-22 Dec 2026 (computed with the astral library; Delhi matches 10 h 19 min reported for 21 Dec)
CITIES = [("Srinagar", 9 * 60 + 52), ("Delhi", 10 * 60 + 19), ("Mumbai", 10 * 60 + 59),
          ("Chennai", 11 * 60 + 21), ("Kanyakumari", 11 * 60 + 39)]


def hm(m):
    return f"{m // 60} h {m % 60} min"


def sun(d, x, y, r=60, k=1.0):
    r = r * k
    for a in range(0, 360, 30):
        c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
        d.line([(x + c * r * 1.25, y + s * r * 1.25), (x + c * r * 1.6, y + s * r * 1.6)], fill=SUN, width=8)
    d.ellipse([x - r, y - r, x + r, y + r], fill=SUN)


def bar(d, y, label, mins, k, col, w=560, x0=350):
    d.rounded_rectangle([x0, y - 32, x0 + w, y + 32], 32, fill=(255, 255, 255, 35))
    frac = mins / (12 * 60)
    if k > 0:
        d.rounded_rectangle([x0, y - 32, x0 + max(64, int(w * frac * k)), y + 32], 32, fill=col)
    text_c(d, (x0 - 20, y), label, font(38, "semi"), WHITE, anchor="rm")
    if k >= 1:
        text_c(d, (x0 + w * frac - 20, y), hm(mins), font(34), DARK, anchor="rm")


def earth(d, cx, cy, r, tropic=False):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=SEA)
    # tilted axis: North Pole leans to the right, away from a Sun on the left
    a = math.radians(23.5)
    dx, dy = math.sin(a) * (r + 70), math.cos(a) * (r + 70)
    d.line([(cx - dx, cy + dy), (cx + dx, cy - dy)], fill=WHITE, width=6)
    text_c(d, (cx + dx + 10, cy - dy - 30), "N", font(44), WHITE)
    # equator and tropics drawn perpendicular to the axis
    def lat(phi, col, w):
        off = r * math.sin(math.radians(phi))
        half = r * math.cos(math.radians(phi))
        ox, oy = math.sin(a) * off, -math.cos(a) * off
        ux, uy = math.cos(a) * half, math.sin(a) * half
        d.line([(cx + ox - ux, cy + oy - uy), (cx + ox + ux, cy + oy + uy)], fill=col, width=w)
    lat(0, (255, 255, 255, 160), 4)
    if tropic:
        lat(23.5, (255, 255, 255, 90), 3)
        lat(-23.5, (255, 120, 120), 6)


def s1(img, d, t, T, th):
    text_c(d, (540, 330), "Daylight this week", font(56), WHITE)
    sun(d, 540, 520, 55, pop(prog(t, 0.1, 0.5)))
    for i, (name, m) in enumerate([CITIES[0], CITIES[3]]):
        k = ease(prog(t, 0.6 + 0.6 * i, 0.8))
        bar(d, 760 + i * 140, name, m, k, th["accent"] if i == 0 else (130, 220, 160))
    if t > 2.2:
        g = pop(prog(t, 2.2, 0.5))
        text_c(d, (540, 1080), "Why?", font(int(90 * g) + 1), th["accent"])


def s2(img, d, t, T, th):
    text_c(d, (540, 320), "around 22 December", font(52, "sym"), th["accent"])
    sun(d, 170, 720, 70)
    k = ease(prog(t, 0.2, 0.8))
    earth(d, 640 + int(40 * (1 - k)), 720, 210)
    if t > 1.2:
        g = pop(prog(t, 1.2, 0.5))
        d.rounded_rectangle([180, 1030, 900, 1130], 40, fill=WHITE)
        text_c(d, (540, 1080), "north tilted away", font(int(52 * g) + 1), DARK)


def s3(img, d, t, T, th):
    sun(d, 150, 720, 70)
    earth(d, 640, 720, 210, tropic=True)
    k = ease(prog(t, 0.3, 0.9))
    # straight ray hitting the Tropic of Capricorn (point at -23.5° on the sunlit edge)
    # with the axis tilted 23.5°, the Tropic of Capricorn meets the sunlit edge exactly at centre height
    tx, ty = 640 - 210, 720
    sx, sy = 245, ty
    d.line([(sx, sy), (sx + (tx - sx) * k, sy)], fill=SUN, width=10)
    if k >= 1:
        d.ellipse([tx - 14, ty - 14, tx + 14, ty + 14], fill=SUN)
    text_c(d, (540, 330), "Sun overhead:", font(48, "semi"), th["soft"])
    if t > 1.0:
        g = pop(prog(t, 1.0, 0.5))
        d.rounded_rectangle([170, 1030, 910, 1130], 40, fill=(255, 120, 120))
        text_c(d, (540, 1080), "Tropic of Capricorn", font(int(52 * g) + 1), DARK)


def s4(img, d, t, T, th):
    gy = 1000  # horizon
    d.rectangle([90, gy, 990, gy + 20], fill=LAND)
    # June arc: high and long (faint); December arc: low and short
    d.arc([140, gy - 560, 940, gy + 560], 180, 360, fill=(255, 255, 255, 70), width=6)
    text_c(d, (540, 400), "June", font(40, "semi"), (255, 255, 255, 140))
    box = [300, gy - 300, 780, gy + 300]
    d.arc(box, 180, 360, fill=th["accent"], width=10)
    text_c(d, (540, 900), "December", font(44), th["accent"])
    k = ease(prog(t, 0.3, max(0.5, T - 0.8)))
    ang = math.radians(180 + 180 * k)
    x, y = 540 + 240 * math.cos(ang), gy + 300 * math.sin(ang)
    sun(d, x, y, 32)
    text_c(d, (540, 1080), "low and short path", font(48, "semi"), WHITE)


def s5(img, d, t, T, th):
    text_c(d, (540, 320), "Farther north = shorter day", font(48), th["accent"])
    for i, (name, m) in enumerate(CITIES):
        k = ease(prog(t, 0.2 + 0.3 * i, 0.6))
        bar(d, 480 + i * 140, name, m, k, th["accent"] if i < 2 else (130, 220, 160))
    text_c(d, (540, 1180), "21–22 Dec 2026", font(30, "reg"), th["soft"])


def s6(img, d, t, T, th):
    text_c(d, (540, 330), "From here on…", font(54), WHITE)
    pts = [("Dec", 0.0), ("Feb", 0.3), ("Apr", 0.62), ("Jun", 1.0)]
    for i, (lab, h) in enumerate(pts):
        g = pop(prog(t, 0.2 + 0.35 * i, 0.5))
        x = 220 + i * 215
        top = 900 - int((120 + 300 * h) * g)
        d.rounded_rectangle([x - 60, top, x + 60, 900], 20, fill=th["accent"] if i == 0 else SUN)
        text_c(d, (x, 950), lab, font(44, "semi"), WHITE)
    if t > 1.8:
        g = pop(prog(t, 1.8, 0.5))
        d.rounded_rectangle([170, 1040, 910, 1140], 40, fill=WHITE)
        text_c(d, (540, 1090), "days grow longer", font(int(54 * g) + 1), DARK)


SCENES = [
    dict(say="Srinagar gets under ten hours of daylight this week, Chennai over eleven. Why?",
         show="Srinagar gets under 10 hours of daylight this week, Chennai over 11. Why?", draw=s1),
    dict(say="Around twenty-second December, Earth's northern half tilts away from the Sun.",
         show="Around 22 December, Earth's northern half tilts away from the Sun.", draw=s2),
    dict(say="The Sun's direct rays fall far south, on the Tropic of Capricorn.", draw=s3),
    dict(say="So our Sun stays low, on a short path across the sky.", draw=s4),
    dict(say="The farther north you are, the shorter your day.", draw=s5),
    dict(say="This week brings the shortest day. After it, days grow longer till June.", draw=s6),
]

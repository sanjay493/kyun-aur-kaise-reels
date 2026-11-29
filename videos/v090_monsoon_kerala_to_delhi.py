import math
from engine import font, text_c, ease, pop, prog, clamp, W

SERIES = "india"
TITLE = "Why the monsoon reaches Delhi weeks after Kerala"
WHITE = (255, 255, 255)
RAIN = (120, 200, 255)

# IMD normal onset dates (1961-2019 data), PIB 15 Apr 2020. Positions roughly from lat/long.
CITIES = [  # name, lon, lat, date, day-of-June
    ("Thiruvananthapuram", 76.9, 8.5, "1 Jun", 1),
    ("Chennai", 80.3, 13.1, "4 Jun", 4),
    ("Mumbai", 72.9, 19.1, "11 Jun", 11),
    ("Kolkata", 88.4, 22.6, "11 Jun", 11),
    ("Delhi", 77.2, 28.6, "27 Jun", 27),
    ("Jaipur", 75.8, 26.9, "1 Jul", 31),
]


def pos(lon, lat):
    x = 180 + (lon - 70) * 38
    y = 1150 - (lat - 7) * 25
    return x, y


def cloud(d, x, y, s=1.0, a=255):
    col = (235, 240, 250, a)
    for dx, dy, r in ((-40, 0, 38), (0, -20, 48), (45, 0, 38)):
        d.ellipse([x + (dx - r) * s, y + (dy - r) * s, x + (dx + r) * s, y + (dy + r) * s], fill=col)


def city_map(d, th, day, label_dates=True, only=None):
    for name, lon, lat, date, dd in CITIES:
        if only and name not in only:
            continue
        x, y = pos(lon, lat)
        wet = day >= dd
        r = 20 if wet else 14
        d.ellipse([x - r, y - r, x + r, y + r], fill=RAIN if wet else (255, 255, 255, 90), outline=WHITE, width=3)
        short = "Kerala" if name == "Thiruvananthapuram" else name
        anchor = "rm" if name in ("Mumbai", "Jaipur") else "lm"
        dx = -32 if anchor == "rm" else 32
        text_c(d, (x + dx, y - 14), short, font(40, "bold"), WHITE, anchor=anchor)
        if label_dates and wet:
            text_c(d, (x + dx, y + 30), date, font(38, "semi"), th["accent"], anchor=anchor)
        if wet:
            for i in range(3):
                yy = y - 90 + ((i * 17 + day * 9) % 40)
                d.line([(x - 20 + i * 20, yy), (x - 26 + i * 20, yy + 18)], fill=RAIN, width=4)


def s1(img, d, t, T, th):
    text_c(d, (540, 340), "Kerala: early June", font(60, "bold"), WHITE)
    text_c(d, (540, 420), "Delhi: late June. Why?", font(60, "bold"), th["accent"])
    city_map(d, th, 1 if t < 1.2 else 27, label_dates=False, only=("Thiruvananthapuram", "Delhi"))


def s2(img, d, t, T, th):
    text_c(d, (540, 340), "First stop: Kerala", font(62, "bold"), WHITE)
    x, y = pos(76.9, 8.5)
    k = ease(prog(t, 0.1, 1.0))
    cloud(d, x - 250 + 250 * k, y - 120, 0.9)
    city_map(d, th, 1 if t > 1.1 else 0)
    if t > 1.3:
        text_c(d, (540, 520), "around 1 June", font(56, "bold"), th["accent"])


def s3(img, d, t, T, th):
    text_c(d, (540, 340), "Then across the country", font(58, "bold"), WHITE)
    day = 1 + int(10 * ease(prog(t, 0.2, 2.0)))
    city_map(d, th, day)
    text_c(d, (540, 420), f"{day} June", font(54, "bold"), th["accent"])


def s4(img, d, t, T, th):
    text_c(d, (540, 340), "Delhi and Jaipur", font(60, "bold"), WHITE)
    day = 11 + int(20 * ease(prog(t, 0.1, 1.3)))
    city_map(d, th, day)
    lab = f"{day} June" if day <= 30 else "1 July"
    text_c(d, (540, 420), lab, font(54, "bold"), th["accent"])


def s5(img, d, t, T, th):
    text_c(d, (540, 340), "IMD normal dates", font(64, "bold"), th["accent"])
    rows = [("Kerala", "1 Jun"), ("Chennai", "4 Jun"), ("Mumbai", "11 Jun"), ("Kolkata", "11 Jun"),
            ("Delhi", "27 Jun"), ("Jaipur", "1 Jul")]
    for i, (c, dt) in enumerate(rows):
        if t > 0.15 * i:
            y = 470 + i * 95
            d.rounded_rectangle([200, y - 40, 880, y + 40], 20, fill=(255, 255, 255, 28))
            text_c(d, (240, y), c, font(48, "semi"), WHITE, anchor="lm")
            text_c(d, (840, y), dt, font(48, "bold"), th["accent"], anchor="rm")
    if t > 1.2:
        text_c(d, (540, 1100), "from data for 1961–2019", font(46, "reg"), th["soft"])


def s6(img, d, t, T, th):
    d.rounded_rectangle([90, 330, W - 90, 1100], 50, fill=(255, 255, 255, 30), outline=th["accent"], width=6)
    g = pop(prog(t, 0.1, 0.45))
    text_c(d, (540, 560), "Kerala first,", font(int(84 * g) + 1, "bold"), WHITE)
    if t > 0.5:
        g2 = pop(prog(t, 0.5, 0.45))
        text_c(d, (540, 740), "Delhi weeks later", font(int(78 * g2) + 1, "bold"), th["accent"])
    for i in range(6):
        cloud(d, 200 + i * 136, 960 + 10 * math.sin(t * 2 + i), 0.5, 160)


SCENES = [
    dict(say="Why does the monsoon reach Delhi almost four weeks after Kerala?", draw=s1),
    dict(say="It first hits Kerala, at India's southern tip, around the first of June.",
         show="It first hits Kerala, at India's southern tip, around 1 June.", draw=s2),
    dict(say="Then it moves across the country. Mumbai and Kolkata: around the eleventh of June.",
         show="Then it moves across the country. Mumbai and Kolkata: around 11 June.", draw=s3),
    dict(say="Delhi: around the twenty-seventh of June. Jaipur: the first of July.",
         show="Delhi: around 27 June. Jaipur: 1 July.", draw=s4),
    dict(say="These are I.M.D.'s normal dates, from data for nineteen sixty-one to twenty nineteen.",
         show="These are IMD's normal dates, from data for 1961 to 2019.", draw=s5),
    dict(say="Kerala first, Delhi weeks later.", draw=s6),
]

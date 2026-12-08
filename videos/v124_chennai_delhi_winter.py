import math
from engine import font, text_c, ease, pop, prog, clamp, W

SERIES = "india"
TITLE = "Why December is chilly in Delhi but mild in Chennai"
WHITE, DARK = (255, 255, 255), (20, 30, 40)
COLD, WARM = (120, 190, 255), (255, 150, 80)
SEA = (60, 130, 210)
SKIN, HAIR = (225, 170, 130), (35, 25, 25)

# NCERT Class 9 Contemporary India I, ch. 4 Climate (cold weather season):
# Chennai average 24-25 °C; northern plains 10-15 °C. Positions roughly from lat/long.
DELHI = (77.2, 28.6)
CHENNAI = (80.3, 13.1)


def pos(lon, lat):
    return 180 + (lon - 68) * 25, 1180 - (lat - 6) * 26


# very rough outline of India (lon, lat), only for orientation
OUTLINE = [(68.4, 23.6), (69.6, 22.4), (70.4, 20.9), (72.6, 21.3), (72.8, 19.0), (73.4, 16.0), (74.6, 13.0),
           (75.8, 10.8), (76.6, 8.9), (77.5, 8.1), (78.2, 8.9), (79.3, 10.3), (79.9, 11.8), (80.3, 13.1),
           (80.1, 15.2), (81.2, 16.4), (82.3, 16.6), (84.8, 19.2), (86.6, 20.3), (87.0, 21.5), (88.2, 21.6),
           (89.0, 21.9), (88.7, 24.3), (88.0, 25.2), (89.0, 26.0), (89.8, 25.9), (92.0, 25.1), (91.2, 23.2),
           (92.4, 22.9), (93.3, 23.9), (94.2, 25.3), (95.2, 26.6), (96.8, 27.6), (95.5, 28.3), (94.0, 27.7),
           (92.0, 27.0), (89.8, 26.8), (88.8, 27.2), (88.1, 26.5), (85.5, 26.8), (84.0, 27.4), (81.1, 28.6),
           (80.0, 30.2), (78.8, 31.1), (78.5, 32.5), (79.5, 32.7), (78.3, 34.0), (77.5, 34.5), (75.5, 34.5),
           (74.0, 34.3), (74.6, 32.6), (75.3, 32.2), (74.6, 31.0), (73.9, 30.1), (72.4, 28.0), (70.6, 27.7),
           (69.6, 26.5), (70.2, 25.4), (70.9, 24.4), (69.8, 24.2), (68.6, 23.8)]


def india(d, sea_a=0):
    if sea_a:
        d.rounded_rectangle([110, pos(0, 23.5)[1], 970, 1190], 30, fill=SEA + (sea_a,))
    d.polygon([pos(*p) for p in OUTLINE], fill=(62, 88, 132), outline=(255, 255, 255, 140))


def person(d, cx, cy, sweater, s=1.0):
    d.ellipse([cx - 45 * s, cy - 150 * s, cx + 45 * s, cy - 60 * s], fill=SKIN)
    d.chord([cx - 47 * s, cy - 156 * s, cx + 47 * s, cy - 90 * s], 180, 360, fill=HAIR)
    if sweater:
        d.rounded_rectangle([cx - 70 * s, cy - 60 * s, cx + 70 * s, cy + 90 * s], 30 * s, fill=(200, 60, 70))
        for i in range(3):
            y = cy - 20 * s + i * 35 * s
            d.line([(cx - 60 * s, y), (cx + 60 * s, y)], fill=(240, 120, 120), width=int(5 * s))
        d.rounded_rectangle([cx - 80 * s, cy - 75 * s, cx + 80 * s, cy - 45 * s], 15 * s, fill=(240, 210, 80))
    else:
        d.rounded_rectangle([cx - 60 * s, cy - 60 * s, cx + 60 * s, cy + 90 * s], 20 * s, fill=(250, 250, 245))
        d.polygon([(cx - 20 * s, cy - 60 * s), (cx + 20 * s, cy - 60 * s), (cx, cy - 25 * s)], fill=SKIN)
    d.rectangle([cx - 50 * s, cy + 90 * s, cx + 50 * s, cy + 180 * s], fill=(50, 60, 110))


def city(d, lon, lat, name, col, label_side="r", sub=None, th=None):
    x, y = pos(lon, lat)
    d.ellipse([x - 22, y - 22, x + 22, y + 22], fill=col, outline=WHITE, width=4)
    anchor = "lm" if label_side == "r" else "rm"
    dx = 38 if label_side == "r" else -38
    text_c(d, (x + dx, y - 12), name, font(48, "bold"), WHITE, anchor=anchor)
    if sub:
        text_c(d, (x + dx, y + 40), sub, font(44, "bold"), col, anchor=anchor)


def s1(img, d, t, T, th):
    text_c(d, (540, 330), "December in India. Why?", font(62, "bold"), WHITE)
    for k, (lab, col, sw) in enumerate((("Delhi", COLD, True), ("Chennai", WARM, False))):
        cx = 300 + 480 * k
        d.rounded_rectangle([cx - 210, 430, cx + 210, 1150], 40, fill=col + (45,), outline=col, width=5)
        text_c(d, (cx, 490), lab, font(60, "bold"), col)
        g = pop(prog(t, 0.3 + 0.5 * k, 0.5))
        person(d, cx, 820, sw, 1.3 * g + 0.01)
        text_c(d, (cx, 1100), "sweater" if sw else "cotton shirt", font(48, "bold"), WHITE)


def s2(img, d, t, T, th):
    text_c(d, (540, 320), "Winter temperature falls", font(60, "bold"), WHITE)
    text_c(d, (540, 395), "from south to north", font(60, "bold"), th["accent"])
    india(d)
    k = ease(prog(t, 0.3, 1.6))
    # arrow from Chennai up to Delhi with gradient dots
    (x1, y1), (x2, y2) = pos(*CHENNAI), pos(*DELHI)
    for i in range(12):
        f = i / 11
        if f > k:
            break
        x, y = x1 + (x2 - x1) * f, y1 + (y2 - y1) * f
        col = tuple(int(WARM[j] + (COLD[j] - WARM[j]) * f) for j in range(3))
        d.ellipse([x - 16, y - 16, x + 16, y + 16], fill=col)
    city(d, *CHENNAI, "Chennai", WARM)
    city(d, *DELHI, "Delhi", COLD)
    text_c(d, (540, 1160), "(NCERT Class 9, Climate)", font(40, "semi"), th["soft"])


def bar(d, x, y_bot, lo, hi, col, lab, k):
    sc = 22  # px per °C
    d.line([(x - 90, y_bot), (x + 90, y_bot)], fill=WHITE, width=4)
    top = y_bot - hi * sc * k
    bot = y_bot - lo * sc * k
    d.rounded_rectangle([x - 70, top, x + 70, y_bot], 16, fill=col + (110,))
    d.rounded_rectangle([x - 70, top, x + 70, bot], 16, fill=col)
    text_c(d, (x, y_bot + 45), lab, font(48, "bold"), WHITE)


def s3(img, d, t, T, th):
    text_c(d, (540, 320), "Average winter temperature", font(56, "bold"), WHITE)
    k = ease(prog(t, 0.2, 1.0))
    bar(d, 330, 1100, 24, 25, WARM, "Chennai", k)
    bar(d, 750, 1100, 10, 15, COLD, "northern plains", k)
    if t > 1.0:
        g = pop(prog(t, 1.0, 0.5))
        text_c(d, (330, 1100 - 25 * 22 - 60), "24–25 °C", font(int(60 * g) + 1, "bold"), WARM)
        text_c(d, (750, 1100 - 15 * 22 - 60), "10–15 °C", font(int(60 * g) + 1, "bold"), COLD)


def s4(img, d, t, T, th):
    text_c(d, (540, 320), "Reason 1: nearer the equator", font(54, "bold"), WHITE)
    # equator line and the two cities; sun high over Chennai, low over Delhi
    india(d)
    city(d, *CHENNAI, "Chennai", WARM, sub="13° N")
    city(d, *DELHI, "Delhi", COLD, sub="29° N")
    k = ease(prog(t, 0.4, 1.0))
    xc, yc = pos(*CHENNAI)
    xd, yd = pos(*DELHI)
    # sun rays: steep on Chennai, slanting on Delhi
    sx1, sy1 = xc + 150, yc - 260 * k
    d.ellipse([sx1 - 40, sy1 - 40, sx1 + 40, sy1 + 40], fill=(255, 210, 80))
    d.line([(sx1, sy1 + 45), (xc + 20, yc - 30)], fill=(255, 210, 80), width=6)
    sx2, sy2 = xd - 220 * k, yd - 90 * k
    d.ellipse([sx2 - 32, sy2 - 32, sx2 + 32, sy2 + 32], fill=(255, 210, 80, 170))
    d.line([(sx2 + 30, sy2 + 15), (xd - 25, yd - 10)], fill=(255, 210, 80, 170), width=5)
    if t > 1.5:
        g = pop(prog(t, 1.5, 0.5))
        text_c(d, (540, 1150), "winter Sun higher in the sky", font(int(50 * g) + 1, "bold"), th["accent"])


def s5(img, d, t, T, th):
    text_c(d, (540, 320), "Reason 2: the sea", font(60, "bold"), WHITE)
    india(d, 90 + int(40 * math.sin(t * 2)))
    city(d, *CHENNAI, "Chennai", WARM)
    city(d, *DELHI, "Delhi", COLD)
    # waves near Chennai
    xc, yc = pos(*CHENNAI)
    for i in range(3):
        y = yc - 20 + i * 45
        x = xc + 330 + 15 * math.sin(t * 3 + i)
        d.arc([x, y - 15, x + 60, y + 15], 200, 340, fill=WHITE, width=4)
    if t > 0.9:
        g = pop(prog(t, 0.9, 0.5))
        text_c(d, (540, 400), "warms and cools slowly", font(int(52 * g) + 1, "bold"), th["accent"])
        text_c(d, (540, 1140), "keeps coasts mild", font(int(46 * g) + 1, "bold"), WHITE)


def s6(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.5))
    text_c(d, (540, 340), "Far north + far from sea", font(int(58 * g) + 1, "bold"), WHITE)
    india(d, 60)
    city(d, *CHENNAI, "Chennai", WARM, sub="mild")
    city(d, *DELHI, "Delhi", COLD, sub="chilly")
    xd, yd = pos(*DELHI)
    for i in range(10):  # cold flakes around Delhi
        a = math.pi * 0.6 + i * 0.09 * math.pi + t * 0.3
        r = 110 + 15 * math.sin(t * 2 + i)
        x, y = xd + r * math.cos(a), yd + r * math.sin(a)
        d.text((x, y), "*", font=font(40, "bold"), fill=COLD, anchor="mm")


SCENES = [
    dict(say="December: sweaters in Delhi, cotton shirts in Chennai. Why?", draw=s1),
    dict(say="N.C.E.R.T. says winter temperatures fall from south to north.",
         show="NCERT says winter temperatures fall from south to north.", draw=s2),
    dict(say="Chennai averages twenty-four to twenty-five degrees Celsius. The northern plains, ten to fifteen.",
         show="Chennai averages 24–25 °C. The northern plains, 10–15 °C.", draw=s3),
    dict(say="Reason one: Chennai is much nearer the equator, so the winter Sun stays higher.", draw=s4),
    dict(say="Reason two: the sea. It warms and cools slowly, keeping the coast mild.", draw=s5),
    dict(say="Far north and far from the sea, Delhi feels the chill.", draw=s6),
]

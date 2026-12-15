from engine import font, text_c, ease, pop, prog

SERIES = "india"
TITLE = "Why is an ocean named after India?"
WHITE, DARK = (255, 255, 255), (25, 30, 45)
SEA, SEA2 = (40, 110, 170), (60, 135, 195)
LAND, COAST = (215, 190, 130), (255, 235, 170)
SHIP = (240, 240, 245)

# A deliberately simplified sketch of the southern peninsula only (no borders), not a map.
PEN = [(250, 300), (830, 300), (800, 420), (720, 520), (640, 680), (575, 830), (545, 880), (515, 830),
       (450, 690), (390, 540), (330, 420)]


def sea(d, top=290, bottom=1180):
    d.rounded_rectangle([70, top, 1010, bottom], 40, fill=SEA)
    for i in range(6):
        y = top + 120 + i * 130
        for x in range(130, 980, 170):
            d.arc([x, y, x + 60, y + 30], 200, 340, fill=SEA2, width=5)


def peninsula(d, k=1.0, coast=0.0):
    d.polygon(PEN, fill=LAND)
    if coast > 0:
        pts = PEN[1:]
        n = coast * (len(pts) - 1)
        for i in range(len(pts) - 1):
            if i >= n:
                break
            f = min(1.0, n - i)
            (x1, y1), (x2, y2) = pts[i], pts[i + 1]
            d.line([(x1, y1), (x1 + (x2 - x1) * f, y1 + (y2 - y1) * f)], fill=COAST, width=12)
            d.ellipse([x1 - 6, y1 - 6, x1 + 6, y1 + 6], fill=COAST)


def ship(d, x, y, s=1.0):
    d.polygon([(x - 50 * s, y), (x + 50 * s, y), (x + 34 * s, y + 26 * s), (x - 34 * s, y + 26 * s)], fill=SHIP)
    d.rectangle([x - 6 * s, y - 50 * s, x + 2 * s, y], fill=SHIP)
    d.polygon([(x + 2 * s, y - 50 * s), (x + 40 * s, y - 14 * s), (x + 2 * s, y - 14 * s)], fill=(255, 160, 60))


def s1(img, d, t, T, th):
    names = [("Pacific", 0.1), ("Atlantic", 0.5), ("Arctic", 0.9)]
    for i, (n, st) in enumerate(names):
        g = pop(prog(t, st, 0.4))
        text_c(d, (540, 380 + i * 120), n, font(int(64 * g) + 1, "semi"), th["soft"])
    if t > 1.4:
        g = pop(prog(t, 1.4, 0.5))
        d.rounded_rectangle([200, 760, 880, 900], 40, fill=th["accent"])
        text_c(d, (540, 830), "INDIAN", font(int(84 * g) + 1), DARK)
    if t > 2.2:
        text_c(d, (540, 1020), "named after a country?", font(int(56 * pop(prog(t, 2.2, 0.5))) + 1, "semi"),
               WHITE)


def s2(img, d, t, T, th):
    sea(d)
    k = ease(prog(t, 0.1, 1.0))
    # slide the peninsula down into the sea
    dy = int(-200 * (1 - k))
    d.polygon([(x, y + dy) for x, y in PEN], fill=LAND)
    text_c(d, (540, 1060), "Indian Ocean", font(60), WHITE)
    text_c(d, (540, 1140), "simplified sketch, not to scale", font(30, "reg"), (200, 220, 240))
    if t > 1.2:
        g = pop(prog(t, 1.2, 0.5))
        text_c(d, (540, 350), "India", font(int(56 * g) + 1), DARK)


def s3(img, d, t, T, th):
    sea(d)
    peninsula(d, coast=ease(prog(t, 0.2, 1.6)))
    if t > 1.0:
        g = pop(prog(t, 1.0, 0.5))
        d.rounded_rectangle([140, 960, 940, 1110], 30, fill=WHITE)
        text_c(d, (540, 1010), "coastline incl. islands", font(int(40 * g) + 1, "semi"), DARK)
        text_c(d, (540, 1068), "≈ 7,500 km", font(int(58 * g) + 1, "sym"), (200, 100, 20))


def s4(img, d, t, T, th):
    sea(d)
    peninsula(d, coast=1.0)
    g = pop(prog(t, 0.4, 0.5))
    d.rounded_rectangle([140, 930, 940, 1120], 30, fill=WHITE)
    text_c(d, (540, 990), "No other country's coastline", font(int(42 * g) + 1, "semi"), DARK)
    text_c(d, (540, 1055), "on this ocean is as long", font(int(42 * g) + 1, "semi"), (200, 100, 20))


def s5(img, d, t, T, th):
    sea(d)
    peninsula(d)
    text_c(d, (160, 360), "Europe", font(38), WHITE)
    text_c(d, (930, 360), "East", font(38), WHITE)
    text_c(d, (930, 405), "Asia", font(38), WHITE)
    # route curving below the peninsula
    pts = [(140, 440), (260, 760), (545, 1040), (820, 760), (940, 440)]
    d.line(pts, fill=(255, 220, 120), width=8, joint="curve")
    k = (t * 0.25) % 1.0
    seg = min(3, int(k * 4))
    f = k * 4 - seg
    (x1, y1), (x2, y2) = pts[seg], pts[seg + 1]
    ship(d, x1 + (x2 - x1) * f, y1 + (y2 - y1) * f - 20)
    text_c(d, (540, 1130), "sea routes pass close by", font(40, "semi"), WHITE)


def s6(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.5))
    text_c(d, (540, 420), "Central place", font(int(76 * g) + 1), WHITE)
    text_c(d, (540, 520), "+ longest coastline", font(int(64 * g) + 1, "semi"), th["soft"])
    if t > 0.9:
        g2 = pop(prog(t, 0.9, 0.5))
        d.rounded_rectangle([140, 680, 940, 860], 40, fill=th["accent"])
        text_c(d, (540, 770), "= Indian Ocean", font(int(80 * g2) + 1), DARK)


SCENES = [
    dict(say="Pacific, Atlantic, Arctic, and Indian. Why is an ocean named after a country?", draw=s1),
    dict(say="India is a southward extension of Asia, reaching deep into this ocean.", draw=s2),
    dict(say="Its coastline, with the islands, is about seven thousand five hundred kilometres.",
         show="Its coastline, with the islands, is about 7,500 km.", draw=s3),
    dict(say="No other country has a coastline as long on this ocean.", draw=s4),
    dict(say="And the sea routes linking Europe and East Asia pass right by it.", draw=s5),
    dict(say="That central place is why the ocean carries India's name.", draw=s6),
]

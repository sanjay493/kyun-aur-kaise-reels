from engine import font, text_c, ease, pop, prog

SERIES = "safe"
TITLE = "Viral 'today' photo? Check its age first"
WHITE, DARK = (255, 255, 255), (25, 30, 40)
PHONE, SCREEN = (30, 32, 40), (240, 244, 250)
WATER, SKY, HOUSE = (80, 140, 200), (170, 200, 230), (200, 120, 90)
RED, GREEN = (240, 90, 90), (90, 210, 130)


def photo(d, x0, y0, w, h):
    """A simple drawn 'flood photo': sky, a house, water."""
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=SKY)
    hx, hy = x0 + w * 0.5, y0 + h * 0.45
    d.rectangle([hx - w * 0.18, hy, hx + w * 0.18, hy + h * 0.35], fill=HOUSE)
    d.polygon([(hx - w * 0.24, hy), (hx + w * 0.24, hy), (hx, hy - h * 0.22)], fill=(150, 70, 60))
    d.rectangle([x0, y0 + h * 0.62, x0 + w, y0 + h], fill=WATER)
    for i in range(4):
        yy = y0 + h * (0.7 + 0.07 * i)
        d.line([(x0 + w * 0.1, yy), (x0 + w * 0.9, yy)], fill=(160, 200, 240), width=3)


def phone(d, cx, cy, s=1.0):
    w, h = 230 * s, 400 * s
    d.rounded_rectangle([cx - w, cy - h, cx + w, cy + h], int(40 * s), fill=PHONE)
    d.rounded_rectangle([cx - w + 18 * s, cy - h + 40 * s, cx + w - 18 * s, cy + h - 40 * s], int(20 * s), fill=SCREEN)
    return cx - w + 18 * s, cy - h + 40 * s, 2 * (w - 18 * s), 2 * (h - 40 * s)


def s1(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.5))
    x, y, w, h = phone(d, 540, 760, 0.95 * g + 0.01)
    if g > 0.9:
        text_c(d, (540, y + 50), "Forwarded many times", font(30, "semi"), (120, 120, 130))
        photo(d, x + 30, y + 90, w - 60, 330)
        text_c(d, (540, y + 480), "\"Flood in our city", font(38), DARK)
        text_c(d, (540, y + 530), "TODAY!!\"", font(38), RED)
    if t > 1.2:
        text_c(d, (540, 330), "Is it really from today?", font(60), th["accent"])


def s2(img, d, t, T, th):
    text_c(d, (540, 330), "Old photo, new claim", font(70), WHITE)
    k = ease(prog(t, 0.2, 0.7))
    photo(d, 300, 520, 480, 340)
    # stamp "2019?" style label, generic: "years ago"
    if k > 0:
        d.rounded_rectangle([600 - 20, 470, 840, 560], 20, fill=(60, 60, 70), outline=WHITE, width=4)
        text_c(d, (710, 515), "years ago", font(40), WHITE)
    if t > 1.0:
        g = pop(prog(t, 1.0, 0.5))
        text_c(d, (540, 980), "comes back again", font(int(56 * g) + 1, "semi"), th["soft"])
        text_c(d, (540, 1060), "with a new story", font(int(56 * g) + 1, "semi"), th["soft"])


def s3(img, d, t, T, th):
    text_c(d, (540, 330), "Search with the image", font(66), WHITE)
    photo(d, 340, 480, 400, 280)
    # lens icon
    g = pop(prog(t, 0.4, 0.5))
    cx, cy = 700, 720
    d.ellipse([cx - 70 * g, cy - 70 * g, cx + 70 * g, cy + 70 * g], outline=th["accent"], width=14)
    d.line([(cx + 50 * g, cy + 50 * g), (cx + 120 * g, cy + 120 * g)], fill=th["accent"], width=18)
    if t > 1.0:
        g2 = pop(prog(t, 1.0, 0.5))
        text_c(d, (540, 970), "Google Lens", font(int(66 * g2) + 1), th["accent"])
        text_c(d, (540, 1060), "(search by image)", font(int(46 * g2) + 1, "semi"), th["soft"])


def s4(img, d, t, T, th):
    text_c(d, (540, 330), "Same picture found on:", font(62), WHITE)
    rows = ("news site", "blog", "old post")
    for i, lab in enumerate(rows):
        g = pop(prog(t, 0.3 + 0.35 * i, 0.5))
        if g <= 0:
            continue
        y = 500 + i * 200
        d.rounded_rectangle([160, y - 70 * g, 920, y + 70 * g], 24, fill=(255, 255, 255, 30), outline=th["soft"], width=4)
        photo(d, 190, y - 50, 120, 100)
        text_c(d, (560, y), lab, font(int(52 * g) + 1, "semi"), WHITE)


def s5(img, d, t, T, th):
    text_c(d, (540, 330), "'About this image'", font(68), th["accent"])
    g = pop(prog(t, 0.3, 0.5))
    d.rounded_rectangle([160, 470, 920, 860], 30, fill=(20, 30, 50), outline=WHITE, width=5)
    text_c(d, (540, 560), "Google first saw it:", font(int(50 * g) + 1, "semi"), th["soft"])
    if t > 1.0:
        g2 = pop(prog(t, 1.0, 0.5))
        text_c(d, (540, 690), "years ago", font(int(90 * g2) + 1), RED)
    text_c(d, (540, 1000), "where available", font(42, "semi"), th["soft"])


def s6(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.5))
    text_c(d, (540, 340), "Not today's news", font(int(74 * g) + 1), RED)
    if t > 0.8:
        g2 = pop(prog(t, 0.8, 0.5))
        d.rounded_rectangle([200, 560, 880, 720], 40, fill=GREEN)
        text_c(d, (540, 640), "1. Check", font(int(70 * g2) + 1), DARK)
    if t > 1.5:
        g3 = pop(prog(t, 1.5, 0.5))
        d.rounded_rectangle([200, 780, 880, 940], 40, fill=(255, 255, 255))
        text_c(d, (540, 860), "2. Then share", font(int(70 * g3) + 1), DARK)


SCENES = [
    dict(say="A flood photo is going viral as today's news. But is it from today?", draw=s1),
    dict(say="Old photos often come back with new claims.", draw=s2),
    dict(say="Before you forward it, search with the image itself, using Google Lens.", draw=s3),
    dict(say="The results show other websites that have the same picture.", draw=s4),
    dict(say="Where available, 'About this image' shows when Google first saw it.", draw=s5),
    dict(say="If it was online years ago, it isn't today's news. Check first, then share.", draw=s6),
]

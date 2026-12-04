from engine import font, text_c, ease, pop, prog, clamp, W

SERIES = "india"
TITLE = "Why does India celebrate maths on 22 December?"
WHITE, DARK = (255, 255, 255), (20, 30, 40)
CREAM, INK = (250, 240, 215), (60, 45, 30)
TAXI, BLACK = (255, 205, 40), (25, 25, 30)
GREEN, GREY = (110, 220, 140), (150, 160, 175)


def calendar(d, cx, cy, g, th):
    w, h = 360 * g, 400 * g
    if g <= 0.02:
        return
    d.rounded_rectangle([cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2], int(30 * g) + 1, fill=WHITE)
    d.rounded_rectangle([cx - w / 2, cy - h / 2, cx + w / 2, cy - h / 2 + 100 * g], int(30 * g) + 1,
                        fill=th["accent"])
    d.rectangle([cx - w / 2, cy - h / 2 + 60 * g, cx + w / 2, cy - h / 2 + 100 * g], fill=th["accent"])
    text_c(d, (cx, cy - h / 2 + 52 * g), "DECEMBER", font(int(46 * g) + 1, "bold"), WHITE)
    text_c(d, (cx, cy + 50 * g), "22", font(int(190 * g) + 1, "bold"), DARK)


def s1(img, d, t, T, th):
    calendar(d, 540, 620, pop(prog(t, 0.1, 0.6)), th)
    if t > 1.0:
        g = pop(prog(t, 1.0, 0.5))
        text_c(d, (540, 920), "Why celebrate", font(int(66 * g) + 1, "bold"), WHITE)
        text_c(d, (540, 1010), "MATHS today?", font(int(76 * g) + 1, "bold"), th["accent"])


def s2(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.5))
    text_c(d, (540, 330), "Srinivasa", font(int(70 * g) + 1, "bold"), WHITE)
    text_c(d, (540, 420), "Ramanujan", font(int(96 * g) + 1, "bold"), th["accent"])
    if t > 0.8:
        g2 = pop(prog(t, 0.8, 0.5))
        d.rounded_rectangle([200, 540, 880, 760], 40, fill=(255, 255, 255, 35), outline=th["soft"], width=4)
        text_c(d, (540, 600), "Born 22 December 1887", font(int(50 * g2) + 1, "bold"), WHITE)
        text_c(d, (540, 690), "Erode, Tamil Nadu", font(int(46 * g2) + 1, "semi"), th["soft"])
    if t > 1.8:
        g3 = pop(prog(t, 1.8, 0.5))
        d.rounded_rectangle([150, 870, 930, 1030], 40, fill=th["accent"])
        text_c(d, (540, 920), "His birthday =", font(int(44 * g3) + 1, "semi"), DARK)
        text_c(d, (540, 985), "National Mathematics Day", font(int(52 * g3) + 1, "bold"), DARK)


def s3(img, d, t, T, th):
    text_c(d, (540, 320), "1913", font(90, "bold"), th["accent"])
    # letter flying from India (left) to Cambridge (right)
    d.rounded_rectangle([90, 520, 400, 700], 30, fill=(255, 255, 255, 30), outline=th["soft"], width=3)
    text_c(d, (245, 610), "India", font(52, "bold"), WHITE)
    d.rounded_rectangle([680, 520, 990, 700], 30, fill=(255, 255, 255, 30), outline=th["soft"], width=3)
    text_c(d, (835, 585), "Cambridge", font(44, "bold"), WHITE)
    text_c(d, (835, 645), "G. H. Hardy", font(38, "semi"), th["soft"])
    k = ease(prog(t, 0.3, 1.4))
    x = 330 + (750 - 330) * k
    y = 470 - 90 * (1 - (2 * k - 1) ** 2)
    d.rectangle([x - 60, y - 40, x + 60, y + 40], fill=CREAM, outline=INK, width=4)
    d.line([(x - 60, y - 40), (x, y + 5), (x + 60, y - 40)], fill=INK, width=4)
    if t > 1.9:
        g = pop(prog(t, 1.9, 0.5))
        text_c(d, (540, 880), "A letter full of", font(int(56 * g) + 1, "bold"), WHITE)
        text_c(d, (540, 960), "new results", font(int(64 * g) + 1, "bold"), th["accent"])
        text_c(d, (540, 1060), "Soon: working together", font(int(46 * g) + 1, "semi"), th["soft"])


def taxi(d, cx, cy, g):
    if g <= 0.02:
        return
    s = g
    d.rounded_rectangle([cx - 300 * s, cy - 60 * s, cx + 300 * s, cy + 90 * s], int(40 * s) + 1, fill=TAXI)
    d.polygon([(cx - 170 * s, cy - 60 * s), (cx - 110 * s, cy - 170 * s), (cx + 120 * s, cy - 170 * s),
               (cx + 190 * s, cy - 60 * s)], fill=TAXI)
    d.polygon([(cx - 140 * s, cy - 68 * s), (cx - 95 * s, cy - 150 * s), (cx - 10 * s, cy - 150 * s),
               (cx - 10 * s, cy - 68 * s)], fill=(170, 210, 240))
    d.polygon([(cx + 10 * s, cy - 68 * s), (cx + 10 * s, cy - 150 * s), (cx + 105 * s, cy - 150 * s),
               (cx + 160 * s, cy - 68 * s)], fill=(170, 210, 240))
    for wx in (-180, 180):
        d.ellipse([cx + (wx - 60) * s, cy + 40 * s, cx + (wx + 60) * s, cy + 160 * s], fill=BLACK)
        d.ellipse([cx + (wx - 25) * s, cy + 75 * s, cx + (wx + 25) * s, cy + 125 * s], fill=GREY)
    d.rounded_rectangle([cx - 120 * s, cy - 20 * s, cx + 120 * s, cy + 60 * s], int(12 * s) + 1, fill=WHITE,
                        outline=BLACK, width=4)
    text_c(d, (cx, cy + 20 * s), "1729", font(int(64 * s) + 1, "bold"), BLACK)


def s4(img, d, t, T, th):
    taxi(d, 540, 640, pop(prog(t, 0.1, 0.6)))
    if t > 1.1:
        g = pop(prog(t, 1.1, 0.5))
        d.rounded_rectangle([240, 880, 840, 1010], 60, fill=WHITE)
        d.polygon([(400, 880), (440, 820), (470, 880)], fill=WHITE)
        text_c(d, (540, 945), "“A dull number”", font(int(56 * g) + 1, "bold"), DARK)
        text_c(d, (540, 1080), "— Hardy", font(int(40 * g) + 1, "semi"), th["soft"])


def s5(img, d, t, T, th):
    text_c(d, (540, 330), "Not dull at all!", font(70, "bold"), th["accent"])
    g = pop(prog(t, 0.4, 0.5))
    if g > 0:
        d.rounded_rectangle([120, 450, 960, 590], 40, fill=(255, 255, 255, 35))
        text_c(d, (540, 520), "1³ + 12³ = 1729", font(int(76 * g) + 1, "bold"), WHITE)
    g2 = pop(prog(t, 1.2, 0.5))
    if g2 > 0:
        d.rounded_rectangle([120, 630, 960, 770], 40, fill=(255, 255, 255, 35))
        text_c(d, (540, 700), "9³ + 10³ = 1729", font(int(76 * g2) + 1, "bold"), WHITE)
    if t > 2.2:
        g3 = pop(prog(t, 2.2, 0.5))
        text_c(d, (540, 880), "Smallest number that's a sum", font(int(48 * g3) + 1, "bold"), WHITE)
        text_c(d, (540, 950), "of two cubes in two ways", font(int(48 * g3) + 1, "bold"), WHITE)
        text_c(d, (540, 1060), "1 + 1728  =  729 + 1000", font(int(42 * g3) + 1, "semi"), th["soft"])


def s6(img, d, t, T, th):
    d.rounded_rectangle([90, 420, W - 90, 1080], 50, fill=(255, 255, 255, 30), outline=th["accent"], width=6)
    g = pop(prog(t, 0.1, 0.5))
    text_c(d, (540, 580), "Even a “dull” number", font(int(62 * g) + 1, "bold"), WHITE)
    if t > 0.7:
        g2 = pop(prog(t, 0.7, 0.5))
        text_c(d, (540, 720), "can hide something", font(int(62 * g2) + 1, "bold"), WHITE)
        text_c(d, (540, 850), "beautiful", font(int(100 * g2) + 1, "bold"), th["accent"])
    if t > 1.4:
        g3 = pop(prog(t, 1.4, 0.5))
        text_c(d, (540, 990), "1729", font(int(60 * g3) + 1, "bold"), th["soft"])


SCENES = [
    dict(say="Why does India celebrate maths on twenty-second December?",
         show="Why does India celebrate maths on 22 December?", draw=s1),
    dict(say="It's Srinivasa Ramanujan's birthday. Born in eighteen eighty-seven, in Erode, Tamil Nadu.",
         show="It's Srinivasa Ramanujan's birthday. Born in 1887, in Erode, Tamil Nadu.", draw=s2),
    dict(say="In nineteen thirteen, he wrote to G. H. Hardy in Cambridge, and soon worked with him.",
         show="In 1913, he wrote to G. H. Hardy in Cambridge, and soon worked with him.", draw=s3),
    dict(say="Hardy said his taxi's number, seventeen twenty-nine, was dull.",
         show="Hardy said his taxi's number, 1729, was dull.", draw=s4),
    dict(say="Ramanujan disagreed. It's the smallest number that's a sum of two cubes in two different ways.",
         draw=s5),
    dict(say="Even a dull number can hide something beautiful.", draw=s6),
]

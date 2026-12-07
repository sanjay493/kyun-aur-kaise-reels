import math
from engine import font, text_c, ease, pop, prog, clamp, W

SERIES = "teen"
TITLE = "How heavy should your school bag be?"
WHITE, DARK = (255, 255, 255), (20, 30, 40)
SKIN = (240, 190, 150)
BAG, BAG2 = (70, 120, 210), (45, 85, 160)
RED, GREEN = (255, 95, 95), (110, 220, 130)


def bag(d, x, y, s=1.0, col=BAG):
    """School bag centred at x, bottom at y."""
    w, h = 140 * s, 260 * s
    d.arc([x - 60 * s, y - h - 50 * s, x + 60 * s, y - h + 30 * s], 180, 360, fill=col, width=int(14 * s))
    d.rounded_rectangle([x - w, y - h, x + w, y], int(40 * s), fill=col)
    d.rounded_rectangle([x - w * 0.7, y - h * 0.45, x + w * 0.7, y - h * 0.08], int(20 * s), fill=BAG2)
    d.line([(x - w * 0.5, y - h * 0.45), (x + w * 0.5, y - h * 0.45)], fill=(230, 230, 240), width=int(5 * s))


def scale(d, x, y, text, th):
    d.rounded_rectangle([x - 170, y, x + 170, y + 70], 20, fill=(220, 225, 235))
    d.rounded_rectangle([x - 90, y + 12, x + 90, y + 58], 10, fill=DARK)
    text_c(d, (x, y + 35), text, font(34, "bold"), th["accent"])


def kid(d, x, y, lean=0.0, bag_s=0.0, one_strap=False):
    """Kid standing with feet at y. lean > 0 bends forward. bag_s > 0 draws a bag on the back."""
    hx = x + 60 * lean
    if bag_s:
        bag(d, x - 110, y - 190, bag_s, BAG)
    d.rounded_rectangle([x - 70, y - 420, x + 70, y - 170], 40, fill=(250, 250, 255))
    d.rectangle([x - 60, y - 170, x - 15, y], fill=(60, 70, 110))
    d.rectangle([x + 15, y - 170, x + 60, y], fill=(60, 70, 110))
    d.ellipse([hx - 75, y - 580, hx + 75, y - 430], fill=SKIN)
    d.chord([hx - 78, y - 590, hx + 78, y - 480], 180, 360, fill=(35, 25, 25))
    if bag_s:
        if one_strap:
            d.line([(x - 40, y - 410), (x + 40, y - 260)], fill=BAG2, width=16)
        else:
            d.line([(x - 50, y - 410), (x - 50, y - 250)], fill=BAG2, width=16)
            d.line([(x + 50, y - 410), (x + 50, y - 250)], fill=BAG2, width=16)


def s1(img, d, t, T, th):
    text_c(d, (540, 340), "Your school bag", font(68, "bold"), WHITE)
    bag(d, 540, 930, 1.2)
    scale(d, 540, 940, "? kg", th)
    if t > 1.0:
        g = pop(prog(t, 1.0, 0.5))
        text_c(d, (540, 1110), "how heavy is OK?", font(int(60 * g) + 1, "bold"), th["accent"])


def s2(img, d, t, T, th):
    text_c(d, (540, 340), "School Bag Policy 2020", font(62, "bold"), WHITE)
    # one-tenth: 10 blocks, one highlighted
    for i in range(10):
        x = 160 + 78 * i
        g = pop(prog(t, 0.2 + 0.08 * i, 0.4))
        col = th["accent"] if i == 0 else (255, 255, 255, 70)
        d.rounded_rectangle([x, 640 - 90 * g, x + 66, 640 + 90 * g], 14, fill=col)
    if t > 1.2:
        g = pop(prog(t, 1.2, 0.5))
        text_c(d, (540, 880), "bag ≈ 10%", font(int(100 * g) + 1, "bold"), th["accent"])
        text_c(d, (540, 1010), "of your body weight", font(int(56 * g) + 1, "semi"), WHITE)


def s3(img, d, t, T, th):
    text_c(d, (540, 340), "Quick check", font(68, "bold"), WHITE)
    kid(d, 330, 1070)
    g = pop(prog(t, 0.3, 0.5))
    text_c(d, (330, 1130), "40 kg", font(int(60 * g) + 1, "bold"), WHITE)
    if t > 1.0:
        g2 = pop(prog(t, 1.0, 0.5))
        text_c(d, (560, 760), "→", font(int(90 * g2) + 1, "sym"), WHITE)
        bag(d, 790, 980, 0.9 * g2 + 0.01)
        text_c(d, (790, 1060), "about 4 kg", font(int(56 * g2) + 1, "bold"), th["accent"])


def s4(img, d, t, T, th):
    text_c(d, (540, 340), "Too heavy?", font(68, "bold"), WHITE)
    k = ease(prog(t, 0.2, 1.0))
    kid(d, 560, 1100, lean=k, bag_s=1.15)
    if t > 1.0:
        g = pop(prog(t, 1.0, 0.5))
        for (x, y) in [(700, 560), (720, 700), (500, 760)]:
            d.line([(x - 25, y - 25), (x + 25, y + 25)], fill=RED, width=8)
            d.line([(x - 25, y + 25), (x + 25, y - 25)], fill=RED, width=8)
        text_c(d, (840, 470), "backache", font(int(56 * g) + 1, "bold"), RED)


def s5(img, d, t, T, th):
    text_c(d, (540, 340), "Both straps", font(68, "bold"), WHITE)
    kid(d, 300, 1080, bag_s=0.9, one_strap=True)
    kid(d, 780, 1080, bag_s=0.9)
    g = pop(prog(t, 0.6, 0.5))
    text_c(d, (300, 1140), "✗", font(int(80 * g) + 1, "sym"), RED)
    text_c(d, (780, 1140), "✓", font(int(80 * g) + 1, "sym"), GREEN)


def s6(img, d, t, T, th):
    text_c(d, (540, 340), "Pack by timetable", font(66, "bold"), WHITE)
    d.rounded_rectangle([110, 440, 520, 900], 24, fill=(255, 255, 255, 40), outline=WHITE, width=4)
    text_c(d, (315, 490), "TOMORROW", font(40, "bold"), th["accent"])
    for i, s in enumerate(["Maths", "Science", "English", "Hindi"]):
        text_c(d, (315, 570 + 80 * i), s, font(44, "semi"), WHITE)
    # extra books slide out of the bag
    bag(d, 780, 960, 1.0)
    k = ease(prog(t, 0.8, 1.0))
    for i, col in enumerate([(230, 120, 90), (120, 200, 140)]):
        x = 740 + 60 * i
        y = 690 - 120 * k
        d.rounded_rectangle([x - 26, y - 100, x + 26, y + 60], 8, fill=col)
    if t > 1.8:
        g = pop(prog(t, 1.8, 0.5))
        text_c(d, (780, 1060), "extras out", font(int(54 * g) + 1, "bold"), th["accent"])


def s7(img, d, t, T, th):
    d.rounded_rectangle([90, 420, W - 90, 1150], 50, fill=(255, 255, 255, 30), outline=th["accent"], width=6)
    g = pop(prog(t, 0.1, 0.5))
    bag(d, 540, 790, 0.9 * g + 0.01)
    if t > 0.6:
        g2 = pop(prog(t, 0.6, 0.5))
        text_c(d, (540, 900), "Lighter bag,", font(int(72 * g2) + 1, "bold"), WHITE)
        text_c(d, (540, 1010), "happier back", font(int(78 * g2) + 1, "bold"), th["accent"])


SCENES = [
    dict(say="How heavy should your school bag be?", draw=s1),
    dict(say="India's School Bag Policy twenty twenty says: about ten percent of your body weight.",
         show="India's School Bag Policy 2020 says: about 10% of your body weight.", draw=s2),
    dict(say="Weigh forty kilos? Then your bag should be about four kilos.",
         show="Weigh 40 kg? Then your bag should be about 4 kg.", draw=s3),
    dict(say="The policy calls heavy bags a common cause of backache in school children.", draw=s4),
    dict(say="Wear both padded straps, not just one shoulder.", draw=s5),
    dict(say="Pack by tomorrow's timetable and leave out extras.", draw=s6),
    dict(say="Lighter bag, happier back.", draw=s7),
]

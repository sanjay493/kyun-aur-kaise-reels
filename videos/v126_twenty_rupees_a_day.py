import math
from engine import font, text_c, ease, pop, prog, clamp, W

SERIES = "money"
TITLE = "₹20 a day = ₹7,300 a year"
WHITE, DARK = (255, 255, 255), (20, 30, 40)
NOTE = (205, 210, 110)       # ₹20 note, greenish yellow (RBI)
GOLD = (250, 196, 70)
GREEN = (90, 210, 120)


def note(d, cx, cy, s=1.0, txt="₹20"):
    d.rounded_rectangle([cx - 110 * s, cy - 55 * s, cx + 110 * s, cy + 55 * s], 12 * s, fill=NOTE, outline=WHITE, width=3)
    d.ellipse([cx + 30 * s, cy - 35 * s, cx + 90 * s, cy + 35 * s], outline=(255, 235, 210), width=int(4 * s))
    text_c(d, (cx - 40 * s, cy), txt, font(max(1, int(48 * s)), "bold"), DARK)


def samosa(d, cx, cy, s=1.0):
    d.polygon([(cx - 90 * s, cy + 60 * s), (cx + 90 * s, cy + 60 * s), (cx, cy - 80 * s)], fill=(225, 165, 70))
    d.line([(cx - 40 * s, cy + 10 * s), (cx + 40 * s, cy + 10 * s)], fill=(190, 120, 40), width=int(5 * s))


def s1(img, d, t, T, th):
    text_c(d, (540, 330), "Just ₹20 a day", font(68, "bold"), WHITE)
    samosa(d, 330, 760, 1.6)
    g = pop(prog(t, 0.5, 0.5))
    note(d, 760, 760, 1.2 * g + 0.01)
    if t > 1.5:
        g2 = pop(prog(t, 1.5, 0.5))
        text_c(d, (540, 1050), "Small, right?", font(int(64 * g2) + 1, "bold"), th["accent"])


def calendar(d, k, th):
    # 365 tiny squares filling in, row by row (25 columns x 15 rows = 375 slots)
    n = int(365 * k)
    for i in range(n):
        c, r = i % 25, i // 25
        x = 200 + c * 28
        y = 480 + r * 34
        d.rectangle([x, y, x + 22, y + 26], fill=th["accent"])


def s2(img, d, t, T, th):
    text_c(d, (540, 330), "× 365 days", font(74, "bold"), th["accent"])
    calendar(d, ease(prog(t, 0.2, 1.6)), th)
    text_c(d, (540, 1060), "every day of the year", font(46, "semi"), WHITE)


def s3(img, d, t, T, th):
    text_c(d, (540, 340), "₹20 × 365 =", font(70, "bold"), WHITE)
    g = pop(prog(t, 0.3, 0.6))
    text_c(d, (540, 520), "₹7,300", font(int(150 * g) + 1, "bold"), th["accent"])
    text_c(d, (540, 650), "a year!", font(int(70 * g) + 1, "bold"), WHITE)
    # stack of notes rising
    n = int(14 * ease(prog(t, 0.5, 1.5)))
    for i in range(n):
        note(d, 540 + (i % 2) * 14 - 7, 1080 - i * 22, 1.1)


def s4(img, d, t, T, th):
    text_c(d, (540, 340), "₹50 a day?", font(70, "bold"), WHITE)
    text_c(d, (540, 430), "₹50 × 365", font(52, "semi"), th["soft"])
    g = pop(prog(t, 0.6, 0.6))
    text_c(d, (540, 640), "₹18,250", font(int(140 * g) + 1, "bold"), th["accent"])
    text_c(d, (540, 760), "a year!", font(int(64 * g) + 1, "bold"), WHITE)
    # comparison bars
    k = ease(prog(t, 0.9, 1.0))
    for j, (lab, v) in enumerate((("₹20/day", 7300), ("₹50/day", 18250))):
        y = 930 + j * 120
        w = 560 * v / 18250 * k
        d.rounded_rectangle([300, y - 40, 300 + max(w, 1), y + 40], 18, fill=th["accent"] if j else GREEN)
        text_c(d, (280, y), lab, font(40, "bold"), WHITE, anchor="rm")


def s5(img, d, t, T, th):
    text_c(d, (540, 330), "RBI's Financial Diary", font(62, "bold"), WHITE)
    # diary page: goal -> daily amount
    d.rounded_rectangle([230, 430, 850, 1040], 26, fill=(250, 246, 232))
    text_c(d, (540, 510), "Big goal", font(52, "bold"), (40, 60, 120))
    k = ease(prog(t, 0.6, 1.2))
    y = 600 + 260 * k
    d.line([(540, 560), (540, y)], fill=(40, 60, 120), width=8)
    d.polygon([(510, y), (570, y), (540, y + 40)], fill=(40, 60, 120))
    if t > 1.4:
        g = pop(prog(t, 1.4, 0.5))
        text_c(d, (540, 950), "small daily amount", font(int(50 * g) + 1, "bold"), (180, 110, 20))
    if t > 2.2:
        g2 = pop(prog(t, 2.2, 0.5))
        text_c(d, (540, 1120), "works both ways", font(int(54 * g2) + 1, "bold"), th["accent"])


def s6(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.5))
    text_c(d, (540, 340), "Small daily amounts", font(int(64 * g) + 1, "bold"), WHITE)
    text_c(d, (540, 430), "become big yearly ones", font(int(60 * g) + 1, "bold"), th["accent"])
    if t > 0.9:
        g2 = pop(prog(t, 0.9, 0.5))
        # spend vs save jars
        for k, (lab, col) in enumerate((("spend", (255, 120, 100)), ("save", GREEN))):
            x = 330 + 420 * k
            d.rounded_rectangle([x - 120, 640, x + 120, 1020], 40, fill=(255, 255, 255, 50), outline=WHITE, width=5)
            h = 280 * g2
            d.rounded_rectangle([x - 105, 1005 - h, x + 105, 1005], 30, fill=col + (200,))
            text_c(d, (x, 1100), lab, font(56, "bold"), WHITE)
        text_c(d, (540, 830), "or", font(54, "bold"), WHITE)


SCENES = [
    dict(say="Twenty rupees a day for a samosa or a cold drink. Small, right?",
         show="₹20 a day for a samosa or a cold drink. Small, right?", draw=s1),
    dict(say="Now multiply by three hundred sixty-five days.", show="Now multiply by 365 days.", draw=s2),
    dict(say="That's seven thousand three hundred rupees a year!", show="That's ₹7,300 a year!", draw=s3),
    dict(say="Fifty rupees a day? Eighteen thousand two hundred fifty rupees a year.",
         show="₹50 a day? ₹18,250 a year.", draw=s4),
    dict(say="The R.B.I.'s Financial Diary turns big goals into small daily amounts. It works both ways.",
         show="The RBI's Financial Diary turns big goals into small daily amounts. It works both ways.", draw=s5),
    dict(say="Small daily amounts become big yearly ones. Spend them, or save them.", draw=s6),
]

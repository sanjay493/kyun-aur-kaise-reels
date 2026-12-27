import math
from engine import font, text_c, ease, pop, prog

SERIES = "english"
TITLE = "Diary or dairy?"
WHITE, DARK = (255, 255, 255), (25, 30, 45)
BOOK, BOOK2, PAGE, MILK, RED, GREEN = (90, 130, 220), (60, 95, 180), (250, 248, 240), (245, 245, 250), (240, 80, 80), (110, 210, 120)


def tag(d, y, s, col, g=1.0, size=50):
    f = font(int(size * g) + 1)
    tw = d.textlength(s, font=f)
    d.rounded_rectangle([540 - tw / 2 - 40, y - 50, 540 + tw / 2 + 40, y + 50], 40, fill=col)
    text_c(d, (540, y), s, f, DARK)


def word(d, cx, cy, s, hl, size, col=WHITE, hcol=None):
    f = font(size)
    x = cx - d.textlength(s, font=f) / 2
    for i, ch in enumerate(s):
        d.text((x, cy), ch, font=f, fill=(hcol if i in hl else col), anchor="lm")
        x += d.textlength(ch, font=f)


def diary(d, cx, cy, s=1.0, label="School Diary"):
    d.rounded_rectangle([cx - 150 * s, cy - 190 * s, cx + 150 * s, cy + 190 * s], int(18 * s), fill=BOOK)
    d.rectangle([cx - 150 * s, cy - 190 * s, cx - 115 * s, cy + 190 * s], fill=BOOK2)
    d.rounded_rectangle([cx - 90 * s, cy - 110 * s, cx + 120 * s, cy - 30 * s], int(10 * s), fill=PAGE)
    text_c(d, (cx + 15 * s, cy - 70 * s), label, font(int(28 * s) + 1, "semi"), DARK)


def glass(d, cx, cy, s=1.0):
    d.polygon([(cx - 70 * s, cy - 120 * s), (cx + 70 * s, cy - 120 * s), (cx + 55 * s, cy + 120 * s),
               (cx - 55 * s, cy + 120 * s)], fill=(255, 255, 255, 80))
    d.polygon([(cx - 64 * s, cy - 80 * s), (cx + 64 * s, cy - 80 * s), (cx + 55 * s, cy + 115 * s),
               (cx - 55 * s, cy + 115 * s)], fill=MILK)


def bowl(d, cx, cy, s, label, col):
    d.chord([cx - 110 * s, cy - 80 * s, cx + 110 * s, cy + 90 * s], 0, 180, fill=col)
    d.ellipse([cx - 110 * s, cy - 15 * s, cx + 110 * s, cy + 15 * s], fill=MILK)
    text_c(d, (cx, cy + 130 * s), label, font(int(40 * s) + 1, "semi"), WHITE)


def s1(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.5))
    d.rounded_rectangle([140, 330, 940, 480], 30, fill=WHITE)
    f = font(int(54 * g) + 1, "semi")
    parts = [("Homework in my ", DARK), ("dairy", RED)]
    x = 540 - sum(d.textlength(s, font=f) for s, _ in parts) / 2
    for s, c in parts:
        d.text((x, 405), s, font=f, fill=c, anchor="lm"); x += d.textlength(s, font=f)
    if t > 0.8:
        k = pop(prog(t, 0.8, 0.5))
        glass(d, 540, 760, k)
    if t > 1.5:
        tag(d, 1060, "written in milk?!", th["accent"], pop(prog(t, 1.5, 0.4)), 52)


def s2(img, d, t, T, th):
    diary(d, 300, 680, 1.0)
    word(d, 760, 470, "DIARY", (1, 2), 96, WHITE, th["accent"])
    for i, lab in enumerate(("homework", "notes", "thoughts")):
        if t > 0.6 + i * 0.4:
            g = pop(prog(t, 0.6 + i * 0.4, 0.4))
            d.rounded_rectangle([600, 600 + i * 130, 920, 700 + i * 130], 30, fill=WHITE)
            text_c(d, (760, 650 + i * 130), lab, font(int(44 * g) + 1, "semi"), th["bg1"])


def s3(img, d, t, T, th):
    word(d, 540, 360, "DAIRY", (1, 2), 96, WHITE, th["accent"])
    glass(d, 220, 720, 0.9)
    for i, (lab, col) in enumerate((("dahi", (245, 240, 230)), ("paneer", (250, 245, 220)), ("ghee", (240, 200, 90)))):
        if t > 0.5 + i * 0.4:
            g = pop(prog(t, 0.5 + i * 0.4, 0.4))
            bowl(d, 470 + i * 200, 720, 0.75 * g + 0.01, lab, col)
    if t > 1.8:
        tag(d, 1080, "milk & milk foods", th["accent"], pop(prog(t, 1.8, 0.4)), 50)


def s4(img, d, t, T, th):
    word(d, 540, 430, "dairy", (1, 2, 3, 4), 110, WHITE, th["accent"])
    if t > 0.6:
        g = pop(prog(t, 0.6, 0.4))
        text_c(d, (540, 600), "rhymes with", font(int(48 * g) + 1, "semi"), th["soft"])
        word(d, 540, 760, "fairy", (1, 2, 3, 4), int(110 * g) + 1, WHITE, th["accent"])
    # little sparkles for "fairy"
    for i in range(6):
        a = t * 2 + i
        x, y = 540 + 330 * math.cos(a), 760 + 120 * math.sin(a * 1.3)
        r = 10 + 4 * math.sin(a * 3)
        d.polygon([(x, y - r * 2), (x + r * 0.6, y), (x, y + r * 2), (x - r * 0.6, y)], fill=th["accent"])


def s_both(img, d, t, T, th):
    diary(d, 270, 640, 0.8, "My Diary")
    glass(d, 810, 640, 0.9)
    f = font(46, "semi")
    lines = [[("I wrote about the ", DARK), ("dairy", th["bg1"])], [("farm in my ", DARK), ("diary", th["bg1"]), (".", DARK)]]
    for k, parts in enumerate(lines):
        if t > 0.4 + k * 0.6:
            y = 960 + k * 120
            d.rounded_rectangle([110, y - 55, 970, y + 55], 30, fill=WHITE)
            x = 540 - sum(d.textlength(s, font=f) for s, _ in parts) / 2
            for s, c in parts:
                d.text((x, y), s, font=f, fill=c, anchor="lm"); x += d.textlength(s, font=f)


def s5(img, d, t, T, th):
    diary(d, 270, 700, 0.85, "My Diary")
    word(d, 720, 520, "DIARY", (1,), 100, WHITE, th["accent"])
    if t > 0.6:
        g = pop(prog(t, 0.6, 0.4))
        text_c(d, (720, 660), "I before A", font(int(52 * g) + 1), WHITE)
    if t > 1.2:
        g = pop(prog(t, 1.2, 0.4))
        text_c(d, (720, 760), "because I write it", font(int(42 * g) + 1, "semi"), th["soft"])
    if t > 1.8:
        tag(d, 1080, "diary = my days", th["accent"], pop(prog(t, 1.8, 0.4)), 50)


SCENES = [
    dict(say="You write homework in your school dairy? Then you're writing it in milk!", draw=s1),
    dict(say="A diary, D. I. A. R. Y., is a book for your days: homework, notes, thoughts.",
         show="A diary (D-I-A-R-Y) is a book for your days: homework, notes, thoughts.", draw=s2),
    dict(say="Dairy, D. A. I. R. Y., is milk and milk foods, like dahi, paneer and ghee.",
         show="Dairy (D-A-I-R-Y) is milk and milk foods, like dahi, paneer and ghee.", draw=s3),
    dict(say="And dairy rhymes with fairy.", draw=s4),
    dict(say="So: I wrote about the dairy farm in my diary.", draw=s_both),
    dict(say="Trick: in diary, I comes first, because I write in it.", draw=s5),
]

import math
from engine import font, text_c, ease, pop, prog

SERIES = "teen"
TITLE = "Why does 1 January feel like a fresh start?"
WHITE, DARK, PAPER, RED = (255, 255, 255), (25, 30, 45), (250, 248, 240), (220, 70, 80)
# Dai, Milkman & Riis 2014, Management Science, "The Fresh Start Effect": Google searches for "diet" and gym visits
# (Penn students) rise at the start of a week, month and year (and after birthdays); landmarks "relegate past
# imperfections to a previous period". Wharton article: the boost "may only increase motivation for a short amount
# of time".


def tag(d, y, s, col, g=1.0, size=50, kind="bold"):
    f = font(int(size * g) + 1, kind)
    tw = d.textlength(s, font=f)
    d.rounded_rectangle([540 - tw / 2 - 40, y - 50, 540 + tw / 2 + 40, y + 50], 40, fill=col)
    text_c(d, (540, y), s, f, DARK)


def calendar(d, cx, cy, top, big, s=1.0, accent=RED):
    w, h = 230 * s, 260 * s
    d.rounded_rectangle([cx - w, cy - h, cx + w, cy + h], int(30 * s), fill=PAPER)
    d.rounded_rectangle([cx - w, cy - h, cx + w, cy - h + 120 * s], int(30 * s), fill=accent)
    d.rectangle([cx - w, cy - h + 80 * s, cx + w, cy - h + 120 * s], fill=accent)
    for k in (-1, 1):
        d.rounded_rectangle([cx + k * 110 * s - 14 * s, cy - h - 40 * s, cx + k * 110 * s + 14 * s,
                             cy - h + 40 * s], 10, fill=(90, 90, 110))
    text_c(d, (cx, cy - h + 62 * s), top, font(int(56 * s) + 1), WHITE)
    text_c(d, (cx, cy + 60 * s), big, font(int(220 * s) + 1), DARK)


def s1(img, d, t, T, th):
    # old page lifts away, a clean "1 JAN" page underneath
    calendar(d, 540, 700, "JANUARY", "1", 1.0, th["accent"])
    k = ease(prog(t, 0.5, 0.9))
    if k < 1:
        off = -700 * k
        rot = 1 - k
        d.rounded_rectangle([310 + off, 440 - 200 * k, 770 + off, 960 - 200 * k], 30,
                            fill=(235, 232, 225, int(255 * rot)))
        text_c(d, (540 + off, 720 - 200 * k), "31", font(200), (120, 120, 130, int(255 * rot)))
    if t > 1.4:
        g = pop(prog(t, 1.4, 0.4))
        text_c(d, (860, 420), "?", font(int(160 * g) + 1), th["accent"])


def s2(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.4))
    # a little sunrise over a page
    r = 150 * g
    d.pieslice([540 - r, 640 - r, 540 + r, 640 + r], 180, 360, fill=(255, 205, 90))
    for k in range(7):
        a = math.pi + math.pi * (k + 0.5) / 7
        L = (200 + 15 * math.sin(t * 4 + k)) * g
        d.line([(540 + math.cos(a) * (r + 25), 640 + math.sin(a) * (r + 25)),
                (540 + math.cos(a) * L, 640 + math.sin(a) * L)], fill=(255, 205, 90), width=10)
    d.line([(200, 640), (880, 640)], fill=WHITE, width=8)
    if t > 0.6:
        tag(d, 820, "the fresh start effect", th["accent"], pop(prog(t, 0.6, 0.4)), 58)
    if t > 1.3:
        text_c(d, (540, 960), "Dai, Milkman & Riis · Wharton, 2014", font(36, "semi"), th["soft"])


def dumbbell(d, cx, cy, s=1.0, col=WHITE):
    d.rectangle([cx - 50 * s, cy - 8 * s, cx + 50 * s, cy + 8 * s], fill=col)
    for k in (-1, 1):
        d.rounded_rectangle([cx + k * 50 * s - 14 * s, cy - 34 * s, cx + k * 50 * s + 14 * s, cy + 34 * s], 6,
                            fill=col)


def s3(img, d, t, T, th):
    # gym and search icons at the top
    dumbbell(d, 330, 340, 1.1)
    d.rounded_rectangle([600, 305, 900, 375], 35, outline=WHITE, width=6)
    d.text((630, 340), "diet", font=font(38, "semi"), fill=WHITE, anchor="lm")
    d.ellipse([835, 320, 865, 350], outline=WHITE, width=5)
    d.line([(860, 345), (878, 363)], fill=WHITE, width=6)
    labels = ["new year", "new month", "new week"]
    for k, lab in enumerate(labels):
        st = T * (0.25 + 0.2 * k)
        x = 230 + k * 310
        d.line([(x - 100, 1000), (x + 100, 1000)], fill=(255, 255, 255, 120), width=4)
        if t > st:
            h = 420 * ease(prog(t, st, 0.6)) * (1.0 - 0.18 * k)
            d.rounded_rectangle([x - 75, 1000 - h, x + 75, 1000], 20, fill=th["accent"])
            text_c(d, (x, 1000 - h - 40), "▲", font(40, "sym"), th["accent"])
            text_c(d, (x, 1060), lab, font(42, "semi"), WHITE)


def s4(img, d, t, T, th):
    k = ease(prog(t, 0.4, 0.9))
    # an old page with scribbled slip-ups slides left and fades; a clean page sits right
    x0 = 330 - 120 * k
    a = int(255 - 150 * k)
    d.rounded_rectangle([x0 - 170, 420, x0 + 170, 880], 24, fill=(235, 232, 225, a))
    for j in range(4):
        y = 500 + j * 90
        d.line([(x0 - 120, y), (x0 + 120, y + 20 * math.sin(j * 2))], fill=(RED[0], RED[1], RED[2], a), width=8)
    text_c(d, (x0, 940), "past you", font(46, "semi"), (255, 255, 255, a))
    g = pop(prog(t, 0.9, 0.4))
    d.rounded_rectangle([600, 420, 940, 880], 24, fill=PAPER)
    text_c(d, (770, 650), "✓", font(int(150 * g) + 1, "sym"), th["accent"])
    text_c(d, (770, 940), "new you", font(46, "semi"), WHITE)
    if t > 1.6:
        tag(d, 1100, "old slip-ups feel further away", th["accent"], pop(prog(t, 1.6, 0.4)), 44)


def s5(img, d, t, T, th):
    # a motivation meter that jumps up then slowly drains
    up = ease(prog(t, 0.1, 0.4))
    down = ease(prog(t, 0.6, 1.2))
    lvl = up * (1 - 0.55 * down)
    d.rounded_rectangle([200, 330, 320, 880], 30, outline=WHITE, width=6)
    h = 520 * lvl
    d.rounded_rectangle([212, 868 - h, 308, 868], 22, fill=th["accent"])
    text_c(d, (260, 940), "boost", font(42, "semi"), WHITE)
    if t > 1.2:
        g = pop(prog(t, 1.2, 0.4))
        d.rounded_rectangle([420, 420, 920, 800], 30, fill=PAPER)
        text_c(d, (670, 490), "my one plan", font(int(46 * g) + 1, "semi"), RED)
        d.text((460, 600), "after school,", font=font(int(40 * g) + 1, "semi"), fill=DARK, anchor="lm")
        d.text((460, 670), "read 10 pages", font=font(int(40 * g) + 1, "semi"), fill=DARK, anchor="lm")
        tag(d, 1080, "one small, clear plan", th["accent"], g, 50)


def s6(img, d, t, T, th):
    days = ["M", "T", "W", "T", "F", "S", "S"]
    for w in range(3):
        for k, dname in enumerate(days):
            x, y = 180 + k * 120, 420 + w * 170
            mon = k == 0
            st = 0.15 + 0.12 * w
            g = pop(prog(t, st + (0.5 if mon else 0), 0.35)) if mon else 1.0
            col = th["accent"] if (mon and t > st + 0.5) else (255, 255, 255, 40)
            r = 50 * (g if mon and t > st + 0.5 else 1.0)
            d.ellipse([x - r, y - r, x + r, y + r], fill=col)
            text_c(d, (x, y), dname, font(44), DARK if (mon and t > st + 0.5) else WHITE)
    if t > 1.3:
        tag(d, 1040, "every Monday = a fresh start", th["accent"], pop(prog(t, 1.3, 0.4)), 48)


SCENES = [
    dict(say="Why does the first of January feel like a clean page?",
         show="Why does 1 January feel like a clean page?", draw=s1),
    dict(say="Researchers call it the fresh start effect.", draw=s2),
    dict(say="Gym visits and Google searches for diet rise when a year, month or week begins.",
         show="Gym visits and Google searches for \"diet\" rise when a year, month or week begins.", draw=s3),
    dict(say="A new date makes old slip-ups feel like they belong to a past you.", draw=s4),
    dict(say="The boost can fade, so turn it into one small plan.", draw=s5),
    dict(say="No need to wait for January: every Monday is a fresh start.", draw=s6),
]

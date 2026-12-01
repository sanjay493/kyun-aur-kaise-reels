from engine import font, text_c, ease, pop, prog, clamp, W

SERIES = "india"
TITLE = "Why is Republic Day on 26 January?"
WHITE, DARK = (255, 255, 255), (20, 30, 40)
SAFFRON, GREEN, NAVY = (255, 153, 51), (19, 136, 8), (0, 0, 128)
PAPER = (255, 248, 230)


def cal(d, cx, cy, day, month, year, s=1.0, top=(220, 60, 60)):
    """A tear-off calendar page."""
    w, h = 300 * s, 330 * s
    d.rounded_rectangle([cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2], int(28 * s), fill=PAPER)
    d.rounded_rectangle([cx - w / 2, cy - h / 2, cx + w / 2, cy - h / 2 + 80 * s], int(28 * s), fill=top)
    d.rectangle([cx - w / 2, cy - h / 2 + 50 * s, cx + w / 2, cy - h / 2 + 80 * s], fill=top)
    text_c(d, (cx, cy - h / 2 + 42 * s), month, font(max(1, int(42 * s)), "bold"), WHITE)
    text_c(d, (cx, cy + 20 * s), day, font(max(1, int(130 * s)), "bold"), DARK)
    text_c(d, (cx, cy + 120 * s), year, font(max(1, int(44 * s)), "semi"), (90, 90, 100))


def flag(d, cx, cy, s=1.0):
    w, h = 330 * s, 220 * s
    x0, y0 = cx - w / 2, cy - h / 2
    d.line([(x0 - 8, y0 - 20), (x0 - 8, y0 + h + 130 * s)], fill=(200, 200, 210), width=10)
    d.rectangle([x0, y0, x0 + w, y0 + h / 3], fill=SAFFRON)
    d.rectangle([x0, y0 + h / 3, x0 + w, y0 + 2 * h / 3], fill=WHITE)
    d.rectangle([x0, y0 + 2 * h / 3, x0 + w, y0 + h], fill=GREEN)
    r = h / 6 - 4
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=NAVY, width=4)
    import math
    for i in range(24):
        a = 2 * math.pi * i / 24
        d.line([(cx, cy), (cx + math.cos(a) * r, cy + math.sin(a) * r)], fill=NAVY, width=2)


def s1(img, d, t, T, th):
    text_c(d, (540, 330), "Free on 15 August...", font(60, "bold"), WHITE)
    g1 = pop(prog(t, 0.1, 0.5))
    cal(d, 300, 640, "15", "AUGUST", "1947", max(0.01, g1), top=GREEN)
    if t > 1.2:
        g2 = pop(prog(t, 1.2, 0.5))
        cal(d, 780, 640, "26", "JANUARY", "?", max(0.01, g2), top=(230, 120, 30))
    if t > 1.8:
        g = pop(prog(t, 1.8, 0.5))
        text_c(d, (540, 1000), "So why Republic Day", font(int(58 * g) + 1, "bold"), th["accent"])
        text_c(d, (540, 1075), "on 26 January?", font(int(58 * g) + 1, "bold"), th["accent"])


def s2(img, d, t, T, th):
    text_c(d, (540, 330), "Lahore, December 1929", font(58, "bold"), WHITE)
    d.rounded_rectangle([120, 450, 960, 1050], 40, fill=(255, 255, 255, 28), outline=th["soft"], width=4)
    text_c(d, (540, 540), "Congress session", font(48, "semi"), th["soft"])
    g = pop(prog(t, 0.6, 0.5))
    text_c(d, (540, 720), "PURNA SWARAJ", font(int(92 * g) + 1, "bold"), th["accent"])
    if t > 1.3:
        text_c(d, (540, 860), "complete independence", font(52, "semi"), WHITE)


def s3(img, d, t, T, th):
    text_c(d, (540, 330), "The first big 26 January", font(56, "bold"), WHITE)
    g = pop(prog(t, 0.1, 0.5))
    cal(d, 540, 680, "26", "JANUARY", "1930", 1.25 * max(0.01, g), top=(230, 120, 30))
    if t > 1.0:
        g2 = pop(prog(t, 1.0, 0.5))
        text_c(d, (540, 1020), "Purna Swaraj Day", font(int(66 * g2) + 1, "bold"), th["accent"])


def s4(img, d, t, T, th):
    text_c(d, (540, 330), "Constitution adopted", font(60, "bold"), WHITE)
    # book
    g = ease(prog(t, 0.0, 0.6))
    bx, by = 300, 700
    d.rounded_rectangle([bx - 150, by - 200 + 40 * (1 - g), bx + 150, by + 200], 20, fill=(40, 70, 150),
                        outline=th["accent"], width=6)
    text_c(d, (bx, by - 60), "THE", font(38, "semi"), th["accent"])
    text_c(d, (bx, by), "CONSTI-", font(46, "bold"), WHITE)
    text_c(d, (bx, by + 55), "TUTION", font(46, "bold"), WHITE)
    if t > 0.6:
        g2 = pop(prog(t, 0.6, 0.5))
        cal(d, 760, 700, "26", "NOVEMBER", "1949", max(0.01, g2), top=(120, 90, 200))


def s5(img, d, t, T, th):
    text_c(d, (540, 330), "In force two months later", font(56, "bold"), WHITE)
    k = ease(prog(t, 0.2, 0.9))
    cal(d, 290, 650, "26", "NOVEMBER", "1949", 0.8, top=(120, 90, 200))
    d.line([(450, 650), (450 + 170 * k, 650)], fill=th["accent"], width=10)
    if k >= 1:
        d.polygon([(620, 625), (660, 650), (620, 675)], fill=th["accent"])
    if t > 0.9:
        g = pop(prog(t, 0.9, 0.5))
        cal(d, 820, 650, "26", "JANUARY", "1950", 0.8 * max(0.01, g), top=(230, 120, 30))
    if t > 1.7:
        g3 = pop(prog(t, 1.7, 0.5))
        text_c(d, (540, 950), "a date chosen for", font(int(54 * g3) + 1, "semi"), th["soft"])
        text_c(d, (540, 1030), "the 1930 legacy", font(int(60 * g3) + 1, "bold"), th["accent"])


def s6(img, d, t, T, th):
    flag(d, 540, 470, 1.0)
    g1 = pop(prog(t, 0.2, 0.5))
    text_c(d, (540, 820), "15 Aug: freedom", font(int(64 * g1) + 1, "bold"), WHITE)
    if t > 1.0:
        g2 = pop(prog(t, 1.0, 0.5))
        text_c(d, (540, 940), "26 Jan: our Republic,", font(int(58 * g2) + 1, "bold"), th["accent"])
        text_c(d, (540, 1020), "under our Constitution", font(int(58 * g2) + 1, "bold"), th["accent"])


SCENES = [
    dict(say="India became free on fifteenth August. Why is Republic Day on twenty-sixth January?",
         show="India became free on 15 August. Why is Republic Day on 26 January?", draw=s1),
    dict(say="In nineteen twenty-nine, the Congress set its goal: Purna Swaraj, complete independence.",
         show="In 1929, the Congress set its goal: Purna Swaraj, complete independence.", draw=s2),
    dict(say="Twenty-sixth January, nineteen thirty, was observed as Purna Swaraj Day.",
         show="26 January 1930 was observed as Purna Swaraj Day.", draw=s3),
    dict(say="Our Constitution was adopted on twenty-sixth November, nineteen forty-nine.",
         show="Our Constitution was adopted on 26 November 1949.", draw=s4),
    dict(say="It came into force on twenty-sixth January, nineteen fifty, chosen for that legacy.",
         show="It came into force on 26 January 1950, chosen for that legacy.", draw=s5),
    dict(say="Fifteenth August: freedom. Twenty-sixth January: our Republic.",
         show="15 August: freedom. 26 January: our Republic.", draw=s6),
]

import math
from engine import font, text_c, ease, pop, prog

SERIES = "india"
TITLE = "India's second official calendar"
WHITE, DARK = (255, 255, 255), (25, 30, 45)
PAGE, RED, GREEN = (250, 248, 240), (225, 80, 70), (40, 140, 80)
MONTHS = ["Chaitra", "Vaisakha", "Jyaishtha", "Ashadha", "Shravana", "Bhadra",
          "Ashvina", "Kartika", "Agrahayana", "Pausha", "Magha", "Phalguna"]


def tag(d, y, s, col, g=1.0, size=50):
    f = font(int(size * g) + 1)
    tw = d.textlength(s, font=f)
    d.rounded_rectangle([540 - tw / 2 - 40, y - 50, 540 + tw / 2 + 40, y + 50], 40, fill=col)
    text_c(d, (540, y), s, f, DARK)


def page(d, cx, cy, s, top, big, bottom, head):
    w, h = 190 * s, 230 * s
    d.rounded_rectangle([cx - w, cy - h, cx + w, cy + h], int(24 * s), fill=PAGE)
    d.rounded_rectangle([cx - w, cy - h, cx + w, cy - h + 90 * s], int(24 * s), fill=head)
    d.rectangle([cx - w, cy - h + 60 * s, cx + w, cy - h + 90 * s], fill=head)
    text_c(d, (cx, cy - h + 45 * s), top, font(int(40 * s) + 1), WHITE)
    size = int(140 * s) + 1
    while size > 10 and d.textlength(big, font=font(size)) > 2 * w - 40 * s:
        size -= 4
    text_c(d, (cx, cy + 10 * s), big, font(size), DARK)
    text_c(d, (cx, cy + 160 * s), bottom, font(int(44 * s) + 1, "semi"), DARK)


def s1(img, d, t, T, th):
    g1 = pop(prog(t, 0.1, 0.5))
    page(d, 290, 640, 0.95 * g1 + 0.01, "March", "22", "1957", RED)
    if t > 0.9:
        g2 = pop(prog(t, 0.9, 0.5))
        page(d, 790, 640, 0.95 * g2 + 0.01, "Chaitra", "1", "1879 Saka", th["accent"])
        text_c(d, (540, 640), "=", font(90), WHITE)
    if t > 1.8:
        tag(d, 1060, "two official calendars", th["accent"], pop(prog(t, 1.8, 0.4)), 48)


def s2(img, d, t, T, th):
    text_c(d, (540, 330), "adopted", font(50, "semi"), th["soft"])
    g = pop(prog(t, 0.2, 0.5))
    text_c(d, (540, 470), "22 March 1957", font(int(90 * g) + 1), WHITE)
    if t > 1.2:
        k = pop(prog(t, 1.2, 0.4))
        page(d, 540, 800, 0.7 * k + 0.01, "National", "Saka", "calendar", th["accent"])


def s3(img, d, t, T, th):
    page(d, 540, 640, 1.0, "Chaitra", "1", "New Year", th["accent"])
    if t > 0.8:
        tag(d, 1060, "usually 22 March", th["accent"], pop(prog(t, 0.8, 0.4)), 50)


def s4(img, d, t, T, th):
    n = int(12 * ease(prog(t, 0.1, 2.2)) + 0.999)
    for i in range(n):
        g = pop(prog(t, 0.1 + i * 0.18, 0.3))
        col, row = i % 3, i // 3
        x, y = 220 + col * 320, 360 + row * 150
        f = font(int(38 * g) + 1, "semi")
        d.rounded_rectangle([x - 145, y - 55, x + 145, y + 55], 28, fill=WHITE if i not in (0, 11) else th["accent"])
        text_c(d, (x, y), MONTHS[i], f, DARK)
    if t > 2.2:
        tag(d, 1040, "12 months", th["accent"], pop(prog(t, 2.2, 0.4)), 50)


def s5(img, d, t, T, th):
    items = [("Gazette of India", ""), ("All India Radio news", ""), ("Govt. of India calendars", "")]
    for i, (s, _) in enumerate(items):
        if t > 0.2 + i * 0.7:
            g = pop(prog(t, 0.2 + i * 0.7, 0.4))
            y = 420 + i * 200
            d.rounded_rectangle([130, y - 75, 950, y + 75], 36, fill=WHITE)
            d.ellipse([170, y - 30, 230, y + 30], fill=th["accent"])
            d.text((270, y), s, font=font(int(50 * g) + 1, "semi"), fill=DARK, anchor="lm")


def s6(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.5))
    text_c(d, (540, 360), "Saka year now", font(54, "semi"), th["soft"])
    text_c(d, (540, 540), "1948", font(int(190 * g) + 1), th["accent"])
    if t > 1.0:
        k = pop(prog(t, 1.0, 0.4))
        text_c(d, (540, 760), "till 21 March 2027", font(int(46 * k) + 1, "semi"), WHITE)


def s7(img, d, t, T, th):
    page(d, 290, 660, 0.9, "January", "26", "2027", RED)
    page(d, 790, 660, 0.9, "Magha", "6", "1948 Saka", th["accent"])
    text_c(d, (540, 660), "=", font(90), WHITE)
    if t > 0.9:
        tag(d, 1080, "look for the second date", th["accent"], pop(prog(t, 0.9, 0.4)), 46)


SCENES = [
    dict(say="India has two official calendars. Do you know the second one?", draw=s1),
    dict(say="On twenty-second March, nineteen fifty-seven, India adopted a national calendar, based on the Saka era.",
         show="On 22 March 1957, India adopted a national calendar, based on the Saka era.", draw=s2),
    dict(say="Its year begins on one Chaitra, usually twenty-second March.",
         show="Its year begins on 1 Chaitra, usually 22 March.", draw=s3),
    dict(say="Twelve months, from Chaitra to Phalguna.", draw=s4),
    dict(say="The Gazette of India, All India Radio news and government calendars use it.", draw=s5),
    dict(say="It's now Saka year nineteen forty-eight.", show="It's now Saka year 1948.", draw=s6),
    dict(say="So look for the second date on a government calendar.", draw=s7),
]

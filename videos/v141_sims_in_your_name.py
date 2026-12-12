import math
from engine import font, text_c, ease, pop, prog

SERIES = "safe"
TITLE = "Is someone using a SIM in your family's name? Check Sanchar Saathi"
WHITE, DARK = (255, 255, 255), (20, 30, 40)
GOOD, BAD = (110, 220, 150), (255, 95, 95)
NUMS = ["98XXX XX123", "70XXX XX456", "88XXX XX789"]


def phone(d, cx, cy, w=380, h=700):
    d.rounded_rectangle([cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2], 50, fill=(30, 35, 50), outline=WHITE, width=6)
    d.rounded_rectangle([cx - w / 2 + 22, cy - h / 2 + 60, cx + w / 2 - 22, cy + h / 2 - 50], 20, fill=(245, 248, 252))
    d.rounded_rectangle([cx - 50, cy - h / 2 + 24, cx + 50, cy - h / 2 + 36], 6, fill=(80, 85, 100))


def sim(d, cx, cy, s=1.0, col=(230, 190, 80)):
    w, h = 120 * s, 160 * s
    d.polygon([(cx - w / 2, cy - h / 2), (cx + w / 2 - 34 * s, cy - h / 2), (cx + w / 2, cy - h / 2 + 34 * s),
               (cx + w / 2, cy + h / 2), (cx - w / 2, cy + h / 2)], fill=col)
    d.rounded_rectangle([cx - 34 * s, cy - 30 * s, cx + 34 * s, cy + 40 * s], 8, fill=(200, 160, 60))


def s1(img, d, t, T, th):
    text_c(d, (540, 340), "A SIM in your name?", font(72), WHITE)
    # ID card
    d.rounded_rectangle([200, 520, 620, 780], 24, fill=(240, 240, 250))
    d.ellipse([230, 560, 350, 680], fill=(180, 190, 210))
    for i, w in enumerate((200, 160, 220)):
        d.rounded_rectangle([380, 580 + i * 50, 380 + w, 600 + i * 50], 8, fill=(170, 180, 200))
    text_c(d, (410, 740), "ID", font(40), DARK)
    for i in range(3):
        g = pop(prog(t, 0.5 + 0.35 * i, 0.5))
        sim(d, 720 + i * 90, 560 + i * 140, 0.8 * g)
    if t > 1.8:
        g = pop(prog(t, 1.8, 0.5))
        text_c(d, (540, 1080), "one nobody at home uses?", font(int(56 * g) + 1), th["accent"])


def s2(img, d, t, T, th):
    text_c(d, (540, 340), "Misused for fraud", font(70), WHITE)
    sim(d, 540, 620, 1.3, (200, 200, 210))
    g = pop(prog(t, 0.3, 0.5))
    d.ellipse([540 - 160 * g, 620 - 160 * g, 540 + 160 * g, 620 + 160 * g], outline=BAD, width=14)
    d.line([(540 - 113 * g, 620 - 113 * g), (540 + 113 * g, 620 + 113 * g)], fill=BAD, width=14)
    if t > 0.9:
        g2 = pop(prog(t, 0.9, 0.5))
        text_c(d, (540, 920), "taken on someone", font(int(56 * g2) + 1), WHITE)
        text_c(d, (540, 995), "else's ID", font(int(56 * g2) + 1), WHITE)


def s3(img, d, t, T, th):
    text_c(d, (540, 330), "Sanchar Saathi", font(72), th["accent"])
    phone(d, 540, 800, 420, 720)
    text_c(d, (540, 520), "Mobile connections", font(32), DARK)
    text_c(d, (540, 560), "in your name", font(32), DARK)
    k = prog(t, 0.3, 1.8)
    n = int(len(NUMS) * k + 0.999) if k > 0 else 0
    for i in range(n):
        y = 650 + i * 120
        d.rounded_rectangle([360, y, 720, y + 90], 16, fill=(225, 232, 245))
        text_c(d, (540, y + 45), NUMS[i], font(38, "semi"), DARK)
    text_c(d, (540, 1060), "login with OTP", font(30, "reg"), (90, 100, 130))


def s4(img, d, t, T, th):
    text_c(d, (540, 330), "Don't know one?", font(72), WHITE)
    phone(d, 540, 800, 420, 720)
    for i in range(3):
        y = 560 + i * 140
        bad = i == 2
        d.rounded_rectangle([360, y, 720, y + 100], 16, fill=(255, 225, 225) if bad else (225, 232, 245))
        text_c(d, (540, y + 50), NUMS[i], font(38, "semi"), DARK)
    if t > 0.8:
        g = pop(prog(t, 0.8, 0.5))
        d.rounded_rectangle([370 - 20 * g, 980, 710 + 20 * g, 1060], 30, fill=BAD)
        text_c(d, (540, 1020), "Not my number", font(int(40 * g) + 1), WHITE)


def s5(img, d, t, T, th):
    text_c(d, (540, 340), "Then it's re-verified", font(68), WHITE)
    g = pop(prog(t, 0.2, 0.5))
    # tower
    d.polygon([(400, 580), (320, 940), (480, 940)], outline=WHITE, width=10)
    d.line([(360, 760), (440, 760)], fill=WHITE, width=8)
    for r in (60, 110):
        d.arc([400 - r, 580 - r, 400 + r, 580 + r], 210, 330, fill=th["accent"], width=8)
    d.rounded_rectangle([700, 600, 960, 860], 30, fill=(255, 255, 255, 40))
    d.ellipse([830 - 70 * g, 730 - 70 * g, 830 + 70 * g, 730 + 70 * g], fill=th["accent"])
    text_c(d, (830, 730), "?", font(int(90 * g) + 1), DARK)
    text_c(d, (540, 1050), "by the telecom company", font(54, "semi"), th["soft"])


def s6(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.5))
    text_c(d, (540, 360), "Every number", font(int(80 * g) + 1), WHITE)
    text_c(d, (540, 460), "in your name", font(int(80 * g) + 1), WHITE)
    for i in range(3):
        y = 620 + i * 140
        d.rounded_rectangle([280, y, 800, y + 100], 20, fill=(255, 255, 255, 40))
        text_c(d, (500, y + 50), NUMS[i], font(44, "semi"), WHITE)
        if t > 0.6 + 0.3 * i:
            d.line([(720, y + 52), (745, y + 75), (785, y + 28)], fill=GOOD, width=12)
    if t > 1.6:
        g2 = pop(prog(t, 1.6, 0.5))
        text_c(d, (540, 1110), "should be one you know", font(int(58 * g2) + 1), th["accent"])


SCENES = [
    dict(say="Could someone be using a SIM card in your parent's name?", draw=s1),
    dict(say="Numbers taken on someone else's I.D. can be misused for fraud.",
         show="Numbers taken on someone else's ID can be misused for fraud.", draw=s2),
    dict(say="Check on Sanchar Saathi. Log in with an O.T.P., and see every mobile number in your name.",
         show="Check on Sanchar Saathi. Log in with an OTP, and see every mobile number in your name.", draw=s3),
    dict(say="One you don't recognise? Mark it, Not my number, and report it.",
         show="One you don't recognise? Mark it 'Not my number' and report it.", draw=s4),
    dict(say="The telecom company then re-verifies that connection.", draw=s5),
    dict(say="Every number in your name should be one you know.", draw=s6),
]

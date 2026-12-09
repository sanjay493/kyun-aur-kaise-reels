import math
from engine import font, text_c, ease, pop, prog, clamp, W

SERIES = "safe"
TITLE = "Lost money to an online fraud? Call 1930"
WHITE, DARK = (255, 255, 255), (20, 30, 40)
RED, GREEN = (255, 95, 95), (110, 220, 130)
CARD = (255, 255, 255, 40)


def phone(d, cx, cy, s=1.0, screen=(30, 35, 45)):
    d.rounded_rectangle([cx - 150 * s, cy - 270 * s, cx + 150 * s, cy + 270 * s], int(36 * s), fill=(30, 35, 45),
                        outline=WHITE, width=5)
    d.rounded_rectangle([cx - 125 * s, cy - 230 * s, cx + 125 * s, cy + 220 * s], int(20 * s), fill=screen)


def bank(d, cx, cy, s=1.0, col=WHITE):
    d.polygon([(cx - 130 * s, cy - 60 * s), (cx, cy - 140 * s), (cx + 130 * s, cy - 60 * s)], fill=col)
    for k in range(4):
        x = cx - 95 * s + k * 63 * s
        d.rectangle([x - 12 * s, cy - 50 * s, x + 12 * s, cy + 70 * s], fill=col)
    d.rectangle([cx - 140 * s, cy + 75 * s, cx + 140 * s, cy + 100 * s], fill=col)


def padlock(d, x, y, s, col):
    shackle_y = y - 60 * s
    d.arc([x - 45 * s, shackle_y - 50 * s, x + 45 * s, shackle_y + 70 * s], 180, 360, fill=col, width=int(16 * s))
    d.line([(x - 45 * s, shackle_y + 10 * s), (x - 45 * s, y)], fill=col, width=int(16 * s))
    d.line([(x + 45 * s, shackle_y + 10 * s), (x + 45 * s, y)], fill=col, width=int(16 * s))
    d.rounded_rectangle([x - 75 * s, y - 15 * s, x + 75 * s, y + 110 * s], int(18 * s), fill=col)
    d.ellipse([x - 13 * s, y + 30 * s, x + 13 * s, y + 56 * s], fill=DARK)


def s1(img, d, t, T, th):
    text_c(d, (540, 340), "Money gone?", font(70, "bold"), WHITE)
    phone(d, 540, 760, 0.9)
    g = pop(prog(t, 0.3, 0.5))
    text_c(d, (540, 660), "₹5,000", font(int(58 * g) + 1, "sym"), RED)
    text_c(d, (540, 760), "debited", font(int(50 * g) + 1, "semi"), WHITE)
    if t > 1.3:
        g2 = pop(prog(t, 1.3, 0.5))
        text_c(d, (540, 1120), "Don't wait!", font(int(70 * g2) + 1, "bold"), th["accent"])


def s2(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.5))
    phone(d, 540, 620, 0.85)
    text_c(d, (540, 620), "1930", font(int(92 * g) + 1, "bold"), th["accent"])
    text_c(d, (540, 930), "cyber fraud helpline", font(int(50 * g) + 1, "semi"), WHITE)
    if t > 1.0:
        g2 = pop(prog(t, 1.0, 0.5))
        text_c(d, (540, 1010), "or", font(int(48 * g2) + 1, "semi"), th["soft"])
        d.rounded_rectangle([150, 1050, 930, 1160], 30, fill=CARD, outline=WHITE, width=4)
        text_c(d, (540, 1105), "cybercrime.gov.in", font(int(58 * g2) + 1, "bold"), WHITE)


def s3(img, d, t, T, th):
    text_c(d, (540, 340), "Alert goes out at once", font(62, "bold"), WHITE)
    # complaint dot travelling to banks and apps
    cx, cy = 540, 560
    d.ellipse([cx - 70, cy - 70, cx + 70, cy + 70], fill=th["accent"])
    text_c(d, (cx, cy), "!", font(90, "bold"), DARK)
    targets = [(220, 920), (540, 980), (860, 920)]
    labels = ["bank", "UPI app", "wallet"]
    for i, ((x, y), lab) in enumerate(zip(targets, labels)):
        k = ease(prog(t, 0.3 + 0.2 * i, 0.8))
        d.line([(cx, cy + 70), (cx + (x - cx) * k, cy + 70 + (y - 140 - cy - 70) * k)], fill=th["soft"], width=6)
        if k > 0.9:
            bank(d, x, y - 20, 0.6, WHITE)
            text_c(d, (x, y + 100), lab, font(44, "semi"), WHITE)


def s4(img, d, t, T, th):
    text_c(d, (540, 340), "Not withdrawn yet?", font(64, "bold"), WHITE)
    bank(d, 540, 640, 1.2, (210, 220, 235))
    g = pop(prog(t, 0.4, 0.6))
    text_c(d, (540, 640), "₹", font(int(110 * g) + 1, "sym"), th["accent"])
    if t > 1.0:
        g2 = pop(prog(t, 1.0, 0.5))
        padlock(d, 540, 900, 0.9 * g2 + 0.01, GREEN)
    if t > 1.6:
        g3 = pop(prog(t, 1.6, 0.5))
        text_c(d, (540, 1110), "money put on hold", font(int(62 * g3) + 1, "bold"), GREEN)


def s5(img, d, t, T, th):
    text_c(d, (540, 340), "Saved by June 2026", font(62, "bold"), WHITE)
    k = ease(prog(t, 0.2, 1.4))
    val = int(11158 * k)
    text_c(d, (540, 640), f"₹{val:,}", font(130, "sym"), th["accent"])
    text_c(d, (540, 790), "crore", font(80, "bold"), WHITE)
    if t > 1.6:
        text_c(d, (540, 1000), "in 32.8 lakh complaints", font(50, "semi"), th["soft"])
        text_c(d, (540, 1080), "Source: PIB, July 2026", font(38, "reg"), th["soft"])


def s6(img, d, t, T, th):
    text_c(d, (540, 340), "Faster = better chance", font(62, "bold"), WHITE)
    # clock hand sweeping
    cx, cy, R = 540, 690, 200
    d.ellipse([cx - R, cy - R, cx + R, cy + R], outline=WHITE, width=10)
    a = math.radians(-90 + (t * 120) % 360)
    d.line([(cx, cy), (cx + R * 0.8 * math.cos(a), cy + R * 0.8 * math.sin(a))], fill=th["accent"], width=12)
    d.ellipse([cx - 14, cy - 14, cx + 14, cy + 14], fill=th["accent"])
    if t > 0.8:
        g = pop(prog(t, 0.8, 0.5))
        text_c(d, (540, 1060), "Remember: 1930", font(int(80 * g) + 1, "bold"), th["accent"])


SCENES = [
    dict(say="Lost money to an online fraud? Don't wait till tomorrow.", draw=s1),
    dict(say="Call one nine three zero, the national cyber fraud helpline, or report at cybercrime dot gov dot in.",
         show="Call 1930, the national cyber fraud helpline, or report at cybercrime.gov.in.", draw=s2),
    dict(say="Your complaint reaches banks and payment apps in real time.", draw=s3),
    dict(say="If the money hasn't been withdrawn yet, it can be put on hold.", draw=s4),
    dict(say="By June twenty twenty-six, over eleven thousand crore rupees had been saved this way.",
         show="By June 2026, over ₹11,000 crore had been saved this way.", draw=s5),
    dict(say="The faster you report, the better the chance. Remember: one nine three zero.",
         show="The faster you report, the better the chance. Remember: 1930.", draw=s6),
]

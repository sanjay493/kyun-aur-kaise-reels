import math
from engine import font, text_c, ease, pop, prog, clamp, W

SERIES = "safe"
TITLE = "Lock your Aadhaar fingerprints"
WHITE, DARK = (255, 255, 255), (20, 30, 40)
RED, GREEN = (255, 95, 95), (110, 220, 130)
CARD = (255, 255, 255, 40)


def fingerprint(d, x, y, r, col, width=6):
    for i in range(6):
        rr = r * (0.25 + 0.15 * i)
        d.arc([x - rr * 0.8, y - rr, x + rr * 0.8, y + rr], 200 - 8 * i, 340 + 8 * i, fill=col, width=width)
        d.arc([x - rr * 0.8, y - rr * 0.9, x + rr * 0.8, y + rr * 1.1], 20, 160, fill=col, width=width)


def padlock(d, x, y, s, col, closed=True):
    shackle_y = y - 60 * s if closed else y - 95 * s
    d.arc([x - 45 * s, shackle_y - 50 * s, x + 45 * s, shackle_y + 70 * s], 180, 360, fill=col, width=int(16 * s))
    d.line([(x - 45 * s, shackle_y + 10 * s), (x - 45 * s, y)], fill=col, width=int(16 * s))
    if closed:
        d.line([(x + 45 * s, shackle_y + 10 * s), (x + 45 * s, y)], fill=col, width=int(16 * s))
    d.rounded_rectangle([x - 75 * s, y - 15 * s, x + 75 * s, y + 110 * s], int(18 * s), fill=col)
    d.ellipse([x - 13 * s, y + 30 * s, x + 13 * s, y + 56 * s], fill=DARK)
    d.rectangle([x - 5 * s, y + 50 * s, x + 5 * s, y + 80 * s], fill=DARK)


def s1(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.5))
    d.rounded_rectangle([110, 430, 520, 760], 30, fill=CARD, outline=WHITE, width=4)
    text_c(d, (315, 540), "password", font(int(52 * g) + 1, "bold"), WHITE)
    if t > 0.9:
        text_c(d, (295, 650), "change it", font(46, "semi"), GREEN)
        text_c(d, (435, 650), "✓", font(46, "sym"), GREEN)
    d.rounded_rectangle([560, 430, 970, 760], 30, fill=CARD, outline=WHITE, width=4)
    fingerprint(d, 765, 590, 120 * g, th["accent"])
    if t > 1.6:
        g2 = pop(prog(t, 1.6, 0.5))
        text_c(d, (765, 860), "change it?", font(int(60 * g2) + 1, "bold"), RED)
        text_c(d, (765, 990), "✗", font(int(130 * g2) + 1, "sym"), RED)


def s2(img, d, t, T, th):
    text_c(d, (540, 340), "Copied fingerprints", font(66, "bold"), WHITE)
    # document with a thumb impression
    d.rounded_rectangle([130, 450, 470, 900], 20, fill=(245, 240, 225))
    for i in range(6):
        d.line([(170, 500 + 45 * i), (430, 500 + 45 * i)], fill=(170, 170, 170), width=6)
    fingerprint(d, 360, 820, 55, (60, 70, 160), 4)
    k = ease(prog(t, 0.6, 1.0))
    fingerprint(d, 360 + 360 * k, 820 - 120 * k, 55, RED, 4)
    if t > 1.5:
        g = pop(prog(t, 1.5, 0.5))
        text_c(d, (780, 520), "₹ ₹ ₹", font(int(80 * g) + 1, "sym"), RED)
        text_c(d, (540, 1080), "money withdrawn", font(int(60 * g) + 1, "bold"), RED)


def s3(img, d, t, T, th):
    text_c(d, (540, 340), "Lock your biometrics", font(66, "bold"), WHITE)
    fingerprint(d, 540, 690, 170, th["accent"], 8)
    k = ease(prog(t, 0.6, 0.6))
    padlock(d, 540, 780 + 40 * (1 - k), 1.4, WHITE, closed=t > 1.2)
    if t > 1.3:
        g = pop(prog(t, 1.3, 0.5))
        text_c(d, (540, 1090), "a UIDAI feature", font(int(58 * g) + 1, "bold"), th["accent"])


def phone(d, x, y, th, t):
    d.rounded_rectangle([x - 190, y - 340, x + 190, y + 340], 40, fill=(30, 35, 50), outline=WHITE, width=6)
    d.rounded_rectangle([x - 165, y - 300, x + 165, y + 300], 24, fill=(245, 245, 250))
    text_c(d, (x, y - 230), "mAadhaar / UIDAI", font(30, "bold"), DARK)
    text_c(d, (x, y - 120), "Enter OTP", font(36, "semi"), DARK)
    n = int(clamp((t - 0.8) / 0.25, 0, 6))
    for i in range(6):
        bx = x - 135 + 46 * i
        d.rounded_rectangle([bx, y - 70, bx + 38, y - 10], 8, outline=(120, 120, 140), width=3)
        if i < n:
            text_c(d, (bx + 19, y - 40), "•", font(40, "bold"), DARK)
    on = t > 2.4
    d.rounded_rectangle([x - 135, y + 60, x + 135, y + 140], 40, fill=GREEN if on else (190, 190, 200))
    text_c(d, (x, y + 100), "LOCKED" if on else "Lock", font(36, "bold"), DARK)


def s4(img, d, t, T, th):
    phone(d, 400, 760, th, t)
    g = pop(prog(t, 0.4, 0.5))
    text_c(d, (800, 640), "OTP to", font(int(50 * g) + 1, "semi"), WHITE)
    text_c(d, (800, 710), "registered", font(int(50 * g) + 1, "bold"), th["accent"])
    text_c(d, (800, 780), "mobile", font(int(50 * g) + 1, "bold"), th["accent"])


def s5(img, d, t, T, th):
    text_c(d, (540, 340), "Locked = blocked", font(66, "bold"), WHITE)
    items = [("finger", 0.1), ("iris", 0.5), ("face", 0.9)]
    for i, (name, st) in enumerate(items):
        x = 230 + 310 * i
        g = pop(prog(t, st, 0.5))
        d.ellipse([x - 110, 520, x + 110, 740], fill=CARD, outline=WHITE, width=4)
        if name == "finger":
            fingerprint(d, x, 630, 75 * g, WHITE, 5)
        elif name == "iris":
            d.ellipse([x - 80 * g, 600, x + 80 * g, 660], outline=WHITE, width=5)
            d.ellipse([x - 25 * g, 605, x + 25 * g, 655], fill=WHITE)
        else:
            d.ellipse([x - 60 * g, 570, x + 60 * g, 690], outline=WHITE, width=5)
            d.arc([x - 30, 620, x + 30, 665], 20, 160, fill=WHITE, width=5)
        text_c(d, (x, 790), name, font(44, "semi"), WHITE)
        if t > 1.4:
            padlock(d, x + 70, 680, 0.45, th["accent"])
    if t > 1.6:
        g = pop(prog(t, 1.6, 0.5))
        text_c(d, (540, 990), "a copy won't work", font(int(60 * g) + 1, "bold"), th["accent"])


def s6(img, d, t, T, th):
    text_c(d, (540, 340), "Need it?", font(70, "bold"), WHITE)
    open_ = 0.5 < t < 2.2
    padlock(d, 540, 700, 1.5, GREEN if open_ else th["accent"], closed=not open_)
    g = pop(prog(t, 0.6, 0.5))
    text_c(d, (540, 1020), "unlock for a short time", font(int(58 * g) + 1, "bold"), WHITE)


def s7(img, d, t, T, th):
    d.rounded_rectangle([90, 420, W - 90, 1150], 50, fill=(255, 255, 255, 30), outline=th["accent"], width=6)
    g = pop(prog(t, 0.1, 0.5))
    fingerprint(d, 540, 600, 110 * g, WHITE, 6)
    text_c(d, (540, 800), "can't be reset", font(int(64 * g) + 1, "bold"), WHITE)
    if t > 1.0:
        g2 = pop(prog(t, 1.0, 0.5))
        text_c(d, (540, 960), "keep it LOCKED", font(int(80 * g2) + 1, "bold"), th["accent"])


SCENES = [
    dict(say="You can change a leaked password. Can you change your fingerprint?", draw=s1),
    dict(say="Fraudsters have copied fingerprints from documents to withdraw money through Aadhaar.", draw=s2),
    dict(say="So U.I.D.A.I. lets you lock your Aadhaar biometrics.",
         show="So UIDAI lets you lock your Aadhaar biometrics.", draw=s3),
    dict(say="Use the m-Aadhaar app or U.I.D.A.I. website, with an O.T.P. to your registered mobile.",
         show="Use the mAadhaar app or UIDAI website, with an OTP to your registered mobile.", draw=s4),
    dict(say="Locked, they can't be used for Aadhaar checks.", draw=s5),
    dict(say="Need it? Unlock it briefly.", draw=s6),
    dict(say="A fingerprint can't be reset. So keep it locked.", draw=s7),
]

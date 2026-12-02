from engine import font, text_c, ease, pop, prog, clamp, W

SERIES = "safe"
TITLE = "Got an unpaid traffic challan SMS with a link?"
WHITE, DARK = (255, 255, 255), (20, 30, 40)
RED, GREEN, BAR = (255, 95, 95), (90, 210, 120), (235, 240, 250)
GREY = (120, 130, 145)


def phone(d, x, y, w=440, h=700):
    d.rounded_rectangle([x, y, x + w, y + h], 50, fill=DARK, outline=WHITE, width=6)
    d.rounded_rectangle([x + 22, y + 50, x + w - 22, y + h - 50], 24, fill=BAR)


def cross(d, cx, cy, k, r=55):
    if k <= 0:
        return
    r *= k
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=RED)
    text_c(d, (cx, cy), "✗", font(int(70 * k) + 1, "sym"), WHITE)


def s1(img, d, t, T, th):
    phone(d, 320, 330)
    g = pop(prog(t, 0.2, 0.5))
    if g > 0:
        d.rounded_rectangle([365, 420, 715, 760], 26, fill=WHITE, outline=(200, 205, 215), width=3)
        text_c(d, (540, 470), "TRAFFIC CHALLAN", font(int(30 * g) + 1, "bold"), RED)
        text_c(d, (540, 530), "Unpaid fine!", font(int(38 * g) + 1, "bold"), DARK)
        text_c(d, (540, 585), "Pay today or", font(int(30 * g) + 1, "semi"), GREY)
        text_c(d, (540, 625), "face action", font(int(30 * g) + 1, "semi"), GREY)
        d.rounded_rectangle([400, 670, 680, 735], 30, fill=(40, 110, 230))
        text_c(d, (540, 702), "Tap to pay ›", font(int(32 * g) + 1, "bold"), WHITE)
    if t > 1.5:
        g2 = pop(prog(t, 1.5, 0.5))
        text_c(d, (540, 1120), "Pay now?", font(int(72 * g2) + 1, "bold"), th["accent"])


def s2(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.5))
    text_c(d, (540, 360), "STOP", font(int(110 * g) + 1, "bold"), RED)
    text_c(d, (540, 490), "Traffic police never send", font(54, "bold"), WHITE)
    text_c(d, (540, 560), "payment links by", font(54, "bold"), WHITE)
    for i, lab in enumerate(("SMS", "WhatsApp", "Email")):
        st = 0.6 + i * 0.4
        if t > st:
            y = 700 + i * 150
            d.rounded_rectangle([280, y - 55, 800, y + 55], 30, fill=BAR)
            text_c(d, (500, y), lab, font(50, "bold"), DARK)
            cross(d, 720, y, pop(prog(t, st + 0.2, 0.4)), 42)


def s3(img, d, t, T, th):
    text_c(d, (540, 330), "Fake links can...", font(62, "bold"), WHITE)
    # fake site lookalike
    if t > 0.2:
        g = pop(prog(t, 0.2, 0.5))
        d.rounded_rectangle([110, 450, 520, 820], 26, fill=BAR)
        d.rectangle([110, 450, 520, 510], fill=(40, 80, 160))
        for k in range(4):
            d.rounded_rectangle([150, 550 + k * 60, 480 - k * 40, 580 + k * 60], 10, fill=(200, 205, 215))
        text_c(d, (315, 900), "copy the real site", font(int(44 * g) + 1, "bold"), WHITE)
    if t > 1.0:
        g = pop(prog(t, 1.0, 0.5))
        d.rounded_rectangle([600, 470, 960, 800], 30, fill=(70, 160, 90))
        text_c(d, (780, 600), "APK", font(int(84 * g) + 1, "bold"), WHITE)
        text_c(d, (780, 700), "app file", font(int(40 * g) + 1, "semi"), WHITE)
        text_c(d, (780, 900), "ask you to install", font(int(44 * g) + 1, "bold"), WHITE)
    if t > 1.8:
        g = pop(prog(t, 1.8, 0.4))
        text_c(d, (540, 1080), "Don't.", font(int(90 * g) + 1, "bold"), RED)


def s4(img, d, t, T, th):
    text_c(d, (540, 330), "Check it yourself", font(64, "bold"), WHITE)
    text_c(d, (540, 420), "type the official site", font(46, "semi"), th["soft"])
    d.rounded_rectangle([70, 560, 1010, 680], 60, fill=BAR)
    url = "echallan.parivahan.gov.in"
    n = int(len(url) * clamp(prog(t, 0.3, 1.6)))
    d.text((120, 620), url[:n], font=font(48, "bold"), fill=DARK, anchor="lm")
    if n < len(url) and int(t * 3) % 2 == 0:
        x = 120 + d.textlength(url[:n], font=font(48, "bold"))
        d.line([(x + 4, 590), (x + 4, 650)], fill=DARK, width=4)
    if t > 2.0:
        g = pop(prog(t, 2.0, 0.5))
        r = 60 * g
        d.ellipse([540 - r, 860 - r, 540 + r, 860 + r], fill=GREEN)
        text_c(d, (540, 860), "✓", font(int(76 * g) + 1, "sym"), WHITE)
        text_c(d, (540, 990), "not a link from a message", font(42, "semi"), WHITE)


def s5(img, d, t, T, th):
    d.rounded_rectangle([90, 400, W - 90, 1100], 50, fill=(255, 255, 255, 30), outline=th["accent"], width=6)
    g = pop(prog(t, 0.1, 0.5))
    text_c(d, (540, 560), "Challan by link?", font(int(80 * g) + 1, "bold"), WHITE)
    if t > 0.6:
        g2 = pop(prog(t, 0.6, 0.5))
        text_c(d, (540, 740), "Don't click.", font(int(84 * g2) + 1, "bold"), RED)
    if t > 1.2:
        g3 = pop(prog(t, 1.2, 0.5))
        text_c(d, (540, 910), "Check it yourself.", font(int(76 * g3) + 1, "bold"), th["accent"])


SCENES = [
    dict(say="An S.M.S. says there's an unpaid traffic challan. Pay now, using this link.",
         show="An SMS says there's an unpaid traffic challan. Pay now, using this link.", draw=s1),
    dict(say="Stop. Traffic police never send direct payment links by S.M.S., WhatsApp or email.",
         show="Stop. Traffic police never send direct payment links by SMS, WhatsApp or email.", draw=s2),
    dict(say="Fake links can copy the real website, or ask you to install an A.P.K. app file. Don't.",
         show="Fake links can copy the real website, or ask you to install an APK app file. Don't.", draw=s3),
    dict(say="To check, type the official site yourself: e-challan dot parivahan dot gov dot in.",
         show="To check, type the official site yourself: echallan.parivahan.gov.in", draw=s4),
    dict(say="Challan by link? Don't click. Check it yourself.", draw=s5),
]

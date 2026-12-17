from engine import font, text_c, ease, pop, prog

SERIES = "safe"
TITLE = "The last letter of an SMS sender is a clue"
WHITE, DARK = (255, 255, 255), (25, 30, 45)
RED, GREY = (240, 80, 80), (120, 130, 150)
# Sender names below are made up ("MYBANK", "SHOPPY"...), not real companies.


def phone(d, x0=200, y0=300, x1=880, y1=1180):
    d.rounded_rectangle([x0, y0, x1, y1], 50, fill=(25, 25, 35), outline=WHITE, width=6)
    d.rounded_rectangle([x0 + 22, y0 + 50, x1 - 22, y1 - 40], 26, fill=(245, 245, 250))


def sender(d, cx, cy, body, suffix, scol, size=54, sk=1.0):
    f = font(size, "sym")
    full = body + suffix
    w = d.textlength(full, font=f)
    x = cx - w / 2
    d.text((x, cy), body, font=f, fill=DARK, anchor="lm")
    if sk > 0:
        fs = font(max(1, int(size * sk)), "sym")
        d.text((x + d.textlength(body, font=f), cy), suffix, font=fs, fill=scol, anchor="lm")


def s1(img, d, t, T, th):
    phone(d)
    sender(d, 540, 420, "AD-MYBANK", "-T", (200, 80, 20), 60)
    d.rounded_rectangle([250, 490, 830, 720], 24, fill=(225, 230, 240))
    for i in range(4):
        d.rounded_rectangle([290, 520 + i * 45, 790 - (i % 2) * 120, 540 + i * 45], 10, fill=(190, 195, 210))
    if t > 0.8:
        f = font(60, "sym")
        cx = 540 + d.textlength("AD-MYBANK-T", font=f) / 2 - d.textlength("-T", font=f) / 2
        g = pop(prog(t, 0.8, 0.5))
        r = 62 * g + 1
        d.ellipse([cx - r, 420 - r, cx + r, 420 + r], outline=th["accent"], width=8)
    if t > 1.5:
        g = pop(prog(t, 1.5, 0.5))
        d.rounded_rectangle([360, 800, 720, 920], 40, fill=th["accent"])
        text_c(d, (540, 860), "a clue!", font(int(60 * g) + 1), DARK)


def s2(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.5))
    text_c(d, (540, 380), "Since 2025", font(int(78 * g) + 1), WHITE)
    text_c(d, (540, 480), "TRAI rules", font(int(56 * g) + 1, "semi"), th["soft"])
    k = ease(prog(t, 0.6, 0.8))
    d.rounded_rectangle([160, 600, 920, 760], 40, fill=WHITE)
    sender(d, 540, 680, "XX-SENDER", "-?", (200, 80, 20), 70, sk=k)
    if t > 1.3:
        g2 = pop(prog(t, 1.3, 0.5))
        text_c(d, (540, 870), "registered business senders", font(int(46 * g2) + 1, "semi"), WHITE)
        text_c(d, (540, 940), "get a letter at the end", font(int(46 * g2) + 1, "semi"), th["accent"])


def s3(img, d, t, T, th):
    rows = [("T", "Transactional", "OTPs, bank alerts"), ("S", "Service", "updates, reminders"),
            ("P", "Promotional", "ads, offers"), ("G", "Government", "official messages")]
    starts = [0.2, 0.46 * T, 0.62 * T, 0.8 * T]
    for i, (L, name, eg) in enumerate(rows):
        if t > starts[i]:
            g = pop(prog(t, starts[i], 0.45))
            y = 380 + i * 205
            d.rounded_rectangle([110, y - 85, 970, y + 85], 34, fill=(255, 255, 255, 36))
            d.rounded_rectangle([130, y - 65, 270, y + 65], 30, fill=th["accent"])
            text_c(d, (200, y), "-" + L, font(int(66 * g) + 1, "sym"), DARK)
            d.text((310, y - 28), name, font=font(int(52 * g) + 1), fill=WHITE, anchor="lm")
            d.text((310, y + 36), eg, font=font(int(38 * g) + 1, "reg"), fill=th["soft"], anchor="lm")


def s4(img, d, t, T, th):
    phone(d)
    sender(d, 540, 420, "+91 9XXXX XXXXX", "", DARK, 50)
    d.rounded_rectangle([280, 480, 800, 760], 24, fill=(225, 230, 240))
    text_c(d, (540, 540), "Dear customer,", font(36, "semi"), DARK)
    text_c(d, (540, 600), "your bank account", font(36, "reg"), DARK)
    text_c(d, (540, 650), "is blocked. Click:", font(36, "reg"), DARK)
    text_c(d, (540, 705), "[ link ]", font(36, "semi"), (40, 90, 220))
    if t > 0.9:
        g = pop(prog(t, 0.9, 0.5))
        d.rounded_rectangle([240, 860, 840, 1010], 40, fill=RED)
        text_c(d, (540, 935), "Be suspicious", font(int(64 * g) + 1), WHITE)


def s5(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.5))
    d.rounded_rectangle([160, 380, 920, 540], 40, fill=WHITE)
    sender(d, 540, 460, "AD-MYBANK", "-T", (200, 80, 20), 66)
    if t > 0.8:
        g2 = pop(prog(t, 0.8, 0.5))
        d.rounded_rectangle([250, 650, 830, 830], 40, fill=(235, 235, 245))
        text_c(d, (540, 740), "OTP  ••••••", font(int(64 * g2) + 1, "sym"), DARK)
        k = ease(prog(t, 1.2, 0.5))
        d.line([(230, 640), (230 + 620 * k, 640 + 200 * k)], fill=RED, width=16)
        d.line([(850, 640), (850 - 620 * k, 640 + 200 * k)], fill=RED, width=16)
    if t > 1.6:
        text_c(d, (540, 960), "never share it", font(int(60 * pop(prog(t, 1.6, 0.5))) + 1), th["accent"])


def s6(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.5))
    text_c(d, (540, 450), "Read the SENDER", font(int(78 * g) + 1), th["accent"])
    if t > 0.8:
        text_c(d, (540, 600), "before the message", font(int(64 * pop(prog(t, 0.8, 0.5))) + 1), WHITE)
    if t > 1.3:
        g2 = pop(prog(t, 1.3, 0.5))
        d.rounded_rectangle([200, 760, 880, 900], 40, fill=WHITE)
        text_c(d, (540, 830), "-T   -S   -P   -G", font(int(60 * g2) + 1, "sym"), (200, 80, 20))


SCENES = [
    dict(say="See the last letter in an SMS sender's name? It's a clue.", draw=s1),
    dict(say="Since twenty twenty-five, T.R.A.I. adds it to registered business senders.",
         show="Since 2025, TRAI adds it to registered business senders.", draw=s2),
    dict(say="T for transactional, like O.T.P.s and bank alerts. S for service. P for promotional. G for government.",
         show="T for transactional, like OTPs and bank alerts. S for service. P for promotional. G for government.",
         draw=s3),
    dict(say="A bank message from a ten-digit mobile number? Be suspicious.",
         show="A \"bank\" message from a 10-digit mobile number? Be suspicious.", draw=s4),
    dict(say="Even with the right letter, never share an O.T.P.",
         show="Even with the right letter, never share an OTP.", draw=s5),
    dict(say="Read the sender before you read the message.", draw=s6),
]

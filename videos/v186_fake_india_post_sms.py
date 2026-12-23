from engine import font, text_c, ease, pop, prog

SERIES = "safe"
TITLE = "“Update your address” parcel SMS? It's fake"
WHITE, DARK = (255, 255, 255), (25, 30, 45)
RED, GREEN, GREY = (240, 80, 80), (120, 220, 130), (120, 130, 150)
LINK = (40, 110, 220)
# The SMS and website below are mock-ups; the link is drawn as a blank bar, not a real address.


def phone(d, x0=230, y0=290, x1=850, y1=1180):
    d.rounded_rectangle([x0, y0, x1, y1], 50, fill=(25, 25, 35), outline=WHITE, width=6)
    d.rounded_rectangle([x0 + 22, y0 + 50, x1 - 22, y1 - 40], 26, fill=(245, 245, 250))


def sms(d, x0, y0, x1, lines, g=1.0):
    h = 70 + 56 * len(lines) + 70
    d.rounded_rectangle([x0, y0, x1, y0 + h], 24, fill=(225, 230, 240))
    f = font(max(1, int(36 * g)), "semi")
    for i, s in enumerate(lines):
        d.text((x0 + 30, y0 + 60 + i * 56), s, font=f, fill=DARK, anchor="lm")
    d.rounded_rectangle([x0 + 30, y0 + h - 70, x0 + 330, y0 + h - 38], 10, fill=LINK)
    return y0 + h


def stamp(d, cx, cy, s, txt, col):
    f = font(int(80 * s) + 1)
    w = d.textlength(txt, font=f)
    d.rounded_rectangle([cx - w / 2 - 30, cy - 65 * s, cx + w / 2 + 30, cy + 65 * s], 20, outline=col,
                        width=max(1, int(12 * s)))
    text_c(d, (cx, cy), txt, f, col)


def parcel(d, cx, cy, s):
    d.polygon([(cx - s, cy - s * 0.4), (cx, cy - s * 0.8), (cx + s, cy - s * 0.4), (cx, cy)], fill=(230, 190, 130))
    d.polygon([(cx - s, cy - s * 0.4), (cx, cy), (cx, cy + s), (cx - s, cy + s * 0.6)], fill=(200, 150, 90))
    d.polygon([(cx + s, cy - s * 0.4), (cx, cy), (cx, cy + s), (cx + s, cy + s * 0.6)], fill=(175, 125, 70))


def s1(img, d, t, T, th):
    phone(d)
    text_c(d, (540, 400), "New message", font(40, "semi"), GREY)
    g = pop(prog(t, 0.2, 0.5))
    if g > 0:
        sms(d, 280, 460, 800, ["Your parcel could not be", "delivered. Update your", "address within 24 hours."],
            g)
    if t > 1.4:
        parcel(d, 540, 940, 110 * pop(prog(t, 1.4, 0.4)))


def s2(img, d, t, T, th):
    phone(d)
    sms(d, 280, 400, 800, ["Your parcel could not be", "delivered. Update your", "address within 24 hours."])
    if t > 0.3:
        stamp(d, 540, 560, pop(prog(t, 0.3, 0.4)), "FAKE", RED)
    if t > 1.0:
        g = pop(prog(t, 1.0, 0.4))
        d.rounded_rectangle([270, 760, 810, 1110], 30, fill=WHITE, outline=GREEN, width=6)
        text_c(d, (540, 820), "PIB Fact Check:", font(int(40 * g) + 1), DARK)
        for i, s in enumerate(["India Post never", "sends messages", "asking you to update", "your address"]):
            text_c(d, (540, 885 + i * 52), s, font(int(36 * g) + 1, "semi"), DARK)


def s3(img, d, t, T, th):
    phone(d)
    d.rounded_rectangle([260, 350, 820, 410], 20, fill=(225, 230, 240))
    d.rounded_rectangle([280, 368, 600, 392], 8, fill=GREY)
    text_c(d, (540, 470), "Re-delivery fee", font(44), DARK)
    g = pop(prog(t, 0.3, 0.5))
    text_c(d, (540, 560), "₹80 only", font(int(66 * g) + 1, "sym"), RED)
    if t > 1.0:
        k = ease(prog(t, 1.0, 0.6))
        for i, lab in enumerate(["Card number", "Expiry", "CVV"]):
            y = 680 + i * 120
            d.rounded_rectangle([290, y, 790, y + 80], 16, fill=WHITE, outline=GREY, width=4)
            d.text((310, y + 40), lab, font=font(32, "semi"), fill=GREY, anchor="lm")
            if k > i / 3:
                d.rounded_rectangle([560, y + 25, 560 + 200 * min(1, (k - i / 3) * 3), y + 55], 8, fill=DARK)


def s4(img, d, t, T, th):
    # card details fly off to a hooded scammer
    k = ease(prog(t, 0.2, 1.0))
    x = 260 + 480 * k
    d.rounded_rectangle([x - 130, 560, x + 130, 720], 20, fill=(90, 140, 230))
    d.rectangle([x - 130, 600, x + 130, 630], fill=(40, 50, 80))
    d.rounded_rectangle([x - 100, 660, x + 20, 690], 8, fill=WHITE)
    d.ellipse([720, 760, 960, 1000], fill=(40, 40, 55))
    d.chord([750, 840, 930, 960], 0, 180, fill=(20, 20, 30))
    d.ellipse([790, 860, 820, 890], fill=th["accent"])
    d.ellipse([860, 860, 890, 890], fill=th["accent"])
    text_c(d, (540, 380), "Your card details", font(52), WHITE)
    if t > 1.2:
        g = pop(prog(t, 1.2, 0.4))
        d.rounded_rectangle([110, 1060, 700, 1170], 44, fill=RED)
        text_c(d, (405, 1115), "go to scammers", font(int(54 * g) + 1), WHITE)


def s5(img, d, t, T, th):
    phone(d)
    sms(d, 280, 400, 800, ["Your parcel could not be", "delivered. Update your", "address within 24 hours."])
    if t > 0.2:
        g = pop(prog(t, 0.2, 0.4))
        cx, cy = 460, 654
        r = 52 * g + 1
        d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=RED, width=10)
        d.line([(cx - r * 0.7, cy - r * 0.7), (cx + r * 0.7, cy + r * 0.7)], fill=RED, width=10)
        text_c(d, (712, 654), "don't tap", font(int(40 * g) + 1), RED)
    if t > 1.2:
        g = pop(prog(t, 1.2, 0.4))
        d.rounded_rectangle([280, 770, 800, 1110], 30, fill=WHITE, outline=GREEN, width=6)
        text_c(d, (540, 840), "Track it yourself:", font(int(40 * g) + 1), DARK)
        text_c(d, (540, 920), "official India Post", font(int(38 * g) + 1, "semi"), DARK)
        text_c(d, (540, 975), "website", font(int(38 * g) + 1, "semi"), DARK)
        text_c(d, (540, 1050), "typed in by you", font(int(32 * g) + 1, "reg"), GREY)


def s6(img, d, t, T, th):
    parcel(d, 540, 560, 150 * pop(prog(t, 0.1, 0.5)))
    if t > 0.6:
        g = pop(prog(t, 0.6, 0.5))
        d.rounded_rectangle([110, 870, 970, 1110], 50, fill=th["accent"])
        text_c(d, (540, 945), "Address-update link?", font(int(56 * g) + 1), DARK)
        text_c(d, (540, 1040), "Don't tap. Check it yourself.", font(int(52 * g) + 1), DARK)


SCENES = [
    dict(say="Your parcel could not be delivered. Update your address within twenty-four hours. Got this text?",
         show="“Your parcel could not be delivered. Update your address within 24 hours.” Got this text?", draw=s1),
    dict(say="It's fake. The government's fact check unit says India Post never sends such address-update messages.",
         draw=s2),
    dict(say="The link opens a look-alike site asking for a small fee and your card details.", draw=s3),
    dict(say="Those details go straight to scammers.", draw=s4),
    dict(say="To track a parcel, type in the official India Post website yourself.",
         draw=s5),
    dict(say="Address-update link? Don't tap. Check it yourself.", draw=s6),
]

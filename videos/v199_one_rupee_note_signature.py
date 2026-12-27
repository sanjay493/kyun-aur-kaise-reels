import math
from engine import font, text_c, ease, pop, prog

SERIES = "money"
TITLE = "Why isn't the ₹1 note signed by the RBI Governor?"
WHITE, DARK = (255, 255, 255), (25, 30, 45)
PINK, GREEN, PURPLE, BLUE = (240, 170, 190), (150, 205, 150), (205, 170, 220), (120, 170, 230)
COIN, COIN2, RED = (225, 225, 230), (175, 175, 185), (240, 80, 80)


def tag(d, y, s, col, g=1.0, size=50):
    f = font(int(size * g) + 1)
    tw = d.textlength(s, font=f)
    d.rounded_rectangle([540 - tw / 2 - 40, y - 50, 540 + tw / 2 + 40, y + 50], 40, fill=col)
    text_c(d, (540, y), s, f, DARK)


def squiggle(d, x, y, w, col, k=1.0, width=5):
    """A made-up signature: a wavy line drawn left to right (k = how much is drawn)."""
    pts = []
    n = int(40 * k)
    for i in range(n + 1):
        u = i / 40
        pts.append((x + w * u, y + 18 * math.sin(u * 14) * (1 - 0.5 * u) - 10 * math.sin(u * 5)))
    if len(pts) > 1:
        d.line(pts, fill=col, width=width, joint="curve")


def note(d, cx, cy, w, h, col, value, issuer, signer, sig_k=1.0, s=1.0):
    """Plain mock-up banknote (not a real design): value, issuer line and a signature box."""
    w, h = w * s, h * s
    x0, y0 = cx - w / 2, cy - h / 2
    d.rounded_rectangle([x0, y0, x0 + w, y0 + h], int(18 * s), fill=col, outline=WHITE, width=5)
    d.rounded_rectangle([x0 + 14 * s, y0 + 14 * s, x0 + w - 14 * s, y0 + h - 14 * s], int(12 * s),
                        outline=(255, 255, 255, 150), width=3)
    text_c(d, (cx, y0 + 55 * s), issuer, font(int(30 * s) + 1, "semi"), DARK)
    text_c(d, (x0 + 110 * s, cy + 10 * s), value, font(int(84 * s) + 1, "sym"), DARK)
    d.ellipse([cx - 40 * s, cy - 45 * s, cx + 60 * s, cy + 55 * s], outline=(255, 255, 255, 200), width=4)
    squiggle(d, x0 + w - 260 * s, cy + 30 * s, 190 * s, DARK, sig_k, max(2, int(5 * s)))
    text_c(d, (x0 + w - 165 * s, cy + 85 * s), signer, font(int(24 * s) + 1, "semi"), DARK)


def s1(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.5))
    note(d, 540, 600, 820, 400, PINK, "₹1", "GOVERNMENT OF INDIA", "", 1.0, max(0.05, g))
    if t > 0.9:
        k = pop(prog(t, 0.9, 0.4))
        d.ellipse([700 - 110 * k, 640 - 90 * k, 700 + 110 * k, 640 + 90 * k], outline=th["accent"], width=8)
    if t > 1.5:
        tag(d, 1010, "not the RBI Governor", th["accent"], pop(prog(t, 1.5, 0.4)), 50)


def s2(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.5))
    note(d, 540, 560, 820, 400, PURPLE, "₹10", "RESERVE BANK OF INDIA", "GOVERNOR", ease(prog(t, 0.6, 1.0)),
         max(0.05, g))
    if t > 1.2:
        tag(d, 960, "issued by the RBI", th["accent"], pop(prog(t, 1.2, 0.4)), 50)
    if t > 1.7:
        text_c(d, (540, 1090), "signed by its Governor", font(46, "semi"), th["soft"])


def building(d, cx, cy, s, col, label):
    d.polygon([(cx - 200 * s, cy - 120 * s), (cx, cy - 220 * s), (cx + 200 * s, cy - 120 * s)], fill=col)
    for i in range(5):
        x = cx - 160 * s + i * 80 * s
        d.rectangle([x - 18 * s, cy - 110 * s, x + 18 * s, cy + 60 * s], fill=col)
    d.rectangle([cx - 220 * s, cy + 60 * s, cx + 220 * s, cy + 95 * s], fill=col)
    text_c(d, (cx, cy + 150 * s), label, font(int(40 * s) + 1), WHITE)


def s3(img, d, t, T, th):
    building(d, 540, 520, 1.0, th["accent"], "Government of India")
    k = ease(prog(t, 0.5, 0.9))
    note(d, 540, 640 + 330 * k, 820, 400, PINK, "₹1", "GOVERNMENT OF INDIA", "", 1.0, 0.55 + 0.15 * k)


def s4(img, d, t, T, th):
    note(d, 540, 560, 820, 400, PINK, "₹1", "GOVERNMENT OF INDIA", "SECRETARY", ease(prog(t, 0.3, 1.2)), 1.0)
    if t > 1.3:
        tag(d, 960, "Finance Ministry secretary", th["accent"], pop(prog(t, 1.3, 0.4)), 48)


def coin(d, cx, cy, r, label):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=COIN, outline=COIN2, width=8)
    text_c(d, (cx, cy), label, font(int(r * 0.7), "sym"), DARK)


def s5(img, d, t, T, th):
    building(d, 270, 480, 0.6, th["accent"], "Govt: mints")
    building(d, 810, 480, 0.6, BLUE, "RBI: distributes")
    k = ease(prog(t, 0.3, 1.6))
    for i, lab in enumerate(("₹1", "₹2", "₹5")):
        x = 270 + 540 * k + (i - 1) * 140
        y = 880 - 80 * math.sin(k * math.pi)
        coin(d, x, y, 60, lab)
    d.line([(400, 1000), (680, 1000)], fill=WHITE, width=6)
    d.polygon([(700, 1000), (675, 985), (675, 1015)], fill=WHITE)
    if t > 1.6:
        text_c(d, (540, 1110), "coins come from the government", font(42, "semi"), th["soft"])


def s6(img, d, t, T, th):
    note(d, 540, 430, 820, 300, PINK, "₹1", "GOVERNMENT OF INDIA", "SECRETARY", 1.0, 0.8)
    note(d, 540, 800, 820, 300, PURPLE, "₹10", "RESERVE BANK OF INDIA", "GOVERNOR", 1.0, 0.8)
    if t > 0.8:
        tag(d, 1080, "signature = who issued it", th["accent"], pop(prog(t, 0.8, 0.4)), 48)


SCENES = [
    dict(say="Look closely at a one rupee note. No R.B.I. Governor's signature.",
         show="Look closely at a ₹1 note. No RBI Governor's signature.", draw=s1),
    dict(say="A ten rupee note is issued by the Reserve Bank and signed by its Governor.",
         show="A ₹10 note is issued by the Reserve Bank and signed by its Governor.", draw=s2),
    dict(say="The one rupee note is issued by the Government of India itself.",
         show="The ₹1 note is issued by the Government of India itself.", draw=s3),
    dict(say="So a Finance Ministry secretary signs it instead.", draw=s4),
    dict(say="Coins too come from the government. The Reserve Bank only distributes them.", draw=s5),
    dict(say="Different signer, same money. The signature tells you who issued the note.", draw=s6),
]

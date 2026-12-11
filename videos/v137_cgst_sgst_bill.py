import math
from engine import font, text_c, ease, pop, prog, clamp, W

SERIES = "money"
TITLE = "CGST + SGST on your bill: are you taxed twice?"
WHITE, DARK = (255, 255, 255), (20, 30, 40)
PAPER = (250, 246, 232)
INK = (40, 50, 70)
BLUE = (90, 160, 255)
ORANGE = (255, 150, 70)
GREEN = (90, 210, 120)


def bill(d, cx, top, rows, hi=None, s=1.0):
    w, lh = 300 * s, 78 * s
    h = 70 * s + lh * len(rows)
    d.rectangle([cx - w, top, cx + w, top + h], fill=PAPER)
    # zigzag bottom
    zz = [(cx - w + i * 30 * s, top + h + (12 * s if i % 2 else 0)) for i in range(int(2 * w / (30 * s)) + 1)]
    d.polygon([(cx - w, top + h)] + zz + [(cx + w, top + h)], fill=PAPER)
    f = font(int(44 * s), "sym")
    for i, (a, b) in enumerate(rows):
        y = top + 50 * s + i * lh
        col = INK
        if hi and a in hi:
            col = hi[a]
            light = tuple(int(c * 0.35 + 255 * 0.65) for c in col)
            d.rounded_rectangle([cx - w + 14, y - 32 * s, cx + w - 14, y + 32 * s], 12, fill=light)
        d.text((cx - w + 30 * s, y), a, font=f, fill=INK, anchor="lm")
        d.text((cx + w - 30 * s, y), b, font=f, fill=INK, anchor="rm")


ROWS = [("Thali", "₹200.00"), ("CGST 2.5%", "₹5.00"), ("SGST 2.5%", "₹5.00"), ("Total", "₹210.00")]


def s1(img, d, t, T, th):
    g = ease(prog(t, 0.0, 0.6))
    bill(d, 540, 420 + 80 * (1 - g), ROWS)
    if t > 1.0:
        g2 = pop(prog(t, 1.0, 0.5))
        text_c(d, (540, 1000), "Taxed twice?", font(int(90 * g2) + 1, "bold"), th["accent"])


def s2(img, d, t, T, th):
    text_c(d, (540, 330), "One tax: GST", font(70, "bold"), WHITE)
    g = pop(prog(t, 0.2, 0.5))
    r = 190 * g
    d.ellipse([540 - r, 680 - r, 540 + r, 680 + r], fill=th["accent"])
    text_c(d, (540, 680), "GST", font(int(100 * g) + 1, "bold"), DARK)
    if t > 1.0:
        k = ease(prog(t, 1.0, 0.8))
        dx = 210 * k
        for sgn, col, lab in ((-1, BLUE, "CGST"), (1, ORANGE, "SGST")):
            cx = 540 + sgn * dx
            d.pieslice([cx - 150, 980 - 150, cx + 150, 980 + 150], 0, 360, fill=col)
            text_c(d, (cx, 980), lab, font(56, "bold"), WHITE)
        text_c(d, (540, 1160), "two equal halves", font(50, "semi"), th["soft"])


def building(d, cx, cy, col, lab, s=1.0):
    d.polygon([(cx - 170 * s, cy - 60 * s), (cx + 170 * s, cy - 60 * s), (cx, cy - 160 * s)], fill=col)
    d.rectangle([cx - 150 * s, cy - 60 * s, cx + 150 * s, cy + 130 * s], fill=col)
    for i in range(4):
        x = cx - 105 * s + i * 70 * s
        d.rectangle([x - 14 * s, cy - 30 * s, x + 14 * s, cy + 110 * s], fill=(255, 255, 255, 120))
    text_c(d, (cx, cy + 200 * s), lab, font(int(48 * s), "bold"), WHITE)


def s3(img, d, t, T, th):
    text_c(d, (540, 320), "Where it goes", font(66, "bold"), WHITE)
    building(d, 280, 720, BLUE, "Centre")
    text_c(d, (280, 480), "CGST", font(54, "bold"), BLUE)
    if t > 1.1:
        building(d, 800, 720, ORANGE, "Your state")
        text_c(d, (800, 480), "SGST", font(54, "bold"), ORANGE)
    k = ease(prog(t, 0.2, 0.8))
    x = 540 - 260 * k
    d.ellipse([x - 50, 1080 - 50, x + 50, 1080 + 50], fill=th["accent"])
    text_c(d, (x, 1080), "₹", font(60, "sym"), DARK)
    if t > 1.1:
        k2 = ease(prog(t, 1.1, 0.8))
        x2 = 540 + 260 * k2
        d.ellipse([x2 - 50, 1080 - 50, x2 + 50, 1080 + 50], fill=th["accent"])
        text_c(d, (x2, 1080), "₹", font(60, "sym"), DARK)


def s4(img, d, t, T, th):
    text_c(d, (540, 330), "On a 5% GST bill", font(64, "bold"), WHITE)
    g = pop(prog(t, 0.2, 0.5))
    text_c(d, (540, 520), "5%", font(int(150 * g) + 1, "bold"), th["accent"])
    if t > 0.8:
        g2 = pop(prog(t, 0.8, 0.5))
        text_c(d, (540, 690), "=", font(int(90 * g2) + 1, "bold"), WHITE)
        text_c(d, (330, 860), "2.5%", font(int(110 * g2) + 1, "bold"), BLUE)
        text_c(d, (540, 860), "+", font(int(90 * g2) + 1, "bold"), WHITE)
        text_c(d, (750, 860), "2.5%", font(int(110 * g2) + 1, "bold"), ORANGE)
        text_c(d, (330, 980), "CGST", font(48, "bold"), BLUE)
        text_c(d, (750, 980), "SGST", font(48, "bold"), ORANGE)


def s5(img, d, t, T, th):
    text_c(d, (540, 320), "₹200 thali", font(66, "bold"), WHITE)
    bill(d, 540, 420, ROWS, hi={"CGST 2.5%": BLUE, "SGST 2.5%": ORANGE})
    if t > 1.0:
        g = pop(prog(t, 1.0, 0.5))
        text_c(d, (540, 920), "₹5 + ₹5 = ₹10 tax", font(int(70 * g) + 1, "sym"), th["accent"])
        text_c(d, (540, 1030), "= 5% of ₹200", font(int(52 * g) + 1, "sym"), WHITE)


def s6(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.5))
    text_c(d, (540, 360), "Two lines on the bill", font(int(64 * g) + 1, "bold"), WHITE)
    text_c(d, (540, 460), "one tax", font(int(80 * g) + 1, "bold"), th["accent"])
    if t > 0.9:
        g2 = pop(prog(t, 0.9, 0.5))
        r = 170 * g2
        d.pieslice([540 - r, 780 - r, 540 + r, 780 + r], 90, 270, fill=BLUE)
        d.pieslice([540 - r, 780 - r, 540 + r, 780 + r], 270, 90, fill=ORANGE)
        text_c(d, (540 - 85 * g2, 780), "Centre", font(int(40 * g2) + 1, "bold"), WHITE)
        text_c(d, (540 + 85 * g2, 780), "State", font(int(40 * g2) + 1, "bold"), WHITE)
        text_c(d, (540, 1060), "shared by both", font(int(58 * g2) + 1, "bold"), WHITE)


SCENES = [
    dict(say="Your bill shows C.G.S.T. and S.G.S.T. Are you paying tax twice?",
         show="Your bill shows CGST and SGST. Are you paying tax twice?", draw=s1),
    dict(say="No. It's one tax, G.S.T., split into two equal halves.",
         show="No. It's one tax, GST, split into two equal halves.", draw=s2),
    dict(say="C.G.S.T. goes to the Centre. S.G.S.T. goes to your state.",
         show="CGST goes to the Centre. SGST goes to your state.", draw=s3),
    dict(say="So five percent G.S.T. is two and a half percent plus two and a half percent.",
         show="So 5% GST is 2.5% + 2.5%.", draw=s4),
    dict(say="A two hundred rupee thali? Five rupees plus five rupees.",
         show="A ₹200 thali? ₹5 + ₹5.", draw=s5),
    dict(say="Two lines on the bill, one tax, shared by Centre and state.", draw=s6),
]

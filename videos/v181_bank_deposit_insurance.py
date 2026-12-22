import math
from engine import font, text_c, ease, pop, prog

SERIES = "money"
TITLE = "If your bank shuts down: ₹5 lakh deposit insurance"
WHITE, DARK = (255, 255, 255), (25, 30, 45)
GREEN, RED, BLUE, GREY = (130, 230, 140), (255, 110, 90), (110, 200, 255), (150, 160, 175)


def tag(d, y, s, col, g=1.0, size=50, x=540, kind="bold"):
    f = font(int(size * g) + 1, kind)
    tw = d.textlength(s, font=f)
    d.rounded_rectangle([x - tw / 2 - 40, y - 50, x + tw / 2 + 40, y + 50], 40, fill=col)
    text_c(d, (x, y), s, f, DARK)


def bank(d, cx, base, w, col=(230, 235, 245), label="BANK", shut=0.0):
    if w < 80:
        return
    h = w * 0.75
    d.polygon([(cx - w / 2 - 20, base - h), (cx, base - h - w * 0.32), (cx + w / 2 + 20, base - h)], fill=col)
    for i in range(4):
        x = cx - w / 2 + 30 + i * (w - 60) / 3
        d.rectangle([x - 16, base - h + 10, x + 16, base - 20], fill=col)
    d.rectangle([cx - w / 2 - 20, base - 20, cx + w / 2 + 20, base], fill=col)
    text_c(d, (cx, base - h - w * 0.12), label, font(int(w * 0.11)), DARK)
    if shut > 0:
        a = int(255 * shut)
        d.line([(cx - w / 2, base - h * 0.8), (cx + w / 2, base - h * 0.2)], fill=RED + (a,), width=26)
        d.line([(cx - w / 2, base - h * 0.2), (cx + w / 2, base - h * 0.8)], fill=RED + (a,), width=26)


def shield(d, cx, cy, s, col):
    pts = [(cx - s, cy - s * 0.9), (cx, cy - s * 1.15), (cx + s, cy - s * 0.9), (cx + s * 0.85, cy + s * 0.3),
           (cx, cy + s * 1.15), (cx - s * 0.85, cy + s * 0.3)]
    d.polygon(pts, fill=col)
    d.line([(cx - s * 0.4, cy), (cx - s * 0.08, cy + s * 0.35), (cx + s * 0.45, cy - s * 0.35)], fill=DARK,
           width=max(1, int(s * 0.16)), joint="curve")


def s1(img, d, t, T, th):
    bank(d, 540, 900, 460, shut=ease(prog(t, 0.6, 0.5)))
    if t > 1.2:
        text_c(d, (540, 1060), "Your savings?", font(int(70 * pop(prog(t, 1.2, 0.4))) + 1), th["accent"])
    text_c(d, (540, 330), "Bank shuts down...", font(58), WHITE)


def s2(img, d, t, T, th):
    g = pop(prog(t, 0.2, 0.5))
    shield(d, 540, 610, 180 * g, th["accent"])
    if t > 0.8:
        text_c(d, (540, 900), "DICGC", font(int(90 * pop(prog(t, 0.8, 0.4))) + 1), WHITE)
        text_c(d, (540, 985), "Deposit Insurance and Credit", font(38, "semi"), th["soft"])
        text_c(d, (540, 1035), "Guarantee Corporation", font(38, "semi"), th["soft"])
    if t > 1.8:
        tag(d, 1150, "part of the Reserve Bank (RBI)", WHITE, pop(prog(t, 1.8, 0.4)), 40)


def s3(img, d, t, T, th):
    items = ["Savings", "Fixed (FD)", "Recurring (RD)", "Current"]
    for i, it in enumerate(items):
        g = ease(prog(t, 0.2 + i * 0.35, 0.4))
        if g <= 0:
            continue
        y = 400 + i * 120
        x = 200 + 60 * (1 - g)
        d.rounded_rectangle([x, y - 45, x + 520, y + 45], 30, fill=(255, 255, 255, int(50 * g)))
        text_c(d, (x + 40, y), it, font(46, "semi"), WHITE, anchor="lm")
        d.line([(x + 440, y), (x + 465, y + 22), (x + 505, y - 25)], fill=GREEN, width=12, joint="curve")
    if t > 1.8:
        g = pop(prog(t, 1.8, 0.5))
        text_c(d, (540, 950), "covered up to", font(44, "semi"), th["soft"])
        text_c(d, (540, 1060), "₹5,00,000", font(int(110 * g) + 1, "sym"), th["accent"])


def s4(img, d, t, T, th):
    k1 = ease(prog(t, 0.2, 0.7))
    k2 = ease(prog(t, 1.0, 0.7))
    x0, x1 = 190, 890
    d.rounded_rectangle([x0, 560, x1, 700], 20, outline=WHITE, width=6)
    mid = x0 + (x1 - x0) * 0.82
    d.rounded_rectangle([x0 + 8, 568, x0 + 8 + (mid - x0 - 8) * k1, 692], 14, fill=BLUE)
    if k2 > 0:
        d.rounded_rectangle([mid, 568, mid + (x1 - 8 - mid) * k2, 692], 14, fill=GREEN)
    text_c(d, (x0 + (mid - x0) / 2, 630), "deposit", font(44), DARK)
    if k2 > 0.5:
        text_c(d, (mid + (x1 - mid) / 2, 760), "interest", font(40, "semi"), GREEN)
    text_c(d, (540, 450), "₹5 lakh limit =", font(56, "sym"), WHITE)
    if t > 1.9:
        tag(d, 950, "deposit + interest together", th["accent"], pop(prog(t, 1.9, 0.4)), 48)


def s5(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.4))
    bank(d, 300, 720, 280 * g, label="BANK A")
    if t > 0.6:
        bank(d, 780, 720, 280 * pop(prog(t, 0.6, 0.4)), label="BANK B")
    if t > 1.0:
        s = pop(prog(t, 1.0, 0.4))
        shield(d, 300, 830, 55 * s, GREEN)
        shield(d, 780, 830, 55 * s, GREEN)
        text_c(d, (300, 950), "₹5 lakh", font(46, "sym"), GREEN)
        text_c(d, (780, 950), "₹5 lakh", font(46, "sym"), GREEN)
    if t > 2.2:
        tag(d, 1130, "premium paid by the bank, not you", WHITE, pop(prog(t, 2.2, 0.4)), 40)


def s6(img, d, t, T, th):
    shield(d, 540, 560, 170 * pop(prog(t, 0.1, 0.5)), th["accent"])
    lines = [("₹5 lakh", th["accent"], 0.4), ("per depositor", WHITE, 0.9), ("per bank", WHITE, 1.4)]
    for i, (s, c, t0) in enumerate(lines):
        if t > t0:
            text_c(d, (540, 850 + i * 100), s, font(int(70 * pop(prog(t, t0, 0.4))) + 1, "sym" if i == 0 else "bold"), c)


SCENES = [
    dict(say="What if your bank shut down tomorrow? Would your savings vanish?", draw=s1),
    dict(say="Here's your safety net: D.I.C.G.C., a part of the Reserve Bank, insures bank deposits.",
         show="Here's your safety net: DICGC, a part of the Reserve Bank, insures bank deposits.", draw=s2),
    dict(say="Savings, fixed, recurring and current deposits are covered up to five lakh rupees.",
         show="Savings, fixed, recurring and current deposits are covered up to ₹5 lakh.", draw=s3),
    dict(say="That limit counts your deposit and its interest together.", draw=s4),
    dict(say="Deposits in two different banks are insured separately. And the bank pays the premium, not you.",
         draw=s5),
    dict(say="Five lakh, per depositor, per bank.", show="₹5 lakh, per depositor, per bank.", draw=s6),
]

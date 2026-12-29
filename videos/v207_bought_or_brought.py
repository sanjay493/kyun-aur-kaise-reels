from engine import font, text_c, ease, pop, prog

SERIES = "english"
TITLE = "Bought or brought?"
WHITE, DARK = (255, 255, 255), (25, 30, 45)
RED, GREEN, COIN, BAG, SAMOSA = (240, 80, 80), (110, 210, 120), (250, 200, 70), (90, 150, 230), (225, 160, 70)


def tag(d, y, s, col, g=1.0, size=50):
    f = font(int(size * g) + 1)
    tw = d.textlength(s, font=f)
    d.rounded_rectangle([540 - tw / 2 - 40, y - 50, 540 + tw / 2 + 40, y + 50], 40, fill=col)
    text_c(d, (540, y), s, f, DARK)


def word(d, cx, cy, s, hl, size, col=WHITE, hcol=None):
    f = font(size)
    x = cx - d.textlength(s, font=f) / 2
    for i, ch in enumerate(s):
        d.text((x, cy), ch, font=f, fill=(hcol if i in hl else col), anchor="lm")
        x += d.textlength(ch, font=f)


def line(d, y, parts, size=50, box=True):
    f = font(size, "semi")
    w = sum(d.textlength(s, font=f) for s, _ in parts)
    if box:
        d.rounded_rectangle([540 - w / 2 - 40, y - 55, 540 + w / 2 + 40, y + 55], 30, fill=WHITE)
    x = 540 - w / 2
    for s, c in parts:
        d.text((x, y), s, font=f, fill=c, anchor="lm"); x += d.textlength(s, font=f)


def coin(d, cx, cy, r):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=COIN, outline=(200, 150, 40), width=5)
    text_c(d, (cx, cy), "₹", font(int(r * 1.1) + 1, "sym"), (150, 100, 20))


def pen(d, cx, cy, s=1.0):
    d.rounded_rectangle([cx - 20 * s, cy - 130 * s, cx + 20 * s, cy + 90 * s], int(12 * s), fill=BAG)
    d.polygon([(cx - 20 * s, cy + 90 * s), (cx + 20 * s, cy + 90 * s), (cx, cy + 140 * s)], fill=(240, 230, 200))
    d.rectangle([cx - 24 * s, cy - 130 * s, cx + 24 * s, cy - 90 * s], fill=(40, 70, 140))


def samosa(d, cx, cy, s=1.0):
    d.polygon([(cx, cy - 70 * s), (cx + 80 * s, cy + 55 * s), (cx - 80 * s, cy + 55 * s)], fill=SAMOSA)
    d.line([(cx, cy - 70 * s), (cx + 10 * s, cy + 55 * s)], fill=(190, 120, 40), width=max(1, int(5 * s)))


def house(d, cx, cy, s=1.0):
    d.polygon([(cx - 120 * s, cy - 20 * s), (cx, cy - 120 * s), (cx + 120 * s, cy - 20 * s)], fill=(240, 120, 90))
    d.rectangle([cx - 95 * s, cy - 20 * s, cx + 95 * s, cy + 110 * s], fill=(250, 235, 210))
    d.rectangle([cx - 25 * s, cy + 30 * s, cx + 25 * s, cy + 110 * s], fill=(150, 100, 70))


def s1(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.5))
    if g > 0:
        line(d, 380, [("I ", DARK), ("brought", RED), (" a pen from the shop", DARK)], int(46 * g) + 1)
    pen(d, 540, 680, 1.1)
    if t > 1.0:
        k = pop(prog(t, 1.0, 0.4))
        text_c(d, (270, 900), "carried it?", font(int(46 * k) + 1, "semi"), WHITE)
        text_c(d, (810, 900), "paid for it?", font(int(46 * k) + 1, "semi"), WHITE)
    if t > 1.7:
        tag(d, 1080, "which one?", th["accent"], pop(prog(t, 1.7, 0.4)), 52)


def s2(img, d, t, T, th):
    text_c(d, (540, 370), "buy → bought", font(90, "sym"), WHITE)
    g = pop(prog(t, 0.4, 0.5))
    coin(d, 330, 700, 90 * g + 1)
    if t > 0.9:
        k = pop(prog(t, 0.9, 0.4))
        text_c(d, (540, 700), "→", font(int(100 * k) + 1, "sym"), WHITE)
        pen(d, 760, 700, 1.0 * k + 0.01)
    if t > 1.6:
        tag(d, 1060, "you pay money", th["accent"], pop(prog(t, 1.6, 0.4)), 52)


def s3(img, d, t, T, th):
    text_c(d, (540, 370), "bring → brought", font(84, "sym"), WHITE)
    # a schoolbag carried along an arrow
    k = ease(prog(t, 0.3, 1.4))
    d.line([(180, 760), (900, 760)], fill=th["soft"], width=8)
    d.polygon([(900, 730), (950, 760), (900, 790)], fill=th["soft"])
    x = 220 + 560 * k
    d.rounded_rectangle([x - 70, 600, x + 70, 740], 26, fill=BAG)
    d.arc([x - 40, 560, x + 40, 630], 180, 360, fill=BAG, width=12)
    if t > 1.6:
        tag(d, 1060, "you carry it with you", th["accent"], pop(prog(t, 1.6, 0.4)), 50)


def s4(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.4))
    coin(d, 200, 520, 60 * g + 1)
    for i in range(2):
        samosa(d, 400 + i * 120, 520, 0.8 * g + 0.01)
    if t > 0.9:
        k = pop(prog(t, 0.9, 0.4))
        house(d, 820, 520, 0.9 * k + 0.01)
    line(d, 820, [("I ", DARK), ("bought", th["bg1"]), (" samosas at the canteen,", DARK)], 42)
    if t > 1.0:
        line(d, 960, [("and ", DARK), ("brought", th["bg1"]), (" them home for Didi.", DARK)], 42)


def s5(img, d, t, T, th):
    word(d, 540, 420, "bRought", (1,), 130, WHITE, th["accent"])
    if t > 0.6:
        g = pop(prog(t, 0.6, 0.4))
        word(d, 540, 640, "bRing", (1,), int(130 * g) + 1, WHITE, th["accent"])
    if t > 1.3:
        tag(d, 1000, "R for bring", th["accent"], pop(prog(t, 1.3, 0.4)), 54)


def s6(img, d, t, T, th):
    for i, (a, b, note, st) in enumerate((("buy", "bought", "pay", 0.2), ("bring", "brought", "carry", 0.9))):
        if t > st:
            g = pop(prog(t, st, 0.4))
            y = 470 + i * 300
            d.rounded_rectangle([130, y - 100, 950, y + 100], 40, fill=WHITE)
            text_c(d, (540, y - 30), f"{a} → {b}", font(int(64 * g) + 1, "sym"), th["bg1"])
            text_c(d, (540, y + 50), note, font(int(44 * g) + 1, "semi"), DARK)
    if t > 1.6:
        tag(d, 1080, "pay, or carry?", th["accent"], pop(prog(t, 1.6, 0.4)), 54)


SCENES = [
    dict(say="I brought a pen from the shop. Did you carry it, or pay for it?", draw=s1),
    dict(say="Bought is the past of buy. You pay money for something.", draw=s2),
    dict(say="Brought is the past of bring. You carry something with you.", draw=s3),
    dict(say="So: I bought samosas at the canteen, and brought them home for Didi.", draw=s4),
    dict(say="Trick: brought has an R, just like bring.", draw=s5),
    dict(say="Buy, bought. Bring, brought. Did you pay, or did you carry?", draw=s6),
]

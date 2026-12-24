from engine import font, text_c, ease, pop, prog

SERIES = "money"
TITLE = "Old, dirty note? Any bank branch will exchange it"
WHITE, DARK = (255, 255, 255), (25, 30, 45)
NOTE, NOTE2, DIRT = (175, 215, 225), (120, 175, 195), (120, 100, 70)
RED, GREEN, GREY = (240, 80, 80), (120, 220, 130), (120, 130, 150)
# The banknote is a plain mock-up (no portrait, emblem or real design).


def note(d, cx, cy, s=1.0, dirty=False, val="₹50", torn=0.0, scrib=False):
    w, h = 420 * s, 200 * s
    x0, y0 = cx - w / 2, cy - h / 2
    if torn > 0:
        gap = 30 * torn
        d.rounded_rectangle([x0 - gap, y0, cx - gap, y0 + h], 12, fill=NOTE)
        d.rounded_rectangle([cx + gap, y0, x0 + w + gap, y0 + h], 12, fill=NOTE)
        text_c(d, (cx - gap - w * 0.25, cy), val, font(int(60 * s) + 1, "sym"), DARK)
        return
    d.rounded_rectangle([x0, y0, x0 + w, y0 + h], 12, fill=NOTE, outline=NOTE2, width=max(1, int(6 * s)))
    d.ellipse([x0 + w - 150 * s, y0 + 40 * s, x0 + w - 40 * s, y0 + h - 40 * s], outline=NOTE2, width=max(1, int(6 * s)))
    text_c(d, (x0 + 120 * s, cy), val, font(int(64 * s) + 1, "sym"), DARK)
    if dirty:
        for (a, b, r) in [(0.2, 0.3, 30), (0.55, 0.7, 40), (0.8, 0.25, 22), (0.4, 0.8, 18)]:
            d.ellipse([x0 + w * a - r * s, y0 + h * b - r * s, x0 + w * a + r * s, y0 + h * b + r * s],
                      fill=DIRT + (140,))
        d.line([(x0 + w * 0.6, y0), (x0 + w * 0.5, y0 + h)], fill=NOTE2, width=max(1, int(5 * s)))
    if scrib:
        pts = [(x0 + 60 * s + i * 22 * s, y0 + h * 0.78 + (12 * s if i % 2 else -12 * s)) for i in range(12)]
        d.line(pts, fill=(40, 60, 200), width=max(1, int(6 * s)))


def tag(d, y, s, col, g=1.0, size=50):
    f = font(int(size * g) + 1)
    tw = d.textlength(s, font=f)
    d.rounded_rectangle([540 - tw / 2 - 40, y - 50, 540 + tw / 2 + 40, y + 50], 40, fill=col)
    text_c(d, (540, y), s, f, DARK)


def bank(d, g=1.0):
    d.polygon([(260, 470), (540, 330), (820, 470)], fill=WHITE)
    text_c(d, (540, 430), "BANK", font(int(50 * g) + 1), DARK)
    for x in (300, 420, 540, 660, 780):
        d.rectangle([x - 22, 490, x + 22, 700], fill=WHITE)
    d.rectangle([250, 710, 830, 750], fill=WHITE)


def s1(img, d, t, T, th):
    note(d, 540, 520, 1.3 * pop(prog(t, 0.1, 0.5)) + 0.01, dirty=True)
    if t > 1.0:
        g = pop(prog(t, 1.0, 0.4))
        d.rounded_rectangle([150, 760, 930, 900], 40, fill=WHITE)
        text_c(d, (540, 830), "“Not taking this one.”", font(int(48 * g) + 1, "semi"), DARK)
    if t > 2.0:
        tag(d, 1080, "Don't throw it", th["accent"], pop(prog(t, 2.0, 0.4)), 52)


def s2(img, d, t, T, th):
    bank(d)
    k = ease(prog(t, 0.2, 0.9))
    note(d, 540, 1100 - 260 * k, 0.6, dirty=True)
    if t > 1.2:
        g = pop(prog(t, 1.2, 0.4))
        d.rounded_rectangle([170, 960, 910, 1070], 40, fill=th["accent"])
        text_c(d, (540, 1015), "Any branch, any person", font(int(46 * g) + 1), DARK)


def s3(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.5))
    d.rounded_rectangle([140, 340, 940, 900], 40, fill=WHITE)
    text_c(d, (540, 420), "Free, at the counter", font(int(48 * g) + 1), DARK)
    for i, (a, b) in enumerate([("Up to", "20 notes"), ("Up to", "₹5,000 a day")]):
        if t > 0.8 + i * 0.7:
            g2 = pop(prog(t, 0.8 + i * 0.7, 0.4))
            y = 560 + i * 180
            text_c(d, (540, y), a, font(int(38 * g2) + 1, "semi"), GREY)
            text_c(d, (540, y + 70), b, font(int(60 * g2) + 1, "sym"), DARK)
    if t > 2.3:
        text_c(d, (540, 1000), "More? Banks give a receipt and pay later.", font(34, "reg"), th["soft"])


def s4(img, d, t, T, th):
    k = 1 - ease(prog(t, 0.5, 0.9))
    note(d, 540, 520, 1.2, torn=max(0.0, k))
    if t > 1.4:
        g = pop(prog(t, 1.4, 0.4))
        note(d, 540, 520, 1.2)
        d.line([(540, 400), (540, 640)], fill=(255, 255, 255, 200), width=10)
        tag(d, 780, "pasted back", WHITE, g, 46)
    if t > 2.0:
        g = pop(prog(t, 2.0, 0.4))
        text_c(d, (540, 940), "both pieces from", font(int(46 * g) + 1, "semi"), WHITE)
        text_c(d, (540, 1005), "the same note", font(int(46 * g) + 1, "semi"), WHITE)


def s5(img, d, t, T, th):
    note(d, 540, 520, 1.2, dirty=True, scrib=True)
    if t > 0.8:
        tag(d, 820, "still legal tender", GREEN, pop(prog(t, 0.8, 0.4)), 52)
    if t > 1.6:
        text_c(d, (540, 1000), "(slogans written across it: not valid)", font(34, "reg"), th["soft"])


def s6(img, d, t, T, th):
    note(d, 540, 520, 1.1 * pop(prog(t, 0.1, 0.5)) + 0.01, dirty=True)
    if t > 0.6:
        g = pop(prog(t, 0.6, 0.5))
        d.rounded_rectangle([140, 880, 940, 1120], 50, fill=th["accent"])
        text_c(d, (540, 955), "Old note?", font(int(58 * g) + 1), DARK)
        text_c(d, (540, 1045), "Bank, not bin.", font(int(62 * g) + 1), DARK)


SCENES = [
    dict(say="Shopkeeper won't take your old, dirty fifty-rupee note? Don't throw it.",
         show="Shopkeeper won't take your old, dirty ₹50 note? Don't throw it.", draw=s1),
    dict(say="R.B.I. rules say every bank branch must exchange soiled notes, even for non-customers.",
         show="RBI rules say every bank branch must exchange soiled notes, even for non-customers.", draw=s2),
    dict(say="Up to twenty notes, up to five thousand rupees a day, free, right at the counter.",
         show="Up to 20 notes, up to ₹5,000 a day, free, right at the counter.", draw=s3),
    dict(say="Torn in two and pasted? It counts, if both pieces are from the same note.", draw=s4),
    dict(say="A note with scribbles or stains is still legal tender.", draw=s5),
    dict(say="Old note? Bank, not bin.", draw=s6),
]

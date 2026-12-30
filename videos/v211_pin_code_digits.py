from engine import font, text_c, ease, pop, prog

SERIES = "india"
TITLE = "What do the six digits of your PIN code mean?"
WHITE, DARK = (255, 255, 255), (25, 30, 45)
PAPER, STAMP, GREY, BOX = (245, 238, 220), (230, 90, 80), (120, 120, 140), (255, 255, 255)
# Digit meanings: Business Standard "What is PIN code"; Wikipedia "Postal Index Number" (citing India Post).
# No real PIN is shown: boxes carry placeholders, so no specific post office is claimed.


def tag(d, y, s, col, g=1.0, size=50):
    f = font(int(size * g) + 1)
    tw = d.textlength(s, font=f)
    d.rounded_rectangle([540 - tw / 2 - 40, y - 50, 540 + tw / 2 + 40, y + 50], 40, fill=col)
    text_c(d, (540, y), s, f, DARK)


def boxes(d, y, hi=(), th=None, labels=None, g=1.0):
    """Six digit boxes; indexes in hi are filled with the accent colour."""
    x0, w, gap = 120, 120, 24
    for i in range(6):
        x = x0 + i * (w + gap)
        on = i in hi
        d.rounded_rectangle([x, y, x + w, y + 150], 22, fill=th["accent"] if on else (255, 255, 255, 40),
                            outline=WHITE, width=5)
        s = labels[i] if labels else "?"
        text_c(d, (x + w / 2, y + 75), s, font(int(78 * g) + 1), DARK if on else WHITE)


def bracket(d, i0, i1, y, col):
    x0, w, gap = 120, 120, 24
    a, b = x0 + i0 * (w + gap), x0 + i1 * (w + gap) + w
    d.line([(a, y), (a, y + 30), (b, y + 30), (b, y)], fill=col, width=7)
    return (a + b) / 2


def envelope(d, g):
    d.rounded_rectangle([140, 380, 940, 880], 24, fill=PAPER)
    d.line([(140, 390), (540, 640), (940, 390)], fill=GREY, width=5)
    d.rectangle([790, 410, 900, 520], outline=STAMP, width=6)
    f = font(36, "reg")
    for k, s in enumerate(["House 12, Gali No. 4", "Some Nagar, Any City"]):
        d.text((220, 690 + k * 55), s, font=f, fill=DARK)
    d.text((220, 805), "PIN  _ _ _ _ _ _", font=font(int(40 * g) + 1), fill=STAMP)


def s1(img, d, t, T, th):
    envelope(d, pop(prog(t, 0.3, 0.4)))
    if t > 1.0:
        boxes(d, 960, (), th, g=pop(prog(t, 1.0, 0.4)))


def s2(img, d, t, T, th):
    g = pop(prog(t, 0.2, 0.4))
    text_c(d, (540, 430), "P I N", font(int(150 * g) + 1), th["accent"])
    if t > 0.7:
        k = pop(prog(t, 0.7, 0.4))
        for j, s in enumerate(["Postal", "Index", "Number"]):
            text_c(d, (540, 600 + j * 95), s, font(int(64 * k) + 1, "semi"), WHITE)
    if t > 1.5:
        tag(d, 1030, "since 1972", th["accent"], pop(prog(t, 1.5, 0.4)), 54)


def s3(img, d, t, T, th):
    lab = ["1" if t < T * 0.68 else "6", "?", "?", "?", "?", "?"]
    boxes(d, 330, (0,), th, lab)
    text_c(d, (192, 530), "zone", font(40, "semi"), th["accent"])
    rows = [("1", "Delhi, Punjab, nearby", T * 0.42), ("6", "Kerala, Tamil Nadu", T * 0.68), ("9", "Army post", T * 0.85)]
    for k, (n, s, st) in enumerate(rows):
        if t > st:
            g = pop(prog(t, st, 0.4))
            y = 680 + k * 160
            d.rounded_rectangle([130, y - 60, 950, y + 60], 30, fill=(255, 255, 255, 40))
            text_c(d, (210, y), n, font(int(70 * g) + 1), th["accent"])
            d.text((290, y), s, font=font(int(46 * g) + 1, "semi"), fill=WHITE, anchor="lm")


def s4(img, d, t, T, th):
    k = 1 if t < 0.6 else (2 if t < 1.2 else 3)
    boxes(d, 420, tuple(range(k)), th, ["•"] * 6)
    if t > 1.2:
        g = pop(prog(t, 1.2, 0.4))
        cx = bracket(d, 0, 2, 600, th["accent"])
        text_c(d, (cx, 700), "sorting district", font(int(48 * g) + 1), th["accent"])
    if t > 0.3:
        text_c(d, (540, 920), "zone → sub-zone → district", font(44, "sym"), WHITE)


def s5(img, d, t, T, th):
    boxes(d, 340, (3, 4, 5), th, ["•"] * 6)
    cx = bracket(d, 3, 5, 520, th["accent"])
    g = pop(prog(t, 0.3, 0.5))
    # a small post office building
    bx, by = 540, 820
    d.polygon([(bx - 230 * g, by - 90), (bx, by - 230 * g), (bx + 230 * g, by - 90)], fill=STAMP)
    d.rectangle([bx - 200 * g, by - 90, bx + 200 * g, by + 150 * g], fill=PAPER)
    d.rectangle([bx - 45 * g, by + 30 * g, bx + 45 * g, by + 150 * g], fill=GREY)
    text_c(d, (bx, by - 30), "POST OFFICE", font(int(42 * g) + 1), DARK)
    if t > 1.0:
        tag(d, 1100, "your delivery post office", th["accent"], pop(prog(t, 1.0, 0.4)), 46)


def s6(img, d, t, T, th):
    steps = [("region", 820, 0.2), ("sorting district", 600, 0.7), ("post office", 380, 1.2)]
    for k, (s, w, st) in enumerate(steps):
        if t > st:
            g = pop(prog(t, st, 0.4))
            y = 420 + k * 190
            d.rounded_rectangle([540 - w / 2, y - 70, 540 + w / 2, y + 70], 36,
                                fill=th["accent"] if k == 2 else (255, 255, 255, 50))
            text_c(d, (540, y), s, font(int(52 * g) + 1), DARK if k == 2 else WHITE)
            if k < 2:
                text_c(d, (540, y + 95), "↓", font(50, "sym"), th["soft"])
    if t > 1.8:
        text_c(d, (540, 1060), "left to right: big to small", font(int(48 * pop(prog(t, 1.8, 0.4))) + 1, "semi"),
               WHITE)


SCENES = [
    dict(say="Why does every Indian address end in six digits?", draw=s1),
    dict(say="That's the PIN code, the Postal Index Number, started in nineteen seventy-two.",
         show="That's the PIN code, the Postal Index Number, started in 1972.", draw=s2),
    dict(say="The first digit is the postal zone. One covers Delhi and Punjab; six, Kerala and Tamil Nadu.",
         show="The first digit is the postal zone. 1 covers Delhi and Punjab; 6, Kerala and Tamil Nadu.", draw=s3),
    dict(say="With the next two digits, it narrows to a sorting district.", draw=s4),
    dict(say="The last three pick your delivery post office.", draw=s5),
    dict(say="Read it left to right: big region, down to one post office.", draw=s6),
]

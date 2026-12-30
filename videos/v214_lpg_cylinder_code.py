from engine import font, text_c, ease, pop, prog

SERIES = "family"
TITLE = "What does B-27 on your gas cylinder mean?"
WHITE, DARK = (255, 255, 255), (25, 30, 45)
RED, RED2, PAINT, GREY = (210, 50, 45), (170, 35, 35), (250, 250, 250), (150, 150, 165)
# TotalEnergies India "How to check your LPG cylinder due date": letter = quarter, digits = year, marked on a side
# collar; not an expiry date but a statutory test due date. PIB (MoPNG): re-test 10 years after manufacture,
# then every 5 years (Gas Cylinder Rules 2016). "B-27" is an example code.


def tag(d, y, s, col, g=1.0, size=50):
    f = font(int(size * g) + 1)
    tw = d.textlength(s, font=f)
    d.rounded_rectangle([540 - tw / 2 - 40, y - 50, 540 + tw / 2 + 40, y + 50], 40, fill=col)
    text_c(d, (540, y), s, f, DARK)


def cylinder(d, cx, top, s=1.0, code="B-27", glow=0.0, accent=(255, 200, 80)):
    """Front view: guard ring on top, stays down to the shoulder, valve in the middle, then the body."""
    bw, bh = 230 * s, 560 * s
    body_top = top + 190 * s
    # body with a rounded shoulder and a foot ring
    d.rounded_rectangle([cx - bw, body_top, cx + bw, body_top + bh], int(120 * s), fill=RED)
    d.rectangle([cx - bw + 30 * s, body_top + bh - 10 * s, cx + bw - 30 * s, body_top + bh + 40 * s], fill=RED2)
    # valve
    d.rectangle([cx - 26 * s, top + 70 * s, cx + 26 * s, body_top + 10 * s], fill=GREY)
    d.rounded_rectangle([cx - 40 * s, top + 60 * s, cx + 40 * s, top + 95 * s], 8, fill=GREY)
    # stays: a wide one on the left (carries the code), a narrow one on the right
    d.rectangle([cx - 190 * s, top + 30 * s, cx - 70 * s, body_top + 30 * s], fill=RED2)
    d.rectangle([cx + 100 * s, top + 30 * s, cx + 160 * s, body_top + 30 * s], fill=RED2)
    # guard ring
    d.rounded_rectangle([cx - 210 * s, top, cx + 180 * s, top + 50 * s], 18, fill=RED2)
    if code:
        x, y = cx - 130 * s, top + 120 * s
        if glow > 0:
            d.rounded_rectangle([x - 72 * s, y - 45 * s, x + 72 * s, y + 45 * s], 12, outline=accent,
                                width=int(8 * glow) + 1)
        text_c(d, (x, y), code, font(int(38 * s) + 1), PAINT)


def s1(img, d, t, T, th):
    cylinder(d, 540, 330, 1.0, "B-27", pop(prog(t, 0.8, 0.5)), th["accent"])
    if t > 1.2:
        g = pop(prog(t, 1.2, 0.4))
        d.ellipse([250, 330, 570, 570], outline=th["accent"], width=int(8 * g) + 1)


def s2(img, d, t, T, th):
    g = pop(prog(t, 0.2, 0.4))
    d.rounded_rectangle([170, 380, 910, 560], 40, fill=(255, 255, 255, 40))
    text_c(d, (540, 470), "expiry date", font(int(70 * g) + 1), WHITE)
    if t > 0.7:
        k = ease(prog(t, 0.7, 0.4))
        d.line([(200, 470), (200 + 680 * k, 470)], fill=(240, 80, 80), width=12)
    if t > 1.3:
        tag(d, 760, "test due date", th["accent"], pop(prog(t, 1.3, 0.4)), 60)


def s3(img, d, t, T, th):
    rows = [("A", "Jan – Mar"), ("B", "Apr – Jun"), ("C", "Jul – Sep"), ("D", "Oct – Dec")]
    for k, (L, m) in enumerate(rows):
        st = T * (0.22 + 0.19 * k)
        if t > st:
            g = pop(prog(t, st, 0.4))
            y = 400 + k * 190
            d.rounded_rectangle([160, y - 75, 920, y + 75], 38, fill=th["accent"] if L == "B" else
                                (255, 255, 255, 40))
            text_c(d, (260, y), L, font(int(90 * g) + 1), DARK if L == "B" else th["accent"])
            d.text((370, y), m, font=font(int(60 * g) + 1, "semi"), fill=DARK if L == "B" else WHITE, anchor="lm")


def s4(img, d, t, T, th):
    g = pop(prog(t, 0.2, 0.4))
    text_c(d, (540, 430), "B-27", font(int(160 * g) + 1), th["accent"])
    if t > 0.7:
        k = pop(prog(t, 0.7, 0.4))
        text_c(d, (360, 600), "B = Apr – Jun", font(int(50 * k) + 1, "semi"), WHITE)
        text_c(d, (760, 600), "27 = 2027", font(int(50 * k) + 1, "semi"), WHITE)
    if t > 1.6:
        tag(d, 820, "due for testing: Apr–Jun 2027", th["accent"], pop(prog(t, 1.6, 0.4)), 46)


def s5(img, d, t, T, th):
    cylinder(d, 540, 330, 1.0, "B-27", 1.0, th["accent"])
    if t > 0.6:
        g = pop(prog(t, 0.6, 0.4))
        tag(d, 1100, "letter = quarter · number = year", th["accent"], g, 44)


SCENES = [
    dict(say="See a code like B twenty-seven painted on your gas cylinder?",
         show="See a code like B-27 painted on your gas cylinder?", draw=s1),
    dict(say="Not an expiry date: it's the test due date.", draw=s2),
    dict(say="The letter is the quarter: A, January to March; B, April to June; C, July to September; "
             "D, October to December.", draw=s3),
    dict(say="The number is the year: B twenty-seven means testing is due April to June, twenty twenty-seven.",
         show="The number is the year: B-27 means testing is due April to June 2027.", draw=s4),
    dict(say="Letter for the quarter, number for the year: read the collar.", draw=s5),
]

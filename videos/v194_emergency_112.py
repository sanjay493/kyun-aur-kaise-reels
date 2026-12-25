from engine import font, text_c, ease, pop, prog

SERIES = "family"
TITLE = "Does everyone at home know 112?"
WHITE, DARK = (255, 255, 255), (25, 30, 45)
POLICE, FIRE, MED = (80, 130, 230), (240, 100, 70), (90, 200, 130)
GREY = (130, 140, 160)


def tag(d, y, s, col, g=1.0, size=50):
    f = font(int(size * g) + 1)
    tw = d.textlength(s, font=f)
    d.rounded_rectangle([540 - tw / 2 - 40, y - 50, 540 + tw / 2 + 40, y + 50], 40, fill=col)
    text_c(d, (540, y), s, f, DARK)


def icon(d, cx, cy, kind, g=1.0):
    r = 95 * g
    col = {"police": POLICE, "fire": FIRE, "med": MED}[kind]
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col)
    if g < 0.3:
        return
    if kind == "police":  # badge star
        d.regular_polygon((cx, cy, 50 * g), 5, fill=WHITE)
    elif kind == "fire":  # flame
        d.polygon([(cx, cy - 55 * g), (cx + 40 * g, cy + 10 * g), (cx + 25 * g, cy + 45 * g),
                   (cx - 25 * g, cy + 45 * g), (cx - 40 * g, cy + 10 * g)], fill=WHITE)
        d.ellipse([cx - 40 * g, cy, cx + 40 * g, cy + 50 * g], fill=WHITE)
    else:  # medical cross
        d.rectangle([cx - 15 * g, cy - 50 * g, cx + 15 * g, cy + 50 * g], fill=WHITE)
        d.rectangle([cx - 50 * g, cy - 15 * g, cx + 50 * g, cy + 15 * g], fill=WHITE)


def phone(d, x0=330, y0=330, x1=750, y1=1180):
    d.rounded_rectangle([x0, y0, x1, y1], 50, fill=(25, 25, 35), outline=WHITE, width=6)
    d.rounded_rectangle([x0 + 20, y0 + 50, x1 - 20, y1 - 40], 26, fill=(245, 245, 250))


def s1(img, d, t, T, th):
    for i, (kind, lab) in enumerate((("fire", "fire"), ("med", "accident"), ("police", "danger"))):
        if t > 0.2 + 0.5 * i:
            g = pop(prog(t, 0.2 + 0.5 * i, 0.4))
            x = 220 + 320 * i
            icon(d, x, 520, kind, g)
            text_c(d, (x, 680), lab, font(int(46 * g) + 1, "semi"), WHITE)
    if t > 1.8:
        tag(d, 900, "Which number?", th["accent"], pop(prog(t, 1.8, 0.4)), 56)


def s2(img, d, t, T, th):
    for i, kind in enumerate(("fire", "med", "police")):
        icon(d, 220 + 320 * i, 420, kind, 0.7)
    k = ease(prog(t, 0.4, 0.8))
    for i in range(3):
        x = 220 + 320 * i
        d.line([(x, 490), (x + (540 - x) * k, 490 + 300 * k)], fill=WHITE, width=8)
    if t > 1.0:
        g = pop(prog(t, 1.0, 0.5))
        d.rounded_rectangle([290, 760, 790, 1000], 60, fill=th["accent"])
        text_c(d, (540, 880), "112", font(int(150 * g) + 1), DARK)


def s3(img, d, t, T, th):
    text_c(d, (540, 330), "112 connects you to", font(52), WHITE)
    for i, (kind, lab) in enumerate((("police", "police"), ("fire", "fire"), ("med", "medical help"))):
        if t > 0.4 + 0.5 * i:
            g = pop(prog(t, 0.4 + 0.5 * i, 0.4))
            y = 500 + 220 * i
            icon(d, 300, y, kind, 0.8 * g)
            d.text((430, y), lab, font=font(int(56 * g) + 1), fill=WHITE, anchor="lm")


def s4(img, d, t, T, th):
    items = [("Call", "112"), ("SMS", "112"), ("App", "112 India")]
    for i, (a, b) in enumerate(items):
        if t > 0.2 + 0.6 * i:
            g = pop(prog(t, 0.2 + 0.6 * i, 0.4))
            y = 450 + 230 * i
            d.rounded_rectangle([170, y - 90, 910, y + 90], 40, fill=WHITE)
            text_c(d, (330, y), a, font(int(60 * g) + 1), th["bg1"])
            text_c(d, (690, y), b, font(int(56 * g) + 1, "semi"), DARK)


def s5(img, d, t, T, th):
    # fridge with a note
    d.rounded_rectangle([300, 300, 780, 1180], 40, fill=(230, 235, 245))
    d.line([(300, 620), (780, 620)], fill=GREY, width=8)
    d.rounded_rectangle([700, 420, 730, 560], 10, fill=GREY)
    d.rounded_rectangle([700, 680, 730, 880], 10, fill=GREY)
    g = pop(prog(t, 0.3, 0.5))
    d.rounded_rectangle([370, 680, 670, 900], 14, fill=(255, 240, 150))
    d.ellipse([505, 665, 535, 695], fill=FIRE)
    text_c(d, (520, 760), "Emergency", font(int(36 * g) + 1, "semi"), DARK)
    text_c(d, (520, 840), "112", font(int(80 * g) + 1), DARK)
    if t > 1.3:
        tag(d, 1060, "Teach Dadi, Nana, little ones", th["accent"], pop(prog(t, 1.3, 0.4)), 44)


def s6(img, d, t, T, th):
    phone(d)
    k = int(ease(prog(t, 0.6, 1.0)) * 3)
    text_c(d, (540, 520), "112"[:k] or " ", font(130), DARK)
    for r in range(4):
        for c in range(3):
            x, y = 430 + c * 110, 700 + r * 105
            d.ellipse([x - 40, y - 40, x + 40, y + 40], fill=(220, 225, 235))
    d.ellipse([490, 1050, 590, 1150], fill=MED)
    if t > 1.6:
        tag(d, 360, "Don't search. Dial.", th["accent"], pop(prog(t, 1.6, 0.4)), 48)


SCENES = [
    dict(say="Fire, accident or danger. Which number would your grandparents call?", draw=s1),
    dict(say="In India, one number works for all three: one one two.",
         show="In India, one number works for all three: 112.", draw=s2),
    dict(say="One one two connects you to police, fire and medical help.",
         show="112 connects you to police, fire and medical help.", draw=s3),
    dict(say="You can call it, send an S.M.S., or use the one one two India app.",
         show="You can call it, send an SMS, or use the 112 India app.", draw=s4),
    dict(say="Write it on the fridge. Teach grandparents and younger siblings too.", draw=s5),
    dict(say="In an emergency, don't search for numbers. Dial one one two.",
         show="In an emergency, don't search for numbers. Dial 112.", draw=s6),
]

from engine import font, text_c, ease, pop, prog

SERIES = "maths"
TITLE = "Up 10%, then down 10%: back where you started?"
WHITE, DARK = (255, 255, 255), (25, 30, 45)
UP, DOWN = (120, 220, 140), (250, 110, 100)
# NCERT Class 8 Mathematics, "Comparing Quantities" (percentage increase and decrease). The ₹1,000 shoes are an
# example; the arithmetic is our own: 1000 + 10% = 1100; 1100 - 10% (110) = 990; 1000 - 10% = 900; 900 + 10% = 990.


def tag(d, y, s, col, g=1.0, size=50, kind="bold"):
    f = font(int(size * g) + 1, kind)
    tw = d.textlength(s, font=f)
    d.rounded_rectangle([540 - tw / 2 - 40, y - 50, 540 + tw / 2 + 40, y + 50], 40, fill=col)
    text_c(d, (540, y), s, f, DARK)


def shoe(d, cx, cy, s=1.0, col=(90, 170, 255)):
    d.rounded_rectangle([cx - 170 * s, cy - 20 * s, cx + 170 * s, cy + 50 * s], int(30 * s), fill=col)
    d.polygon([(cx - 170 * s, cy), (cx - 150 * s, cy - 130 * s), (cx - 20 * s, cy - 130 * s),
               (cx + 60 * s, cy - 30 * s), (cx + 170 * s, cy - 10 * s), (cx + 170 * s, cy + 10 * s)], fill=col)
    d.rectangle([cx - 175 * s, cy + 40 * s, cx + 175 * s, cy + 62 * s], fill=WHITE)
    for k in range(3):
        x = cx - 110 * s + k * 40 * s
        d.line([(x, cy - 110 * s), (x + 30 * s, cy - 70 * s)], fill=WHITE, width=max(2, int(8 * s)))


def price_tag(d, cx, cy, txt, g=1.0, col=(255, 255, 255)):
    f = font(int(80 * g) + 1)
    tw = d.textlength(txt, font=f)
    d.rounded_rectangle([cx - tw / 2 - 40, cy - 70, cx + tw / 2 + 40, cy + 70], 30, fill=col)
    text_c(d, (cx, cy), txt, f, DARK)


def bar(d, x, h, col, label, g=1.0):
    base = 1120
    hh = h * g
    d.rounded_rectangle([x - 90, base - hh, x + 90, base], 20, fill=col)
    text_c(d, (x, base - hh - 50), label, font(48), WHITE)


def s1(img, d, t, T, th):
    shoe(d, 540, 560, 1.4)
    price_tag(d, 540, 860, "₹1,000", pop(prog(t, 0.2, 0.4)), th["accent"])
    if t > 1.4:
        g = pop(prog(t, 1.4, 0.4))
        text_c(d, (330, 1050), "+10%", font(int(70 * g) + 1), UP)
        text_c(d, (750, 1050), "−10%", font(int(70 * g) + 1), DOWN)
    if t > 2.8:
        text_c(d, (540, 1150), "= ₹1,000 ?", font(int(60 * pop(prog(t, 2.8, 0.4))) + 1), WHITE)


def s2(img, d, t, T, th):
    bar(d, 330, 500, (255, 255, 255, 120), "₹1,000", ease(prog(t, 0.1, 0.5)))
    if t > 0.8:
        g = ease(prog(t, 0.8, 0.6))
        bar(d, 750, 550, UP, "₹1,100", g)
        d.rounded_rectangle([660, 1120 - 550 * g, 840, 1120 - 500 * g], 10, fill=th["accent"])
    if t > 1.6:
        tag(d, 380, "10% of 1,000 = 100", th["accent"], pop(prog(t, 1.6, 0.4)), 50)


def s3(img, d, t, T, th):
    bar(d, 330, 550, UP, "₹1,100", 1.0)
    if t > 0.5:
        g = ease(prog(t, 0.5, 0.6))
        bar(d, 750, 550 - 55 * g, DOWN, "₹1,100" if g < 0.5 else "₹990", 1.0)
    if t > 1.4:
        tag(d, 380, "10% of 1,100 = 110", th["accent"], pop(prog(t, 1.4, 0.4)), 50)


def s4(img, d, t, T, th):
    shoe(d, 540, 520, 1.2)
    price_tag(d, 540, 800, "₹990", pop(prog(t, 0.2, 0.4)), th["accent"])
    if t > 1.2:
        g = pop(prog(t, 1.2, 0.4))
        text_c(d, (540, 990), "₹10 less than ₹1,000", font(int(56 * g) + 1, "semi"), DOWN)


def s5(img, d, t, T, th):
    y = 560
    steps = ["₹1,000", "₹900", "₹990"]
    xs = [200, 540, 880]
    for k, s in enumerate(steps):
        st = 0.2 + 0.6 * k
        if t > st:
            g = pop(prog(t, st, 0.4))
            text_c(d, (xs[k], y), s, font(int(62 * g) + 1), th["accent"] if k == 2 else WHITE)
    for k, (lab, col) in enumerate([("−10%", DOWN), ("+10%", UP)]):
        st = 0.5 + 0.6 * k
        if t > st:
            text_c(d, ((xs[k] + xs[k + 1]) / 2, y - 110), lab, font(50), col)
            d.line([(xs[k] + 100, y + 70), (xs[k + 1] - 100, y + 70)], fill=col, width=8)
    if t > 1.8:
        tag(d, 850, "same ₹990 either way", th["accent"], pop(prog(t, 1.8, 0.4)), 52)


def s6(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.4))
    text_c(d, (540, 520), "10% of what?", font(int(110 * g) + 1), th["accent"])
    if t > 1.0:
        k = pop(prog(t, 1.0, 0.4))
        text_c(d, (540, 720), "the second % is of a new number", font(int(46 * k) + 1, "semi"), WHITE)


SCENES = [
    dict(say="Shoes cost one thousand rupees. The price goes up ten percent, then down ten percent. "
             "Back to one thousand?",
         show="Shoes cost ₹1,000. The price goes up 10%, then down 10%. Back to ₹1,000?", draw=s1),
    dict(say="Up ten percent: one thousand plus one hundred is one thousand one hundred.",
         show="Up 10%: ₹1,000 + ₹100 = ₹1,100.", draw=s2),
    dict(say="Now down ten percent, but of one thousand one hundred. That's one hundred ten off.",
         show="Now down 10%, but of ₹1,100. That's ₹110 off.", draw=s3),
    dict(say="New price: nine hundred ninety rupees. Ten rupees less than where you started.",
         show="New price: ₹990. ₹10 less than where you started.", draw=s4),
    dict(say="Swap the order, and you still end at nine hundred ninety.",
         show="Swap the order, and you still end at ₹990.", draw=s5),
    dict(say="A second percent is of a new number. So always ask: ten percent of what?",
         show="A second percent is of a new number. So always ask: 10% of what?", draw=s6),
]

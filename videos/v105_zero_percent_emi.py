from engine import font, text_c, ease, pop, prog, clamp, W

SERIES = "money"
TITLE = "Is 0% EMI really interest-free?"
WHITE, DARK = (255, 255, 255), (20, 30, 40)
RED, GREEN, CARD = (255, 95, 95), (90, 210, 120), (240, 245, 250)
GREY = (120, 130, 145)


def phone_icon(d, cx, cy, s=1.0):
    w, h = 170 * s, 300 * s
    d.rounded_rectangle([cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2], int(28 * s), fill=DARK,
                        outline=WHITE, width=5)
    d.rounded_rectangle([cx - w / 2 + 12, cy - h / 2 + 30, cx + w / 2 - 12, cy + h / 2 - 30], int(14 * s),
                        fill=(80, 150, 230))


def s1(img, d, t, T, th):
    phone_icon(d, 540, 560, 1.1)
    g = pop(prog(t, 0.4, 0.5))
    if g > 0:
        d.rounded_rectangle([600, 360, 960, 500], 30, fill=th["accent"])
        text_c(d, (780, 430), "0% EMI!", font(int(64 * g) + 1, "bold"), DARK)
    if t > 1.4:
        g2 = pop(prog(t, 1.4, 0.5))
        text_c(d, (540, 870), "Free money?", font(int(80 * g2) + 1, "bold"), WHITE)


def s2(img, d, t, T, th):
    text_c(d, (540, 330), "R.B.I. circular, 2013", font(52, "semi"), th["soft"])
    g = pop(prog(t, 0.3, 0.6))
    if g > 0:
        d.rounded_rectangle([100, 430, W - 100, 830], 40, fill=CARD)
        text_c(d, (540, 530), "\"the very concept of", font(int(50 * g) + 1, "semi"), DARK)
        text_c(d, (540, 610), "zero percent interest", font(int(56 * g) + 1, "bold"), DARK)
        text_c(d, (540, 690), "is non-existent\"", font(int(56 * g) + 1, "bold"), RED)
    if t > 1.6:
        text_c(d, (540, 920), "Reserve Bank of India", font(44, "semi"), WHITE)


def s3(img, d, t, T, th):
    text_c(d, (540, 330), "Where's the interest?", font(62, "bold"), WHITE)
    g = pop(prog(t, 0.3, 0.5))
    if g > 0:
        d.rounded_rectangle([110, 460, W - 110, 680], 36, fill=CARD)
        text_c(d, (540, 530), "Often hidden in a", font(int(48 * g) + 1, "semi"), GREY)
        text_c(d, (540, 610), "processing fee", font(int(64 * g) + 1, "bold"), RED)
    if t > 1.4:
        g2 = pop(prog(t, 1.4, 0.5))
        text_c(d, (540, 820), "Low EMI", font(int(60 * g2) + 1, "bold"), WHITE)
        text_c(d, (540, 910), "≠ low total", font(int(60 * g2) + 1, "bold"), th["accent"])


def s4(img, d, t, T, th):
    text_c(d, (540, 330), "Do the maths", font(68, "bold"), th["accent"])
    lines = [("All EMIs", "+"), ("Fees", "+"), ("Charges", "=")]
    for i, (lab, op) in enumerate(lines):
        st = 0.3 + i * 0.45
        if t > st:
            y = 470 + i * 110
            text_c(d, (480, y), lab, font(56, "bold"), WHITE)
            text_c(d, (720, y), op, font(56, "bold"), th["accent"])
    if t > 1.8:
        g = pop(prog(t, 1.8, 0.5))
        d.rounded_rectangle([170, 780, 910, 900], 36, fill=th["accent"])
        text_c(d, (540, 840), "Total you pay", font(int(56 * g) + 1, "bold"), DARK)
    if t > 2.6:
        g2 = pop(prog(t, 2.6, 0.5))
        text_c(d, (540, 1010), "vs. price if you pay now", font(int(50 * g2) + 1, "bold"), WHITE)


def s5(img, d, t, T, th):
    d.rounded_rectangle([90, 420, W - 90, 1080], 50, fill=(255, 255, 255, 30), outline=th["accent"], width=6)
    g = pop(prog(t, 0.1, 0.5))
    text_c(d, (540, 580), "Don't compare EMIs.", font(int(64 * g) + 1, "bold"), WHITE)
    if t > 0.8:
        g2 = pop(prog(t, 0.8, 0.5))
        text_c(d, (540, 740), "Compare totals.", font(int(84 * g2) + 1, "bold"), th["accent"])


SCENES = [
    dict(say="Zero percent E.M.I. on a new phone. Free money?",
         show="0% EMI on a new phone. Free money?", draw=s1),
    dict(say="The Reserve Bank of India said in twenty thirteen: the very concept of zero percent interest is non-existent.",
         show="The Reserve Bank of India said in 2013: \"the very concept of zero percent interest is non-existent.\"",
         draw=s2),
    dict(say="It found the interest was often hidden in a processing fee. A low E.M.I. doesn't mean a low total.",
         show="It found the interest was often hidden in a processing fee. A low EMI doesn't mean a low total.",
         draw=s3),
    dict(say="So add up every E.M.I., fee and charge. Compare that total with the price if you pay now.",
         show="So add up every EMI, fee and charge. Compare that total with the price if you pay now.", draw=s4),
    dict(say="Don't compare E.M.I.s. Compare totals.", show="Don't compare EMIs. Compare totals.", draw=s5),
]

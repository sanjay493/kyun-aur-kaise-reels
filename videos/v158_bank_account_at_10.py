from engine import font, text_c, ease, pop, prog

SERIES = "money"
TITLE = "Your own bank account at 10?"
WHITE, DARK = (255, 255, 255), (25, 30, 40)
CARD, CARD2 = (90, 150, 230), (60, 110, 190)
GREEN, RED = (110, 220, 140), (240, 100, 100)


def bank(d, cx, cy, s, th):
    d.polygon([(cx - 230 * s, cy - 110 * s), (cx + 230 * s, cy - 110 * s), (cx, cy - 230 * s)], fill=th["accent"])
    for i in range(5):
        x = cx - 180 * s + i * 90 * s
        d.rectangle([x - 20 * s, cy - 100 * s, x + 20 * s, cy + 120 * s], fill=WHITE)
    d.rectangle([cx - 250 * s, cy + 120 * s, cx + 250 * s, cy + 160 * s], fill=th["accent"])


def passbook(d, cx, cy, s=1.0, name="My account"):
    d.rounded_rectangle([cx - 200 * s, cy - 140 * s, cx + 200 * s, cy + 140 * s], int(20 * s), fill=(40, 110, 90),
                        outline=WHITE, width=max(2, int(5 * s)))
    text_c(d, (cx, cy - 50 * s), "PASSBOOK", font(int(44 * s) + 1), WHITE)
    text_c(d, (cx, cy + 40 * s), name, font(int(34 * s) + 1, "semi"), (200, 235, 220))


def s1(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.5))
    text_c(d, (540, 380), "10", font(int(220 * g) + 1), th["accent"])
    text_c(d, (540, 540), "or older?", font(int(64 * g) + 1), WHITE)
    if t > 0.9:
        g2 = pop(prog(t, 0.9, 0.5))
        passbook(d, 540, 820, g2 + 0.01)


def s2(img, d, t, T, th):
    text_c(d, (540, 330), "RBI rules, 2025", font(70), WHITE)
    g = pop(prog(t, 0.2, 0.5))
    text_c(d, (540, 450), "any age", font(int(66 * g) + 1), th["accent"])
    # child + guardian figures
    for x, h, col in ((420, 1.0, (240, 200, 160)), (660, 0.7, (230, 185, 145))):
        gg = pop(prog(t, 0.6, 0.5))
        r = 70 * h * gg
        top = 1000 - 360 * h
        d.ellipse([x - r, top - r, x + r, top + r], fill=col)
        d.rounded_rectangle([x - 90 * h * gg, top + 80 * h, x + 90 * h * gg, 1000], 30, fill=(110, 140, 210))
    if t > 1.3:
        g2 = pop(prog(t, 1.3, 0.5))
        text_c(d, (420, 1080), "guardian", font(int(40 * g2) + 1, "semi"), th["soft"])
        text_c(d, (660, 1080), "you", font(int(40 * g2) + 1, "semi"), th["soft"])
        text_c(d, (540, 1150), "savings account, together", font(int(38 * g2) + 1, "reg"), WHITE)


def s3(img, d, t, T, th):
    text_c(d, (540, 330), "10 or older", font(72), th["accent"])
    text_c(d, (540, 410), "(each bank sets its age)", font(38, "semi"), th["soft"])
    g = pop(prog(t, 0.2, 0.5))
    bank(d, 540, 700, 0.9 * g + 0.01, th)
    if t > 1.1:
        g2 = pop(prog(t, 1.1, 0.5))
        d.rounded_rectangle([200, 940, 880, 1100], 34, fill=WHITE)
        text_c(d, (540, 1020), "open & run it yourself", font(int(54 * g2) + 1), DARK)


def s4(img, d, t, T, th):
    text_c(d, (540, 330), "The bank sets limits", font(68), WHITE)
    # balance meter that stops at zero
    k = ease(prog(t, 0.3, 1.6))
    bal = 500 - 600 * k
    shown = max(0, bal)
    d.rounded_rectangle([200, 480, 880, 760], 36, fill=(255, 255, 255, 30), outline=th["accent"], width=5)
    text_c(d, (540, 560), "balance", font(44, "semi"), th["soft"])
    text_c(d, (540, 670), f"₹{int(shown)}", font(96), GREEN if shown > 0 else WHITE)
    if bal <= 0:
        g = pop(prog(t, 0.3 + 1.6 * 500 / 600, 0.5))
        d.rounded_rectangle([230, 860, 850, 1040], 36, fill=RED)
        text_c(d, (540, 920), "can't go", font(int(50 * g) + 1), WHITE)
        text_c(d, (540, 990), "below zero", font(int(60 * g) + 1), WHITE)


def s5(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.5))
    text_c(d, (540, 370), "First account", font(int(76 * g) + 1), th["accent"])
    text_c(d, (540, 470), "before first job", font(int(70 * g) + 1), WHITE)
    passbook(d, 540, 800, 1.1, "since age 10")
    text_c(d, (540, 1120), "ask your bank about its minor account", font(34, "reg"), th["soft"])


SCENES = [
    dict(say="Ten or older? You may be able to run your own bank account.",
         show="10 or older? You may be able to run your own bank account.", draw=s1),
    dict(say="Since twenty twenty-five, R.B.I. rules let children of any age have a savings account with a guardian.",
         show="Since 2025, RBI rules let children of any age have a savings account with a guardian.", draw=s2),
    dict(say="From age ten or older, depending on the bank, you may open and run one yourself.",
         show="From age 10 or older, depending on the bank, you may open and run one yourself.", draw=s3),
    dict(say="The bank sets your limits, and the account can never go below zero.", draw=s4),
    dict(say="Your first bank account can start long before your first job.", draw=s5),
]

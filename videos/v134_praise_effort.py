from engine import font, text_c, ease, pop, prog

SERIES = "family"
TITLE = "\"So smart!\" or \"You worked hard!\": which praise helps more?"
WHITE, DARK = (255, 255, 255), (30, 35, 50)
RED, GREEN, BLUE = (255, 120, 110), (120, 220, 140), (110, 190, 255)
CARD = (255, 255, 255, 40)


def kid(d, cx, cy, s, shirt, smile=True):
    d.rounded_rectangle([cx - 110 * s, cy + 70 * s, cx + 110 * s, cy + 260 * s], int(60 * s), fill=shirt)
    d.ellipse([cx - 90 * s, cy - 90 * s, cx + 90 * s, cy + 90 * s], fill=(225, 175, 135))
    d.chord([cx - 95 * s, cy - 102 * s, cx + 95 * s, cy + 50 * s], 180, 360, fill=(35, 28, 28))
    for x in (-32, 32):
        d.ellipse([cx + (x - 10) * s, cy - 4 * s, cx + (x + 10) * s, cy + 18 * s], fill=DARK)
    if smile:
        d.arc([cx - 34 * s, cy + 18 * s, cx + 34 * s, cy + 62 * s], 20, 160, fill=DARK, width=int(6 * s))
    else:
        d.line([cx - 25 * s, cy + 50 * s, cx + 25 * s, cy + 50 * s], fill=DARK, width=int(6 * s))


def bubble(d, cx, cy, w, h, l1, l2, col, g):
    w, h = w * g, h * g
    d.rounded_rectangle([cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2], int(40 * g) + 1, fill=col)
    d.polygon([(cx - 25, cy + h / 2 - 4), (cx + 25, cy + h / 2 - 4), (cx, cy + h / 2 + 45)], fill=col)
    text_c(d, (cx, cy - 34), l1, font(int(54 * g) + 1), DARK)
    text_c(d, (cx, cy + 34), l2, font(int(54 * g) + 1), DARK)


def s1(img, d, t, T, th):
    text_c(d, (540, 340), "Which praise helps more?", font(60), WHITE)
    kid(d, 290, 840, 1.15, BLUE)
    kid(d, 790, 840, 1.15, GREEN)
    if t > 0.5:
        bubble(d, 290, 570, 400, 180, "You're so", "smart!", BLUE, pop(prog(t, 0.5, 0.5)))
    if t > 1.6:
        bubble(d, 790, 570, 400, 180, "You worked", "hard!", GREEN, pop(prog(t, 1.6, 0.5)))


def s2(img, d, t, T, th):
    text_c(d, (540, 340), "Now choose a task", font(66), WHITE)
    text_c(d, (540, 425), "a 1998 study of 10–12 year olds", font(46, "semi"), th["soft"])
    for i, (x, a, b) in enumerate(((290, "look", "smart"), (790, "learn", "more"))):
        g = pop(prog(t, 0.6 + 0.8 * i, 0.5))
        if g > 0:
            d.rounded_rectangle([x - 200 * g, 760 - 230 * g, x + 200 * g, 760 + 230 * g], 40, fill=CARD, outline=th["accent"], width=6)
            text_c(d, (x, 715), a, font(int(84 * g) + 1), WHITE)
            text_c(d, (x, 815), b, font(int(84 * g) + 1), WHITE)
    text_c(d, (540, 760), "or", font(60), th["accent"])
    text_c(d, (540, 1080), "Which would you pick?", font(56), th["accent"])


def grid(d, t, n, col, cx=540, y0=600):
    for i in range(10):
        x, y = cx - 360 + (i % 5) * 180, y0 + (i // 5) * 210
        on = t > 0.4 + i * 0.1 and i < n
        c = col if on else (255, 255, 255, 60)
        d.ellipse([x - 42, y - 70, x + 42, y + 14], fill=c)
        d.rounded_rectangle([x - 60, y + 22, x + 60, y + 110], 40, fill=c)


def s3(img, d, t, T, th):
    text_c(d, (540, 340), "Told \"You're smart\"", font(66), BLUE)
    grid(d, t, 7, BLUE)
    text_c(d, (540, 450), "chose to look smart:", font(52), WHITE)
    g = pop(prog(t, 1.4, 0.5))
    text_c(d, (540, 1080), "67%", font(int(130 * g) + 1), th["accent"])


def s4(img, d, t, T, th):
    text_c(d, (540, 340), "Told \"You worked hard\"", font(62), GREEN)
    grid(d, t, 9, GREEN)
    text_c(d, (540, 450), "chose to learn more:", font(52), WHITE)
    g = pop(prog(t, 1.4, 0.5))
    text_c(d, (540, 1080), "92%", font(int(130 * g) + 1), th["accent"])


def s5(img, d, t, T, th):
    text_c(d, (540, 340), "After a tough round", font(66), WHITE)
    text_c(d, (540, 425), "average scores on a similar test", font(46, "semi"), th["soft"])
    k = ease(prog(t, 0.6, 1.3))
    for x, dy, col, lab in ((290, 190, BLUE, "\"smart\""), (790, -190, GREEN, "\"worked hard\"")):
        d.rounded_rectangle([x - 200, 500, x + 200, 1010], 40, fill=CARD)
        xa, ya, xb, yb = x - 120, 755 - dy * .7, x - 120 + 210 * k, 755 - dy * .7 + dy * 1.4 * k
        d.line([(xa, ya), (xb, yb)], fill=col, width=22)
        d.ellipse([xb - 30, yb - 30, xb + 30, yb + 30], fill=col)
        text_c(d, (x, 1075), lab, font(50), col)
        if t > 1.9:
            text_c(d, (x, 555), "dropped" if dy > 0 else "rose", font(54), WHITE)


def s6(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.5))
    text_c(d, (540, 360), "Praise the effort,", font(int(80 * g) + 1), th["accent"])
    text_c(d, (540, 470), "not just the brain", font(int(68 * g) + 1), WHITE)
    kid(d, 540, 830, 1.2, GREEN)
    for i in range(6):
        x = 170 + i * 148
        y = 620 + (i % 2) * 70 + (0 if i not in (2, 3) else -30)
        g2 = pop(prog(t, 0.5 + 0.12 * i, 0.4))
        if g2 > 0:
            text_c(d, (x, y), "★", font(int(70 * g2) + 1, "sym"), (255, 215, 90))


SCENES = [
    dict(say="Which praise helps a child more? You're so smart, or, you worked hard?",
         show="Which praise helps a child more: \"You're so smart!\" or \"You worked hard!\"?", draw=s1),
    dict(say="In a nineteen ninety-eight study, children were praised one way, then chose their next task. Look smart, or learn more?",
         show="In a 1998 study, children were praised one way, then chose their next task: look smart, or learn more?", draw=s2),
    dict(say="Called smart, two in three chose looking smart.", draw=s3),
    dict(say="Praised for effort, nine in ten chose learning.", draw=s4),
    dict(say="After a tough round, the smart group's scores dropped. The effort group's rose.",
         show="After a tough round, the \"smart\" group's scores dropped. The effort group's rose.", draw=s5),
    dict(say="So praise the effort, not just the brain.", draw=s6),
]

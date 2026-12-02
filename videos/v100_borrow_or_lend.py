from engine import font, text_c, ease, pop, prog, clamp, W

SERIES = "english"
TITLE = "Borrow or lend? (Can you borrow me your pen?)"
WHITE, DARK = (255, 255, 255), (40, 30, 30)
RED, GREEN = (255, 95, 95), (110, 215, 130)
PEN, CAP = (70, 120, 230), (30, 50, 120)
SKIN, HAIR = (235, 185, 145), (40, 28, 25)


def pen(d, x, y, s=1.0):
    d.rounded_rectangle([x - 90 * s, y - 16 * s, x + 70 * s, y + 16 * s], int(10 * s), fill=PEN)
    d.rounded_rectangle([x + 30 * s, y - 18 * s, x + 80 * s, y + 18 * s], int(8 * s), fill=CAP)
    d.polygon([(x - 90 * s, y - 14 * s), (x - 125 * s, y), (x - 90 * s, y + 14 * s)], fill=(240, 220, 190))


def kid(d, cx, cy, name, shirt):
    d.pieslice([cx - 110, cy + 60, cx + 110, cy + 280], 180, 360, fill=shirt)
    d.ellipse([cx - 80, cy - 80, cx + 80, cy + 80], fill=SKIN)
    d.chord([cx - 82, cy - 86, cx + 82, cy + 40], 180, 360, fill=HAIR)
    for ex in (-28, 28):
        d.ellipse([cx + ex - 8, cy + 5, cx + ex + 8, cy + 21], fill=DARK)
    d.arc([cx - 28, cy + 20, cx + 28, cy + 55], 20, 160, fill=DARK, width=5)
    text_c(d, (cx, cy + 210), name, font(44, "bold"), WHITE)


def bubble(d, x0, y0, x1, y1, txt, size, col=WHITE):
    d.rounded_rectangle([x0, y0, x1, y1], 40, fill=col)
    d.polygon([(x0 + 80, y1 - 2), (x0 + 60, y1 + 50), (x0 + 140, y1 - 2)], fill=col)
    text_c(d, ((x0 + x1) / 2, (y0 + y1) / 2), txt, font(size, "bold"), DARK)


def mark(d, cx, cy, ok, k):
    if k <= 0:
        return
    r = 55 * k
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=GREEN if ok else RED)
    text_c(d, (cx, cy), "✓" if ok else "✗", font(int(70 * k) + 1, "sym"), WHITE)


def s1(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.5))
    bubble(d, 110, 420, 970, 620, "Can you borrow me your pen?", int(52 * g) + 1)
    kid(d, 300, 860, "Aman", (90, 160, 220))
    if t > 1.4:
        mark(d, 900, 430, False, pop(prog(t, 1.4, 0.4)))
        text_c(d, (720, 900), "Sounds normal...", font(50, "bold"), th["soft"])
        text_c(d, (720, 980), "but it's wrong", font(58, "bold"), RED)


def s2(img, d, t, T, th):
    rows = [("LEND", "give for a while", 0.2), ("BORROW", "take for a while", 1.2)]
    for i, (w, m, st) in enumerate(rows):
        if t > st:
            g = pop(prog(t, st, 0.5))
            y = 560 + i * 300
            d.rounded_rectangle([100, y - 110, 980, y + 110], 45, fill=(255, 255, 255, 30), outline=th["accent"], width=4)
            text_c(d, (540, y - 40), w, font(int(78 * g) + 1, "bold"), th["accent"])
            text_c(d, (540, y + 50), "= " + m, font(int(52 * g) + 1, "semi"), WHITE)


def s3(img, d, t, T, th):
    kid(d, 250, 640, "Riya (owner)", (230, 120, 150))
    kid(d, 830, 640, "Aman", (90, 160, 220))
    k = ease(prog(t, 0.4, 1.2))
    pen(d, 360 + (720 - 360) * k, 800, 0.9)
    if t > 0.9:
        g = pop(prog(t, 0.9, 0.5))
        text_c(d, (250, 960), "lends", font(int(66 * g) + 1, "bold"), th["accent"])
    if t > 1.7:
        g = pop(prog(t, 1.7, 0.5))
        text_c(d, (830, 960), "borrows", font(int(66 * g) + 1, "bold"), th["accent"])
    d.line([(420, 1080), (660, 1080)], fill=WHITE, width=6)
    d.polygon([(660, 1060), (700, 1080), (660, 1100)], fill=WHITE)


def s4(img, d, t, T, th):
    text_c(d, (540, 330), "Say it right", font(66, "bold"), WHITE)
    items = [("Can you lend me your pen?", 0.2), ("Can I borrow your pen?", 1.4)]
    for i, (s, st) in enumerate(items):
        if t > st:
            g = pop(prog(t, st, 0.5))
            y = 520 + i * 320
            bubble(d, 100, y - 90, 900, y + 90, s, int(50 * g) + 1)
            mark(d, 930, y - 70, True, pop(prog(t, st + 0.3, 0.4)))


def s5(img, d, t, T, th):
    rows = [("borrow", "FROM", "someone", 0.2), ("lend", "TO", "someone", 1.0)]
    for i, (v, p, o, st) in enumerate(rows):
        if t > st:
            g = pop(prog(t, st, 0.5))
            y = 560 + i * 280
            d.text((110, y), v, font=font(int(72 * g) + 1, "bold"), fill=WHITE, anchor="lm")
            d.text((400, y), p, font=font(int(72 * g) + 1, "bold"), fill=th["accent"], anchor="lm")
            d.text((700, y), o, font=font(int(56 * g) + 1, "semi"), fill=th["soft"], anchor="lm")


def s6(img, d, t, T, th):
    d.rounded_rectangle([90, 400, W - 90, 1100], 50, fill=(255, 255, 255, 30), outline=th["accent"], width=6)
    g = pop(prog(t, 0.1, 0.5))
    text_c(d, (540, 540), "Give: lend", font(int(86 * g) + 1, "bold"), WHITE)
    if t > 0.6:
        g2 = pop(prog(t, 0.6, 0.5))
        text_c(d, (540, 700), "Take: borrow", font(int(86 * g2) + 1, "bold"), th["accent"])
    if t > 1.2:
        pen(d, 560, 920, 1.3)


SCENES = [
    dict(say="Can you borrow me your pen? Sounds normal, but it's wrong.",
         show="“Can you borrow me your pen?” Sounds normal, but it's wrong.", draw=s1),
    dict(say="Lend means give for a while. Borrow means take for a while.", draw=s2),
    dict(say="The owner lends. The person who takes it borrows.", draw=s3),
    dict(say="So: can you lend me your pen? Or: can I borrow your pen?",
         show="So: “Can you lend me your pen?” Or: “Can I borrow your pen?”", draw=s4),
    dict(say="Remember: you borrow from someone, and you lend to someone.", draw=s5),
    dict(say="Give: lend. Take: borrow. Same pen, two directions.", draw=s6),
]

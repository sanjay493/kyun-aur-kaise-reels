from engine import font, text_c, ease, pop, prog

SERIES = "safe"
TITLE = "A caller says 'install this app'? Hang up"
WHITE, DARK = (255, 255, 255), (25, 30, 45)
RED, GREEN, GREY = (240, 80, 80), (90, 200, 120), (120, 130, 150)
# The app shown is a generic made-up "screen share" icon, not a real product.


def phone(d, x0, y0, x1, y1, screen=(245, 245, 250)):
    d.rounded_rectangle([x0, y0, x1, y1], 40, fill=(25, 25, 35), outline=WHITE, width=5)
    d.rounded_rectangle([x0 + 18, y0 + 40, x1 - 18, y1 - 30], 22, fill=screen)


def app_icon(d, cx, cy, s=1.0):
    r = 70 * s
    d.rounded_rectangle([cx - r, cy - r, cx + r, cy + r], int(28 * s), fill=(60, 120, 230))
    d.rectangle([cx - 40 * s, cy - 28 * s, cx + 40 * s, cy + 22 * s], outline=WHITE, width=int(7 * s))
    d.line([(cx, cy + 22 * s), (cx, cy + 40 * s)], fill=WHITE, width=int(7 * s))
    d.line([(cx - 22 * s, cy + 42 * s), (cx + 22 * s, cy + 42 * s)], fill=WHITE, width=int(7 * s))


def bubble(d, x0, y0, x1, y1, txt, f, fill=WHITE, ink=DARK):
    d.rounded_rectangle([x0, y0, x1, y1], 34, fill=fill)
    d.polygon([(x0 + 60, y1), (x0 + 110, y1), (x0 + 50, y1 + 50)], fill=fill)
    text_c(d, ((x0 + x1) / 2, (y0 + y1) / 2), txt, f, ink)


def s1(img, d, t, T, th):
    phone(d, 330, 560, 750, 1180, (40, 50, 70))
    text_c(d, (540, 700), "Unknown caller", font(36, "semi"), WHITE)
    text_c(d, (540, 760), "+91 9XXXX XXXXX", font(34, "sym"), (180, 190, 210))
    d.ellipse([400, 1020, 500, 1120], fill=GREEN)
    d.ellipse([580, 1020, 680, 1120], fill=RED)
    g = pop(prog(t, 0.3, 0.5))
    bubble(d, 140, 300, 940, 470, "\"Install this app, I'll fix it!\"", font(int(46 * g) + 1, "semi"))
    if t > 1.5:
        g2 = pop(prog(t, 1.5, 0.5))
        r = 85 * g2
        d.ellipse([630 - r, 1070 - r, 630 + r, 1070 + r], outline=th["accent"], width=8)


def s2(img, d, t, T, th):
    phone(d, 120, 360, 470, 960)
    app_icon(d, 295, 620, 1.0)
    text_c(d, (295, 740), "screen share", font(32, "semi"), DARK)
    k = ease(prog(t, 0.4, 1.0))
    # mirror arrow to the scammer's laptop
    d.line([(490, 660), (490 + 120 * k, 660)], fill=th["accent"], width=12)
    if k >= 1:
        d.polygon([(610, 635), (640, 660), (610, 685)], fill=th["accent"])
    if t > 1.0:
        g = pop(prog(t, 1.0, 0.5))
        d.rounded_rectangle([660, 520, 990, 760], 18, fill=(25, 25, 35), outline=WHITE, width=5)
        d.rounded_rectangle([680, 540, 970, 740], 10, fill=(245, 245, 250))
        d.rounded_rectangle([780, 580, 870, 700], 12, fill=(60, 120, 230))
        d.polygon([(630, 770), (1020, 770), (1000, 800), (650, 800)], fill=(70, 70, 85))
    if t > 1.6:
        g = pop(prog(t, 1.6, 0.5))
        d.rounded_rectangle([170, 1030, 910, 1140], 40, fill=th["accent"])
        text_c(d, (540, 1085), "they see your screen", font(int(54 * g) + 1), DARK)


def s3(img, d, t, T, th):
    phone(d, 290, 320, 790, 1150)
    msgs = [("Your OTP is 4 8 2 9 1 7", 0.2), ("Bank: new login alert", 0.9), ("UPI request ₹9,999", 1.6)]
    for i, (m, st) in enumerate(msgs):
        if t > st:
            g = ease(prog(t, st, 0.4))
            y = 450 + i * 160
            d.rounded_rectangle([330, y - 55, 750, y + 55], 22, fill=(225, 230, 240, int(255 * g)))
            text_c(d, (540, y), m, font(28, "sym"), DARK)
    # eye watching
    if t > 0.6:
        g = pop(prog(t, 0.6, 0.5))
        r = 70 * g
        d.ellipse([540 - r * 1.6, 980 - r, 540 + r * 1.6, 980 + r], fill=WHITE, outline=RED, width=6)
        d.ellipse([540 - r * 0.6, 980 - r * 0.6, 540 + r * 0.6, 980 + r * 0.6], fill=RED)


def s4(img, d, t, T, th):
    # money leaving
    d.rounded_rectangle([140, 420, 520, 820], 30, fill=WHITE)
    text_c(d, (330, 500), "Your account", font(40, "semi"), DARK)
    k = ease(prog(t, 0.2, 1.8))
    bal = int(25000 * (1 - k))
    text_c(d, (330, 650), f"₹{bal:,}", font(64, "sym"), RED if k > 0.5 else DARK)
    for i in range(3):
        ph = (t * 0.8 + i / 3) % 1.0
        x = 540 + 360 * ph
        d.rounded_rectangle([x - 50, 600 - 28, x + 50, 600 + 28], 10, fill=(130, 200, 140, int(255 * (1 - ph))))
        text_c(d, (x, 600), "₹", font(36, "sym"), DARK)
    if t > 1.0:
        g = pop(prog(t, 1.0, 0.5))
        d.rounded_rectangle([170, 960, 910, 1080], 40, fill=th["accent"])
        text_c(d, (540, 1020), "money moved out", font(int(58 * g) + 1), DARK)


def s5(img, d, t, T, th):
    text_c(d, (540, 340), "R.B.I. advice", font(60), th["accent"])
    rows = [("✔", "Company's official helpline asks", GREEN, 0.2), ("✘", "Caller on a personal number", RED, 1.0)]
    for i, (sym, lab, col, st) in enumerate(rows):
        g = pop(prog(t, st, 0.5))
        y = 560 + i * 230
        d.rounded_rectangle([110, y - 90, 970, y + 90], 40, fill=(255, 255, 255, 40), outline=col, width=6)
        text_c(d, (200, y), sym, font(int(80 * g) + 1, "sym"), col)
        text_c(d, (590, y), lab, font(int(40 * g) + 1, "semi"), WHITE)


def s6(img, d, t, T, th):
    phone(d, 330, 400, 750, 1000, (40, 50, 70))
    app_icon(d, 540, 640, 1.0)
    if t > 0.4:
        g = pop(prog(t, 0.4, 0.5))
        d.line([(440, 540), (640, 740)], fill=RED, width=int(16 * g) + 1)
        d.line([(640, 540), (440, 740)], fill=RED, width=int(16 * g) + 1)
        text_c(d, (540, 860), "uninstalled", font(40, "semi"), WHITE)
    if t > 1.2:
        g = pop(prog(t, 1.2, 0.5))
        d.rounded_rectangle([170, 1050, 910, 1160], 40, fill=th["accent"])
        text_c(d, (540, 1105), "Caller says install? Hang up.", font(int(44 * g) + 1), DARK)


SCENES = [
    dict(say="A caller says: install this app, I'll fix your problem.", draw=s1),
    dict(say="It's often a screen-sharing app. Then the caller sees your screen, and can even control it.",
         draw=s2),
    dict(say="Every O.T.P. and bank alert that pops up, they see too.",
         show="Every OTP and bank alert that pops up, they see too.", draw=s3),
    dict(say="That's how money gets moved out.", draw=s4),
    dict(say="R.B.I.: install one only if a company's official helpline asks. Never for a caller on a personal number.",
         show="RBI: install one only if a company's official helpline asks. Never for a caller on a personal number.",
         draw=s5),
    dict(say="Afterwards, remove it. Caller says install? Hang up.", draw=s6),
]

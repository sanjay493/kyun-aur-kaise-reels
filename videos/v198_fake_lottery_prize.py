from engine import font, text_c, ease, pop, prog

SERIES = "safe"
TITLE = "Won ₹25 lakh in a draw you never entered?"
WHITE, DARK = (255, 255, 255), (25, 30, 45)
RED, GREEN, GREY, GOLD = (240, 80, 80), (120, 220, 130), (120, 130, 150), (250, 196, 70)
# The message on screen is a mock-up with no real names, numbers or links.


def phone(d, x0=230, y0=290, x1=850, y1=1180):
    d.rounded_rectangle([x0, y0, x1, y1], 50, fill=(25, 25, 35), outline=WHITE, width=6)
    d.rounded_rectangle([x0 + 22, y0 + 50, x1 - 22, y1 - 40], 26, fill=(245, 245, 250))


def msg(d, x0, y0, x1, lines, g=1.0, col=(225, 230, 240)):
    h = 50 + 56 * len(lines)
    d.rounded_rectangle([x0, y0, x1, y0 + h], 24, fill=col)
    f = font(max(1, int(36 * g)), "sym")
    for i, s in enumerate(lines):
        d.text((x0 + 30, y0 + 52 + i * 56), s, font=f, fill=DARK, anchor="lm")
    return y0 + h


def stamp(d, cx, cy, s, txt, col):
    f = font(int(80 * s) + 1)
    w = d.textlength(txt, font=f)
    d.rounded_rectangle([cx - w / 2 - 30, cy - 65 * s, cx + w / 2 + 30, cy + 65 * s], 20, outline=col,
                        width=max(1, int(12 * s)))
    text_c(d, (cx, cy), txt, f, col)


def tag(d, y, s, col, g=1.0, size=50):
    f = font(int(size * g) + 1)
    tw = d.textlength(s, font=f)
    d.rounded_rectangle([540 - tw / 2 - 40, y - 50, 540 + tw / 2 + 40, y + 50], 40, fill=col)
    text_c(d, (540, y), s, f, DARK)


WIN = ["Congratulations! You", "have won ₹25,00,000", "in our lucky draw!"]
FEE = ["To claim your prize,", "first pay a small", "processing fee today."]


def s1(img, d, t, T, th):
    phone(d)
    text_c(d, (540, 400), "New message", font(40, "semi"), GREY)
    g = pop(prog(t, 0.2, 0.5))
    if g > 0:
        msg(d, 280, 460, 800, WIN, g)
    if t > 1.2:
        g = pop(prog(t, 1.2, 0.4))
        text_c(d, (540, 820), "₹25 lakh?!", font(int(80 * g) + 1, "sym"), GOLD)
        text_c(d, (540, 950), "but you never entered", font(int(40 * g) + 1, "semi"), DARK)


def s2(img, d, t, T, th):
    phone(d)
    y = msg(d, 280, 380, 800, WIN)
    if t > 0.5:
        msg(d, 280, y + 40, 800, FEE, pop(prog(t, 0.5, 0.4)), (255, 225, 200))
    text_c(d, (540, 1080), "message shown is a mock-up", font(28, "reg"), GREY)


def s3(img, d, t, T, th):
    items = ["processing fee", "GST", "another charge", "one more fee…"]
    for i, s in enumerate(items):
        st = 0.3 + i * 0.6
        if t > st:
            g = pop(prog(t, st, 0.4))
            y = 380 + i * 150
            d.rounded_rectangle([200, y - 55, 880, y + 55], 30, fill=WHITE)
            text_c(d, (540, y), "pay: " + s, font(int(46 * g) + 1, "semi"), RED if i else DARK)
    if t > 2.6:
        tag(d, 1060, "the prize never comes", th["accent"], pop(prog(t, 2.6, 0.4)), 50)


def s4(img, d, t, T, th):
    d.rounded_rectangle([170, 380, 910, 900], 36, fill=WHITE, outline=GREEN, width=6)
    text_c(d, (540, 460), "Delhi Police:", font(50), DARK)
    lines = ["“Any message informing", "that you have won a", "lottery or a prize, is, in all",
             "likelihood, a fraud.”"]
    for i, s in enumerate(lines):
        if t > 0.3 + i * 0.25:
            text_c(d, (540, 570 + i * 78), s, font(42, "semi"), DARK)
    if t > 1.5:
        stamp(d, 540, 1040, pop(prog(t, 1.5, 0.4)), "FRAUD", RED)


def s5(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.4))
    d.rounded_rectangle([160, 360, 920, 560], 36, fill=WHITE)
    text_c(d, (540, 425), "Never entered?", font(int(48 * g) + 1), DARK)
    text_c(d, (540, 495), "You can't have won.", font(int(48 * g) + 1), RED)
    if t > 1.2:
        g = pop(prog(t, 1.2, 0.4))
        d.rounded_rectangle([160, 640, 920, 840], 36, fill=WHITE)
        text_c(d, (540, 705), "Asked to pay", font(int(48 * g) + 1), DARK)
        text_c(d, (540, 775), "to get a prize?", font(int(48 * g) + 1), DARK)
        stamp(d, 540, 1000, g, "SCAM", RED)


SCENES = [
    dict(say="A message says you've won twenty-five lakh rupees in a draw you never entered.",
         show="A message says you've won ₹25 lakh in a draw you never entered.", draw=s1),
    dict(say="To claim it, pay a small processing fee first.", draw=s2),
    dict(say="That fee is the scam. One fee leads to another. The prize never comes.", draw=s3),
    dict(say="Delhi Police warns: a message saying you've won a lottery is, in all likelihood, a fraud.",
         draw=s4),
    dict(say="You can't win a draw you never entered. Asked to pay for a prize? It's a scam.", draw=s5),
]

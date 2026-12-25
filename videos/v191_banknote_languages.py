from engine import font, text_c, ease, pop, prog

SERIES = "india"
TITLE = "How many languages are on a ₹10 note?"
WHITE, DARK = (255, 255, 255), (25, 30, 45)
NOTE, NOTE2, INK = (240, 205, 150), (205, 160, 100), (110, 70, 40)
# The banknote is a plain mock-up (no portrait, emblem or real design). Script text is drawn as
# grey lines, not real writing, so nothing on screen is a wrong spelling in any language.


def note(d, cx, cy, s=1.0, back=False):
    w, h = 760 * s, 360 * s
    x0, y0 = cx - w / 2, cy - h / 2
    d.rounded_rectangle([x0, y0, x0 + w, y0 + h], 18, fill=NOTE, outline=NOTE2, width=max(1, int(8 * s)))
    if not back:
        text_c(d, (x0 + 130 * s, y0 + 80 * s), "₹10", font(max(1, int(70 * s)), "sym"), INK)
        d.ellipse([x0 + w - 230 * s, y0 + 70 * s, x0 + w - 60 * s, y0 + h - 70 * s], outline=NOTE2,
                  width=max(1, int(7 * s)))
    else:
        text_c(d, (x0 + w - 130 * s, y0 + 80 * s), "₹10", font(max(1, int(70 * s)), "sym"), INK)


def lines(d, x, y, n, w, gap=22, col=INK, wd=8):
    for i in range(n):
        d.rounded_rectangle([x, y + i * gap, x + w * (0.65 + 0.35 * ((i * 7) % 5) / 4), y + i * gap + wd],
                            4, fill=col)


def tag(d, y, s, col, g=1.0, size=50):
    f = font(int(size * g) + 1)
    tw = d.textlength(s, font=f)
    d.rounded_rectangle([540 - tw / 2 - 40, y - 50, 540 + tw / 2 + 40, y + 50], 40, fill=col)
    text_c(d, (540, y), s, f, DARK)


def s1(img, d, t, T, th):
    note(d, 540, 560, ease(prog(t, 0.1, 0.5)) + 0.01)
    if t > 0.9:
        g = pop(prog(t, 0.9, 0.4))
        d.ellipse([700, 760, 900, 960], outline=WHITE, width=14)
        d.line([(880, 940), (980, 1040)], fill=WHITE, width=22)
    if t > 1.5:
        tag(d, 1100, "How many languages?", th["accent"], pop(prog(t, 1.5, 0.4)), 50)


def s2(img, d, t, T, th):
    note(d, 540, 560)
    g = pop(prog(t, 0.4, 0.5))
    d.rounded_rectangle([370, 520, 610, 600], 14, outline=th["accent"], width=max(1, int(8 * g)))
    lines(d, 395, 538, 2, 190, 26, INK, 10)
    if t > 0.9:
        g2 = pop(prog(t, 0.9, 0.4))
        tag(d, 870, "Hindi: in the centre", th["accent"], g2, 50)
    text_c(d, (540, 320), "FRONT", font(48), th["soft"])


def s3(img, d, t, T, th):
    k = ease(prog(t, 0.0, 0.6))
    s = abs(1 - 2 * k) + 0.02  # flip: squash to a line and open again
    w_s = s
    # draw flipped note by squashing width
    w, h = 760 * w_s, 360
    d.rounded_rectangle([540 - w / 2, 380, 540 + w / 2, 380 + h], 18, fill=NOTE, outline=NOTE2, width=8)
    if k > 0.5:
        text_c(d, (540 + w / 2 - 130 * w_s, 460), "₹10", font(max(1, int(70 * w_s)), "sym"), INK)
        lines(d, 540 - w / 2 + 50 * w_s, 520, 3, 220 * w_s, 30, INK, 10)
        d.rounded_rectangle([540 - w / 2 + 40 * w_s, 500, 540 - w / 2 + 300 * w_s, 620], 12,
                            outline=WHITE, width=6)
        text_c(d, (540 - w / 2 + 170 * w_s, 660), "English", font(max(1, int(36 * w_s)), "semi"), INK)
    text_c(d, (540, 320), "BACK", font(48), th["soft"])
    if t > 1.2:
        g = pop(prog(t, 1.2, 0.4))
        d.rounded_rectangle([600, 820, 980, 1180], 20, fill=(255, 255, 255, 40), outline=th["accent"], width=6)
        lines(d, 630, 845, 13, 300, 25, th["soft"], 9)
        text_c(d, (360, 1000), "the panel", font(int(50 * g) + 1), th["accent"])
        d.line([(500, 1000), (570, 1000)], fill=th["accent"], width=10)
        d.polygon([(570, 980), (595, 1000), (570, 1020)], fill=th["accent"])
        d.rounded_rectangle([600, 500, 720, 640], 10, outline=th["accent"], width=5)
        lines(d, 615, 515, 5, 90, 24, INK, 7)
        d.line([(660, 640), (760, 820)], fill=(255, 255, 255, 140), width=4)


def s4(img, d, t, T, th):
    text_c(d, (540, 330), "The language panel", font(54), WHITE)
    n = int(15 * ease(prog(t, 0.3, 1.6)))
    for i in range(15):
        r, c = divmod(i, 3)
        x, y = 200 + c * 240, 430 + r * 120
        if i < n:
            d.rounded_rectangle([x - 100, y - 45, x + 100, y + 45], 22, fill=WHITE)
            d.rounded_rectangle([x - 70, y - 8, x + 40 - 25 * ((i * 3) % 4), y + 8], 6, fill=INK)
            text_c(d, (x + 70, y), str(i + 1), font(30), th["bg1"])
    if t > 2.0:
        tag(d, 1100, "the note's value, 15 times", th["accent"], pop(prog(t, 2.0, 0.4)), 46)


def s5(img, d, t, T, th):
    items = [("15", "panel"), ("+1", "Hindi"), ("+1", "English")]
    for i, (num, lab) in enumerate(items):
        if t > 0.2 + 0.5 * i:
            g = pop(prog(t, 0.2 + 0.5 * i, 0.4))
            x = 210 + i * 330
            d.rounded_rectangle([x - 140, 380, x + 140, 640], 36, fill=WHITE)
            text_c(d, (x, 480), num, font(int(100 * g) + 1), th["bg1"])
            text_c(d, (x, 585), lab, font(int(40 * g) + 1, "semi"), DARK)
    if t > 1.8:
        g = pop(prog(t, 1.8, 0.5))
        text_c(d, (540, 820), "=", font(int(110 * g) + 1), WHITE)
        text_c(d, (540, 1000), "17", font(int(200 * g) + 1), th["accent"])
        text_c(d, (540, 1140), "languages", font(int(54 * g) + 1, "semi"), WHITE)


def s6(img, d, t, T, th):
    # a pocket with the note peeking out
    note(d, 540, 560, 0.8)
    d.rounded_rectangle([230, 600, 850, 1000], 60, fill=(60, 80, 140), outline=WHITE, width=8)
    d.line([(260, 660), (820, 660)], fill=(255, 255, 255, 120), width=5)
    text_c(d, (540, 820), "17 languages", font(70), WHITE)
    if t > 0.9:
        tag(d, 1110, "India, in your pocket", th["accent"], pop(prog(t, 0.9, 0.4)), 54)


SCENES = [
    dict(say="Look closely at a ten-rupee note. How many languages can you find on it?", show="Look closely at a ₹10 note. How many languages can you find on it?", draw=s1),
    dict(say="First, Hindi, printed big in the centre.", draw=s2),
    dict(say="Flip it over. There's English, and next to it, a little panel.", draw=s3),
    dict(say="That panel writes the note's value in fifteen more languages.",
         show="That panel writes the note's value in 15 more languages.", draw=s4),
    dict(say="Fifteen, plus Hindi, plus English. That's seventeen languages on one note.",
         show="15, plus Hindi, plus English. That's 17 languages on one note.", draw=s5),
    dict(say="One small note, seventeen languages. That's India, right in your pocket.",
         show="One small note, 17 languages. That's India, right in your pocket.", draw=s6),
]

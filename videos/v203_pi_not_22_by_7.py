import math
from engine import font, text_c, ease, pop, prog

SERIES = "maths"
TITLE = "Is π exactly 22/7?"
WHITE, DARK = (255, 255, 255), (25, 30, 45)
RED, GREEN = (240, 90, 90), (110, 210, 120)


def tag(d, y, s, col, g=1.0, size=50):
    f = font(int(size * g) + 1)
    tw = d.textlength(s, font=f)
    d.rounded_rectangle([540 - tw / 2 - 40, y - 50, 540 + tw / 2 + 40, y + 50], 40, fill=col)
    text_c(d, (540, y), s, f, DARK)


def digits(d, cx, cy, s, n, size, col, hl=(), hcol=None):
    """Type out the first n characters of s, centred on the full string's width."""
    f = font(size)
    x = cx - d.textlength(s, font=f) / 2
    for i, ch in enumerate(s[:n]):
        d.text((x, cy), ch, font=f, fill=(hcol if i in hl else col), anchor="lm")
        x += d.textlength(ch, font=f)


def circle(d, cx, cy, r, th, k=1.0):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=WHITE, width=8)
    d.line([(cx - r, cy), (cx + r, cy)], fill=th["accent"], width=8)
    if k < 1:
        d.arc([cx - r, cy - r, cx + r, cy + r], 180, 180 + 360 * k, fill=th["accent"], width=14)


def s1(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.5))
    circle(d, 540, 560, 200 * g + 1, th, ease(prog(t, 0.3, 1.6)))
    text_c(d, (540, 560 - 75), "π", font(int(120 * g) + 1, "sym"), WHITE)
    if t > 1.0:
        k = pop(prog(t, 1.0, 0.4))
        text_c(d, (540, 900), "π = 22/7 ?", font(int(96 * k) + 1), th["accent"])
    if t > 1.8:
        tag(d, 1080, "exactly?", th["accent"], pop(prog(t, 1.8, 0.4)), 54)


def s2(img, d, t, T, th):
    text_c(d, (540, 360), "22 ÷ 7", font(80), WHITE)
    s = "3.142857142857…"
    n = int(len(s) * ease(prog(t, 0.3, 2.2)))
    digits(d, 540, 560, s, n, 72, WHITE, hl=range(8, 14), hcol=th["accent"])
    if t > 1.6:
        g = pop(prog(t, 1.6, 0.4))
        text_c(d, (540, 700), "142857 repeats", font(int(50 * g) + 1, "semi"), th["accent"])
    if t > 2.4:
        tag(d, 1040, "a fraction", th["accent"], pop(prog(t, 2.4, 0.4)), 50)


def s3(img, d, t, T, th):
    text_c(d, (540, 360), "π", font(110, "sym"), WHITE)
    s = "3.14159265358…"
    n = int(len(s) * ease(prog(t, 0.3, 2.2)))
    digits(d, 540, 560, s, n, 72, WHITE)
    if t > 1.8:
        g = pop(prog(t, 1.8, 0.4))
        text_c(d, (540, 700), "never ends, never repeats", font(int(46 * g) + 1, "semi"), th["accent"])


def s4(img, d, t, T, th):
    f = font(76)
    a, b = "3.142857…", "3.141592…"
    text_c(d, (190, 430), "22/7", font(50, "semi"), th["soft"])
    digits(d, 580, 430, a, len(a), 76, WHITE, hl=(4,), hcol=RED if t > 0.8 else WHITE)
    text_c(d, (190, 690), "π", font(60), th["soft"])
    digits(d, 580, 690, b, len(b), 76, WHITE, hl=(4,), hcol=GREEN if t > 0.8 else WHITE)
    if t > 0.8:
        x0 = 580 - d.textlength(a, font=f) / 2 + d.textlength(a[:4], font=f)
        w = d.textlength(a[4], font=f)
        d.rounded_rectangle([x0 - 12, 360, x0 + w + 12, 760], 20, outline=th["accent"], width=6)
    if t > 1.5:
        tag(d, 1040, "3rd decimal differs", th["accent"], pop(prog(t, 1.5, 0.4)), 48)


def s5(img, d, t, T, th):
    # two boxes: fraction (repeating) vs irrational
    for i, (head, body, col) in enumerate((("22/7", "a fraction", RED), ("π", "no fraction", GREEN))):
        if t > 0.2 + i * 0.9:
            g = pop(prog(t, 0.2 + i * 0.9, 0.4))
            cx = 300 + i * 480
            d.rounded_rectangle([cx - 200, 380, cx + 200, 780], 36, fill=WHITE)
            text_c(d, (cx, 520), head, font(int(100 * g) + 1, "sym" if head == "π" else "bold"), th["bg1"])
            text_c(d, (cx, 680), body, font(int(42 * g) + 1, "semi"), col)
    if t > 2.0:
        tag(d, 1020, "π is irrational", th["accent"], pop(prog(t, 2.0, 0.4)), 54)


def s6(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.5))
    d.rounded_rectangle([170, 400, 910, 700], 40, fill=WHITE)
    text_c(d, (540, 490), "22/7", font(int(90 * g) + 1), th["bg1"])
    text_c(d, (540, 610), "a handy shortcut", font(int(50 * g) + 1, "semi"), DARK)
    if t > 1.0:
        tag(d, 1000, "not π itself", th["accent"], pop(prog(t, 1.0, 0.4)), 56)


SCENES = [
    dict(say="We often use twenty-two by seven for pi. But are they exactly equal?",
         show="We often use 22/7 for π. But are they exactly equal?", draw=s1),
    dict(say="Twenty-two by seven is three point one four two eight five seven, repeating.",
         show="22/7 is 3.142857, repeating.", draw=s2),
    dict(say="Pi is three point one four one five nine, and never repeats.",
         show="π is 3.14159…, and never repeats.", draw=s3),
    dict(say="They differ in the third decimal place.", draw=s4),
    dict(say="Pi can't be written as any fraction. It's irrational.",
         show="π can't be written as any fraction. It's irrational.", draw=s5),
    dict(say="So twenty-two by seven is a handy shortcut, not pi itself.",
         show="So 22/7 is a handy shortcut, not π itself.", draw=s6),
]

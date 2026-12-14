from engine import font, text_c, ease, pop, prog

SERIES = "money"
TITLE = "Your ₹500 note makes you a promise"
WHITE, DARK = (255, 255, 255), (25, 30, 40)
NOTE, NOTE2, INK = (196, 196, 190), (170, 172, 168), (70, 75, 85)
BLUE = (110, 190, 255)


def note(d, cx, cy, s=1.0, text=True):
    """A simple schematic of a banknote (not a replica)."""
    w, h = 450 * s, 190 * s
    d.rounded_rectangle([cx - w, cy - h, cx + w, cy + h], int(18 * s), fill=NOTE)
    d.rounded_rectangle([cx - w + 14 * s, cy - h + 14 * s, cx + w - 14 * s, cy + h - 14 * s], int(12 * s),
                        outline=NOTE2, width=max(2, int(4 * s)))
    d.ellipse([cx + 180 * s, cy - 100 * s, cx + 330 * s, cy + 100 * s], fill=NOTE2)
    text_c(d, (cx - 300 * s, cy - 120 * s), "₹500", font(int(54 * s) + 1, "bold"), INK)
    if text:
        # lines of small print
        for i in range(3):
            y = cy - 30 * s + i * 34 * s
            d.rounded_rectangle([cx - 360 * s, y - 7 * s, cx + 120 * s, y + 7 * s], int(6 * s), fill=NOTE2)
        # signature squiggle
        d.line([(cx - 240 * s, cy + 140 * s), (cx - 200 * s, cy + 110 * s), (cx - 160 * s, cy + 145 * s),
                (cx - 110 * s, cy + 112 * s), (cx - 60 * s, cy + 140 * s)], fill=INK, width=max(2, int(5 * s)))
    return w, h


def s1(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.5))
    note(d, 540, 700, g + 0.01)
    text_c(d, (540, 340), "Read the small print", font(66), th["accent"])
    if t > 0.8:
        # magnifier over the small print
        k = ease(prog(t, 0.8, 0.6))
        cx, cy = 300 + 120 * k, 700
        d.ellipse([cx - 110, cy - 110, cx + 110, cy + 110], outline=WHITE, width=12)
        d.line([(cx + 78, cy + 78), (cx + 160, cy + 160)], fill=WHITE, width=20)
    text_c(d, (540, 1150), "simple drawing, not a real note", font(32, "reg"), th["soft"])


def s2(img, d, t, T, th):
    text_c(d, (540, 330), "It says:", font(66), WHITE)
    d.rounded_rectangle([100, 450, 980, 960], 36, fill=NOTE)
    lines = ("\"I promise", "to pay the bearer", "the sum of", "five hundred rupees\"")
    for i, ln in enumerate(lines):
        g = pop(prog(t, 0.2 + 0.45 * i, 0.5))
        if g > 0:
            text_c(d, (540, 540 + i * 110), ln, font(int(62 * g) + 1), DARK)
    if t > 2.4:
        text_c(d, (540, 1080), "bearer = whoever holds it", font(int(48 * pop(prog(t, 2.4, 0.5))) + 1, "semi"),
               th["soft"])


def s3(img, d, t, T, th):
    text_c(d, (540, 330), "Who promises?", font(72), WHITE)
    g = pop(prog(t, 0.3, 0.5))
    # a bank building
    cx, cy = 540, 700
    s = g + 0.01
    d.polygon([(cx - 260 * s, cy - 120 * s), (cx + 260 * s, cy - 120 * s), (cx, cy - 260 * s)], fill=th["accent"])
    for i in range(5):
        x = cx - 200 * s + i * 100 * s
        d.rectangle([x - 22 * s, cy - 110 * s, x + 22 * s, cy + 140 * s], fill=WHITE)
    d.rectangle([cx - 280 * s, cy + 140 * s, cx + 280 * s, cy + 180 * s], fill=th["accent"])
    if t > 1.0:
        g2 = pop(prog(t, 1.0, 0.5))
        text_c(d, (540, 980), "Reserve Bank of India", font(int(62 * g2) + 1), th["accent"])
        text_c(d, (540, 1070), "signed by its Governor", font(int(48 * g2) + 1, "semi"), th["soft"])


def s4(img, d, t, T, th):
    text_c(d, (540, 330), "RBI Act, 1934", font(72), WHITE)
    g = pop(prog(t, 0.3, 0.5))
    d.rounded_rectangle([140, 470, 940, 800], 36, fill=(255, 255, 255, 25), outline=th["accent"], width=6)
    text_c(d, (540, 570), "RBI issues the note", font(int(58 * g) + 1, "semi"), WHITE)
    if t > 1.0:
        g2 = pop(prog(t, 1.0, 0.5))
        text_c(d, (540, 690), "must honour its value", font(int(58 * g2) + 1, "semi"), th["accent"])
    if t > 1.8:
        g3 = pop(prog(t, 1.8, 0.5))
        text_c(d, (540, 920), "on demand", font(int(80 * g3) + 1), BLUE)


def s5(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.5))
    text_c(d, (540, 340), "Not just paper:", font(int(72 * g) + 1), WHITE)
    text_c(d, (540, 440), "a promise in your pocket", font(int(62 * g) + 1), th["accent"])
    # pocket with a note peeking out
    k = ease(prog(t, 0.5, 0.8))
    note(d, 540, 760 - 120 * k, 0.6, text=False)
    d.rounded_rectangle([250, 760, 830, 1120], 50, fill=(60, 80, 140))
    d.line([(250, 800), (830, 800)], fill=(90, 110, 170), width=8)


SCENES = [
    dict(say="Your five hundred rupee note makes you a promise. Read the small print.",
         show="Your ₹500 note makes you a promise. Read the small print.", draw=s1),
    dict(say="It says: I promise to pay the bearer the sum of five hundred rupees.", draw=s2),
    dict(say="The promise is from the Reserve Bank of India, and its Governor signs it.", draw=s3),
    dict(say="R.B.I. issues the note, and under the R.B.I. Act, it must honour that value on demand.",
         show="RBI issues the note, and under the RBI Act, it must honour that value on demand.", draw=s4),
    dict(say="So a note isn't just paper. It's a promise in your pocket.", draw=s5),
]

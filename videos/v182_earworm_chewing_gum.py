import math
from engine import font, text_c, ease, pop, prog

SERIES = "teen"
TITLE = "Song stuck in your head? Try chewing gum"
WHITE, DARK = (255, 255, 255), (25, 30, 45)
NOTE, GUM, KEY, GREY = (255, 210, 110), (120, 230, 200), (110, 200, 255), (160, 150, 190)


def tag(d, y, s, col, g=1.0, size=50, x=540):
    f = font(int(size * g) + 1)
    tw = d.textlength(s, font=f)
    d.rounded_rectangle([x - tw / 2 - 40, y - 50, x + tw / 2 + 40, y + 50], 40, fill=col)
    text_c(d, (x, y), s, f, DARK)


def note(d, x, y, s, col=NOTE):
    d.ellipse([x - 22 * s, y - 16 * s, x + 22 * s, y + 16 * s], fill=col)
    d.rectangle([x + 15 * s, y - 85 * s, x + 23 * s, y], fill=col)
    d.polygon([(x + 23 * s, y - 85 * s), (x + 55 * s, y - 60 * s), (x + 23 * s, y - 55 * s)], fill=col)


def head(d, cx, cy, s, chew=0.0):
    d.ellipse([cx - 200 * s, cy - 230 * s, cx + 200 * s, cy + 200 * s], fill=(240, 200, 170))
    d.chord([cx - 205 * s, cy - 240 * s, cx + 205 * s, cy + 60 * s], 180, 360, fill=(40, 30, 40))
    for ex in (-75, 75):
        d.ellipse([cx + (ex - 18) * s, cy - 30 * s, cx + (ex + 18) * s, cy + 6 * s], fill=DARK)
    m = 10 + 22 * chew
    d.ellipse([cx - 45 * s, cy + 90 * s - m * s / 2, cx + 45 * s, cy + 90 * s + m * s / 2], fill=(150, 60, 70))


def loop_notes(d, cx, cy, r, t, n=5, col=NOTE):
    for i in range(n):
        a = t * 2.2 + i * 2 * math.pi / n
        note(d, cx + math.cos(a) * r, cy + math.sin(a) * r * 0.4, 0.8, col)


def s1(img, d, t, T, th):
    head(d, 540, 860, 0.9)
    loop_notes(d, 540, 470, 270, t)
    d.arc([360, 400, 720, 540], 200, 520 if t > 0.5 else 300, fill=th["accent"], width=8)
    if t > 1.3:
        tag(d, 1120, "an EARWORM", th["accent"], pop(prog(t, 1.3, 0.4)), 60)


def s2(img, d, t, T, th):
    text_c(d, (540, 320), "University of Reading, UK", font(48), th["accent"])
    d.rounded_rectangle([330, 560, 750, 920], 40, fill=(60, 50, 90), outline=WHITE, width=6)
    d.ellipse([470, 670, 610, 810], outline=WHITE, width=10)
    d.polygon([(520, 700), (520, 780), (585, 740)], fill=WHITE)
    for i in range(4):
        x = 330 + 420 * ((t * 0.4 + i / 4) % 1)
        note(d, x + 60, 500 - 25 * math.sin(t * 3 + i), 0.7)
    if t > 1.0:
        text_c(d, (540, 1020), "a catchy pop song", font(52), WHITE)


def keypad(d, cx, cy, pressed):
    d.rounded_rectangle([cx - 140, cy - 90, cx + 140, cy + 90], 30, fill=(70, 70, 100))
    off = 14 if pressed else 0
    d.rounded_rectangle([cx - 100, cy - 60 + off, cx + 100, cy + 40 + off], 24, fill=KEY)
    text_c(d, (cx, cy - 10 + off), "TUNE!", font(42), DARK)


def s3(img, d, t, T, th):
    head(d, 540, 560, 0.65)
    if (t * 1.3) % 1 < 0.45:
        note(d, 700, 330, 1.0)
    pressed = (t * 1.3) % 1 < 0.2
    keypad(d, 540, 960, pressed)
    d.line([(540, 780), (540, 850)], fill=WHITE, width=6)
    d.polygon([(520, 845), (560, 845), (540, 870)], fill=WHITE)
    text_c(d, (540, 1130), "press when it pops back", font(44, "semi"), th["soft"])


def bars(d, k, th):
    base = 1000
    for x, val, col, lab in ((360, 1.0, GREY, "no gum"), (720, 0.7, GUM, "chewing gum")):
        h = 460 * val * k
        d.rounded_rectangle([x - 100, base - h, x + 100, base], 20, fill=col)
        text_c(d, (x, base + 60), lab, font(44, "semi"), col)
    text_c(d, (540, 360), "times the tune came back", font(46, "semi"), WHITE)


def s4(img, d, t, T, th):
    bars(d, ease(prog(t, 0.2, 0.9)), th)
    if t > 1.3:
        text_c(d, (540, 1170), "(illustration, not the exact data)", font(32, "reg"), th["soft"])


def s5(img, d, t, T, th):
    chew = 0.5 + 0.5 * math.sin(t * 9)
    head(d, 540, 700, 0.9, chew)
    d.rounded_rectangle([690, 790, 800, 830], 12, fill=GUM)
    for i, a in enumerate((-0.6, 0.6)):
        x = 540 + 250 * math.sin(a)
        note(d, x, 390, 0.8, (255, 210, 110, 90))
        d.line([(x - 50, 330), (x + 60, 420)], fill=(255, 110, 90), width=10)
    if t > 1.0:
        tag(d, 1120, "blocks the silent singing", th["accent"], pop(prog(t, 1.0, 0.4)), 50)


def s6(img, d, t, T, th):
    text_c(d, (540, 360), "Song on loop?", font(70), WHITE)
    g = pop(prog(t, 0.4, 0.5))
    d.rounded_rectangle([540 - 220 * g, 560, 540 + 220 * g, 720], 30, fill=GUM)
    text_c(d, (540, 640), "GUM", font(int(80 * g) + 1), DARK)
    if t > 1.0:
        tag(d, 900, "chew it out", th["accent"], pop(prog(t, 1.0, 0.4)), 60)


SCENES = [
    dict(say="A song stuck on repeat in your head? That's called an earworm.", draw=s1),
    dict(say="Researchers at the University of Reading played students a catchy pop song.", draw=s2),
    dict(say="Then they asked them to press a key every time the tune popped back into their head.", draw=s3),
    dict(say="Students chewing gum pressed less often.", draw=s4),
    dict(say="Chewing seems to block the silent singing in your head.", draw=s5),
    dict(say="Song on loop? Try a stick of gum.", draw=s6),
]

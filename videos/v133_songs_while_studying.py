import math
from engine import font, text_c, ease, pop, prog

SERIES = "study"
TITLE = "Songs while studying: help or distraction?"
WHITE, DARK = (255, 255, 255), (20, 30, 40)
RED, GREEN, YEL = (255, 105, 105), (110, 220, 130), (255, 205, 80)
CARD = (255, 255, 255, 40)


def note(d, x, y, s, col):
    d.ellipse([x - 26 * s, y - 18 * s, x + 26 * s, y + 18 * s], fill=col)
    d.line([(x + 22 * s, y), (x + 22 * s, y - 110 * s)], fill=col, width=int(9 * s))
    d.line([(x + 22 * s, y - 110 * s), (x + 62 * s, y - 80 * s)], fill=col, width=int(12 * s))


def book(d, cx, cy, s=1.0):
    for sg in (-1, 1):
        pts = [(cx, cy - 90 * s), (cx + sg * 230 * s, cy - 130 * s), (cx + sg * 230 * s, cy + 110 * s), (cx, cy + 150 * s)]
        d.polygon(pts, fill=(250, 246, 235))
        for i in range(4):
            y = cy - 60 * s + i * 45 * s
            d.line([(cx + sg * 30 * s, y), (cx + sg * 200 * s, y - 28 * s)], fill=(150, 160, 180), width=int(8 * s))
    d.line([(cx, cy - 90 * s), (cx, cy + 150 * s)], fill=(190, 190, 200), width=int(6 * s))


def headphones(d, cx, cy, r, col):
    d.arc([cx - r, cy - r, cx + r, cy + r], 180, 360, fill=col, width=26)
    for sg in (-1, 1):
        x = cx + sg * (r - 12)
        d.rounded_rectangle([x - 42, cy - 30, x + 42, cy + 120], 34, fill=col)


def s1(img, d, t, T, th):
    text_c(d, (540, 340), "Songs while studying?", font(66), WHITE)
    headphones(d, 540, 700, 230, th["accent"])
    book(d, 540, 900, 1.0)
    for i in range(4):
        x = 200 + i * 225
        note(d, x, 540 + 30 * math.sin(t * 3 + i * 1.7) - (40 if i in (1, 2) else 0), 0.8, YEL)


def s2(img, d, t, T, th):
    text_c(d, (540, 340), "A 2014 study", font(70), WHITE)
    text_c(d, (540, 425), "reading with…", font(50, "semi"), th["soft"])
    for i, (lab, col) in enumerate((("silence", GREEN), ("music, no words", YEL), ("songs with words", RED))):
        g = pop(prog(t, 0.4 + 0.5 * i, 0.5))
        y = 570 + i * 200
        d.rounded_rectangle([540 - 400 * g, y - 75, 540 + 400 * g, y + 75], 36, fill=CARD)
        d.ellipse([190, y - 34, 258, y + 34], fill=col)
        if t > 0.4 + 0.5 * i:
            d.text((300, y), lab, font=font(60), fill=WHITE, anchor="lm")


def s3(img, d, t, T, th):
    text_c(d, (540, 340), "Songs with words", font(70), WHITE)
    g = pop(prog(t, 0.4, 0.5))
    text_c(d, (540, 450), "scored lower than silence", font(int(58 * g) + 1), RED)
    note(d, 420, 760, 2.0, RED)
    k = ease(prog(t, 0.4, 0.9))
    d.line([(740, 590), (740, 590 + 220 * k)], fill=RED, width=26)
    yy = 590 + 220 * k
    d.polygon([(680, yy), (800, yy), (740, yy + 80)], fill=RED)
    if t > 1.6:
        g2 = pop(prog(t, 1.6, 0.5))
        text_c(d, (540, 1060), "even songs they liked", font(int(60 * g2) + 1), YEL)


def s4(img, d, t, T, th):
    text_c(d, (540, 340), "Music without words", font(66), WHITE)
    for x, lab, col in ((300, "no words", YEL), (780, "silence", GREEN)):
        d.rounded_rectangle([x - 180, 520, x + 180, 880], 36, fill=CARD)
        text_c(d, (x, 950), lab, font(54), col)
    note(d, 290, 750, 1.6, YEL)
    d.arc([700, 620, 860, 780], 0, 360, fill=GREEN, width=12)
    for x in (755, 805):
        d.ellipse([x - 9, 670, x + 9, 688], fill=GREEN)
    d.line([(745, 735), (815, 735)], fill=GREEN, width=10)
    g = pop(prog(t, 0.7, 0.5))
    text_c(d, (540, 700), "≈", font(int(130 * g) + 1, "sym"), WHITE)
    text_c(d, (540, 1090), "no clear difference", font(60), th["accent"])


def s5(img, d, t, T, th):
    text_c(d, (540, 340), "Words vs words", font(70), WHITE)
    k = ease(prog(t, 0.2, 1.2))
    cx, cy = 540, 760
    d.ellipse([cx - 190, cy - 160, cx + 190, cy + 160], fill=(245, 170, 180))
    for a, b, c, e in ((-120, -90, 0, 20), (0, -100, 120, 10), (-100, 0, 30, 110), (20, 10, 140, 110)):
        d.arc([cx + a, cy + b, cx + c, cy + e], 20, 250, fill=(205, 110, 130), width=12)
    x1, x2 = 60 + 120 * k, 1020 - 120 * k
    d.rounded_rectangle([x1 - 20, 500, x1 + 330, 600], 30, fill=th["accent"])
    text_c(d, (x1 + 155, 550), "book words", font(48), DARK)
    d.rounded_rectangle([x2 - 330, 930, x2 + 20, 1030], 30, fill=RED)
    text_c(d, (x2 - 155, 980), "song words", font(48), DARK)
    if t > 1.2:
        g = pop(prog(t, 1.2, 0.4))
        text_c(d, (540, 760), "?!", font(int(150 * g) + 1), WHITE, stroke_width=8, stroke_fill=DARK)


def s6(img, d, t, T, th):
    for i, (a, b, col) in enumerate((("Reading?", "silence or no-words music", GREEN), ("Break?", "sing your heart out!", YEL))):
        g = pop(prog(t, 0.2 + 1.2 * i, 0.5))
        y = 500 + i * 350
        if t > 0.2 + 1.2 * i:
            d.rounded_rectangle([540 - 450 * g, y - 130, 540 + 450 * g, y + 130], 40, fill=CARD)
            text_c(d, (540, y - 50), a, font(int(76 * g) + 1), col)
            text_c(d, (540, y + 55), b, font(int(54 * g) + 1), WHITE)
    text_c(d, (540, 1100), "♪  ♫", font(90, "sym"), th["accent"])


SCENES = [
    dict(say="Your favourite song helps you study. Or does it?", draw=s1),
    dict(say="In a twenty fourteen study, students read passages in silence, with instrumental music, or with songs.",
         show="In a 2014 study, students read passages in silence, with instrumental music, or with songs.", draw=s2),
    dict(say="With songs, they scored lower than in silence. Even songs they liked!", draw=s3),
    dict(say="Music without words did about as well as silence.", draw=s4),
    dict(say="One likely reason: the song's words compete with your book's words.", draw=s5),
    dict(say="So when you read, skip the lyrics. Save the singing for your break.", draw=s6),
]

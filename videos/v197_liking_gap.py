import math
from engine import font, text_c, ease, pop, prog

SERIES = "teen"
TITLE = "Think they didn't like you? The liking gap"
WHITE, DARK = (255, 255, 255), (25, 30, 45)
SKIN, SKIN2, BLUE, GREEN, GREY = (240, 200, 160), (200, 150, 110), (110, 200, 255), (120, 220, 130), (150, 150, 175)
# Boothby, Cooney, Sandstrom & Clark (2018), Psychological Science: on average people liked their
# conversation partner more than they thought the partner liked them. Bars below are illustrative, not data.


def kid(d, x, y, shirt, skin, s=1.0, smile=True, worry=False):
    d.ellipse([x - 70 * s, y - 210 * s, x + 70 * s, y - 70 * s], fill=skin)
    d.pieslice([x - 72 * s, y - 214 * s, x + 72 * s, y - 120 * s], 180, 360, fill=(40, 30, 30))
    for ex in (-26, 26):
        d.ellipse([x + (ex - 8) * s, y - 145 * s, x + (ex + 8) * s, y - 129 * s], fill=DARK)
    if smile:
        d.arc([x - 30 * s, y - 135 * s, x + 30 * s, y - 95 * s], 20, 160, fill=DARK, width=max(1, int(6 * s)))
    if worry:
        d.arc([x - 25 * s, y - 108 * s, x + 25 * s, y - 85 * s], 200, 340, fill=DARK, width=max(1, int(6 * s)))
    d.rounded_rectangle([x - 95 * s, y - 60 * s, x + 95 * s, y + 160 * s], int(45 * s), fill=shirt)


def bubble(d, x, y, w, h, col=WHITE):
    d.rounded_rectangle([x - w / 2, y - h / 2, x + w / 2, y + h / 2], 30, fill=col)


def tag(d, y, s, col, g=1.0, size=50):
    f = font(int(size * g) + 1)
    tw = d.textlength(s, font=f)
    d.rounded_rectangle([540 - tw / 2 - 40, y - 50, 540 + tw / 2 + 40, y + 50], 40, fill=col)
    text_c(d, (540, y), s, f, DARK)


def s1(img, d, t, T, th):
    kid(d, 320, 760, BLUE, SKIN, 1.0, smile=False, worry=True)
    kid(d, 760, 760, GREEN, SKIN2, 1.0)
    if t > 0.6:
        g = pop(prog(t, 0.6, 0.4))
        d.ellipse([200, 330, 460, 500], fill=WHITE)
        d.ellipse([290, 520, 320, 550], fill=WHITE)
        text_c(d, (330, 415), "Was I weird?", font(int(36 * g) + 1, "semi"), DARK)
    if t > 1.5:
        tag(d, 1060, "first chat with someone new", th["accent"], pop(prog(t, 1.5, 0.4)), 44)


def s2(img, d, t, T, th):
    kid(d, 320, 760, BLUE, SKIN, 0.9)
    kid(d, 760, 760, GREEN, SKIN2, 0.9)
    k = prog(t, 0.2, 2.2)
    for i in range(3):
        if k > i * 0.3:
            x = 430 + i * 110 if i % 2 == 0 else 650 - (i - 1) * 110
            bubble(d, 540, 420 + i * 95, 260, 70, WHITE if i % 2 == 0 else th["soft"])
            for j in range(3):
                d.ellipse([500 + j * 40 - 9, 411 + i * 95, 500 + j * 40 + 9, 429 + i * 95], fill=GREY)
    text_c(d, (540, 1060), "5 minutes", font(60), th["accent"])


def bar(d, y, label, val, col, k, th):
    text_c(d, (540, y - 60), label, font(44, "semi"), WHITE)
    d.rounded_rectangle([160, y - 25, 920, y + 25], 25, fill=(110, 60, 110))
    w = 760 * val * k
    if w > 30:
        d.rounded_rectangle([160, y - 25, 160 + w, y + 25], 25, fill=col)


def s3(img, d, t, T, th):
    text_c(d, (540, 330), "After the chat", font(56), WHITE)
    bar(d, 520, "How much I liked them", 0.85, th["accent"], ease(prog(t, 0.2, 1.0)), th)
    bar(d, 720, "How much I think they liked me", 0.6, GREY, ease(prog(t, 1.0, 1.0)), th)
    if t > 1.8:
        text_c(d, (540, 870), "on average, in the study", font(42, "semi"), th["soft"])
        text_c(d, (540, 1150), "bars are an illustration, not data", font(30, "reg"), th["soft"])


def s4(img, d, t, T, th):
    tag(d, 380, "the liking gap", th["accent"], pop(prog(t, 0.1, 0.4)), 64)
    bar(d, 600, "liked them", 0.85, th["accent"], 1.0, th)
    bar(d, 780, "think they liked me", 0.6, GREY, 1.0, th)
    if t > 0.8:
        k = ease(prog(t, 0.8, 0.5))
        x0, x1 = 160 + 760 * 0.6, 160 + 760 * 0.85
        d.rectangle([x0, 830, x0 + (x1 - x0) * k, 838], fill=WHITE)
        d.line([(x0, 815), (x0, 850)], fill=WHITE, width=5)
        if k >= 1:
            d.line([(x1, 815), (x1, 850)], fill=WHITE, width=5)
            text_c(d, ((x0 + x1) / 2, 895), "gap", font(44), WHITE)


def s5(img, d, t, T, th):
    kid(d, 320, 800, BLUE, SKIN, 0.9, smile=False, worry=True)
    kid(d, 760, 800, GREEN, SKIN2, 0.9)
    # self-focus cloud
    d.ellipse([170, 380, 470, 560], fill=WHITE)
    for i, s in enumerate(("my voice…", "my joke…")):
        text_c(d, (320, 440 + i * 60), s, font(36, "semi"), DARK)
    if t > 0.8:
        g = pop(prog(t, 0.8, 0.4))
        for i, (ox, oy) in enumerate(((-90, -230), (0, -280), (90, -230))):
            cx, cy = 760 + ox, 800 + oy
            r = 26 * g
            d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=th["accent"])
        text_c(d, (760, 420), "smiles, interest", font(36, "semi"), th["soft"])
    if t > 1.4:
        tag(d, 1100, "missed signals", th["accent"], pop(prog(t, 1.4, 0.4)), 50)


def s6(img, d, t, T, th):
    kid(d, 540, 820, BLUE, SKIN, 1.1)
    if t > 0.5:
        tag(d, 420, "you probably did fine", th["accent"], pop(prog(t, 0.5, 0.4)), 54)


SCENES = [
    dict(say="Talked to someone new, and now you think it went badly?", draw=s1),
    dict(say="In one study, pairs of strangers chatted for five minutes.", draw=s2),
    dict(say="Afterwards, people liked their partner more than they guessed their partner liked them.", draw=s3),
    dict(say="Researchers call this the liking gap.", draw=s4),
    dict(say="We're so busy judging ourselves, we miss their smiles and interest.", draw=s5),
    dict(say="So after an awkward first chat, go easy on yourself. You probably did better than you think.",
         draw=s6),
]

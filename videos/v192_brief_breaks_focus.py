from engine import font, text_c, ease, pop, prog

SERIES = "study"
TITLE = "Focus fading in a long study session? Take a tiny break"
WHITE, DARK = (255, 255, 255), (25, 30, 45)
RED, GREEN, GREY = (240, 100, 100), (120, 220, 140), (130, 140, 165)


def tag(d, y, s, col, g=1.0, size=50):
    f = font(int(size * g) + 1)
    tw = d.textlength(s, font=f)
    d.rounded_rectangle([540 - tw / 2 - 40, y - 50, 540 + tw / 2 + 40, y + 50], 40, fill=col)
    text_c(d, (540, y), s, f, DARK)


def screen(d, x0=240, y0=360, x1=840, y1=780):
    d.rounded_rectangle([x0, y0, x1, y1], 30, fill=(30, 35, 55), outline=WHITE, width=8)
    d.rectangle([(x0 + x1) / 2 - 40, y1, (x0 + x1) / 2 + 40, y1 + 60], fill=WHITE)
    d.rounded_rectangle([(x0 + x1) / 2 - 140, y1 + 55, (x0 + x1) / 2 + 140, y1 + 80], 10, fill=WHITE)


def clock(d, cx, cy, r, frac, th):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=WHITE)
    if frac > 0:
        d.pieslice([cx - r + 10, cy - r + 10, cx + r - 10, cy + r - 10], -90, -90 + 360 * frac, fill=th["accent"])
    d.ellipse([cx - 12, cy - 12, cx + 12, cy + 12], fill=DARK)


def focus_bar(d, y, val, col, label):
    d.text((150, y), label, font=font(40, "semi"), fill=WHITE, anchor="lm")
    x0, x1 = 290, 790
    d.rounded_rectangle([x0, y - 32, x1, y + 32], 20, fill=(255, 255, 255, 50))
    w = (x1 - x0) * val
    if w > 40:
        d.rounded_rectangle([x0, y - 32, x0 + w, y + 32], 20, fill=col)


def s1(img, d, t, T, th):
    # a book with a focus meter that slowly drains
    d.polygon([(220, 520), (540, 470), (540, 820), (220, 870)], fill=WHITE)
    d.polygon([(860, 520), (540, 470), (540, 820), (860, 870)], fill=(225, 230, 245))
    for i in range(6):
        d.line([(260, 560 + 45 * i), (500, 522 + 45 * i)], fill=GREY, width=6)
        d.line([(580, 522 + 45 * i), (820, 560 + 45 * i)], fill=GREY, width=6)
    k = ease(prog(t, 0.3, 2.2))
    text_c(d, (540, 360), "focus", font(52), WHITE)
    focus_bar(d, 980, 1 - 0.7 * k, GREEN if k < 0.5 else RED, "")


def s2(img, d, t, T, th):
    screen(d)
    # same dull shape flashing on screen
    if int(t * 3) % 2 == 0:
        d.rectangle([500, 530, 580, 610], fill=th["accent"])
    text_c(d, (540, 330), "84 people · one boring task", font(46, "semi"), WHITE)
    if t > 0.8:
        g = pop(prog(t, 0.8, 0.4))
        clock(d, 540, 1030, 110 * g + 1, ease(prog(t, 0.8, 1.6)) * 50 / 60, th)
        text_c(d, (800, 1030), "≈ 50 min", font(int(50 * g) + 1, "sym"), WHITE)


def s3(img, d, t, T, th):
    text_c(d, (540, 340), "Performance over time", font(50), WHITE)
    d.line([(180, 450), (180, 950), (920, 950)], fill=WHITE, width=6)
    k = ease(prog(t, 0.2, 1.5))
    pts = [(180 + 740 * i / 20, 500 + 380 * (i / 20) ** 1.3) for i in range(int(20 * k) + 1)]
    if len(pts) > 1:
        d.line(pts, fill=RED, width=12)
    text_c(d, (550, 1010), "time →", font(42, "sym"), th["soft"])
    if t > 1.6:
        tag(d, 1120, "most got worse", RED, pop(prog(t, 1.6, 0.4)), 50)


def s4(img, d, t, T, th):
    screen(d)
    text_c(d, (540, 300), "One group:", font(52), WHITE)
    for i, start in enumerate((0.6, 1.6)):
        if t > start:
            g = pop(prog(t, start, 0.4))
            x = 380 + 320 * i
            d.rounded_rectangle([x - 130, 470, x + 130, 670], 26, fill=WHITE)
            text_c(d, (x, 545), "4 7 2 9", font(int(54 * g) + 1), th["bg1"])
            text_c(d, (x, 625), "switch!", font(int(36 * g) + 1, "semi"), DARK)
    if t > 1.0:
        tag(d, 1060, "a tiny switch, just twice", th["accent"], pop(prog(t, 1.0, 0.4)), 48)


def s5(img, d, t, T, th):
    text_c(d, (540, 340), "Performance over time", font(50), WHITE)
    d.line([(180, 450), (180, 950), (920, 950)], fill=WHITE, width=6)
    pts = [(180 + 740 * i / 20, 500 + 380 * (i / 20) ** 1.3) for i in range(21)]
    d.line(pts, fill=RED + (120,), width=8)
    k = ease(prog(t, 0.2, 1.3))
    d.line([(180, 520), (180 + 740 * k, 520)], fill=GREEN, width=14)
    for fx in (0.33, 0.66):
        if k > fx:
            d.ellipse([180 + 740 * fx - 16, 504, 180 + 740 * fx + 16, 536], fill=WHITE)
    d.text((900, 590), "break group", font=font(36, "semi"), fill=GREEN, anchor="rm")
    d.text((700, 880), "no breaks", font=font(36, "semi"), fill=RED, anchor="rm")
    if t > 1.5:
        tag(d, 1100, "no drop at all", GREEN, pop(prog(t, 1.5, 0.4)), 52)


def s6(img, d, t, T, th):
    # a brain with a fading goal note, then a refresh
    d.ellipse([290, 380, 790, 800], fill=(245, 170, 190))
    for i in range(4):
        d.arc([330 + i * 100, 430, 450 + i * 100, 560], 200, 340, fill=(215, 130, 155), width=10)
        d.arc([330 + i * 100, 600, 450 + i * 100, 730], 20, 160, fill=(215, 130, 155), width=10)
    fade = 1 - ease(prog(t, 0.3, 1.0))
    if t > 1.6:
        fade = ease(prog(t, 1.6, 0.4))
    a = int(60 + 195 * fade)
    d.rounded_rectangle([370, 530, 710, 650], 24, fill=(255, 255, 255, a))
    text_c(d, (540, 590), "GOAL", font(56), th["bg1"] + (a,))
    text_c(d, (540, 900), "seen nonstop → faded", font(44, "sym") if t < 1.6 else font(44, "sym"),
           th["soft"] if t < 1.6 else WHITE)
    if t > 1.6:
        tag(d, 1060, "a short switch refreshes it", th["accent"], pop(prog(t, 1.6, 0.4)), 46)


def s7(img, d, t, T, th):
    # study blocks with small breaks between them
    blocks = [(170, 410, WHITE, "study"), (430, 520, th["accent"], "tiny break"), (530, 770, WHITE, "study"),
              (790, 900, th["accent"], "")]
    k = ease(prog(t, 0.2, 1.2))
    for i, (x0, x1, col, lab) in enumerate(blocks):
        if k * 4 > i:
            d.rounded_rectangle([x0, 560, x1, 720], 24, fill=col)
    text_c(d, (290, 640), "study", font(44), DARK)
    text_c(d, (650, 640), "study", font(44), DARK)
    text_c(d, (475, 800), "break", font(36, "semi"), th["accent"])
    text_c(d, (845, 800), "break", font(36, "semi"), th["accent"])
    if t > 1.2:
        tag(d, 1060, "Plan tiny breaks", th["accent"], pop(prog(t, 1.2, 0.4)), 56)


SCENES = [
    dict(say="Studying the same thing for an hour? Your focus quietly slips.", draw=s1),
    dict(say="In one study, eighty-four people did a boring computer task for about fifty minutes.",
         show="In one study, 84 people did a boring computer task for about 50 minutes.", draw=s2),
    dict(say="Most of them got worse over time.", draw=s3),
    dict(say="But one group briefly switched to a tiny second task, just twice.", draw=s4),
    dict(say="Their performance didn't drop at all.", draw=s5),
    dict(say="The brain stops noticing a goal it sees nonstop. A short switch refreshes it.", draw=s6),
    dict(say="Long study session? Plan tiny breaks.", draw=s7),
]

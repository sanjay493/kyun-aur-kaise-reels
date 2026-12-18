from engine import font, text_c, ease, pop, prog

SERIES = "study"
TITLE = "Read it aloud to remember it"
WHITE, DARK = (255, 255, 255), (25, 30, 45)
GOOD, GREY = (120, 225, 150), (120, 130, 170)
BOOK = (250, 245, 230)


def book(d, cx, cy, s=1.0):
    d.polygon([(cx - 220 * s, cy - 120 * s), (cx, cy - 90 * s), (cx, cy + 140 * s), (cx - 220 * s, cy + 110 * s)],
              fill=BOOK, outline=(200, 190, 160))
    d.polygon([(cx + 220 * s, cy - 120 * s), (cx, cy - 90 * s), (cx, cy + 140 * s), (cx + 220 * s, cy + 110 * s)],
              fill=BOOK, outline=(200, 190, 160))
    for i in range(5):
        y = cy - 60 * s + i * 38 * s
        d.line([(cx - 190 * s, y), (cx - 30 * s, y + 6 * s)], fill=(170, 170, 190), width=int(5 * s))
        d.line([(cx + 30 * s, y + 6 * s), (cx + 190 * s, y)], fill=(170, 170, 190), width=int(5 * s))


def waves(d, cx, cy, k, col):
    for i in range(3):
        r = 40 + i * 45
        if k * 3 > i:
            d.arc([cx - r, cy - r, cx + r, cy + r], -45, 45, fill=col, width=8)


def s1(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.5))
    book(d, 540, 520, g + 0.01)
    if t > 0.8:
        g2 = pop(prog(t, 0.8, 0.5))
        d.rounded_rectangle([100, 760, 490, 900], 36, fill=(255, 255, 255, 50), outline=GREY, width=6)
        text_c(d, (295, 830), "silent", font(int(56 * g2) + 1), WHITE)
        text_c(d, (540, 830), "or", font(int(46 * g2) + 1, "semi"), th["soft"])
        d.rounded_rectangle([590, 760, 980, 900], 36, fill=th["accent"])
        text_c(d, (785, 830), "out loud", font(int(56 * g2) + 1), DARK)
    if t > 1.8:
        g3 = pop(prog(t, 1.8, 0.5))
        text_c(d, (540, 1020), "which sticks?", font(int(64 * g3) + 1), th["accent"])


def s2(img, d, t, T, th):
    text_c(d, (540, 330), "Univ. of Waterloo, Canada", font(48, "semi"), th["soft"])
    text_c(d, (540, 420), "4 ways to study words", font(60), WHITE)
    labels = ["Read silently", "Hear someone else", "Hear your own recording", "Read aloud yourself"]
    for i, lab in enumerate(labels):
        g = pop(prog(t, 0.4 + 0.35 * i, 0.5))
        y = 560 + i * 145
        d.rounded_rectangle([130, y - 55, 950, y + 55], 30, fill=(255, 255, 255, 45))
        text_c(d, (540, y), lab, font(int(50 * g) + 1, "semi"), WHITE)


def s3(img, d, t, T, th):
    labels = ["Read silently", "Hear someone else", "Hear your own recording", "Read aloud yourself"]
    k = ease(prog(t, 0.6, 0.6))
    for i, lab in enumerate(labels):
        y = 400 + i * 145
        win = i == 3
        fill = th["accent"] if (win and k > 0.5) else (255, 255, 255, 45)
        d.rounded_rectangle([130, y - 55, 950, y + 55], 30, fill=fill)
        text_c(d, (540, y), lab, font(52 if win else 46, "semi"), DARK if (win and k > 0.5) else th["soft"])
    if k > 0.5:
        text_c(d, (895, 835), "★", font(64, "sym"), DARK)
    if t > 1.4:
        g = pop(prog(t, 1.4, 0.5))
        d.rounded_rectangle([170, 960, 910, 1100], 36, fill=WHITE)
        text_c(d, (540, 1030), "the production effect", font(int(52 * g) + 1, "semi"), DARK)


def s4(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.5))
    # a row of grey lines with one bright line that "stands out"
    for i in range(6):
        y = 400 + i * 95
        loud = i == 3
        col = th["accent"] if loud else GREY
        w = 760 if loud else 640
        d.rounded_rectangle([480 - w / 2, y - 22, 480 + w / 2, y + 22], 22, fill=col)
    waves(d, 890, 685, ease(prog(t, 0.3, 1.0)), th["accent"])
    if t > 1.0:
        g2 = pop(prog(t, 1.0, 0.5))
        text_c(d, (540, 1050), "said aloud = stands out", font(int(58 * g2) + 1), WHITE)


def s5(img, d, t, T, th):
    text_c(d, (540, 340), "Works best when...", font(62), WHITE)
    g = pop(prog(t, 0.2, 0.5))
    for i in range(6):
        y = 470 + i * 90
        key = i in (1, 4)
        col = th["accent"] if key else GREY
        d.rounded_rectangle([170, y - 20, 830, y + 20], 20, fill=col)
        if key:
            waves(d, 870, y, 1.0 * g, th["accent"])
    if t > 1.0:
        g2 = pop(prog(t, 1.0, 0.5))
        text_c(d, (540, 1060), "aloud for KEY lines only", font(int(56 * g2) + 1), GOOD)


def s6(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.5))
    d.rounded_rectangle([120, 440, 960, 680], 40, fill=th["accent"])
    text_c(d, (540, 520), "Say the key points", font(int(64 * g) + 1), DARK)
    text_c(d, (540, 605), "out loud", font(int(64 * g) + 1), DARK)
    if t > 0.8:
        g2 = pop(prog(t, 0.8, 0.5))
        text_c(d, (540, 820), "your voice makes", font(int(56 * g2) + 1, "semi"), WHITE)
        text_c(d, (540, 900), "them stick", font(int(56 * g2) + 1, "semi"), WHITE)


SCENES = [
    dict(say="Reading your notes silently? Saying them aloud may help you remember more.", draw=s1),
    dict(say="Researchers tested four ways to study words: reading silently, hearing someone else, "
             "hearing your own recording, and reading aloud.", draw=s2),
    dict(say="Reading aloud to yourself won. It's called the production effect.", draw=s3),
    dict(say="Saying a word makes it stand out.", draw=s4),
    dict(say="So use it for key lines, not every line.", draw=s5),
    dict(say="Say the key points out loud. Your voice makes them stick.", draw=s6),
]

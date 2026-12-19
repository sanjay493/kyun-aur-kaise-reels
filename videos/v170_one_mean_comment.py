import math
from engine import font, text_c, ease, pop, prog

SERIES = "teen"
TITLE = "Ten kind comments, one mean one: which one sticks?"
WHITE, DARK = (255, 255, 255), (25, 30, 45)
KIND, MEAN = (130, 220, 150), (240, 90, 90)
NICE = ["Great job!", "Love this 😊", "So well done", "Nice!", "You're good at this",
        "Proud of you", "Superb", "Amazing work", "Keep going!", "Brilliant"]
NICE = [n.replace(" 😊", "") for n in NICE]  # keep fonts simple
BAD = "This is boring"


def chip(d, cx, cy, txt, col, f, alpha=255):
    w = d.textlength(txt, font=f) / 2 + 30
    d.rounded_rectangle([cx - w, cy - 38, cx + w, cy + 38], 30, fill=(*col, alpha))
    text_c(d, (cx, cy), txt, f, DARK)


POS = [(300, 360), (760, 360), (300, 480), (760, 480), (300, 600), (760, 600), (300, 720), (760, 720),
       (300, 840), (760, 840)]


def s1(img, d, t, T, th):
    f = font(36, "semi")
    for i, (txt, (x, y)) in enumerate(zip(NICE, POS)):
        if t > 0.1 * i:
            chip(d, x, y, txt, KIND, f)
    if t > 1.2:
        g = pop(prog(t, 1.2, 0.5))
        chip(d, 540, 990, BAD, MEAN, font(int(44 * g) + 1, "semi"))
    if t > 1.8:
        text_c(d, (540, 1120), "which one stays at night?", font(44, "semi"), th["soft"])


def s2(img, d, t, T, th):
    f = font(36, "semi")
    k = ease(prog(t, 0.1, 1.2))
    for txt, (x, y) in zip(NICE, POS):
        chip(d, x, y, txt, KIND, f, int(255 * (1 - 0.75 * k)))
    s = 44 + 30 * k
    chip(d, 540, 990, BAD, MEAN, font(int(s), "semi"))
    if t > 1.2:
        g = pop(prog(t, 1.2, 0.5))
        d.rounded_rectangle([160, 1080, 920, 1180], 40, fill=th["accent"])
        text_c(d, (540, 1130), "negativity bias", font(int(60 * g) + 1), DARK)


def scale(d, tilt, cx=540, cy=640):
    # balance: left pan = bad (heavier), right pan = good
    d.polygon([(cx - 40, cy + 380), (cx + 40, cy + 380), (cx, cy + 40)], fill=(200, 200, 220))
    dx, dy = 300 * math.cos(tilt), 300 * math.sin(tilt)
    a, b = (cx - dx, cy + dy), (cx + dx, cy - dy)
    d.line([a, b], fill=WHITE, width=12)
    for (x, y), col, lab in ((a, MEAN, "bad"), (b, KIND, "good")):
        d.line([(x, y), (x - 70, y + 120)], fill=WHITE, width=4)
        d.line([(x, y), (x + 70, y + 120)], fill=WHITE, width=4)
        d.chord([x - 110, y + 60, x + 110, y + 180], 0, 180, fill=col)
        text_c(d, (x, y + 210), lab, font(44, "semi"), WHITE)


def s3(img, d, t, T, th):
    k = ease(prog(t, 0.3, 1.2))
    scale(d, -0.35 * k)
    text_c(d, (540, 340), "Feedback · events · moods", font(46, "sym"), th["soft"])
    if t > 1.4:
        g = pop(prog(t, 1.4, 0.5))
        text_c(d, (540, 450), "bad weighs more", font(int(58 * g) + 1), WHITE)


def s4(img, d, t, T, th):
    # ancestor spotting danger
    d.rounded_rectangle([140, 380, 940, 1000], 40, fill=(40, 90, 60))
    for x in (230, 380, 700, 860):
        d.polygon([(x - 50, 1000), (x + 50, 1000), (x, 800)], fill=(30, 70, 45))
    k = pop(prog(t, 0.4, 0.5))
    for ex in (500, 580):
        d.ellipse([ex - 22 * k, 860 - 14 * k, ex + 22 * k, 860 + 14 * k], fill=(255, 220, 60))
        d.ellipse([ex - 6 * k, 860 - 12 * k, ex + 6 * k, 860 + 12 * k], fill=DARK)
    if t > 1.0:
        g = pop(prog(t, 1.0, 0.5))
        text_c(d, (540, 520), "spot danger fast", font(int(64 * g) + 1), WHITE)
    text_c(d, (540, 1080), "a possible reason", font(40, "semi"), th["soft"])


def s5(img, d, t, T, th):
    g = pop(prog(t, 0.2, 0.5))
    d.rounded_rectangle([160, 420, 920, 600], 50, fill=WHITE)
    text_c(d, (540, 510), "louder ≠ truer", font(int(80 * g) + 1, "sym"), DARK)
    if t > 1.0:
        f = font(32, "semi")
        for i in range(10):
            x = 210 + (i % 5) * 165
            y = 760 + (i // 5) * 100
            d.rounded_rectangle([x - 70, y - 35, x + 70, y + 35], 28, fill=KIND)
        d.rounded_rectangle([470, 960, 610, 1030], 28, fill=MEAN)
        text_c(d, (540, 1100), "1 out of 11", font(48, "semi"), th["soft"])


def s6(img, d, t, T, th):
    f = font(36, "semi")
    for i, (txt, (x, y)) in enumerate(zip(NICE[:6], POS[:6])):
        k = pop(prog(t, 0.15 * i, 0.5))
        chip(d, x, y + 40, txt, KIND, font(int(36 * (0.6 + 0.4 * k)) + 1, "semi"))
    if t > 1.2:
        g = pop(prog(t, 1.2, 0.5))
        d.rounded_rectangle([160, 900, 920, 1040], 50, fill=th["accent"])
        text_c(d, (540, 970), "let the kind ones count", font(int(52 * g) + 1), DARK)


SCENES = [
    dict(say="Ten kind comments, one mean one. Which one replays in your head at night?", draw=s1),
    dict(say="Usually the mean one. It's called negativity bias.", draw=s2),
    dict(say="A big research review found bad feedback, bad events and bad moods affect us more than good ones.",
         draw=s3),
    dict(say="One idea: noticing danger fast helped our ancestors survive.", draw=s4),
    dict(say="But louder isn't truer. One comment isn't the whole picture.", draw=s5),
    dict(say="Read the kind ones again, slowly. Let them count too.", draw=s6),
]

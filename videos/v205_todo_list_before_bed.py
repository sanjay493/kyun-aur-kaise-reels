import math
from engine import font, text_c, ease, pop, prog

SERIES = "study"
TITLE = "Can't sleep thinking about tomorrow? Write a to-do list"
WHITE, DARK = (255, 255, 255), (25, 30, 45)
PAPER, LINE, BED, PILLOW, MOON, TICK = (250, 248, 238), (200, 210, 230), (120, 90, 170), (235, 235, 245), (250, 230, 150), (110, 210, 120)


def tag(d, y, s, col, g=1.0, size=50):
    f = font(int(size * g) + 1)
    tw = d.textlength(s, font=f)
    d.rounded_rectangle([540 - tw / 2 - 40, y - 50, 540 + tw / 2 + 40, y + 50], 40, fill=col)
    text_c(d, (540, y), s, f, DARK)


def bed(d, cx, cy, eyes_open=True):
    d.rounded_rectangle([cx - 300, cy, cx + 300, cy + 120], 30, fill=BED)
    d.rounded_rectangle([cx - 290, cy - 60, cx - 130, cy + 10], 30, fill=PILLOW)
    d.ellipse([cx - 250, cy - 120, cx - 140, cy - 10], fill=(240, 190, 150))
    if eyes_open:
        for ex in (-215, -175):
            d.ellipse([cx + ex - 9, cy - 80, cx + ex + 9, cy - 62], fill=DARK)
    else:
        for ex in (-215, -175):
            d.arc([cx + ex - 12, cy - 82, cx + ex + 12, cy - 62], 0, 180, fill=DARK, width=5)
    d.rounded_rectangle([cx - 140, cy - 40, cx + 300, cy + 30], 30, fill=(160, 130, 210))


def note(d, x0, y0, w, items, n, title, th, ticks=False):
    d.rounded_rectangle([x0, y0, x0 + w, y0 + 110 + 80 * len(items)], 24, fill=PAPER)
    text_c(d, (x0 + w / 2, y0 + 55), title, font(42), th["bg1"])
    for i, s in enumerate(items[:n]):
        y = y0 + 140 + i * 80
        d.line([(x0 + 30, y + 30), (x0 + w - 30, y + 30)], fill=LINE, width=3)
        if ticks:
            d.line([(x0 + 40, y), (x0 + 55, y + 15), (x0 + 80, y - 15)], fill=TICK, width=7)
        else:
            d.rectangle([x0 + 40, y - 15, x0 + 70, y + 15], outline=th["bg1"], width=4)
        d.text((x0 + 95, y), s, font=font(36, "semi"), fill=DARK, anchor="lm")


def s1(img, d, t, T, th):
    d.ellipse([820, 300, 920, 400], fill=MOON)
    bed(d, 540, 900, True)
    thoughts = ["maths test!", "project?", "bag packed?"]
    for i, s in enumerate(thoughts):
        if t > 0.4 + i * 0.5:
            g = pop(prog(t, 0.4 + i * 0.5, 0.4))
            x, y = 360 + i * 170, 700 - i * 130
            f = font(int(40 * g) + 1, "semi")
            tw = d.textlength(s, font=f)
            d.rounded_rectangle([x - tw / 2 - 25, y - 40, x + tw / 2 + 25, y + 40], 40, fill=WHITE)
            text_c(d, (x, y), s, f, DARK)


def s2(img, d, t, T, th):
    text_c(d, (540, 340), "sleep lab study", font(56), WHITE)
    g = pop(prog(t, 0.3, 0.5))
    text_c(d, (540, 560), "57", font(int(170 * g) + 1), th["accent"])
    text_c(d, (540, 700), "young adults", font(48, "semi"), WHITE)
    if t > 1.2:
        tag(d, 920, "5 minutes of writing", th["accent"], pop(prog(t, 1.2, 0.4)), 48)


def s3(img, d, t, T, th):
    note(d, 70, 380, 450, ["revise ch. 4", "buy chart", "call Riya"], int(ease(prog(t, 0.3, 1.2)) * 3) + (1 if t > 1.5 else 0),
         "To-do", th)
    if t > 1.0:
        note(d, 560, 380, 450, ["homework", "football", "read"], int(ease(prog(t, 1.2, 1.2)) * 3) + (1 if t > 2.4 else 0),
             "Done", th, ticks=True)


def s4(img, d, t, T, th):
    text_c(d, (540, 330), "minutes to fall asleep (average)", font(40, "semi"), WHITE)
    base = 1000
    for i, (lab, v, col) in enumerate((("To-do list", 15.8, th["accent"]), ("Done list", 25.1, (200, 200, 215)))):
        k = ease(prog(t, 0.2 + i * 0.3, 1.0))
        x = 330 + i * 420
        h = v * 22 * k
        d.rounded_rectangle([x - 100, base - h, x + 100, base], 20, fill=col)
        text_c(d, (x, base - h - 45), f"{v * k:.1f}", font(52), WHITE)
        text_c(d, (x, base + 50), lab, font(40, "semi"), WHITE)
    if t > 1.6:
        tag(d, 1150, "about 9 min faster", th["accent"], pop(prog(t, 1.6, 0.4)), 48)


def s5(img, d, t, T, th):
    for i, (s, ok) in enumerate((("study", False), ("revise ch. 4 sums", True))):
        if t > 0.2 + i * 0.8:
            g = pop(prog(t, 0.2 + i * 0.8, 0.4))
            y = 470 + i * 250
            d.rounded_rectangle([140, y - 80, 940, y + 80], 36, fill=WHITE)
            text_c(d, (540, y), s, font(int(56 * g) + 1, "semi"), DARK)
            col = TICK if ok else (240, 90, 90)
            text_c(d, (540, y + 125), "specific" if ok else "vague", font(40, "semi"), col)
    if t > 1.9:
        tag(d, 1080, "specific = faster sleep", th["accent"], pop(prog(t, 1.9, 0.4)), 48)


def s6(img, d, t, T, th):
    d.ellipse([820, 300, 920, 400], fill=MOON)
    note(d, 320, 330, 440, ["revise ch. 4", "buy chart"], 2, "Tomorrow", th)
    bed(d, 540, 920, eyes_open=t < 0.9)
    if t > 1.0:
        for i in range(3):
            g = pop(prog(t, 1.0 + i * 0.3, 0.3))
            text_c(d, (480 + i * 60, 800 - i * 50), "z", font(int((40 + i * 12) * g) + 1), WHITE)


SCENES = [
    dict(say="Lying awake, thinking about everything you have to do tomorrow?", draw=s1),
    dict(say="In a sleep lab study, fifty-seven young adults wrote for five minutes before bed.",
         show="In a sleep lab study, 57 young adults wrote for five minutes before bed.", draw=s2),
    dict(say="Some wrote a to-do list for the coming days. Others listed what they'd done.", draw=s3),
    dict(say="The to-do list group fell asleep about nine minutes faster.", draw=s4),
    dict(say="And the more specific the list, the faster they fell asleep.", draw=s5),
    dict(say="So put tomorrow on paper, and let your mind rest.", draw=s6),
]

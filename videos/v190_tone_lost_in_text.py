from engine import font, text_c, ease, pop, prog

SERIES = "teen"
TITLE = "You meant it as a joke. Why did it read as rude?"
WHITE, DARK = (255, 255, 255), (25, 30, 45)
ME, THEM, RED, GREY = (120, 200, 255), (235, 235, 240), (240, 90, 90), (130, 140, 160)


def phone(d, x0=250, y0=300, x1=830, y1=1180):
    d.rounded_rectangle([x0, y0, x1, y1], 50, fill=(25, 25, 35), outline=WHITE, width=6)
    d.rounded_rectangle([x0 + 22, y0 + 50, x1 - 22, y1 - 40], 26, fill=(245, 245, 250))


def bubble(d, y, s, mine=True, g=1.0, size=38, right=780):
    f = font(max(1, int(size * g)), "semi")
    tw = d.textlength(s, font=f)
    if mine:
        x1 = right; x0 = x1 - tw - 60
    else:
        x0 = 300; x1 = x0 + tw + 60
    d.rounded_rectangle([x0, y - 40, x1, y + 40], 30, fill=ME if mine else (215, 220, 230))
    d.text(((x0 + x1) / 2, y), s, font=f, fill=DARK, anchor="mm")


def tag(d, y, s, col, g=1.0, size=50):
    f = font(int(size * g) + 1)
    tw = d.textlength(s, font=f)
    d.rounded_rectangle([540 - tw / 2 - 40, y - 50, 540 + tw / 2 + 40, y + 50], 40, fill=col)
    text_c(d, (540, y), s, f, DARK)


def s1(img, d, t, T, th):
    phone(d)
    bubble(d, 450, "Nice haircut!", True, pop(prog(t, 0.2, 0.4)))
    if t > 0.9:
        bubble(d, 560, "Wow. Thanks.", False, pop(prog(t, 0.9, 0.4)))
    if t > 1.6:
        g = pop(prog(t, 1.6, 0.4))
        bubble(d, 670, "?? I was joking!", True, g)
    if t > 2.2:
        text_c(d, (540, 900), "?", font(int(180 * pop(prog(t, 2.2, 0.4))) + 1), RED)


def s2(img, d, t, T, th):
    text_c(d, (540, 340), "The study", font(56), WHITE)
    g = pop(prog(t, 0.3, 0.5))
    for i, (lab, col) in enumerate([("sarcastic", (255, 170, 90)), ("serious", (150, 200, 255))]):
        x = 320 + i * 440
        d.rounded_rectangle([x - 180, 430, x + 180, 530], 40, fill=col)
        text_c(d, (x, 480), lab, font(int(44 * g) + 1), DARK)
    if t > 1.0:
        g2 = pop(prog(t, 1.0, 0.4))
        d.rounded_rectangle([170, 640, 510, 900], 30, fill=WHITE)
        text_c(d, (340, 720), "✉", font(int(90 * g2) + 1, "sym"), DARK)
        text_c(d, (340, 830), "email", font(int(44 * g2) + 1), DARK)
    if t > 1.5:
        g3 = pop(prog(t, 1.5, 0.4))
        d.rounded_rectangle([570, 640, 910, 900], 30, fill=WHITE)
        for k in range(7):
            h = 30 + 50 * abs(((k * 37) % 7) - 3) / 3
            d.rounded_rectangle([630 + k * 32, 730 - h * g3 / 2, 650 + k * 32, 730 + h * g3 / 2], 8, fill=DARK)
        text_c(d, (740, 830), "voice", font(int(44 * g3) + 1), DARK)


def bar(d, y, label, val, col, k, th):
    d.text((150, y), label, font=font(42), fill=WHITE, anchor="lm")
    x0, x1 = 400, 860
    d.rounded_rectangle([x0, y - 35, x1, y + 35], 20, fill=(255, 255, 255, 50))
    w = (x1 - x0) * val / 100 * k
    if w > 40:
        d.rounded_rectangle([x0, y - 35, x0 + w, y + 35], 20, fill=col)
    if k > 0.95:
        d.text((x0 + w + 15, y), f"{val}%", font=font(40), fill=WHITE, anchor="lm")


def s3(img, d, t, T, th):
    text_c(d, (540, 360), "Senders expected", font(50), WHITE)
    text_c(d, (540, 430), "their tone to land", font(50), WHITE)
    bar(d, 620, "expected", 78, th["accent"], ease(prog(t, 0.5, 1.0)), th)


def s4(img, d, t, T, th):
    bar(d, 420, "expected", 78, th["accent"], 1.0, th)
    bar(d, 580, "voice", 75, (150, 220, 150), ease(prog(t, 0.2, 0.8)), th)
    if t > 1.0:
        bar(d, 740, "email", 56, RED, ease(prog(t, 1.0, 0.8)), th)
    if t > 1.9:
        g = pop(prog(t, 1.9, 0.4))
        d.line([(630, 340), (630, 820)], fill=WHITE, width=4)
        text_c(d, (630, 870), "50% = coin toss", font(int(36 * g) + 1, "semi"), th["soft"])
    if t > 2.4:
        tag(d, 1080, "email ≈ a coin toss", RED, pop(prog(t, 2.4, 0.4)), 52)


def s5(img, d, t, T, th):
    d.ellipse([140, 420, 440, 720], fill=(255, 220, 180))
    d.ellipse([220, 530, 250, 560], fill=DARK)
    d.ellipse([330, 530, 360, 560], fill=DARK)
    d.arc([230, 560, 350, 650], 20, 160, fill=DARK, width=8)
    g = pop(prog(t, 0.3, 0.4))
    if g > 0:
        d.ellipse([300, 300, 560, 440], fill=WHITE)
        text_c(d, (430, 370), "just joking!", font(int(36 * g) + 1, "semi"), DARK)
    if t > 1.0:
        g2 = pop(prog(t, 1.0, 0.4))
        d.rounded_rectangle([560, 520, 960, 640], 30, fill=ME)
        text_c(d, (760, 580), "Nice haircut", font(int(40 * g2) + 1, "semi"), DARK)
        text_c(d, (760, 700), "only words arrive", font(int(38 * g2) + 1, "semi"), WHITE)
    if t > 1.8:
        tag(d, 1000, "Tone stays in your head", th["accent"], pop(prog(t, 1.8, 0.4)), 48)


def s6(img, d, t, T, th):
    phone(d, 330, 300, 750, 800)
    bubble(d, 470, "Nice haircut!", True, pop(prog(t, 0.1, 0.4)), 34, 705)
    if t > 0.6:
        g = pop(prog(t, 0.6, 0.5))
        d.rounded_rectangle([110, 870, 970, 1120], 50, fill=th["accent"])
        text_c(d, (540, 945), "Tone gets lost in text.", font(int(54 * g) + 1), DARK)
        text_c(d, (540, 1040), "If it matters, say it.", font(int(54 * g) + 1), DARK)


SCENES = [
    dict(say="You texted a joke. Your friend read it as rude. Why?", draw=s1),
    dict(say="In one study, students sent sarcastic or serious lines by email or voice.", draw=s2),
    dict(say="Senders expected the tone to land seventy-eight percent of the time.",
         show="Senders expected the tone to land 78% of the time.", draw=s3),
    dict(say="By voice, it mostly did. By email, only fifty-six percent: nearly a coin toss.",
         show="By voice, it mostly did. By email, only 56%: nearly a coin toss.", draw=s4),
    dict(say="You hear your tone in your head. They only see words.", draw=s5),
    dict(say="Tone gets lost in text. If it matters, say it.", draw=s6),
]

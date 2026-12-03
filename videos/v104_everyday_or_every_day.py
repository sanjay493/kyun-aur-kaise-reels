from engine import font, text_c, ease, pop, prog, clamp, W

SERIES = "english"
TITLE = "Everyday or every day?"
WHITE, DARK = (255, 255, 255), (20, 30, 40)
RED, GREEN, CARD = (255, 95, 95), (90, 210, 120), (250, 244, 232)


def tick(d, cx, cy, k, ok=True, r=50):
    if k <= 0:
        return
    r *= k
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=GREEN if ok else RED)
    text_c(d, (cx, cy), "✓" if ok else "✗", font(int(r * 1.3) + 1, "sym"), WHITE)


def card(d, y, txt, size=50, h=130):
    d.rounded_rectangle([80, y - h // 2, W - 80, y + h // 2], 34, fill=CARD)
    text_c(d, (540, y), txt, font(size, "bold"), DARK)


def s1(img, d, t, T, th):
    text_c(d, (540, 340), "Spot the mistake", font(66, "bold"), th["accent"])
    if t > 0.3:
        card(d, 560, "I study English everyday.", 50)
    if t > 1.4:
        g = pop(prog(t, 1.4, 0.5))
        text_c(d, (540, 760), "One word or two?", font(int(64 * g) + 1, "bold"), WHITE)


def s2(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.5))
    text_c(d, (540, 360), "every day", font(int(100 * g) + 1, "bold"), th["accent"])
    text_c(d, (540, 470), "two words = each day", font(52, "semi"), WHITE)
    if t > 0.8:
        g2 = pop(prog(t, 0.8, 0.5))
        text_c(d, (540, 600), "tells you WHEN", font(int(58 * g2) + 1, "bold"), th["soft"])
    if t > 1.4:
        card(d, 820, "I study English every day.", 48)
        tick(d, 900, 950, pop(prog(t, 1.6, 0.4)))


def s3(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.5))
    text_c(d, (540, 360), "everyday", font(int(100 * g) + 1, "bold"), th["accent"])
    text_c(d, (540, 470), "one word = ordinary", font(52, "semi"), WHITE)
    if t > 0.8:
        g2 = pop(prog(t, 0.8, 0.5))
        text_c(d, (540, 600), "describes a noun", font(int(58 * g2) + 1, "bold"), th["soft"])
    if t > 1.3:
        card(d, 790, "everyday clothes", 54, 110)
    if t > 1.8:
        card(d, 940, "an everyday problem", 54, 110)


def s4(img, d, t, T, th):
    text_c(d, (540, 330), "The test", font(70, "bold"), th["accent"])
    text_c(d, (540, 430), "Swap in \"each day\"", font(54, "semi"), WHITE)
    if t > 0.6:
        card(d, 620, "I study English each day.", 48)
        tick(d, 900, 750, pop(prog(t, 0.9, 0.4)))
        text_c(d, (420, 750), "so: every day", font(48, "bold"), GREEN)
    if t > 1.8:
        card(d, 920, "each day clothes", 52, 110)
        tick(d, 900, 1040, pop(prog(t, 2.0, 0.4)), ok=False)
        text_c(d, (420, 1040), "so: everyday", font(48, "bold"), RED)


def s5(img, d, t, T, th):
    d.rounded_rectangle([90, 420, W - 90, 1080], 50, fill=(255, 255, 255, 30), outline=th["accent"], width=6)
    g = pop(prog(t, 0.1, 0.5))
    text_c(d, (540, 560), "You wear", font(int(56 * g) + 1, "semi"), WHITE)
    text_c(d, (540, 650), "everyday clothes", font(int(70 * g) + 1, "bold"), th["accent"])
    if t > 1.0:
        g2 = pop(prog(t, 1.0, 0.5))
        text_c(d, (540, 820), "every day.", font(int(90 * g2) + 1, "bold"), WHITE)


SCENES = [
    dict(say="I study English everyday. Spot the mistake? It's one word or two.",
         show="\"I study English everyday.\" Spot the mistake? It's one word or two.", draw=s1),
    dict(say="Every day, two words, means each day. It tells you when. I study English every day.",
         draw=s2),
    dict(say="Everyday, one word, means ordinary. It describes a noun: everyday clothes, an everyday problem.",
         draw=s3),
    dict(say="The test: swap in each day. If it still makes sense, use two words.",
         show="The test: swap in \"each day\". If it still makes sense, use two words.", draw=s4),
    dict(say="So: you wear everyday clothes every day.", draw=s5),
]

from engine import font, text_c, ease, pop, prog, clamp, W

SERIES = "teen"
TITLE = "How loud is too loud in your earphones?"
WHITE, DARK = (255, 255, 255), (20, 30, 40)
RED, GREEN, CARD = (255, 95, 95), (90, 210, 120), (245, 240, 248)


def volume_bar(d, y, frac, col):
    x0, x1 = 140, W - 140
    d.rounded_rectangle([x0, y - 40, x1, y + 40], 40, fill=(255, 255, 255, 50), outline=WHITE, width=4)
    if frac > 0.02:
        d.rounded_rectangle([x0 + 6, y - 34, x0 + 6 + (x1 - x0 - 12) * frac, y + 34], 34, fill=col)


def earbuds(d, cx, cy, s=1.0):
    for dx in (-110, 110):
        x = cx + dx * s
        d.ellipse([x - 55 * s, cy - 55 * s, x + 55 * s, cy + 55 * s], fill=WHITE)
        d.rounded_rectangle([x - 18 * s, cy + 30 * s, x + 18 * s, cy + 170 * s], int(16 * s), fill=WHITE)
        d.ellipse([x - 25 * s, cy - 25 * s, x + 25 * s, cy + 25 * s], fill=(200, 200, 215))


def s1(img, d, t, T, th):
    earbuds(d, 540, 470, 1.0)
    f = ease(prog(t, 0.4, 1.4))
    volume_bar(d, 820, f, RED if f > 0.6 else GREEN)
    text_c(d, (540, 920), f"{int(f * 100)}%", font(64, "bold"), WHITE)
    if t > 2.0:
        g = pop(prog(t, 2.0, 0.5))
        text_c(d, (540, 1060), "Volume right up?", font(int(56 * g) + 1, "bold"), th["accent"])


def s2(img, d, t, T, th):
    text_c(d, (540, 330), "W.H.O. says", font(54, "semi"), th["soft"])
    g = pop(prog(t, 0.3, 0.6))
    text_c(d, (540, 480), "Over 1 billion", font(int(90 * g) + 1, "bold"), th["accent"])
    text_c(d, (540, 590), "people aged 12–35", font(56, "bold"), WHITE)
    if t > 1.4:
        g2 = pop(prog(t, 1.4, 0.5))
        text_c(d, (540, 760), "at risk of hearing loss", font(int(54 * g2) + 1, "bold"), WHITE)
        text_c(d, (540, 850), "from loud listening", font(int(48 * g2) + 1, "semi"), th["soft"])


def s3(img, d, t, T, th):
    text_c(d, (540, 340), "Damage builds slowly", font(62, "bold"), WHITE)
    # tiny hair cells
    for i in range(9):
        x = 220 + i * 80
        bent = t > 0.8 + i * 0.15
        top = (x + 40, 560) if bent else (x, 500)
        col = (190, 150, 170) if bent else th["accent"]
        d.line([(x, 720), top], fill=col, width=14)
        d.ellipse([top[0] - 14, top[1] - 14, top[0] + 14, top[1] + 14], fill=col)
    d.rounded_rectangle([170, 720, 910, 760], 20, fill=(255, 255, 255, 80))
    text_c(d, (540, 820), "sensory cells in the inner ear", font(40, "semi"), th["soft"])
    if t > 2.0:
        g = pop(prog(t, 2.0, 0.5))
        text_c(d, (540, 980), "can become permanent", font(int(60 * g) + 1, "bold"), RED)


def s4(img, d, t, T, th):
    text_c(d, (540, 330), "The simple rule", font(66, "bold"), th["accent"])
    f = 0.6 * ease(prog(t, 0.3, 1.0))
    volume_bar(d, 560, f, GREEN)
    x60 = 140 + 6 + (W - 280 - 12) * 0.6
    if t > 1.0:
        d.line([(x60, 490), (x60, 630)], fill=th["accent"], width=6)
        text_c(d, (x60, 690), "60%", font(60, "bold"), th["accent"])
    if t > 1.6:
        g = pop(prog(t, 1.6, 0.5))
        text_c(d, (540, 850), "Keep it below", font(int(56 * g) + 1, "bold"), WHITE)
        text_c(d, (540, 940), "60% of max", font(int(70 * g) + 1, "bold"), WHITE)


def s5(img, d, t, T, th):
    text_c(d, (540, 330), "Also", font(66, "bold"), WHITE)
    items = ["Well-fitted earphones", "Noise-cancelling if you can", "Give your ears breaks"]
    for i, s in enumerate(items):
        st = 0.3 + i * 0.6
        if t > st:
            y = 500 + i * 170
            d.rounded_rectangle([110, y - 60, W - 110, y + 60], 30, fill=CARD)
            text_c(d, (540, y), s, font(46, "bold"), DARK)


def s6(img, d, t, T, th):
    d.rounded_rectangle([90, 420, W - 90, 1080], 50, fill=(255, 255, 255, 30), outline=th["accent"], width=6)
    g = pop(prog(t, 0.1, 0.5))
    text_c(d, (540, 600), "Turn it down now,", font(int(70 * g) + 1, "bold"), WHITE)
    if t > 0.8:
        g2 = pop(prog(t, 0.8, 0.5))
        text_c(d, (540, 760), "hear it all later.", font(int(76 * g2) + 1, "bold"), th["accent"])


SCENES = [
    dict(say="Earphones in, volume right up? Your ears keep count.", draw=s1),
    dict(say="The W.H.O. says over one billion people aged twelve to thirty-five risk hearing loss from loud listening.",
         show="The WHO says over 1 billion people aged 12 to 35 risk hearing loss from loud listening.",
         draw=s2),
    dict(say="Loud sound damages tiny cells in the inner ear. Over time, the loss can become permanent.",
         draw=s3),
    dict(say="The simple rule: keep the volume below sixty percent of maximum.",
         show="The simple rule: keep the volume below 60% of maximum.", draw=s4),
    dict(say="Use well-fitted earphones, noise-cancelling if possible. Take breaks.", draw=s5),
    dict(say="Turn it down now, hear it all later.", draw=s6),
]

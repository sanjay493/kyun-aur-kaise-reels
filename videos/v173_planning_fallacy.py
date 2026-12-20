from engine import font, text_c, ease, pop, prog

SERIES = "study"
TITLE = "Why your project always takes longer than planned"
WHITE, DARK = (255, 255, 255), (25, 30, 45)
RED, GREEN, YEL = (255, 120, 120), (130, 230, 140), (255, 210, 90)


def calendar(d, x0, y0, n_lit, cross_from=None, th=None, k=1.0):
    days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
    for i, dd in enumerate(days):
        r, c = divmod(i, 4)
        x, y = x0 + c * 200, y0 + r * 200
        fill = (255, 255, 255, 40)
        if i < n_lit:
            fill = th["accent"]
        elif cross_from is not None and i < cross_from:
            fill = RED
        d.rounded_rectangle([x, y, x + 170, y + 170], 26, fill=fill)
        text_c(d, (x + 85, y + 85), dd, font(42, "semi"), DARK if fill != (255, 255, 255, 40) else WHITE)


def s1(img, d, t, T, th):
    text_c(d, (540, 330), "Science project", font(54), WHITE)
    calendar(d, 150, 430, 2, None, th)
    if t > 1.0:
        k = int(2 + 5 * ease(prog(t, 1.0, 1.4)))
        calendar(d, 150, 430, 2, k, th)
    if t > 1.0:
        text_c(d, (540, 900), "planned: 2 days", font(46, "semi"), th["accent"])
    if t > 2.4:
        g = pop(prog(t, 2.4, 0.5))
        text_c(d, (540, 1000), "took: a week!", font(int(60 * g) + 1), RED)


def s2(img, d, t, T, th):
    text_c(d, (540, 330), "the planning fallacy", font(58), th["accent"])
    # left: hope (smooth road), right: past (bumpy road)
    g = ease(prog(t, 0.2, 0.6))
    d.rounded_rectangle([110, 450, 520, 950], 36, fill=(255, 255, 255, 35), outline=GREEN, width=5)
    text_c(d, (315, 510), "the plan", font(44), GREEN)
    d.line([(160, 820), (160 + 310 * g, 820)], fill=GREEN, width=14)
    text_c(d, (315, 890), "smooth!", font(38, "semi"), WHITE)
    if t > 0.9:
        g2 = ease(prog(t, 0.9, 0.8))
        d.rounded_rectangle([560, 450, 970, 950], 36, fill=(255, 255, 255, 35), outline=RED, width=5)
        text_c(d, (765, 510), "real life", font(44), RED)
        pts = [(610, 820), (660, 700), (700, 800), (760, 640), (810, 780), (860, 690), (920, 820)]
        n = max(2, int(len(pts) * g2))
        d.line(pts[:n], fill=RED, width=12, joint="curve")
        text_c(d, (765, 890), "delays", font(38, "semi"), WHITE)
    if t > 2.0:
        g3 = pop(prog(t, 2.0, 0.5))
        d.rounded_rectangle([170, 1020, 910, 1120], 40, fill=WHITE)
        text_c(d, (540, 1070), "past delays forgotten", font(int(48 * g3) + 1), DARK)


def bars(d, t, rows, th, x0=330, w=600, scale=60.0):
    for i, (lab, val, col) in enumerate(rows):
        y = 520 + i * 170
        k = ease(prog(t, 0.2 + 0.6 * i, 0.7))
        text_c(d, (x0 - 20, y), lab, font(40, "semi"), WHITE, anchor="rm")
        d.rounded_rectangle([x0, y - 45, x0 + w, y + 45], 30, fill=(255, 255, 255, 30))
        if k > 0:
            d.rounded_rectangle([x0, y - 45, x0 + max(60, int(w * val / scale * k)), y + 45], 30, fill=col)
        if k >= 1:
            text_c(d, (x0 + w * val / scale - 20, y), f"{val:.0f} days", font(38), DARK, anchor="rm")


def s3(img, d, t, T, th):
    text_c(d, (540, 330), "One study: a big final project", font(46), th["soft"])
    bars(d, t, [("guessed", 33.9, th["accent"]), ("actual", 55.5, RED)], th)
    if t > 1.8:
        text_c(d, (540, 1010), "average days (Buehler et al., 1994)", font(34, "reg"), th["soft"])


def s4(img, d, t, T, th):
    text_c(d, (540, 330), "Even the worst case…", font(52), WHITE)
    bars(d, t, [("best guess", 33.9, th["accent"]), ("worst case", 48.6, YEL), ("actual", 55.5, RED)], th)
    if t > 2.0:
        g = pop(prog(t, 2.0, 0.5))
        d.rounded_rectangle([200, 1030, 880, 1130], 40, fill=WHITE)
        text_c(d, (540, 1080), "…was too short", font(int(52 * g) + 1), DARK)


def s5(img, d, t, T, th):
    g = pop(prog(t, 0.2, 0.5))
    d.rounded_rectangle([170, 360, 910, 980], 30, fill=(250, 248, 235))
    for i in range(7):
        d.line([(210, 470 + i * 70), (870, 470 + i * 70)], fill=(200, 210, 230), width=3)
    text_c(d, (540, 420), "Before I plan…", font(int(46 * g) + 1), DARK)
    lines = [("Last project:", "5 days", (60, 60, 80)), ("Last essay:", "3 evenings", (60, 60, 80)),
             ("This one:", "plan 5–6 days", (30, 120, 70))]
    for i, (a, b, col) in enumerate(lines):
        if t > 0.8 + 0.7 * i:
            y = 535 + i * 140
            text_c(d, (230, y), a, font(42, "semi"), col, anchor="lm")
            text_c(d, (860, y), b, font(42), col, anchor="rm")
    text_c(d, (540, 1060), "use how long it really took", font(44, "semi"), th["accent"])


def s6(img, d, t, T, th):
    g = pop(prog(t, 0.2, 0.5))
    d.rounded_rectangle([140, 470, 940, 640], 40, fill=th["accent"])
    text_c(d, (540, 555), "Plan from your past,", font(int(56 * g) + 1), DARK)
    if t > 1.0:
        g2 = pop(prog(t, 1.0, 0.5))
        d.rounded_rectangle([140, 700, 940, 870], 40, fill=WHITE)
        text_c(d, (540, 785), "not your hopes.", font(int(60 * g2) + 1), DARK)


SCENES = [
    dict(say="Planned two days for your science project, and it took a week?",
         show="Planned 2 days for your science project, and it took a week?", draw=s1),
    dict(say="Psychologists call it the planning fallacy. We plan from hopes and forget past delays.", draw=s2),
    dict(say="In one study, students guessed their final project would take about thirty-four days. It took about fifty-six.",
         show="In one study, students guessed their final project would take about 34 days. It took about 56.", draw=s3),
    dict(say="Even their worst-case guess was too short.", draw=s4),
    dict(say="What helps: recall how long similar tasks really took, then plan.", draw=s5),
    dict(say="Plan from your past, not your hopes.", draw=s6),
]

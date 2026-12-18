from engine import font, text_c, ease, pop, prog

SERIES = "money"
TITLE = "28-day plans: 13 recharges a year, not 12"
WHITE, DARK = (255, 255, 255), (25, 30, 45)
RED, GREEN, BLUE = (255, 110, 110), (120, 220, 140), (120, 190, 255)
PHONE = (40, 45, 70)


def phone(d, cx, cy, s=1.0, screen=(240, 245, 255)):
    d.rounded_rectangle([cx - 110 * s, cy - 200 * s, cx + 110 * s, cy + 200 * s], int(30 * s), fill=PHONE)
    d.rounded_rectangle([cx - 95 * s, cy - 175 * s, cx + 95 * s, cy + 170 * s], int(18 * s), fill=screen)
    d.ellipse([cx - 8 * s, cy - 192 * s, cx + 8 * s, cy - 182 * s], fill=(90, 95, 120))


def dots(d, n, k, x0, y0, cols=5, gap=140, r=54, col=GREEN, hi=None):
    """n numbered recharge dots, revealed one by one with k (0-1)."""
    shown = int(n * k + 0.999) if k > 0 else 0
    for i in range(shown):
        x = x0 + (i % cols) * gap
        y = y0 + (i // cols) * gap
        c = RED if hi is not None and i == hi else col
        d.ellipse([x - r, y - r, x + r, y + r], fill=c)
        text_c(d, (x, y), str(i + 1), font(46), DARK)


def s1(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.5))
    phone(d, 540, 560, 1.4 * g + 0.01)
    if g > 0.6:
        text_c(d, (540, 470), "Recharge", font(46), DARK)
        text_c(d, (540, 560), "done ✓", font(50, "sym"), (40, 150, 80))
    if t > 1.0:
        g2 = pop(prog(t, 1.0, 0.5))
        text_c(d, (540, 930), "13 times a year?", font(int(84 * g2) + 1), th["accent"])
    if t > 1.8:
        g3 = pop(prog(t, 1.8, 0.5))
        text_c(d, (540, 1060), "not 12", font(int(70 * g3) + 1), RED)


def s2(img, d, t, T, th):
    text_c(d, (540, 340), "Plan validity", font(66), WHITE)
    g = pop(prog(t, 0.2, 0.5))
    d.rounded_rectangle([140, 460, 940, 640], 36, fill=WHITE)
    text_c(d, (540, 550), "28 days", font(int(96 * g) + 1), DARK)
    if t > 1.0:
        g2 = pop(prog(t, 1.0, 0.5))
        d.rounded_rectangle([140, 720, 940, 900], 36, fill=(255, 255, 255, 60))
        text_c(d, (540, 810), "most months: 30 or 31 days", font(int(50 * g2) + 1, "semi"), WHITE)
        text_c(d, (540, 1000), "up to 3 days short", font(int(60 * g2) + 1), RED)


def s3(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.5))
    text_c(d, (540, 340), "365 ÷ 28 ≈ 13", font(int(88 * g) + 1, "sym"), th["accent"])
    dots(d, 13, ease(prog(t, 0.6, 1.8)), 260, 520)
    if t > 2.6:
        g2 = pop(prog(t, 2.6, 0.5))
        text_c(d, (540, 1000), "13 × 28 = 364 days", font(int(56 * g2) + 1, "sym"), WHITE)


def s4(img, d, t, T, th):
    text_c(d, (540, 340), "One extra recharge", font(66), WHITE)
    dots(d, 13, 1.0, 260, 520, hi=12 if t > 0.5 else None)
    if t > 0.5:
        g = pop(prog(t, 0.5, 0.5))
        d.rounded_rectangle([200, 900, 880, 1060], 36, fill=RED)
        text_c(d, (540, 980), "every year", font(int(70 * g) + 1), WHITE)


def s5(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.5))
    d.rounded_rectangle([110, 300, 970, 400], 30, fill=th["accent"])
    text_c(d, (540, 350), "TRAI rule, 2022", font(int(58 * g) + 1), DARK)
    if t > 0.7:
        g2 = pop(prog(t, 0.7, 0.5))
        d.rounded_rectangle([110, 470, 970, 690], 36, fill=WHITE)
        text_c(d, (540, 540), "At least one plan", font(int(52 * g2) + 1, "semi"), DARK)
        text_c(d, (540, 620), "valid for 30 days", font(int(60 * g2) + 1), (30, 120, 70))
    if t > 1.6:
        g3 = pop(prog(t, 1.6, 0.5))
        d.rounded_rectangle([110, 760, 970, 980], 36, fill=WHITE)
        text_c(d, (540, 830), "and one that renews", font(int(52 * g3) + 1, "semi"), DARK)
        text_c(d, (540, 910), "on the same date", font(int(60 * g3) + 1), (30, 120, 70))
        text_c(d, (540, 1070), "every month", font(int(56 * g3) + 1, "semi"), WHITE)


def s6(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.5))
    text_c(d, (540, 360), "Before you pay", font(int(66 * g) + 1), WHITE)
    if t > 0.5:
        g2 = pop(prog(t, 0.5, 0.5))
        d.rounded_rectangle([140, 480, 940, 680], 40, fill=th["accent"])
        text_c(d, (540, 580), "check the DAYS", font(int(72 * g2) + 1), DARK)
    if t > 1.2:
        g3 = pop(prog(t, 1.2, 0.5))
        text_c(d, (540, 790), "not just the price", font(int(60 * g3) + 1, "semi"), WHITE)
        text_c(d, (540, 940), "₹ per day = price ÷ days", font(int(50 * g3) + 1, "sym"), GREEN)


SCENES = [
    dict(say="Why do you recharge your phone thirteen times a year, not twelve?",
         show="Why do you recharge your phone 13 times a year, not 12?", draw=s1),
    dict(say="Many plans last twenty-eight days, not a full month.",
         show="Many plans last 28 days, not a full month.", draw=s2),
    dict(say="A year has three hundred sixty-five days. Divide by twenty-eight: about thirteen.",
         show="A year has 365 days. Divide by 28: about 13.", draw=s3),
    dict(say="That's one extra recharge every year.", draw=s4),
    dict(say="So in twenty twenty-two, T.R.A.I. told companies to also offer a thirty-day plan, "
             "and one that renews on the same date each month.",
         show="So in 2022, TRAI told companies to also offer a 30-day plan, "
              "and one that renews on the same date each month.", draw=s5),
    dict(say="Before you pay, check the days, not just the price.", draw=s6),
]

from engine import font, text_c, ease, pop, prog

SERIES = "english"
TITLE = "Emigrate or immigrate?"
WHITE, DARK = (255, 255, 255), (25, 30, 45)
SAFFRON, GREEN, NAVY, CRED = (255, 153, 51), (19, 136, 8), (0, 0, 128), (215, 40, 40)
# Merriam-Webster, "Must an 'Immigrant' Also Be an 'Emigrant'?": immigrate stresses entering a country, emigrate
# stresses leaving; emigrate from, immigrate to/into. Dictionary entry: emigrate = "to leave one's place of
# residence or country to live elsewhere". Etymonline: immigrate from Latin in- + migrare. "E for exit, I for in"
# is our memory trick.


def tag(d, y, s, col, g=1.0, size=50, kind="bold"):
    f = font(int(size * g) + 1, kind)
    tw = d.textlength(s, font=f)
    d.rounded_rectangle([540 - tw / 2 - 40, y - 50, 540 + tw / 2 + 40, y + 50], 40, fill=col)
    text_c(d, (540, y), s, f, DARK)


def box(d, cx, cy, name, kind, glow=0.0, accent=(255, 210, 110)):
    w, h = 190, 150
    d.rounded_rectangle([cx - w, cy - h, cx + w, cy + h], 30, fill=(255, 255, 255, 40),
                        outline=accent if glow > 0 else (255, 255, 255, 90), width=int(4 + 6 * glow))
    # simple flag
    fx, fy = cx - 75, cy - 110
    if kind == "in":
        for k, c in enumerate((SAFFRON, WHITE, GREEN)):
            d.rectangle([fx, fy + k * 30, fx + 150, fy + (k + 1) * 30], fill=c)
        d.ellipse([fx + 62, fy + 32, fx + 88, fy + 58], outline=NAVY, width=3)
    else:
        d.rectangle([fx, fy, fx + 38, fy + 90], fill=CRED)
        d.rectangle([fx + 38, fy, fx + 112, fy + 90], fill=WHITE)
        d.rectangle([fx + 112, fy, fx + 150, fy + 90], fill=CRED)
        d.polygon([(fx + 75, fy + 18), (fx + 92, fy + 55), (fx + 75, fy + 48), (fx + 58, fy + 55)], fill=CRED)
    text_c(d, (cx, cy + 70), name, font(52), WHITE)


def plane(d, x, y, s=1.0, col=WHITE):
    d.polygon([(x - 50 * s, y), (x + 50 * s, y - 6 * s), (x + 62 * s, y), (x + 50 * s, y + 6 * s)], fill=col)
    d.polygon([(x - 5 * s, y), (x + 15 * s, y - 40 * s), (x + 28 * s, y - 40 * s), (x + 20 * s, y)], fill=col)
    d.polygon([(x - 5 * s, y), (x + 15 * s, y + 40 * s), (x + 28 * s, y + 40 * s), (x + 20 * s, y)], fill=col)
    d.polygon([(x - 50 * s, y), (x - 40 * s, y - 25 * s), (x - 32 * s, y - 25 * s), (x - 35 * s, y)], fill=col)


def journey(d, t, th, k):
    box(d, 260, 520, "India", "in")
    box(d, 820, 520, "Canada", "ca")
    x = 360 + (720 - 360) * k
    d.line([(360, 760), (720, 760)], fill=(255, 255, 255, 80), width=6)
    plane(d, x, 760, 1.0, th["accent"])


def s1(img, d, t, T, th):
    journey(d, t, th, ease(prog(t, 0.3, 1.6)))
    if t > 1.2:
        g = pop(prog(t, 1.2, 0.4))
        text_c(d, (330, 980), "emigrate", font(int(64 * g) + 1), WHITE)
        text_c(d, (540, 980), "/", font(int(64 * g) + 1), th["soft"])
        text_c(d, (760, 980), "immigrate", font(int(64 * g) + 1), WHITE)
        text_c(d, (540, 1100), "?", font(int(90 * g) + 1), th["accent"])


def s2(img, d, t, T, th):
    journey(d, t, th, 0.5)
    g = pop(prog(t, 0.2, 0.4))
    tag(d, 980, "both!", th["accent"], g, 70)


def s3(img, d, t, T, th):
    box(d, 260, 520, "India", "in", ease(prog(t, 0.2, 0.4)), th["accent"])
    k = ease(prog(t, 0.3, 1.0))
    plane(d, 520 + 160 * k, 520, 1.0, th["accent"])
    if t > 0.5:
        g = pop(prog(t, 0.5, 0.4))
        text_c(d, (720, 440), "EXIT →", font(int(56 * g) + 1, "sym"), th["accent"])
    if t > 0.9:
        g = pop(prog(t, 0.9, 0.4))
        text_c(d, (540, 820), "emigrate = leave", font(int(70 * g) + 1), WHITE)
        text_c(d, (540, 940), "emigrate FROM India", font(int(52 * g) + 1, "semi"), th["soft"])


def s4(img, d, t, T, th):
    box(d, 820, 520, "Canada", "ca", ease(prog(t, 0.2, 0.4)), th["accent"])
    k = ease(prog(t, 0.3, 1.0))
    plane(d, 480 + 120 * k, 520, 1.0, th["accent"])
    if t > 0.5:
        g = pop(prog(t, 0.5, 0.4))
        text_c(d, (330, 440), "→ IN", font(int(56 * g) + 1, "sym"), th["accent"])
    if t > 0.9:
        g = pop(prog(t, 0.9, 0.4))
        text_c(d, (540, 820), "immigrate = come in", font(int(68 * g) + 1), WHITE)
        text_c(d, (540, 940), "immigrate TO Canada", font(int(52 * g) + 1, "semi"), th["soft"])


def s5(img, d, t, T, th):
    for k, (L, w, rest) in enumerate([("E", "exit", "migrate"), ("I", "in", "mmigrate")]):
        st = 0.2 + 0.6 * k
        if t > st:
            g = pop(prog(t, st, 0.4))
            y = 470 + k * 300
            d.ellipse([140, y - 100, 340, y + 100], fill=th["accent"])
            text_c(d, (240, y), L, font(int(130 * g) + 1), DARK)
            text_c(d, (450, y), "=", font(80), WHITE)
            d.text((540, y), w, font=font(int(100 * g) + 1), fill=WHITE, anchor="lm")


def s6(img, d, t, T, th):
    journey(d, t, th, ease(prog(t, 0.1, 1.4)))
    if t > 0.6:
        g = pop(prog(t, 0.6, 0.4))
        text_c(d, (260, 870), "emigrate", font(int(56 * g) + 1), th["accent"])
        text_c(d, (260, 935), "leaving", font(int(40 * g) + 1, "semi"), WHITE)
        text_c(d, (820, 870), "immigrate", font(int(56 * g) + 1), th["accent"])
        text_c(d, (820, 935), "arriving", font(int(40 * g) + 1, "semi"), WHITE)
    if t > 1.3:
        tag(d, 1060, "one journey, two words", th["accent"], pop(prog(t, 1.3, 0.4)), 52)


SCENES = [
    dict(say="Your uncle moved from India to Canada. Did he emigrate or immigrate?", draw=s1),
    dict(say="Both! It depends on which side you're looking from.", draw=s2),
    dict(say="Emigrate means to leave a country. You emigrate from India.", draw=s3),
    dict(say="Immigrate means to come into a new country to live. You immigrate to Canada.", draw=s4),
    dict(say="Trick: E for exit, I for in.", draw=s5),
    dict(say="Leaving, emigrate; arriving, immigrate. One journey, two words.", draw=s6),
]

from engine import font, text_c, ease, pop, prog

SERIES = "english"
TITLE = "\"We discussed about the trip\": spot the mistake"
WHITE, DARK = (255, 255, 255), (25, 30, 45)
RED, GREEN = (240, 100, 90), (110, 215, 130)
# Merriam-Webster: discuss is a transitive verb, "to talk about"; examples "discussing the news of the day",
# "She discussed the plan with several colleagues" (object follows directly, no "about"). Dictionary.com: "verb (used
# with object)". The noun takes about/of: Merriam-Webster example "a heated discussion about politics", "much
# discussion of the plan". "Talked about" is ordinary usage.


def tag(d, y, s, col, g=1.0, size=50, kind="bold"):
    f = font(int(size * g) + 1, kind)
    tw = d.textlength(s, font=f)
    d.rounded_rectangle([540 - tw / 2 - 40, y - 50, 540 + tw / 2 + 40, y + 50], 40, fill=col)
    text_c(d, (540, y), s, f, DARK)


def card(d, y, words, g=1.0, size=60, strike=None, col=WHITE, hl=None):
    """A sentence card; words is a list, strike = index of word to cross out, hl = index to highlight."""
    f = font(int(size * g) + 1)
    gap = 20
    widths = [d.textlength(w, font=f) for w in words]
    total = sum(widths) + gap * (len(words) - 1)
    d.rounded_rectangle([540 - total / 2 - 50, y - 75, 540 + total / 2 + 50, y + 75], 36, fill=(255, 255, 255, 35))
    x = 540 - total / 2
    for k, (w, wd) in enumerate(zip(words, widths)):
        c = col
        if hl is not None and k == hl:
            c = GREEN
        if strike is not None and k == strike:
            c = RED
        d.text((x, y), w, font=f, fill=c, anchor="lm")
        if strike is not None and k == strike:
            d.line([(x - 6, y), (x + wd + 6, y)], fill=RED, width=8)
        x += wd + gap


def s1(img, d, t, T, th):
    card(d, 560, ["We", "discussed", "about", "the", "trip."], pop(prog(t, 0.1, 0.4)), 58)
    if t > 1.2:
        g = pop(prog(t, 1.2, 0.4))
        text_c(d, (540, 800), "spot the mistake", font(int(60 * g) + 1), th["accent"])
        text_c(d, (540, 920), "?", font(int(110 * g) + 1), th["accent"])


def s2(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.4))
    text_c(d, (540, 520), "discuss", font(int(110 * g) + 1), th["accent"])
    if t > 0.6:
        g2 = pop(prog(t, 0.6, 0.4))
        text_c(d, (540, 680), "=", font(int(90 * g2) + 1), WHITE)
        text_c(d, (540, 850), "talk about", font(int(100 * g2) + 1), WHITE)


def s3(img, d, t, T, th):
    text_c(d, (540, 420), "discuss about", font(70), WHITE)
    text_c(d, (540, 560), "=", font(70), th["soft"])
    if t > 0.4:
        g = pop(prog(t, 0.4, 0.4))
        f = font(int(70 * g) + 1)
        full = d.textlength("talk about about", font=f)
        x0 = 540 - full / 2 + d.textlength("talk ", font=f)
        text_c(d, (540, 720), "talk about about", f, WHITE)
        d.ellipse([x0 - 14, 650, 540 + full / 2 + 30, 790], outline=RED, width=int(8 * g) + 1)
    if t > 1.2:
        tag(d, 1000, "\"about\" twice!", RED, pop(prog(t, 1.2, 0.4)), 56)


def s4(img, d, t, T, th):
    card(d, 450, ["We", "discussed", "about", "the", "trip."], 1.0, 54, strike=2)
    if t > 0.6:
        card(d, 700, ["We", "discussed", "the", "trip."], pop(prog(t, 0.6, 0.4)), 58, hl=1)
        d.line([(540, 540), (540, 600)], fill=th["accent"], width=8)
    if t > 1.4:
        g = pop(prog(t, 1.4, 0.4))
        text_c(d, (540, 920), "discuss + what you discuss", font(int(50 * g) + 1, "semi"), th["soft"])


def s5(img, d, t, T, th):
    text_c(d, (540, 380), "the noun is different", font(56, "semi"), th["soft"])
    card(d, 620, ["a", "discussion", "about", "the", "trip"], pop(prog(t, 0.3, 0.4)), 54, hl=2)
    if t > 1.2:
        tag(d, 880, "✓ perfectly fine", GREEN, pop(prog(t, 1.2, 0.4)), 52, "sym")


def s6(img, d, t, T, th):
    card(d, 560, ["We", "talked", "about", "the", "trip."], pop(prog(t, 0.2, 0.4)), 58, hl=2)
    if t > 1.0:
        tag(d, 820, "✓ talk needs about", GREEN, pop(prog(t, 1.0, 0.4)), 52, "sym")


def s7(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.4))
    text_c(d, (540, 440), "discuss it", font(int(80 * g) + 1), WHITE)
    if t > 0.5:
        text_c(d, (540, 570), "or talk about it.", font(int(80 * pop(prog(t, 0.5, 0.4))) + 1), WHITE)
    if t > 1.1:
        text_c(d, (540, 760), "Never both.", font(int(90 * pop(prog(t, 1.1, 0.4))) + 1), th["accent"])


SCENES = [
    dict(say="We discussed about the trip. Can you spot the mistake?", draw=s1),
    dict(say="Discuss already means talk about.", draw=s2),
    dict(say="So, discuss about says about twice.", show="So \"discuss about\" says \"about\" twice.", draw=s3),
    dict(say="Say: we discussed the trip. Discuss takes its object directly.", draw=s4),
    dict(say="The noun is different. A discussion about the trip is perfectly fine.", draw=s5),
    dict(say="Same with talk: we talked about the trip.", draw=s6),
    dict(say="Discuss it, or talk about it. Never both.", draw=s7),
]

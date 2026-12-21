import math
from engine import font, text_c, ease, pop, prog

SERIES = "family"
TITLE = "What was your grandmother like at your age?"
WHITE, DARK = (255, 255, 255), (25, 30, 45)
CYAN, GREEN, PINK = (110, 215, 255), (130, 230, 140), (255, 150, 170)
SKIN = (225, 170, 130)


def person(d, cx, cy, r, hair=(40, 28, 28), col=(250, 250, 255), bun=False, plaits=False, specs=False, smile=True):
    if bun:
        d.ellipse([cx - r * 0.4, cy - r * 1.55, cx + r * 0.4, cy - r * 0.8], fill=hair)
    if plaits:
        for s in (-1, 1):
            d.line([(cx + s * r * 0.95, cy), (cx + s * r * 1.15, cy + r * 1.3)], fill=hair, width=int(r * 0.28))
            d.ellipse([cx + s * r * 1.15 - r * .2, cy + r * 1.2, cx + s * r * 1.15 + r * .2, cy + r * 1.55], fill=(230, 60, 70))
    d.rounded_rectangle([cx - r * 1.15, cy + r * 0.85, cx + r * 1.15, cy + r * 2.2], int(r * 0.5), fill=col)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=SKIN)
    d.chord([cx - r * 1.05, cy - r * 1.12, cx + r * 1.05, cy + r * 0.45], 180, 360, fill=hair)
    for ex in (-0.36, 0.36):
        x = cx + ex * r
        d.ellipse([x - r * .1, cy, x + r * .1, cy + r * .2], fill=DARK)
        if specs:
            d.ellipse([x - r * .27, cy - r * .17, x + r * .27, cy + r * .37], outline=(60, 60, 80), width=max(3, int(r * .05)))
    if specs:
        d.line([(cx - r * .1, cy + r * .1), (cx + r * .1, cy + r * .1)], fill=(60, 60, 80), width=max(3, int(r * .05)))
    if smile:
        d.arc([cx - r * .35, cy + r * .2, cx + r * .35, cy + r * .72], 20, 160, fill=(120, 40, 50), width=max(4, int(r * .07)))


GREY = (205, 205, 212)


def tag(d, y, s, col, g=1.0, size=48):
    f = font(size)
    tw = d.textlength(s, font=f)
    d.rounded_rectangle([540 - tw / 2 - 40, y - 50, 540 + tw / 2 + 40, y + 50], 40, fill=col)
    text_c(d, (540, y), s, font(int(size * g) + 1), DARK)


def s1(img, d, t, T, th):
    person(d, 290, 700, 115, GREY, (200, 90, 110), bun=True, specs=True)
    text_c(d, (290, 1010), "today", font(46, "semi"), WHITE)
    g = pop(prog(t, 0.9, 0.5))
    if g > 0:
        # old photo frame
        d.rounded_rectangle([590, 440, 970, 940], 16, fill=(245, 232, 205))
        d.rectangle([620, 470, 940, 850], fill=(205, 180, 140))
        person(d, 780, 640, 82, (60, 45, 40), (240, 240, 240), plaits=True)
        d.rectangle([620, 850, 940, 910], fill=(245, 232, 205))
        text_c(d, (780, 893), "age 13", font(int(42 * g) + 1, "semi"), (110, 80, 50))
        text_c(d, (780, 1010), "back then?", font(46, "semi"), th["accent"])
    text_c(d, (540, 350), "Do you know?", font(64), WHITE)


def s2(img, d, t, T, th):
    k = ease(prog(t, 0.2, 1.4))
    n = int(66 * k)
    for i in range(66):
        r, c = divmod(i, 11)
        x, y = 190 + c * 70, 350 + r * 56
        col = th["accent"] if i < n else (255, 255, 255, 40)
        d.ellipse([x - 13, y - 22, x + 13, y + 4], fill=col)
        d.rounded_rectangle([x - 19, y + 6, x + 19, y + 28], 9, fill=col)
    text_c(d, (540, 725), f"{n} teenagers", font(50), WHITE)
    qs = ["Where did your grandparents grow up?", "How did you get your name?", "What went wrong for your parents at school?"]
    qs[2] = "What was school like for your parents?"
    for i, q in enumerate(qs):
        t0 = T * 0.45 + i * 0.5
        if t > t0:
            y = 835 + i * 112
            d.rounded_rectangle([110, y - 46, 970, y + 46], 30, fill=WHITE)
            text_c(d, (540, y), q, font(int(38 * pop(prog(t, t0, 0.35))) + 1, "semi"), DARK)
    text_c(d, (540, 1175), "20 yes/no questions like these", font(34, "reg"), th["soft"])


def book(d, cx, cy, s, col):
    d.rounded_rectangle([cx - s, cy - s * .7, cx + s, cy + s * .7], 10, fill=col)
    d.rectangle([cx - s * .92, cy - s * .6, cx + s * .92, cy + s * .55], fill=(250, 246, 230))
    d.line([(cx, cy - s * .6), (cx, cy + s * .55)], fill=(200, 190, 160), width=5)
    for i in range(3):
        for a in (-1, 1):
            x0 = cx + (a * .5 - .3) * s
            d.line([(x0, cy - s * .3 + i * s * .28), (x0 + s * .6, cy - s * .3 + i * s * .28)], fill=(170, 165, 150), width=5)


def s3(img, d, t, T, th):
    k = ease(prog(t, 0.4, 1.6))
    book(d, 300, 560, 120, PINK)
    text_c(d, (300, 720), "stories known", font(42, "semi"), WHITE)
    person(d, 780, 520, 75, col=CYAN)
    text_c(d, (780, 720), "self-esteem", font(42, "semi"), WHITE)
    for x, c in ((300, PINK), (780, CYAN)):
        d.rounded_rectangle([x - 60, 780, x + 60, 1060], 26, fill=(255, 255, 255, 35))
        d.rounded_rectangle([x - 60, 1060 - 60 - 190 * k, x + 60, 1060], 26, fill=c)
        d.polygon([(x - 30, 1040 - 190 * k), (x + 30, 1040 - 190 * k), (x, 1012 - 190 * k)], fill=DARK)
    text_c(d, (540, 920), "tend to", font(40, "semi"), th["soft"])
    text_c(d, (540, 970), "go together", font(40, "semi"), th["soft"])
    text_c(d, (540, 350), "What they found", font(54), th["accent"])


def s4(img, d, t, T, th):
    text_c(d, (290, 600), "stories", font(60), PINK)
    text_c(d, (790, 600), "confidence", font(60), CYAN)
    k = ease(prog(t, 0.2, 0.5))
    d.line([(430, 600), (430 + 110 * k, 600)], fill=WHITE, width=12)
    d.polygon([(430 + 110 * k, 572), (470 + 110 * k, 600), (430 + 110 * k, 628)], fill=WHITE)
    if t > 0.8:
        text_c(d, (505, 480), "?", font(int(130 * pop(prog(t, 0.8, 0.4))) + 1), th["accent"])
    if t > 1.2:
        tag(d, 860, "linked, not proven as cause", WHITE, pop(prog(t, 1.2, 0.4)), 46)


def s5(img, d, t, T, th):
    text_c(d, (540, 350), "not the facts…", font(50, "semi"), th["soft"])
    person(d, 280, 760, 95, GREY, (200, 90, 110), bun=True, specs=True)
    person(d, 800, 790, 85, col=WHITE)
    for i in range(3):
        p = (t * 0.45 + i / 3) % 1
        x, y = 390 + 300 * p, 640 - 110 * math.sin(math.pi * p)
        q = 17 + 6 * math.sin(math.pi * p)
        a = int(255 * min(1, 4 * p, 4 * (1 - p)))
        d.ellipse([x - q - q * .5, y - q, x + q * .1, y + q * .35], fill=PINK + (a,))
        d.ellipse([x - q * .1, y - q, x + q * 1.5, y + q * .35], fill=PINK + (a,))
        d.polygon([(x - q * 1.4, y - q * .1), (x + q * 1.4, y - q * .1), (x, y + q * 1.5)], fill=PINK + (a,))
    if t > T * 0.55:
        tag(d, 1100, "the sharing matters", th["accent"], pop(prog(t, T * 0.55, 0.4)), 54)


def s6(img, d, t, T, th):
    # dinner table with thalis
    person(d, 260, 640, 72, GREY, (200, 90, 110), bun=True, specs=True)
    person(d, 540, 620, 72, col=(150, 200, 160))
    person(d, 820, 660, 66, col=WHITE)
    d.rounded_rectangle([110, 790, 970, 870], 30, fill=(150, 95, 60))
    d.rectangle([180, 870, 220, 1010], fill=(120, 75, 45))
    d.rectangle([860, 870, 900, 1010], fill=(120, 75, 45))
    for x in (260, 540, 820):
        d.ellipse([x - 78, 790, x + 78, 834], fill=(215, 220, 230))
        for o, c in ((-34, (240, 190, 70)), (0, (120, 180, 90)), (34, (250, 245, 235))):
            d.ellipse([x + o - 15, 800, x + o + 15, 820], fill=c)
    g = pop(prog(t, 0.4, 0.4))
    if g > 0:
        d.rounded_rectangle([420, 370, 970, 500], 40, fill=WHITE)
        d.polygon([(800, 495), (850, 495), (825, 550)], fill=WHITE)
        text_c(d, (695, 435), "Tell me about…", font(int(50 * g) + 1), DARK)
    if t > T * 0.5:
        tag(d, 1110, "ask one question tonight", th["accent"], pop(prog(t, T * 0.5, 0.4)), 50)


SCENES = [
    dict(say="What was your grandmother like at your age?", draw=s1),
    dict(say="Researchers at Emory University asked sixty-six teenagers twenty family questions, like where their grandparents grew up.",
         show="Researchers at Emory University asked 66 teenagers 20 family questions, like where their grandparents grew up.", draw=s2),
    dict(say="Teens who knew more family stories tended to have higher self-esteem.", draw=s3),
    dict(say="That doesn't prove stories build confidence.", draw=s4),
    dict(say="But the researchers say what matters isn't the facts, it's sharing the stories.", draw=s5),
    dict(say="So ask one question at dinner tonight. A family story is waiting.", draw=s6),
]

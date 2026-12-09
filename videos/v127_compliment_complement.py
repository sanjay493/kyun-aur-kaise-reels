import math
from engine import font, text_c, ease, pop, prog, clamp, W

SERIES = "english"
TITLE = "Compliment or complement?"
WHITE, DARK = (255, 255, 255), (20, 30, 40)
PINK, BLUE = (255, 140, 170), (120, 200, 255)
SAMOSA, CHUTNEY = (225, 165, 70), (90, 190, 90)
CARD = (255, 255, 255, 40)


def word(d, xy, pre, mid, post, size, col_mid, col=WHITE):
    """Draw pre+mid+post centred, with the middle letter highlighted."""
    f = font(size, "bold")
    wpre, wmid, wpost = (d.textlength(s, font=f) for s in (pre, mid, post))
    x0 = xy[0] - (wpre + wmid + wpost) / 2
    d.text((x0, xy[1]), pre, font=f, fill=col, anchor="lm")
    d.text((x0 + wpre, xy[1]), mid, font=f, fill=col_mid, anchor="lm")
    d.text((x0 + wpre + wmid, xy[1]), post, font=f, fill=col, anchor="lm")


def speech(d, x, y, w, h, txt, size=54):
    d.rounded_rectangle([x - w / 2, y - h / 2, x + w / 2, y + h / 2], 36, fill=WHITE)
    d.polygon([(x - 60, y + h / 2 - 2), (x - 20, y + h / 2 - 2), (x - 80, y + h / 2 + 60)], fill=WHITE)
    text_c(d, (x, y), txt, font(size, "bold"), DARK)


def samosa(d, cx, cy, s=1.0):
    d.polygon([(cx, cy - 130 * s), (cx - 130 * s, cy + 90 * s), (cx + 130 * s, cy + 90 * s)], fill=SAMOSA)
    d.line([(cx, cy - 130 * s), (cx - 130 * s, cy + 90 * s), (cx + 130 * s, cy + 90 * s), (cx, cy - 130 * s)],
           fill=(170, 110, 40), width=int(8 * s))
    for k in range(3):
        d.ellipse([cx - 40 * s + 35 * k * s, cy + 20 * s, cx - 28 * s + 35 * k * s, cy + 32 * s], fill=(170, 110, 40))


def bowl(d, cx, cy, s=1.0):
    d.chord([cx - 110 * s, cy - 90 * s, cx + 110 * s, cy + 90 * s], 0, 180, fill=(235, 235, 240))
    d.ellipse([cx - 100 * s, cy - 20 * s, cx + 100 * s, cy + 20 * s], fill=CHUTNEY)


def s1(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.5))
    speech(d, 540, 420, int(560 * g) + 2, 150, "Nice drawing!" if g > 0.6 else "", 60)
    if t > 0.8:
        g2 = pop(prog(t, 0.8, 0.5))
        word(d, (540, 700), "compl", "i", "ment", int(84 * g2) + 1, PINK)
        text_c(d, (540, 830), "or", font(int(56 * g2) + 1, "semi"), th["soft"])
        word(d, (540, 960), "compl", "e", "ment", int(84 * g2) + 1, BLUE)
    if t > 1.6:
        g3 = pop(prog(t, 1.6, 0.4))
        text_c(d, (540, 1110), "?", font(int(110 * g3) + 1, "bold"), th["accent"])


def s2(img, d, t, T, th):
    word(d, (540, 360), "compl", "i", "ment", 90, PINK)
    text_c(d, (540, 470), "= praise", font(66, "bold"), WHITE)
    g = pop(prog(t, 0.4, 0.5))
    speech(d, 540, 700, int(620 * g) + 2, 150, "Great job!" if g > 0.6 else "", 62)
    if t > 1.2:
        g2 = pop(prog(t, 1.2, 0.5))
        text_c(d, (540, 960), "I like hearing it", font(int(62 * g2) + 1, "bold"), PINK)
        text_c(d, (540, 1070), "i  =  I like it", font(int(50 * g2) + 1, "semi"), th["soft"])


def s3(img, d, t, T, th):
    word(d, (540, 360), "compl", "e", "ment", 90, BLUE)
    text_c(d, (540, 470), "= completes", font(66, "bold"), WHITE)
    # jigsaw: two halves sliding together
    k = ease(prog(t, 0.3, 1.0))
    gap = 140 * (1 - k)
    d.rounded_rectangle([250 - gap, 640, 540 - gap, 960], 24, fill=th["accent"])
    d.ellipse([500 - gap, 760, 580 - gap, 840], fill=th["accent"])
    d.rounded_rectangle([540 + gap, 640, 830 + gap, 960], 24, fill=BLUE)
    d.ellipse([500 - gap, 760, 580 - gap, 840], fill=th["accent"])  # knob drawn on top of the right piece
    if k > 0.95:
        g = pop(prog(t, 1.4, 0.5))
        text_c(d, (540, 1080), "complete!", font(int(64 * g) + 1, "bold"), WHITE)


def s4(img, d, t, T, th):
    text_c(d, (540, 340), "Chutney complements", font(62, "bold"), WHITE)
    text_c(d, (540, 420), "a samosa", font(62, "bold"), WHITE)
    k = ease(prog(t, 0.2, 0.9))
    samosa(d, 380 - 120 * (1 - k), 760, 1.1)
    bowl(d, 720 + 120 * (1 - k), 800, 1.0)
    if t > 1.2:
        g = pop(prog(t, 1.2, 0.5))
        text_c(d, (540, 1060), "together: complete", font(int(60 * g) + 1, "bold"), BLUE)


def s5(img, d, t, T, th):
    text_c(d, (540, 340), "Maths too!", font(66, "bold"), WHITE)
    text_c(d, (540, 420), "complementary angles", font(54, "bold"), BLUE)
    ox, oy, L = 300, 1000, 520
    d.line([(ox, oy), (ox + L, oy)], fill=WHITE, width=10)
    d.line([(ox, oy), (ox, oy - L)], fill=WHITE, width=10)
    d.rectangle([ox, oy - 50, ox + 50, oy], outline=WHITE, width=5)
    k = ease(prog(t, 0.3, 0.9))
    a = math.radians(30)
    d.line([(ox, oy), (ox + L * math.cos(a) * k, oy - L * math.sin(a) * k)], fill=th["accent"], width=10)
    if k > 0.5:
        d.arc([ox - 230, oy - 230, ox + 230, oy + 230], -30, 0, fill=th["accent"], width=8)
        d.arc([ox - 160, oy - 160, ox + 160, oy + 160], -90, -30, fill=BLUE, width=8)
        text_c(d, (ox + 290, oy - 70), "30°", font(48, "sym"), th["accent"])
        text_c(d, (ox + 110, oy - 230), "60°", font(48, "sym"), BLUE)
    if t > 1.4:
        g = pop(prog(t, 1.4, 0.5))
        text_c(d, (540, 1110), "30° + 60° = 90°", font(int(60 * g) + 1, "sym"), WHITE)


def s6(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.5))
    d.rounded_rectangle([110, 430, 970, 690], 30, fill=CARD, outline=PINK, width=5)
    text_c(d, (540, 510), "praise", font(int(58 * g) + 1, "semi"), WHITE)
    word(d, (540, 610), "compl", "i", "ment", int(72 * g) + 1, PINK)
    if t > 0.9:
        g2 = pop(prog(t, 0.9, 0.5))
        d.rounded_rectangle([110, 760, 970, 1020], 30, fill=CARD, outline=BLUE, width=5)
        text_c(d, (540, 840), "completes", font(int(58 * g2) + 1, "semi"), WHITE)
        word(d, (540, 940), "compl", "e", "ment", int(72 * g2) + 1, BLUE)
    if t > 1.6:
        g3 = pop(prog(t, 1.6, 0.5))
        word(d, (540, 1120), "e as in compl", "e", "te", int(52 * g3) + 1, BLUE, th["accent"])


SCENES = [
    dict(say="Your friend says, \"Nice drawing!\" Is that a compliment with an I, or a complement with an E?",
         draw=s1),
    dict(say="A compliment, with an I, is praise. I like hearing it!", draw=s2),
    dict(say="A complement, with an E, completes something.", draw=s3),
    dict(say="Chutney complements a samosa. Together, they feel complete.", draw=s4),
    dict(say="In maths, complementary angles complete a right angle. Thirty plus sixty makes ninety.",
         show="In maths, complementary angles complete a right angle. 30° + 60° = 90°.", draw=s5),
    dict(say="Praise gets an I. Completes gets an E, just like complete.", draw=s6),
]

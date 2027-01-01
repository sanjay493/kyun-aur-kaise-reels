import math
from engine import font, text_c, ease, pop, prog

SERIES = "science"
TITLE = "Why can't you tickle yourself?"
WHITE, DARK = (255, 255, 255), (25, 30, 45)
SKIN, BRAIN, CEREB = (240, 190, 150), (245, 170, 190), (200, 120, 200)
# Sarah-Jayne Blakemore (UCL Institute of Cognitive Neuroscience), Scientific American "Why can't a person tickle
# himself?": the cerebellum can predict sensations when your own movement causes them but not when someone else
# does; the prediction is used to cancel the response of other brain areas to the tickle; with a robot, a delay
# between your movement and the touch makes it feel more tickly (the longer the delay, the more tickly).
# UCL news 2016: the cerebellum tamps down the brain's response ahead of time.


def tag(d, y, s, col, g=1.0, size=50, kind="bold"):
    f = font(int(size * g) + 1, kind)
    tw = d.textlength(s, font=f)
    d.rounded_rectangle([540 - tw / 2 - 40, y - 50, 540 + tw / 2 + 40, y + 50], 40, fill=col)
    text_c(d, (540, y), s, f, DARK)


def brain(d, cx, cy, s=1.0, glow=0.0, accent=(120, 230, 140)):
    """Side view: big pink cerebrum, small striped cerebellum at the back-bottom."""
    d.rectangle([cx - 20 * s, cy + 100 * s, cx + 30 * s, cy + 250 * s], fill=(230, 150, 170))
    d.ellipse([cx - 230 * s, cy - 160 * s, cx + 230 * s, cy + 150 * s], fill=BRAIN)
    for k in range(4):
        a = -0.9 + k * 0.6
        d.arc([cx - 170 * s + k * 20 * s, cy - 120 * s, cx + 120 * s - k * 30 * s, cy + 90 * s],
              math.degrees(a) - 160, math.degrees(a) - 60, fill=(215, 130, 160), width=max(2, int(8 * s)))
    ex, ey = cx + 150 * s, cy + 130 * s
    if glow > 0:
        r = (95 + 25 * glow) * s
        d.ellipse([ex - r, ey - r * 0.75, ex + r, ey + r * 0.75], outline=accent, width=int(10 * glow) + 1)
    d.ellipse([ex - 90 * s, ey - 65 * s, ex + 90 * s, ey + 65 * s], fill=CEREB)
    for k in range(3):
        d.line([(ex - 70 * s, ey - 30 * s + k * 30 * s), (ex + 70 * s, ey - 30 * s + k * 30 * s)],
               fill=(170, 90, 170), width=max(2, int(6 * s)))
    


def hand(d, cx, cy, s=1.0, wiggle=0.0, col=SKIN):
    d.rounded_rectangle([cx - 70 * s, cy - 50 * s, cx + 70 * s, cy + 60 * s], int(30 * s), fill=col)
    for k in range(4):
        x = cx - 55 * s + k * 37 * s
        dy = 20 * s * math.sin(wiggle + k * 1.3)
        d.rounded_rectangle([x - 14 * s, cy - 150 * s + dy, x + 14 * s, cy - 40 * s], int(14 * s), fill=col)


def feather_lines(d, cx, cy, t, col):
    for k in range(3):
        r = 40 + 30 * k + 10 * math.sin(t * 6 + k)
        d.arc([cx - r, cy - r, cx + r, cy + r], 200, 340, fill=col, width=6)


def s1(img, d, t, T, th):
    # a hand trying to tickle its own palm / foot: nothing happens
    d.rounded_rectangle([560, 760, 900, 880], 60, fill=SKIN)  # a foot
    d.ellipse([860, 740, 930, 800], fill=SKIN)
    hand(d, 420, 800 - 30 * math.sin(t * 5), 1.2, t * 8)
    if t > 1.0:
        g = pop(prog(t, 1.0, 0.4))
        text_c(d, (540, 480), "not ticklish?!", font(int(80 * g) + 1), th["accent"])


def s2(img, d, t, T, th):
    brain(d, 540, 620, 1.3, pop(prog(t, 0.6, 0.5)), th["accent"])
    if t > 1.0:
        g = pop(prog(t, 1.0, 0.4))
        d.line([(760, 900), (860, 1000)], fill=th["accent"], width=6)
        text_c(d, (860, 1050), "cerebellum", font(int(48 * g) + 1, "semi"), th["accent"])
    if t > 1.8:
        tag(d, 330, "predicts: \u201cI'm doing this\u201d", th["accent"], pop(prog(t, 1.8, 0.4)), 48)


def s3(img, d, t, T, th):
    # a dial turning the touch signal down
    brain(d, 540, 520, 0.9, 1.0, th["accent"])
    cx, cy = 540, 960
    d.ellipse([cx - 130, cy - 130, cx + 130, cy + 130], outline=WHITE, width=8)
    k = ease(prog(t, 0.4, 1.2))
    a = math.radians(-30 - 120 * k)
    d.line([(cx, cy), (cx + 110 * math.cos(a), cy - 110 * math.sin(a))], fill=th["accent"], width=12)
    text_c(d, (cx - 200, cy + 110), "low", font(38, "semi"), WHITE)
    text_c(d, (cx + 200, cy + 110), "high", font(38, "semi"), WHITE)
    if t > 1.4:
        text_c(d, (cx, cy + 190), "touch turned down", font(int(44 * pop(prog(t, 1.4, 0.4))) + 1, "semi"),
               th["accent"])


def s4(img, d, t, T, th):
    # a friend's hand, in a different colour: surprise
    d.rounded_rectangle([300, 820, 700, 950], 60, fill=SKIN)
    d.ellipse([660, 800, 740, 870], fill=SKIN)
    hand(d, 760 - 40 * math.sin(t * 4), 780, 1.1, t * 10, (200, 140, 100))
    if t > 0.6:
        feather_lines(d, 540, 760, t, th["accent"])
    if t > 1.2:
        g = pop(prog(t, 1.2, 0.4))
        text_c(d, (540, 430), "can't predict it!", font(int(80 * g) + 1), th["accent"])
        text_c(d, (540, 560), "full-strength tickle", font(int(50 * g) + 1, "semi"), WHITE)


def s5(img, d, t, T, th):
    # robot arm with a delay clock
    d.rectangle([160, 760, 260, 1120], fill=(170, 180, 200))
    k = math.sin(t * 3)
    d.line([(210, 760), (420, 620 + 30 * k)], fill=(170, 180, 200), width=40)
    d.line([(420, 620 + 30 * k), (640, 760)], fill=(170, 180, 200), width=30)
    d.ellipse([620, 740, 680, 800], fill=th["accent"])
    d.rounded_rectangle([640, 820, 960, 940], 60, fill=SKIN)
    if t > 0.8:
        g = pop(prog(t, 0.8, 0.4))
        tag(d, 360, "add a small delay", th["accent"], g, 52)
    if t > 1.8:
        text_c(d, (540, 500), "= ticklier", font(int(70 * pop(prog(t, 1.8, 0.4))) + 1), WHITE)


def s6(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.4))
    text_c(d, (540, 520), "expected = ignored", font(int(76 * g) + 1), WHITE)
    if t > 1.0:
        tag(d, 720, "surprise makes the tickle", th["accent"], pop(prog(t, 1.0, 0.4)), 54)


SCENES = [
    dict(say="Why can't you tickle yourself, however hard you try?", draw=s1),
    dict(say="Your cerebellum, at the back of the brain, predicts how your own moves will feel.", draw=s2),
    dict(say="That prediction turns down the brain's response.", draw=s3),
    dict(say="A friend's fingers are unpredictable, so their tickle hits full strength.", draw=s4),
    dict(say="U.C.L. researchers used a robot to delay people's own tickle, and it felt ticklier.",
         show="UCL researchers used a robot to delay people's own tickle, and it felt ticklier.",
         draw=s5),
    dict(say="Your brain tunes out what it sees coming. Surprise makes the tickle.", draw=s6),
]

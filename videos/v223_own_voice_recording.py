from engine import font, text_c, ease, pop, prog
import math

SERIES = "science"
TITLE = "Why does your voice sound strange on a recording?"
WHITE, DARK = (255, 255, 255), (25, 30, 45)
SKIN, BONE, AIR = (236, 190, 150), (250, 235, 200), (120, 200, 255)
# Scientific American, "Why does my voice sound different when it is recorded?": your voice reaches the inner ear
# two ways, through the air (ear canal, eardrum) and through the tissues/bones of the head straight to the cochlea;
# the bone-conducted route boosts deeper, lower-frequency vibrations; a recording eliminates the bone-conducted part,
# so it sounds thinner and higher to you. The Conversation (Neel Bhatt, UW Medicine, 17 May 2021): "internal bone
# conduction appears to boost the lower frequencies"; recordings "can sound thinner and higher pitched".
# Listeners only ever receive the air-conducted sound (they don't share your skull). Drawing is a simple cartoon.


def tag(d, y, s, col, g=1.0, size=50, kind="bold"):
    f = font(int(size * g) + 1, kind)
    tw = d.textlength(s, font=f)
    d.rounded_rectangle([540 - tw / 2 - 40, y - 50, 540 + tw / 2 + 40, y + 50], 40, fill=col)
    text_c(d, (540, y), s, f, DARK)


def head(d, cx, cy, s=1.0, skull=0.0):
    """Side-view head facing right. skull > 0 fades in a bone outline."""
    r = 190 * s
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=SKIN)
    d.polygon([(cx + r * 0.85, cy - 20 * s), (cx + r * 1.15, cy + 30 * s), (cx + r * 0.9, cy + 50 * s)], fill=SKIN)
    d.ellipse([cx + 70 * s, cy - 70 * s, cx + 100 * s, cy - 40 * s], fill=DARK)  # eye
    d.ellipse([cx - 60 * s, cy - 40 * s, cx - 10 * s, cy + 40 * s], fill=(215, 160, 125))  # ear
    d.arc([cx + 90 * s, cy + 40 * s, cx + 160 * s, cy + 100 * s], 20, 160, fill=DARK, width=max(2, int(8 * s)))
    if skull > 0:
        a = int(255 * skull)
        d.arc([cx - r * 0.8, cy - r * 0.8, cx + r * 0.8, cy + r * 0.8], 0, 360, fill=BONE + (a,),
              width=max(2, int(14 * s)))


def waves(d, x, y, t, col, n=3, dirn=1, s=1.0):
    for k in range(n):
        ph = (t * 1.2 + k / n) % 1.0
        rr = (30 + 110 * ph) * s
        a = int(255 * (1 - ph))
        if dirn > 0:
            d.arc([x - rr, y - rr, x + rr, y + rr], -40, 40, fill=col + (a,), width=max(2, int(8 * s)))
        else:
            d.arc([x - rr, y - rr, x + rr, y + rr], 140, 220, fill=col + (a,), width=max(2, int(8 * s)))


def s1(img, d, t, T, th):
    # phone playing back your voice
    g = ease(prog(t, 0, 0.5))
    d.rounded_rectangle([390, 330 + 30 * (1 - g), 690, 880 + 30 * (1 - g)], 40, fill=(40, 44, 60))
    d.rounded_rectangle([410, 370, 670, 840], 26, fill=(245, 247, 252))
    d.ellipse([490, 470, 590, 570], fill=(240, 90, 90))
    text_c(d, (540, 640), "my voice.m4a", font(30, "semi"), DARK)
    for k in range(9):
        h = 20 + 50 * abs(math.sin(t * 5 + k))
        d.rectangle([440 + k * 25, 740 - h / 2, 455 + k * 25, 740 + h / 2], fill=(120, 130, 160))
    waves(d, 700, 600, t, th["accent"], dirn=1)
    if t > 1.2:
        tag(d, 1060, "is that really me?", th["accent"], pop(prog(t, 1.2, 0.4)), 52)


def s2(img, d, t, T, th):
    head(d, 540, 640, 1.2)
    if t > 0.5:
        g = pop(prog(t, 0.5, 0.4))
        text_c(d, (540, 1000), "2 routes to your ears", font(int(66 * g) + 1), WHITE)


def s3(img, d, t, T, th):
    head(d, 540, 620, 1.2, skull=ease(prog(t, 1.2, 0.6)))
    # route 1: through the air, from mouth round to the ear
    k = ease(prog(t, 0.2, 1.0))
    pts = [(790, 700), (880, 820), (540, 900), (290, 760), (470, 620)]
    seg = int(k * (len(pts) - 1) * 10)
    path = []
    for i in range(seg + 1):
        u = i / 10
        j = min(int(u), len(pts) - 2)
        f = u - j
        path.append((pts[j][0] + (pts[j + 1][0] - pts[j][0]) * f, pts[j][1] + (pts[j + 1][1] - pts[j][1]) * f))
    if len(path) > 1:
        d.line(path, fill=AIR, width=10)
    text_c(d, (540, 300), "1. through the air", font(50), AIR)
    if t > 1.2:
        g = pop(prog(t, 1.2, 0.4))
        text_c(d, (540, 1080), "2. through your skull bones", font(int(50 * g) + 1), BONE)
        d.line([(720, 700), (620, 640), (520, 620)], fill=BONE, width=12)


def s4(img, d, t, T, th):
    head(d, 540, 560, 1.0, skull=1.0)
    d.line([(700, 620), (610, 580), (520, 560)], fill=BONE, width=12)
    if t > 0.4:
        g = pop(prog(t, 0.4, 0.4))
        text_c(d, (540, 860), "bone route boosts", font(int(56 * g) + 1, "semi"), WHITE)
        text_c(d, (540, 950), "LOW, deep sounds", font(int(70 * g) + 1), BONE)
    # low wave
    if t > 0.8:
        pts = [(160 + x * 8, 1090 + 45 * math.sin(x * 0.12 + t * 3)) for x in range(96)]
        d.line(pts, fill=BONE, width=8)


def s5(img, d, t, T, th):
    # microphone hears only the air route
    d.rounded_rectangle([480, 360, 600, 560], 60, fill=(200, 205, 220))
    d.rectangle([530, 560, 550, 680], fill=(200, 205, 220))
    d.rectangle([470, 680, 610, 700], fill=(200, 205, 220))
    waves(d, 380, 460, t, AIR, dirn=-1)
    text_c(d, (540, 780), "recording = air route only", font(48), AIR)
    if t > 0.8:
        g = pop(prog(t, 0.8, 0.4))
        pts = [(160 + x * 8, 950 + 35 * math.sin(x * 0.45 + t * 6)) for x in range(96)]
        d.line(pts, fill=AIR, width=6)
        text_c(d, (540, 1080), "thinner, higher", font(int(64 * g) + 1), WHITE)


def s6(img, d, t, T, th):
    # a friend listening
    head(d, 330, 600, 0.8)
    for cx in (780,):
        r = 150
        d.ellipse([cx - r, 600 - r, cx + r, 600 + r], fill=(200, 160, 130))
        d.ellipse([cx + 20, 580, cx + 70, 640], fill=(175, 130, 105))  # ear facing left
        d.ellipse([cx - 80, 540, cx - 55, 565], fill=DARK)
    waves(d, 500, 620, t, AIR, dirn=1, s=1.0)
    if t > 0.6:
        g = pop(prog(t, 0.6, 0.4))
        text_c(d, (540, 900), "others hear", font(int(56 * g) + 1, "semi"), WHITE)
        text_c(d, (540, 990), "only the air route", font(int(66 * g) + 1), AIR)


def s7(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.4))
    text_c(d, (540, 540), "Strange to you,", font(int(80 * g) + 1), WHITE)
    if t > 0.7:
        text_c(d, (540, 680), "normal to them.", font(int(80 * pop(prog(t, 0.7, 0.4))) + 1), th["accent"])


SCENES = [
    dict(say="Why does your voice sound so strange on a recording?", draw=s1),
    dict(say="When you speak, your voice reaches your ears two ways.", draw=s2),
    dict(say="Through the air, like everyone else hears it. And through the bones of your skull.", draw=s3),
    dict(say="That bone route boosts the low, deep sounds.", draw=s4),
    dict(say="A recording catches only the air route, so it sounds thinner and higher.", draw=s5),
    dict(say="Other people only ever hear the air route.", draw=s6),
    dict(say="Strange to you, normal to them.", draw=s7),
]

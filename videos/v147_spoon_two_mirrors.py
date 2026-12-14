import math
from engine import font, text_c, ease, pop, prog

SERIES = "science"
TITLE = "Why are you upside down in a spoon?"
WHITE, DARK = (255, 255, 255), (25, 30, 40)
STEEL, STEEL2, SHINE = (200, 205, 215), (140, 148, 165), (235, 240, 248)
RAY1, RAY2 = (255, 200, 80), (120, 200, 255)


def spoon(d, cx, cy, s=1.0, back=False):
    """Spoon bowl (an oval) with a handle going down."""
    d.rounded_rectangle([cx - 18 * s, cy + 150 * s, cx + 18 * s, cy + 360 * s], int(16 * s), fill=STEEL2)
    d.ellipse([cx - 120 * s, cy - 170 * s, cx + 120 * s, cy + 170 * s], fill=STEEL2)
    d.ellipse([cx - 108 * s, cy - 158 * s, cx + 108 * s, cy + 158 * s], fill=STEEL if not back else SHINE)
    if back:
        d.ellipse([cx - 70 * s, cy - 120 * s, cx - 20 * s, cy - 40 * s], fill=(255, 255, 255))


def face(d, cx, cy, s=1.0, flip=False):
    """A tiny face: hair on top, smile at the bottom. flip=True draws it upside down."""
    k = -1 if flip else 1
    d.ellipse([cx - 50 * s, cy - 60 * s, cx + 50 * s, cy + 60 * s], fill=(240, 190, 150))
    # hair
    hy = cy - k * 52 * s
    d.ellipse([cx - 52 * s, hy - 22 * s, cx + 52 * s, hy + 22 * s], fill=(40, 30, 30))
    # eyes
    ey = cy - k * 10 * s
    for ex in (-18, 18):
        d.ellipse([cx + ex * s - 6 * s, ey - 6 * s, cx + ex * s + 6 * s, ey + 6 * s], fill=DARK)
    # mouth
    my = cy + k * 28 * s
    if flip:
        d.arc([cx - 20 * s, my - 4 * s, cx + 20 * s, my + 22 * s], 200, 340, fill=(160, 60, 60), width=max(2, int(5 * s)))
    else:
        d.arc([cx - 20 * s, my - 22 * s, cx + 20 * s, my + 4 * s], 20, 160, fill=(160, 60, 60), width=max(2, int(5 * s)))


def s1(img, d, t, T, th):
    text_c(d, (540, 330), "Look into a spoon...", font(70), WHITE)
    g = pop(prog(t, 0.1, 0.5))
    spoon(d, 540, 640, 1.15 * g + 0.01)
    if t > 0.7:
        face(d, 540, 640, 0.9 * pop(prog(t, 0.7, 0.5)) + 0.01, flip=True)
    if t > 1.4:
        text_c(d, (540, 1150), "upside down?!", font(int(64 * pop(prog(t, 1.4, 0.5))) + 1), th["accent"])


def s2(img, d, t, T, th):
    text_c(d, (540, 330), "Flip it over", font(72), WHITE)
    g = ease(prog(t, 0.1, 0.6))
    # spin the spoon: squash horizontally while turning
    sx = abs(math.cos(g * math.pi)) * 0.9 + 0.1
    cx, cy = 540, 640
    d.rounded_rectangle([cx - 18 * sx, cy + 170, cx + 18 * sx, cy + 470], 16, fill=STEEL2)
    d.ellipse([cx - 135 * sx, cy - 190, cx + 135 * sx, cy + 190], fill=STEEL2)
    d.ellipse([cx - 122 * sx, cy - 178, cx + 122 * sx, cy + 178], fill=SHINE if g > 0.5 else STEEL)
    if g >= 1:
        face(d, cx, cy, 0.6, flip=False)
        text_c(d, (540, 1150), "right way up, but smaller", font(52, "semi"), th["soft"])


def s3(img, d, t, T, th):
    text_c(d, (540, 330), "Inside curves IN", font(72), WHITE)
    text_c(d, (540, 420), "CONCAVE mirror", font(66), th["accent"])
    # side view: a cave-shaped curve opening to the left
    g = ease(prog(t, 0.2, 0.7))
    d.arc([520, 540, 900, 1080], 270, 270 + 180 * g, fill=SHINE, width=16)
    if t > 1.0:
        text_c(d, (330, 810), "con-CAVE", font(int(60 * pop(prog(t, 1.0, 0.5))) + 1), th["soft"])
        text_c(d, (330, 890), "like a cave", font(int(44 * pop(prog(t, 1.0, 0.5))) + 1), WHITE)


def s4(img, d, t, T, th):
    text_c(d, (540, 330), "Rays cross over", font(72), WHITE)
    # mirror on the right (side view), object on the left
    d.arc([480, 500, 760, 1100], 310, 410, fill=SHINE, width=14)
    mx = 752  # approximate mirror surface x near centre
    # object: an upright arrow with head (top) and chin (bottom)
    d.line([(160, 640), (160, 880)], fill=WHITE, width=10)
    d.polygon([(160, 610), (135, 655), (185, 655)], fill=WHITE)
    text_c(d, (160, 580), "head", font(36, "semi"), RAY1)
    text_c(d, (160, 920), "chin", font(36, "semi"), RAY2)
    k = ease(prog(t, 0.3, 0.9))
    # head ray hits mirror high, comes back crossing to the low side; chin ray the other way
    for (y0, ym, y1, col) in ((640, 700, 960, RAY1), (880, 900, 600, RAY2)):
        x_a = 160 + (mx - 160) * min(1, k * 2)
        y_a = y0 + (ym - y0) * min(1, k * 2)
        d.line([(160, y0), (x_a, y_a)], fill=col, width=7)
        if k > 0.5:
            k2 = (k - 0.5) * 2
            d.line([(mx, ym), (mx - (mx - 380) * k2, ym + (y1 - ym) * k2)], fill=col, width=7)
    if t > 1.5:
        g = pop(prog(t, 1.5, 0.5))
        text_c(d, (540, 1110), "head ends up at the bottom", font(int(50 * g) + 1, "semi"), th["accent"])


def s5(img, d, t, T, th):
    text_c(d, (540, 330), "Back bulges OUT", font(72), WHITE)
    text_c(d, (540, 420), "CONVEX mirror", font(66), RAY2)
    g = ease(prog(t, 0.2, 0.7))
    d.arc([180, 540, 560, 1080], 270, 270 + 180 * g, fill=SHINE, width=16)
    if t > 1.0:
        p = pop(prog(t, 1.0, 0.5))
        face(d, 740, 760, 0.8 * p + 0.01)
        text_c(d, (740, 920), "always upright", font(int(48 * p) + 1, "semi"), WHITE)
        text_c(d, (740, 990), "and smaller", font(int(48 * p) + 1, "semi"), th["soft"])


def s6(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.5))
    text_c(d, (540, 340), "One spoon,", font(int(84 * g) + 1), WHITE)
    text_c(d, (540, 450), "two mirrors", font(int(84 * g) + 1), th["accent"])
    spoon(d, 330, 690, 0.75)
    face(d, 330, 690, 0.55, flip=True)
    spoon(d, 750, 690, 0.75, back=True)
    face(d, 750, 690, 0.4)
    text_c(d, (330, 1060), "concave", font(48, "semi"), th["accent"])
    text_c(d, (750, 1060), "convex", font(48, "semi"), RAY2)


SCENES = [
    dict(say="Look into a shiny steel spoon. Why are you upside down?", draw=s1),
    dict(say="Flip it over, and you're the right way up, but smaller.", draw=s2),
    dict(say="The inside of the spoon curves inward, like a cave. It's a concave mirror.", draw=s3),
    dict(say="Light from your head and chin reflects off it and crosses over, so your image flips.", draw=s4),
    dict(say="The back bulges outward. It's a convex mirror, and its image always stays upright.", draw=s5),
    dict(say="One spoon, two mirrors.", draw=s6),
]

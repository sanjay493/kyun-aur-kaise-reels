import math
from engine import font, text_c, ease, pop, prog

SERIES = "science"
TITLE = "Why do we always see the same side of the Moon?"
WHITE, DARK = (255, 255, 255), (25, 30, 45)
EARTH, LAND, MOON, CRATER, MARK = (80, 150, 240), (110, 200, 120), (225, 225, 215), (180, 180, 170), (255, 120, 90)


def tag(d, y, s, col, g=1.0, size=50):
    f = font(int(size * g) + 1)
    tw = d.textlength(s, font=f)
    d.rounded_rectangle([540 - tw / 2 - 40, y - 50, 540 + tw / 2 + 40, y + 50], 40, fill=col)
    text_c(d, (540, y), s, f, DARK)


def earth(d, cx, cy, r):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=EARTH)
    d.ellipse([cx - r * 0.5, cy - r * 0.6, cx + r * 0.2, cy - r * 0.05], fill=LAND)
    d.ellipse([cx + r * 0.05, cy + r * 0.1, cx + r * 0.6, cy + r * 0.6], fill=LAND)


def moon(d, cx, cy, r, face_ang, marked=True):
    """Moon with craters; a bright marker shows the 'face' pointing at angle face_ang (radians)."""
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=MOON)
    for ox, oy, rr in ((-0.3, -0.25, 0.2), (0.3, 0.2, 0.16), (-0.1, 0.4, 0.12)):
        d.ellipse([cx + (ox - rr) * r, cy + (oy - rr) * r, cx + (ox + rr) * r, cy + (oy + rr) * r], fill=CRATER)
    if marked:
        fx, fy = cx + 0.62 * r * math.cos(face_ang), cy + 0.62 * r * math.sin(face_ang)
        d.ellipse([fx - 0.28 * r, fy - 0.28 * r, fx + 0.28 * r, fy + 0.28 * r], fill=MARK)


def orbit(d, cx, cy, R, ang, spin_lock=True, show_ring=True, r=55):
    if show_ring:
        d.ellipse([cx - R, cy - R, cx + R, cy + R], outline=(255, 255, 255, 90), width=3)
    mx, my = cx + R * math.cos(ang), cy + R * math.sin(ang)
    face = ang + math.pi if spin_lock else -math.pi / 2
    moon(d, mx, my, r, face)
    return mx, my


def s1(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.5))
    moon(d, 540, 620, 220 * g + 1, t * 1.6, True)
    # spin arrow
    if t > 0.6:
        d.arc([280, 360, 800, 880], 200, 320, fill=th["accent"], width=10)
        q = math.radians(320)
        x, y = 540 + 260 * math.cos(q), 620 + 260 * math.sin(q)
        d.polygon([(x + 25, y + 10), (x - 20, y - 20), (x - 10, y + 28)], fill=th["accent"])
    if t > 1.4:
        tag(d, 1050, "it spins… yet one side?", th["accent"], pop(prog(t, 1.4, 0.4)), 48)


def s2(img, d, t, T, th):
    earth(d, 540, 680, 110)
    ang = -math.pi / 2 + 2 * math.pi * ease(prog(t, 0.2, 2.4))
    orbit(d, 540, 680, 330, ang, True)
    tag(d, 1120, "one orbit ≈ 27 days", th["accent"], pop(prog(t, 0.6, 0.4)), 50)


def s3(img, d, t, T, th):
    # Moon alone, turning once on its axis (marker goes all the way round)
    k = ease(prog(t, 0.2, 2.2))
    moon(d, 540, 640, 230, math.pi / 2 + 2 * math.pi * k)
    text_c(d, (540, 330), "one turn on its axis", font(52), WHITE)
    tag(d, 1060, "also ≈ 27 days", th["accent"], pop(prog(t, 0.6, 0.4)), 50)


def s4(img, d, t, T, th):
    earth(d, 540, 680, 110)
    ang = -math.pi / 2 + 2 * math.pi * ease(prog(t, 0.1, 2.6))
    mx, my = orbit(d, 540, 680, 330, ang, True)
    # sight line from Earth to the marked face
    d.line([(540, 680), (mx, my)], fill=(255, 255, 255, 120), width=4)
    earth(d, 540, 680, 110)
    tag(d, 1120, "same face toward Earth", th["accent"], pop(prog(t, 0.8, 0.4)), 48)


def s5(img, d, t, T, th):
    earth(d, 300, 660, 120)
    # stretched (bulging) Moon tugged by Earth's gravity
    k = ease(prog(t, 0.3, 1.2))
    cx, cy, r = 800, 660, 120
    d.ellipse([cx - r * (1 + 0.25 * k), cy - r * (1 - 0.1 * k), cx + r * (1 + 0.25 * k), cy + r * (1 - 0.1 * k)],
              fill=MOON)
    for i in range(3):
        x = 480 + i * 60 + (t * 80) % 60
        d.line([(x, 660), (x + 40, 660)], fill=th["accent"], width=8)
    d.polygon([(470, 660), (500, 640), (500, 680)], fill=th["accent"])
    text_c(d, (540, 380), "Earth's gravity", font(52), WHITE)
    text_c(d, (540, 450), "slowed its spin", font(52), th["accent"])
    if t > 1.3:
        tag(d, 1040, "tidal locking", th["accent"], pop(prog(t, 1.3, 0.4)), 54)


def s6(img, d, t, T, th):
    # top view: a chair in the middle, a person walking round while facing it
    cx, cy, R = 540, 700, 300
    d.rounded_rectangle([cx - 60, cy - 60, cx + 60, cy + 60], 14, fill=th["accent"])
    d.rounded_rectangle([cx - 60, cy - 85, cx + 60, cy - 55], 10, fill=(200, 140, 80))
    d.ellipse([cx - R, cy - R, cx + R, cy + R], outline=(255, 255, 255, 90), width=3)
    ang = -math.pi / 2 + 2 * math.pi * ease(prog(t, 0.2, 2.4))
    px, py = cx + R * math.cos(ang), cy + R * math.sin(ang)
    d.ellipse([px - 50, py - 50, px + 50, py + 50], fill=(240, 190, 150))
    fx, fy = px - 35 * math.cos(ang), py - 35 * math.sin(ang)  # nose points at the chair
    d.ellipse([fx - 14, fy - 14, fx + 14, fy + 14], fill=MARK)
    text_c(d, (540, 300), "face the chair, walk round", font(46), WHITE)
    if t > 1.5:
        text_c(d, (540, 1110), "you turned once too!", font(50), th["accent"])


SCENES = [
    dict(say="The Moon does spin. So why do we only see one side?", draw=s1),
    dict(say="It takes about twenty-seven days to go once around Earth.",
         show="It takes about 27 days to go once around Earth.", draw=s2),
    dict(say="And in that same time, it turns exactly once on its axis.", draw=s3),
    dict(say="So the same side always faces Earth.", draw=s4),
    dict(say="Earth's gravity slowed its spin long ago, until the two matched. That's called tidal locking.", draw=s5),
    dict(say="Walk around a chair while facing it. You turn once too.", draw=s6),
]

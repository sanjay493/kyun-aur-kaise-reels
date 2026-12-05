import math
from engine import font, text_c, ease, pop, prog, clamp, W

SERIES = "science"
TITLE = "Why the Moon looks huge near the horizon"
WHITE, DARK = (255, 255, 255), (20, 30, 40)
MOON, MOON2 = (255, 236, 190), (230, 205, 150)
SKY = (18, 28, 60)
CITY = (12, 16, 30)
RED, GREEN = (255, 95, 95), (90, 210, 120)


def moon(d, x, y, r, col=MOON):
    d.ellipse([x - r, y - r, x + r, y + r], fill=col)
    c2 = MOON2 + ((col[3],) if len(col) == 4 else ())
    for dx, dy, rr in ((-0.3, -0.2, 0.18), (0.25, 0.15, 0.22), (-0.05, 0.4, 0.12)):
        d.ellipse([x + dx * r - rr * r, y + dy * r - rr * r, x + dx * r + rr * r, y + dy * r + rr * r], fill=c2)


def skyline(d, y0, x0=100, x1=980):
    d.rectangle([x0, y0, x1, y0 + 120], fill=CITY)
    xs = [(100, 70, 120), (180, 60, 190), (250, 90, 90), (350, 50, 230), (410, 100, 140),
          (520, 60, 70), (590, 80, 200), (680, 70, 110), (760, 50, 260), (820, 90, 150), (920, 60, 100)]
    for x, w, h in xs:
        if x >= x0 and x + w <= x1 + 1:
            d.rectangle([x, y0 - h, x + w, y0], fill=CITY)
            for wy in range(int(y0 - h + 20), int(y0 - 10), 40):
                d.rectangle([x + 12, wy, x + 22, wy + 14], fill=(255, 210, 120, 160))


def s1(img, d, t, T, th):
    d.rounded_rectangle([100, 420, 980, 1180], 40, fill=SKY)
    # rising: huge moon low, then a small moon high
    k = ease(prog(t, 1.4, 1.4))
    if k < 1:
        g = 1 - k
        moon(d, 640, 830, 170, MOON + (int(255 * g),))
    if k > 0:
        moon(d, 360, 560, 70, MOON + (int(255 * k),))
    skyline(d, 1060)
    text_c(d, (540, 330), "Moonrise: HUGE" if k < 0.5 else "Hours later: small", font(66, "bold"), WHITE)
    if t > 2.4:
        g = pop(prog(t, 2.4, 0.5))
        text_c(d, (720, 600), "Did it shrink?", font(int(56 * g) + 1, "bold"), th["accent"])


def photo(d, x, y, low, th):
    d.rounded_rectangle([x - 190, y - 250, x + 190, y + 250], 20, fill=(240, 240, 240))
    d.rectangle([x - 165, y - 225, x + 165, y + 190], fill=SKY)
    if low:
        moon(d, x, y + 110, 45)
        d.rectangle([x - 165, y + 150, x + 165, y + 190], fill=CITY)
        d.rectangle([x - 120, y + 110, x - 80, y + 150], fill=CITY)
        d.rectangle([x + 60, y + 90, x + 110, y + 150], fill=CITY)
    else:
        moon(d, x, y - 120, 45)
    text_c(d, (x, y + 222), "low" if low else "high", font(36, "bold"), DARK)


def s2(img, d, t, T, th):
    text_c(d, (540, 320), "Same zoom, two photos", font(60, "bold"), WHITE)
    g1 = pop(prog(t, 0.1, 0.5))
    g2 = pop(prog(t, 0.5, 0.5))
    if g1 > 0.3:
        photo(d, 300, 720, True, th)
    if g2 > 0.3:
        photo(d, 780, 720, False, th)
    if t > 1.3:
        g = pop(prog(t, 1.3, 0.5))
        text_c(d, (540, 1080), "SAME width", font(int(80 * g) + 1, "bold"), th["accent"])


def s3(img, d, t, T, th):
    text_c(d, (540, 320), "The arm's-length test", font(60, "bold"), WHITE)
    d.rounded_rectangle([100, 420, 980, 1180], 40, fill=SKY)
    moon(d, 540, 620, 60)
    # outstretched finger rising from below
    k = ease(prog(t, 0.3, 0.9))
    fy = 1180 - 620 * k
    d.rounded_rectangle([480, fy, 600, 1180], 55, fill=(240, 190, 150))
    # fingernail
    d.rounded_rectangle([497, fy + 16, 583, fy + 120], 40, fill=(255, 215, 200), outline=(220, 160, 140), width=3)
    if t > 1.4:
        g = pop(prog(t, 1.4, 0.5))
        text_c(d, (540, 470), "nail covers the Moon", font(int(48 * g) + 1, "bold"), th["accent"])
        text_c(d, (800, 900), "low or high", font(int(48 * g) + 1, "bold"), WHITE)


def s4(img, d, t, T, th):
    # head silhouette with a thought: big moon vs real moon
    d.ellipse([340, 460, 740, 860], fill=(60, 80, 110))
    d.rounded_rectangle([420, 820, 660, 1000], 60, fill=(60, 80, 110))
    g = 0.5 + 0.5 * math.sin(t * 3)
    moon(d, 540, 650, 90 + 10 * g)
    text_c(d, (540, 320), "The change is in your head", font(56, "bold"), WHITE)
    if t > 0.8:
        gg = pop(prog(t, 0.8, 0.5))
        text_c(d, (540, 1100), "the Moon illusion", font(int(74 * gg) + 1, "bold"), th["accent"])


def s5(img, d, t, T, th):
    text_c(d, (540, 320), "But WHY does the brain", font(58, "bold"), WHITE)
    text_c(d, (540, 400), "do this?", font(58, "bold"), WHITE)
    d.ellipse([340, 520, 740, 920], fill=(60, 80, 110))
    d.rounded_rectangle([420, 880, 660, 1060], 60, fill=(60, 80, 110))
    for i, (x, y, st) in enumerate(((300, 560, 0.3), (790, 600, 0.7), (250, 820, 1.1), (840, 850, 1.5))):
        if t > st:
            g = pop(prog(t, st, 0.5))
            bob = 8 * math.sin(t * 3 + i)
            text_c(d, (x, y + bob), "?", font(int(100 * g) + 1, "bold"), th["accent"])
    if t > 1.8:
        g = pop(prog(t, 1.8, 0.5))
        text_c(d, (540, 1130), "still debated", font(int(66 * g) + 1, "bold"), th["accent"])


def s6(img, d, t, T, th):
    d.rounded_rectangle([90, 420, W - 90, 1100], 50, fill=(255, 255, 255, 30), outline=th["accent"], width=6)
    g = pop(prog(t, 0.1, 0.5))
    text_c(d, (540, 560), "Your eyes can", font(int(66 * g) + 1, "bold"), WHITE)
    text_c(d, (540, 650), "fool you.", font(int(66 * g) + 1, "bold"), WHITE)
    if t > 0.9:
        g2 = pop(prog(t, 0.9, 0.5))
        text_c(d, (540, 820), "Test before", font(int(78 * g2) + 1, "bold"), th["accent"])
        text_c(d, (540, 930), "you trust.", font(int(78 * g2) + 1, "bold"), th["accent"])


SCENES = [
    dict(say="A rising full Moon looks huge. Hours later, high up, it looks small. Did it shrink?", draw=s1),
    dict(say="No. Photograph it low and high at the same zoom: same width.", draw=s2),
    dict(say="Hold out your arm: your fingernail covers it, low or high.", draw=s3),
    dict(say="The change happens in your brain: the Moon illusion.", draw=s4),
    dict(say="Scientists still don't fully agree why.", draw=s5),
    dict(say="Your eyes can fool you. Test before you trust.", draw=s6),
]

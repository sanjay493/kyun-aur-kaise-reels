import math
from engine import font, text_c, ease, pop, prog

SERIES = "science"
TITLE = "You see the Sun before it actually rises"
WHITE, DARK = (255, 255, 255), (25, 30, 45)
SUN, EARTH, SKY1, SKY2 = (255, 200, 70), (70, 140, 90), (60, 110, 170), (30, 60, 110)
# NCERT Class 10 Science, "The Human Eye and the Colourful World" (atmospheric refraction): the Sun is visible about
# 2 minutes before the actual sunrise and about 2 minutes after the actual sunset; light passes from rarer to
# denser air near the ground and is bent. Diagram not to scale.


def tag(d, y, s, col, g=1.0, size=50, kind="bold"):
    f = font(int(size * g) + 1, kind)
    tw = d.textlength(s, font=f)
    d.rounded_rectangle([540 - tw / 2 - 40, y - 50, 540 + tw / 2 + 40, y + 50], 40, fill=col)
    text_c(d, (540, y), s, f, DARK)


def scene_base(d):
    """Side view: a big curve of Earth at the bottom, air above it, observer on the left."""
    # top of a huge circle (centre far below), clipped to the stage so it stays above the subtitles
    pts = [(x, 1000 + (x - 540) ** 2 / 3000) for x in range(-20, 1101, 20)]
    d.polygon(pts + [(1100, 1200), (-20, 1200)], fill=EARTH)
    # observer
    x, y = 300, 980
    d.ellipse([x - 18, y - 80, x + 18, y - 44], fill=(240, 190, 150))
    d.line([(x, y - 44), (x, y - 2)], fill=WHITE, width=10)


def horizon(d, show_label=True):
    d.line([(300, 960), (1060, 960)], fill=(255, 255, 255, 140), width=4)
    if show_label:
        d.text((480, 925), "horizon", font=font(34, "semi"), fill=(255, 255, 255, 200), anchor="lm")


def s1(img, d, t, T, th):
    scene_base(d)
    horizon(d)
    # sun appears on the horizon while a clock ticks "2 min early"
    k = ease(prog(t, 0.3, 1.0))
    d.ellipse([880 - 70, 930 - 70 * k - 10, 880 + 70, 930 + 140 - 70 * k - 10], fill=SUN)
    # clock
    cx, cy = 540, 470
    d.ellipse([cx - 120, cy - 120, cx + 120, cy + 120], fill=(255, 255, 255, 40), outline=WHITE, width=6)
    a = -math.pi / 2 + t * 1.6
    d.line([(cx, cy), (cx + 90 * math.cos(a), cy + 90 * math.sin(a))], fill=th["accent"], width=10)
    d.line([(cx, cy), (cx, cy - 60)], fill=WHITE, width=10)
    if t > 1.0:
        tag(d, 700, "≈ 2 minutes early", th["accent"], pop(prog(t, 1.0, 0.4)), 54, "sym")


def s2(img, d, t, T, th):
    # air layers: thin up high, dense near the ground (dots)
    rows = [(380, 6, "thinner air"), (600, 12, None), (820, 22, "denser air")]
    for k, (y, n, lab) in enumerate(rows):
        g = ease(prog(t, 0.2 + 0.3 * k, 0.4))
        for j in range(int(n * g)):
            x = 120 + (j * 840 / n) + 20 * math.sin(j * 1.7 + t)
            yy = y + 40 * math.sin(j * 2.3)
            d.ellipse([x - 12, yy - 12, x + 12, yy + 12], fill=(150, 200, 255))
        if lab and g > 0.5:
            text_c(d, (540, y + 110), lab, font(46, "semi"), WHITE)
    d.rectangle([60, 1060, 1020, 1120], fill=EARTH)
    text_c(d, (540, 1090), "ground", font(36, "semi"), WHITE)


def s3(img, d, t, T, th):
    # a straight ray bending as it enters denser air (stepped layers)
    for k in range(4):
        y0 = 360 + k * 180
        d.rectangle([80, y0, 1000, y0 + 180], fill=(150, 200, 255, 15 + 22 * k))
    pts = [(960, 360), (760, 540), (600, 720), (480, 900), (400, 1080)]
    k = ease(prog(t, 0.2, 1.2))
    n = 1 + k * (len(pts) - 1)
    for j in range(min(int(n), len(pts) - 1)):
        d.line([pts[j], pts[j + 1]], fill=SUN, width=12)
    if n % 1 and int(n) < len(pts) - 1:
        a, b = pts[int(n)], pts[int(n) + 1]
        f = n % 1
        d.line([a, (a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f)], fill=SUN, width=12)
    if t > 1.4:
        tag(d, 1140, "atmospheric refraction", th["accent"], pop(prog(t, 1.4, 0.4)), 52)


def s4(img, d, t, T, th):
    scene_base(d)
    horizon(d, False)
    # real sun below the horizon (dashed), apparent sun above it, curved ray to the eye
    rx, ry = 900, 1010
    for k in range(16):
        a = k * math.pi / 8
        d.arc([rx - 60, ry - 60, rx + 60, ry + 60], math.degrees(a), math.degrees(a) + 12, fill=SUN, width=6)
    d.text((rx, ry + 100), "real Sun", font=font(36, "semi"), fill=WHITE, anchor="mm")
    k = ease(prog(t, 0.3, 1.0))
    pts = []
    for j in range(31):
        u = j / 30
        x = rx - 60 + (300 - (rx - 60)) * u
        y = ry - 10 + (905 - (ry - 10)) * u - 90 * math.sin(math.pi * u)
        pts.append((x, y))
    m = max(2, int(len(pts) * k))
    d.line(pts[:m], fill=SUN, width=8)
    if t > 1.2:
        g = pop(prog(t, 1.2, 0.4))
        ax, ay = 900, 830
        d.ellipse([ax - 60 * g, ay - 60 * g, ax + 60 * g, ay + 60 * g], fill=SUN)
        d.line([(300, 905), (ax - 60, ay + 10)], fill=(255, 255, 255, 120), width=4)
        text_c(d, (ax, ay - 110), "what you see", font(40, "semi"), th["accent"])
    text_c(d, (540, 380), "not to scale", font(32, "reg"), th["soft"])


def s5(img, d, t, T, th):
    scene_base(d)
    horizon(d)
    # sunset: sun sinks but stays visible
    k = ease(prog(t, 0.1, 1.4))
    d.ellipse([820 - 70, 830 + 70 * k - 70, 820 + 70, 830 + 70 * k + 70], fill=(255, 150, 70))
    scene_base(d)  # redraw the ground over the sinking Sun
    horizon(d)
    if t > 0.9:
        tag(d, 520, "≈ 2 minutes later", th["accent"], pop(prog(t, 0.9, 0.4)), 54, "sym")


def s6(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.4))
    text_c(d, (330, 520), "+2 min", font(int(90 * g) + 1), th["accent"])
    text_c(d, (330, 630), "sunrise", font(44, "semi"), WHITE)
    text_c(d, (750, 520), "+2 min", font(int(90 * g) + 1), th["accent"])
    text_c(d, (750, 630), "sunset", font(44, "semi"), WHITE)
    if t > 0.8:
        tag(d, 860, "bent light = a longer day", th["accent"], pop(prog(t, 0.8, 0.4)), 52)


SCENES = [
    dict(say="You see the Sun about two minutes before it actually rises.",
         show="You see the Sun about 2 minutes before it actually rises.", draw=s1),
    dict(say="Air near the ground is denser than air higher up.", draw=s2),
    dict(say="Sunlight bends as it passes into denser air: atmospheric refraction.", draw=s3),
    dict(say="So light from a Sun still below the horizon curves down to your eyes.", draw=s4),
    dict(say="At sunset, it stays visible about two minutes longer.",
         show="At sunset, it stays visible about 2 minutes longer.", draw=s5),
    dict(say="Bent sunlight gives us a slightly longer day.", draw=s6),
]

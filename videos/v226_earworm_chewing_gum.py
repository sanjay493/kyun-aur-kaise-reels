from engine import font, text_c, ease, pop, prog
import math

SERIES = "teen"
TITLE = "Song stuck in your head? Try chewing gum"
WHITE, DARK = (255, 255, 255), (25, 30, 45)
SKIN, GUM = (236, 190, 150), (255, 150, 200)
# University of Reading press release, 28 Apr 2015 (Beaman et al., Quarterly Journal of Experimental Psychology):
# 98 volunteers heard catchy songs ("Play Hard", David Guetta; "Payphone", Maroon 5), then for three minutes tried
# not to think of them, pressing a key each time they did; chewing gum "reduced the amount they 'heard' the song by
# one third" compared with no activity / finger tapping. Suggested reason (Dr Phil Beaman): gum may interfere with
# our own "inner speech"; more research needed. A recent poll cited there: over 90% of people get earworms at least
# once a week. No song titles or lyrics are shown on screen.


def tag(d, y, s, col, g=1.0, size=50, kind="bold"):
    f = font(int(size * g) + 1, kind)
    tw = d.textlength(s, font=f)
    d.rounded_rectangle([540 - tw / 2 - 40, y - 50, 540 + tw / 2 + 40, y + 50], 40, fill=col)
    text_c(d, (540, y), s, f, DARK)


def note(d, x, y, s, col):
    d.ellipse([x - 22 * s, y - 16 * s, x + 22 * s, y + 16 * s], fill=col)
    d.rectangle([x + 16 * s, y - 80 * s, x + 24 * s, y], fill=col)
    d.polygon([(x + 24 * s, y - 80 * s), (x + 60 * s, y - 60 * s), (x + 24 * s, y - 50 * s)], fill=col)


def head(d, cx, cy, t, chew=0.0, s=1.0):
    r = 200 * s
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=SKIN)
    d.ellipse([cx - 80 * s, cy - 50 * s, cx - 50 * s, cy - 20 * s], fill=DARK)
    d.ellipse([cx + 50 * s, cy - 50 * s, cx + 80 * s, cy - 20 * s], fill=DARK)
    m = 10 + 20 * abs(math.sin(t * 8)) * chew
    d.rounded_rectangle([cx - 50 * s, cy + 70 * s, cx + 50 * s, cy + (80 + m) * s], 10, fill=(150, 60, 70))


def loop(d, cx, cy, t, col, R=150, n=5, size=0.8):
    for k in range(n):
        a = t * 1.6 + k * 2 * math.pi / n
        note(d, cx + R * math.cos(a), cy + R * 0.45 * math.sin(a), size, col)


def s1(img, d, t, T, th):
    head(d, 540, 760, t)
    loop(d, 540, 470, t, th["accent"])
    if t > 1.4:
        g = pop(prog(t, 1.4, 0.4))
        d.rounded_rectangle([700, 900, 900, 980], 30, fill=GUM)
        text_c(d, (800, 940), "gum?", font(int(44 * g) + 1), DARK)


def s2(img, d, t, T, th):
    # 10 little heads, 9 with a note
    for k in range(10):
        st = 0.1 + 0.08 * k
        if t > st:
            g = pop(prog(t, st, 0.3))
            x = 180 + (k % 5) * 180
            y = 480 + (k // 5) * 260
            d.ellipse([x - 60 * g, y - 60 * g, x + 60 * g, y + 60 * g], fill=SKIN)
            if k < 9:
                note(d, x + 35, y - 80, 0.55 * g, th["accent"])
    if t > 1.3:
        g = pop(prog(t, 1.3, 0.4))
        text_c(d, (540, 1000), "over 9 in 10 people, weekly", font(int(56 * g) + 1), WHITE)


def s3(img, d, t, T, th):
    text_c(d, (540, 330), "University of Reading, UK", font(48, "semi"), th["soft"])
    g = pop(prog(t, 0.2, 0.4))
    text_c(d, (540, 490), "98", font(int(150 * g) + 1), th["accent"])
    text_c(d, (540, 620), "volunteers", font(int(56 * g) + 1), WHITE)
    if t > 0.9:
        # headphones playing
        g2 = pop(prog(t, 0.9, 0.4))
        d.arc([420, 730, 660, 970], 180, 360, fill=WHITE, width=int(16 * g2) + 1)
        d.rounded_rectangle([400, 840, 450, 940], 16, fill=WHITE)
        d.rounded_rectangle([630, 840, 680, 940], 16, fill=WHITE)
        note(d, 760, 880, 0.7, th["accent"])
        text_c(d, (540, 1060), "heard catchy pop songs", font(int(48 * g2) + 1, "semi"), WHITE)


def s4(img, d, t, T, th):
    # bars: song "heard", no gum vs gum
    base = 1000
    hmax = 480
    k = ease(prog(t, 0.2, 0.8))
    d.rounded_rectangle([230, base - hmax * k, 450, base], 20, fill=th["soft"])
    text_c(d, (340, base + 60), "no gum", font(44, "semi"), WHITE)
    if t > 0.7:
        k2 = ease(prog(t, 0.7, 0.8))
        d.rounded_rectangle([630, base - hmax * 2 / 3 * k2, 850, base], 20, fill=GUM)
        text_c(d, (740, base + 60), "chewing gum", font(44, "semi"), WHITE)
    text_c(d, (540, 330), "times the song popped up", font(46, "semi"), th["soft"])
    if t > 1.5:
        tag(d, 440, "about ⅓ less", th["accent"], pop(prog(t, 1.5, 0.4)), 54, "sym")


def s5(img, d, t, T, th):
    head(d, 540, 700, t, chew=1.0)
    # speech bubble of inner voice fading
    a = int(255 * (0.5 + 0.5 * math.cos(t * 3)))
    d.ellipse([650, 330, 930, 500], fill=(255, 255, 255, max(40, a // 2)))
    note(d, 790, 430, 0.6, th["accent"] + (a,))
    text_c(d, (540, 1000), "may block your inner voice", font(50, "semi"), WHITE)
    text_c(d, (540, 1080), "(the one that sings along)", font(40, "reg"), th["soft"])


def s6(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.4))
    text_c(d, (540, 520), "Jaw busy,", font(int(90 * g) + 1), WHITE)
    if t > 0.6:
        text_c(d, (540, 660), "loop weaker.", font(int(90 * pop(prog(t, 0.6, 0.4))) + 1), th["accent"])


SCENES = [
    dict(say="A song stuck on loop in your head? Try chewing gum.", draw=s1),
    dict(say="More than nine in ten people get these earworms at least once a week.", draw=s2),
    dict(say="In a University of Reading study, ninety-eight volunteers heard catchy pop songs.",
         show="In a University of Reading study, 98 volunteers heard catchy pop songs.", draw=s3),
    dict(say="Those who then chewed gum heard the song in their head about a third less often.", draw=s4),
    dict(say="Chewing may block your inner voice, the one that silently sings along.", draw=s5),
    dict(say="Jaw busy, loop weaker.", draw=s6),
]

from engine import font, text_c, ease, pop, prog

SERIES = "safe"
TITLE = "The padlock doesn't mean a site is safe"
WHITE, DARK = (255, 255, 255), (25, 30, 45)
RED, GREEN, GREY, LOCK = (240, 80, 80), (120, 220, 130), (120, 130, 150), (250, 196, 70)
# Addresses on screen are invented examples (".example" is a reserved test domain), not real sites.


def tag(d, y, s, col, g=1.0, size=50):
    f = font(int(size * g) + 1)
    tw = d.textlength(s, font=f)
    d.rounded_rectangle([540 - tw / 2 - 40, y - 50, 540 + tw / 2 + 40, y + 50], 40, fill=col)
    text_c(d, (540, y), s, f, DARK)


def padlock(d, cx, cy, s=1.0, col=LOCK):
    d.arc([cx - 30 * s, cy - 62 * s, cx + 30 * s, cy + 2 * s], 180, 360, fill=col, width=max(1, int(11 * s)))
    d.line([(cx - 30 * s, cy - 30 * s), (cx - 30 * s, cy)], fill=col, width=max(1, int(11 * s)))
    d.line([(cx + 30 * s, cy - 30 * s), (cx + 30 * s, cy)], fill=col, width=max(1, int(11 * s)))
    d.rounded_rectangle([cx - 45 * s, cy - 8 * s, cx + 45 * s, cy + 58 * s], int(10 * s), fill=col)


def bar(d, y, url, g=1.0, hl=None):
    d.rounded_rectangle([110, y - 60, 970, y + 60], 60, fill=WHITE)
    padlock(d, 175, y - 6, 0.55)
    f = font(int(40 * g) + 1, "semi")
    x = 230
    for i, ch in enumerate(url):
        d.text((x, y), ch, font=f, fill=(RED if hl and i in hl else DARK), anchor="lm")
        x += d.textlength(ch, font=f)


def s1(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.5))
    padlock(d, 540, 560, 3.0 * g + 0.01)
    if t > 0.9:
        bar(d, 860, "https://yourbank.example", pop(prog(t, 0.9, 0.4)))
    if t > 1.6:
        tag(d, 1060, "safe site?", th["accent"], pop(prog(t, 1.6, 0.4)), 54)


def s2(img, d, t, T, th):
    # you -> scrambled data -> site; a snoop in the middle sees nothing
    text_c(d, (180, 420), "you", font(48), WHITE)
    text_c(d, (900, 420), "website", font(48), WHITE)
    d.line([(180, 520), (900, 520)], fill=th["soft"], width=6)
    k = ease(prog(t, 0.2, 1.6))
    x = 200 + 680 * k
    d.rounded_rectangle([x - 90, 480, x + 90, 560], 20, fill=LOCK)
    text_c(d, (x, 520), "#@%&*", font(36, "sym"), DARK)
    if t > 0.9:
        g = pop(prog(t, 0.9, 0.4))
        d.ellipse([480 - 70 * g, 680 - 70 * g, 600 + 70 * g, 800 + 70 * g], fill=GREY)
        text_c(d, (540, 740), "?", font(int(90 * g) + 1), WHITE)
        text_c(d, (540, 900), "can't read or change it", font(int(42 * g) + 1, "semi"), WHITE)
    if t > 1.7:
        tag(d, 1060, "lock = encrypted", th["accent"], pop(prog(t, 1.7, 0.4)), 52)


def s3(img, d, t, T, th):
    bar(d, 420, "https://yourbank.example")
    text_c(d, (540, 520), "real", font(40, "semi"), GREEN)
    if t > 0.6:
        g = pop(prog(t, 0.6, 0.4))
        bar(d, 700, "https://yourbamk-login.example", g)
        text_c(d, (540, 800), "fake, but it has a lock too", font(int(40 * g) + 1, "semi"), RED)
    if t > 1.6:
        d.rounded_rectangle([150, 920, 930, 1100], 30, fill=WHITE)
        text_c(d, (540, 975), "Google: nearly all phishing", font(40, "semi"), DARK)
        text_c(d, (540, 1040), "sites use HTTPS", font(40, "semi"), DARK)


def s4(img, d, t, T, th):
    url = "https://yourbamk-login.example"
    hl = set(range(12, 16)) if t > 0.8 else None
    bar(d, 480, url, 1.0, hl)
    if t > 0.8:
        g = pop(prog(t, 0.8, 0.4))
        text_c(d, (540, 620), "“bamk”, not “bank”", font(int(52 * g) + 1, "sym"), RED)
    if t > 1.5:
        tag(d, 900, "read the address first", th["accent"], pop(prog(t, 1.5, 0.4)), 50)


def s5(img, d, t, T, th):
    padlock(d, 540, 520, 2.2)
    g = pop(prog(t, 0.3, 0.4))
    d.rounded_rectangle([200, 740, 880, 860], 40, fill=WHITE)
    text_c(d, (540, 800), "private ✓", font(int(60 * g) + 1, "sym"), (40, 150, 70))
    if t > 1.1:
        g = pop(prog(t, 1.1, 0.4))
        d.rounded_rectangle([200, 900, 880, 1020], 40, fill=WHITE)
        text_c(d, (540, 960), "trustworthy ✗", font(int(60 * g) + 1, "sym"), RED)


SCENES = [
    dict(say="See a padlock next to a website's address? That doesn't mean the site is safe.", draw=s1),
    dict(say="The lock only means your connection is encrypted. No one in between can read or change the data.",
         draw=s2),
    dict(say="But a fake site can have a lock too. Google says nearly all phishing sites use H.T.T.P.S.",
         show="But a fake site can have a lock too. Google says nearly all phishing sites use HTTPS.", draw=s3),
    dict(say="So check the address itself, letter by letter, before you type a password.", draw=s4),
    dict(say="The lock means private, not trustworthy.", draw=s5),
]

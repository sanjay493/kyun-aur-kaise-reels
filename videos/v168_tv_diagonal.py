from engine import font, text_c, ease, pop, prog

SERIES = "maths"
TITLE = "Is a 32-inch TV 32 inches wide?"
WHITE, DARK = (255, 255, 255), (25, 30, 45)
SCREEN, FRAME = (40, 70, 120), (20, 20, 28)
RED, CYAN, GREEN = (255, 110, 110), (110, 215, 255), (130, 230, 140)

# TV drawn at 25 px per inch: 27.9 x 15.7 in -> 697 x 392 px
X0, Y0, X1, Y1 = 192, 470, 889, 862


def tv(d, stand=True):
    d.rounded_rectangle([X0 - 22, Y0 - 22, X1 + 22, Y1 + 22], 18, fill=FRAME)
    d.rectangle([X0, Y0, X1, Y1], fill=SCREEN)
    if stand:
        d.rectangle([520, Y1 + 22, 560, Y1 + 90], fill=FRAME)
        d.rounded_rectangle([420, Y1 + 80, 660, Y1 + 105], 10, fill=FRAME)


def dline(d, a, b, k, col, w=10):
    x = a[0] + (b[0] - a[0]) * k
    y = a[1] + (b[1] - a[1]) * k
    if k > 0:
        d.line([a, (x, y)], fill=col, width=w)


def s1(img, d, t, T, th):
    tv(d)
    k = ease(prog(t, 0.3, 1.0))
    dline(d, (X0, 380), (X1, 380), k, CYAN)
    text_c(d, (540, 330), "32 inches wide?", font(54), WHITE)
    if t > 1.4:
        g = pop(prog(t, 1.4, 0.5))
        text_c(d, (540, 665), "?", font(int(200 * g) + 1), th["accent"])


def s2(img, d, t, T, th):
    tv(d)
    k = ease(prog(t, 0.2, 1.2))
    dline(d, (X0, Y1), (X1, Y0), k, th["accent"], 12)
    for (x, y) in ((X0, Y1), (X1, Y0)):
        d.ellipse([x - 14, y - 14, x + 14, y + 14], fill=th["accent"])
    if t > 1.2:
        g = pop(prog(t, 1.2, 0.5))
        d.rounded_rectangle([160, 1000, 920, 1110], 40, fill=th["accent"])
        text_c(d, (540, 1055), "corner to corner = 32\"", font(int(50 * g) + 1, "sym"), DARK)
    text_c(d, (540, 330), "screen only, not the frame", font(42, "semi"), th["soft"])


def s3(img, d, t, T, th):
    tv(d, stand=False)
    d.line([(X0, Y1), (X1, Y1)], fill=CYAN, width=12)
    d.line([(X1, Y1), (X1, Y0)], fill=RED, width=12)
    d.line([(X0, Y1), (X1, Y0)], fill=th["accent"], width=12)
    d.rectangle([X1 - 40, Y1 - 40, X1, Y1], outline=WHITE, width=5)
    g = pop(prog(t, 0.4, 0.5))
    d.rounded_rectangle([210, 990, 870, 1110], 40, fill=WHITE)
    text_c(d, (540, 1050), "a right triangle!", font(int(60 * g) + 1), DARK)


def s4(img, d, t, T, th):
    tv(d, stand=False)
    text_c(d, (540, 340), "16 : 9 screen", font(60, "sym"), WHITE)
    k1 = ease(prog(t, 0.3, 0.8))
    dline(d, (X0, Y1 + 70), (X1, Y1 + 70), k1, CYAN)
    if k1 >= 1:
        text_c(d, (540, Y1 + 130), "width ≈ 27.9\"", font(50, "sym"), CYAN)
    k2 = ease(prog(t, 1.2, 0.8))
    dline(d, (X1 + 55, Y1), (X1 + 55, Y0), k2, RED)
    if k2 >= 1:
        d.rounded_rectangle([X0 + 60, 620, X0 + 520, 720], 30, fill=(255, 255, 255, 230))
        text_c(d, (X0 + 290, 670), "height ≈ 15.7\"", font(50, "sym"), (200, 50, 50))


def s5(img, d, t, T, th):
    text_c(d, (540, 340), "Baudhayana–Pythagoras", font(54), th["accent"])
    rows = [("27.9²", "≈ 778", CYAN), ("+ 15.7²", "≈ 246", RED), ("= 1024", "= 32²", th["accent"])]
    for i, (a, b, col) in enumerate(rows):
        g = pop(prog(t, 0.3 + 0.6 * i, 0.5))
        y = 520 + i * 170
        d.rounded_rectangle([150, y - 65, 930, y + 65], 36, fill=(255, 255, 255, 40), outline=col, width=5)
        text_c(d, (370, y), a, font(int(66 * g) + 1, "sym"), WHITE)
        text_c(d, (720, y), b, font(int(66 * g) + 1, "sym"), col)
    if t > 2.2:
        g = pop(prog(t, 2.2, 0.5))
        text_c(d, (540, 1060), "width² + height² = diagonal²", font(int(46 * g) + 1, "sym"), WHITE)


def s6(img, d, t, T, th):
    tv(d)
    d.line([(X0, Y1), (X1, Y0)], fill=th["accent"], width=12)
    g = pop(prog(t, 0.3, 0.5))
    d.rounded_rectangle([200, 300, 880, 410], 40, fill=th["accent"])
    text_c(d, (540, 355), "size = the diagonal", font(int(56 * g) + 1), DARK)
    if t > 1.2:
        g2 = pop(prog(t, 1.2, 0.5))
        d.rounded_rectangle([200, 1030, 880, 1140], 40, fill=WHITE)
        text_c(d, (540, 1085), "measure the width", font(int(54 * g2) + 1), DARK)


SCENES = [
    dict(say="Is a thirty-two-inch TV thirty-two inches wide? No, it's narrower.",
         show="Is a 32-inch TV 32 inches wide? No, it's narrower.", draw=s1),
    dict(say="TV size is measured diagonally, from one corner of the screen to the other.", draw=s2),
    dict(say="Width, height and that diagonal make a right triangle.", draw=s3),
    dict(say="On a sixteen by nine screen, the width is about twenty-eight inches, the height about sixteen.",
         show="On a 16:9 screen, the width is about 28 inches, the height about 16.", draw=s4),
    dict(say="The Baudhayana Pythagoras theorem checks it: width squared plus height squared equals thirty-two squared.",
         show="The Baudhayana–Pythagoras theorem checks it: width² + height² = 32².", draw=s5),
    dict(say="So the size is the diagonal. Buying for a wall? Measure the width.", draw=s6),
]

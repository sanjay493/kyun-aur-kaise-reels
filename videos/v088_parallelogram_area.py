from engine import font, text_c, ease, pop, prog, clamp, W

SERIES = "maths"
TITLE = "Why a parallelogram's area is base × height"
WHITE = (255, 255, 255)
FILL, TRI = (110, 200, 255), (255, 150, 120)
U = 80  # px per cm
X0, YB = 140, 1000          # bottom-left corner
B, H, S = 8 * U, 5 * U, 2 * U   # base 8, height 5, slant offset 2


def para(d, tri_dx=0.0, show_tri=True, outline=True):
    # parallelogram = triangle (left) + rest. Bottom-left (X0,YB), top-left (X0+S, YB-H)
    rest = [(X0 + S, YB), (X0 + B, YB), (X0 + B + S, YB - H), (X0 + S, YB - H)]
    d.polygon(rest, fill=FILL)
    if show_tri:
        tri = [(X0 + tri_dx, YB), (X0 + S + tri_dx, YB), (X0 + S + tri_dx, YB - H)]
        d.polygon(tri, fill=TRI)
    if outline:
        d.polygon([(X0, YB), (X0 + B, YB), (X0 + B + S, YB - H), (X0 + S, YB - H)], outline=WHITE, width=5)


def s1(img, d, t, T, th):
    text_c(d, (540, 340), "It leans over...", font(66, "bold"), WHITE)
    k = ease(prog(t, 0.1, 0.8))
    d.polygon([(X0, YB), (X0 + B * k, YB), (X0 + B * k + S, YB - H), (X0 + S, YB - H)], fill=FILL, outline=WHITE)
    if t > 1.0:
        g = pop(prog(t, 1.0, 0.5))
        text_c(d, (540, 1110), "area = base × height?", font(int(60 * g) + 1, "bold"), th["accent"])


def s2(img, d, t, T, th):
    text_c(d, (540, 340), "Cut off a triangle", font(66, "bold"), WHITE)
    para(d)
    k = ease(prog(t, 0.3, 0.8))
    yy = YB - H + H * k
    for y in range(int(YB - H), int(yy), 28):  # dashed cut line
        d.line([(X0 + S, y), (X0 + S, min(y + 16, yy))], fill=th["accent"], width=6)


def s3(img, d, t, T, th):
    text_c(d, (540, 340), "Slide it across", font(66, "bold"), WHITE)
    k = ease(prog(t, 0.2, 1.2))
    para(d, tri_dx=B * k, outline=False)
    if k >= 1:
        d.rectangle([X0 + S, YB - H, X0 + B + S, YB], outline=WHITE, width=5)
        g = pop(prog(t, 1.5, 0.5))
        text_c(d, (540, 1110), "a rectangle!", font(int(64 * g) + 1, "bold"), th["accent"])


def rect(d):
    d.rectangle([X0 + S, YB - H, X0 + B + S, YB], fill=FILL, outline=WHITE, width=5)
    d.polygon([(X0 + B, YB), (X0 + B + S, YB), (X0 + B + S, YB - H)], fill=TRI)


def s4(img, d, t, T, th):
    text_c(d, (540, 340), "Same pieces, same area", font(60, "bold"), WHITE)
    rect(d)
    if t > 0.6:
        text_c(d, (X0 + S + B / 2, YB + 55), "base", font(50, "bold"), th["accent"])
        text_c(d, (X0 + S - 30, YB - H / 2), "height", font(50, "bold"), th["accent"], anchor="rm")
    if t > 1.2:
        g = pop(prog(t, 1.2, 0.5))
        text_c(d, (540, 1170), "base × height", font(int(64 * g) + 1, "bold"), th["accent"])


def s5(img, d, t, T, th):
    text_c(d, (540, 340), "Height = straight up", font(62, "bold"), WHITE)
    para(d, show_tri=False)
    d.polygon([(X0, YB), (X0 + S, YB), (X0 + S, YB - H)], fill=FILL)
    d.polygon([(X0, YB), (X0 + B, YB), (X0 + B + S, YB - H), (X0 + S, YB - H)], outline=WHITE, width=5)
    # correct height: dashed vertical
    for y in range(int(YB - H), YB, 28):
        d.line([(X0 + S, y), (X0 + S, y + 16)], fill=(150, 235, 140), width=7)
    d.line([(X0 + S, YB - 30), (X0 + S + 30, YB - 30), (X0 + S + 30, YB)], fill=(150, 235, 140), width=4)
    text_c(d, (X0 + S + 50, YB - H / 2), "✓", font(70, "sym"), (150, 235, 140), anchor="lm")
    if t > 0.8:
        g = pop(prog(t, 0.8, 0.4))
        # slanted side: wrong
        d.line([(X0, YB), (X0 + S, YB - H)], fill=(255, 110, 110), width=8)
        text_c(d, (X0 - 10, YB - H / 2 - 40), "✗", font(int(70 * g) + 1, "sym"), (255, 110, 110), anchor="mm")
        text_c(d, (540, 1110), "not the slanted side", font(56, "bold"), (255, 110, 110))


def s6(img, d, t, T, th):
    para(d)
    text_c(d, (X0 + B / 2, YB + 55), "8 cm", font(52, "bold"), th["accent"])
    for y in range(int(YB - H), YB, 28):
        d.line([(X0 + S, y), (X0 + S, y + 16)], fill=WHITE, width=5)
    text_c(d, (X0 + S + 30, YB - H / 2), "5 cm", font(52, "bold"), th["accent"], anchor="lm")
    if t > 0.5:
        g = pop(prog(t, 0.5, 0.5))
        text_c(d, (540, 340), "8 × 5 = 40 cm²", font(int(72 * g) + 1, "bold"), th["accent"])


def s7(img, d, t, T, th):
    d.rounded_rectangle([90, 330, W - 90, 1100], 50, fill=(255, 255, 255, 30), outline=th["accent"], width=6)
    g = pop(prog(t, 0.1, 0.45))
    text_c(d, (540, 560), "Slanted or not:", font(int(70 * g) + 1, "bold"), WHITE)
    if t > 0.5:
        g2 = pop(prog(t, 0.5, 0.45))
        text_c(d, (540, 760), "base × height", font(int(90 * g2) + 1, "bold"), th["accent"])


SCENES = [
    dict(say="A parallelogram leans over. So why is its area just base times height?",
         show="A parallelogram leans over. So why is its area just base × height?", draw=s1),
    dict(say="Cut a triangle off one end.", draw=s2),
    dict(say="Slide it to the other end, and it becomes a rectangle!", draw=s3),
    dict(say="Same pieces, same area: base times height.", show="Same pieces, same area: base × height.", draw=s4),
    dict(say="Height is the straight-up distance, not the slanted side.", draw=s5),
    dict(say="Base eight centimetres, height five: area, forty square centimetres.",
         show="Base 8 cm, height 5 cm: area, 40 cm².", draw=s6),
    dict(say="Slanted or not: base times height.", show="Slanted or not: base × height.", draw=s7),
]

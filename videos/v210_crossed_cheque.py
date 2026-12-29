from PIL import Image, ImageDraw
from engine import font, text_c, ease, pop, prog

SERIES = "money"
TITLE = "Why draw two lines on a cheque?"
WHITE, DARK = (255, 255, 255), (25, 30, 45)
PAPER, INK, RED, GREEN, GREY, CASH = ((235, 245, 250), (30, 60, 150), (240, 80, 80), (110, 210, 120),
                                      (120, 130, 150), (150, 210, 150))
# The cheque on screen is a labelled SAMPLE with an invented bank name and no real details.


def tag(d, y, s, col, g=1.0, size=50):
    f = font(int(size * g) + 1)
    tw = d.textlength(s, font=f)
    d.rounded_rectangle([540 - tw / 2 - 40, y - 50, 540 + tw / 2 + 40, y + 50], 40, fill=col)
    text_c(d, (540, y), s, f, DARK)


def rotated_text(img, cx, cy, txt, f, col, angle):
    w, h = int(f.getlength(txt)) + 10, f.size + 20
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((w / 2, h / 2), txt, font=f, fill=col, anchor="mm")
    im = im.rotate(angle, expand=True, resample=Image.BICUBIC)
    img.alpha_composite(im, dest=(int(cx - im.width / 2), int(cy - im.height / 2)))


def cheque(d, y0=380, lines=0.0, payee=0.0, img=None):
    x0, x1, y1 = 90, 990, y0 + 420
    d.rounded_rectangle([x0, y0, x1, y1], 20, fill=PAPER, outline=GREY, width=4)
    text_c(d, (760, y0 + 45), "SAMPLE BANK  ·  SPECIMEN", font(28, "semi"), GREY)
    f = font(30, "reg")
    d.text((x0 + 300, y0 + 130), "Pay  ________________", font=f, fill=DARK, anchor="lm")
    d.text((x0 + 300, y0 + 200), "Rupees  ______________", font=f, fill=DARK, anchor="lm")
    d.text((x0 + 40, y0 + 270), "₹ ________", font=font(30, "sym"), fill=DARK, anchor="lm")
    d.text((x1 - 300, y0 + 360), "Signature", font=f, fill=GREY, anchor="lm")
    if lines > 0:
        # two parallel slanting lines across the top-left corner
        for off in (0, 110):
            ax, ay = x0 + 20 + off, y0 + 175
            bx, by = x0 + 160 + off, y0 + 25
            d.line([(ax, ay), (ax + (bx - ax) * lines, ay + (by - ay) * lines)], fill=INK, width=7)
    if payee > 0 and img is not None:
        rotated_text(img, x0 + 145, y0 + 100, "A/c Payee", font(max(1, int(34 * payee)), "semi"), INK, 47)


def counter(d, cx, cy):
    d.rectangle([cx - 160, cy, cx + 160, cy + 160], fill=(150, 110, 80))
    d.rectangle([cx - 160, cy - 20, cx + 160, cy], fill=(110, 80, 60))
    text_c(d, (cx, cy + 80), "CASH", font(44), WHITE)


def s1(img, d, t, T, th):
    cheque(d, 380, ease(prog(t, 0.6, 1.0)))
    if t > 1.6:
        g = pop(prog(t, 1.6, 0.4))
        text_c(d, (540, 920), "why these two lines?", font(int(52 * g) + 1), th["accent"])


def s2(img, d, t, T, th):
    cheque(d, 380, 1.0)
    g = pop(prog(t, 0.3, 0.4))
    d.ellipse([75, 385, 385, 585], outline=th["accent"], width=int(8 * g) + 1)
    if t > 0.8:
        tag(d, 980, "a crossed cheque", th["accent"], pop(prog(t, 0.8, 0.4)), 54)


def s3(img, d, t, T, th):
    counter(d, 290, 520)
    g = pop(prog(t, 0.4, 0.4))
    if g > 0:
        d.line([(150, 470), (430, 720)], fill=RED, width=int(14 * g) + 1)
        d.line([(430, 470), (150, 720)], fill=RED, width=int(14 * g) + 1)
    if t > 1.0:
        k = pop(prog(t, 1.0, 0.4))
        d.rounded_rectangle([600, 470, 960, 720], 30, fill=WHITE)
        text_c(d, (780, 560), "bank", font(int(50 * k) + 1), th["bg1"])
        text_c(d, (780, 630), "account ✓", font(int(50 * k) + 1, "sym"), (40, 150, 70))
    if t > 1.7:
        tag(d, 960, "not cash at the counter", th["accent"], pop(prog(t, 1.7, 0.4)), 48)


def s4(img, d, t, T, th):
    cheque(d, 380, 1.0, pop(prog(t, 0.3, 0.5)), img)
    if t > 1.0:
        g = pop(prog(t, 1.0, 0.4))
        d.rounded_rectangle([150, 900, 930, 1080], 30, fill=WHITE)
        text_c(d, (540, 955), "only into the account of", font(int(42 * g) + 1, "semi"), DARK)
        text_c(d, (540, 1025), "the person named", font(int(42 * g) + 1, "semi"), DARK)


def s5(img, d, t, T, th):
    # lost cheque picked up by a stranger, stopped at the counter
    k = ease(prog(t, 0.2, 1.0))
    x = 220 + 120 * k
    d.rounded_rectangle([x - 110, 520, x + 110, 640], 12, fill=PAPER, outline=GREY, width=3)
    d.line([(x - 95, 600), (x - 50, 540)], fill=INK, width=5)
    d.line([(x - 70, 600), (x - 25, 540)], fill=INK, width=5)
    text_c(d, (220, 460), "lost?", font(46, "semi"), WHITE)
    counter(d, 780, 520)
    if t > 1.0:
        g = pop(prog(t, 1.0, 0.4))
        text_c(d, (780, 450), "✗", font(int(110 * g) + 1, "sym"), RED)
    if t > 1.5:
        tag(d, 920, "no quick cash for a stranger", th["accent"], pop(prog(t, 1.5, 0.4)), 44)


def s6(img, d, t, T, th):
    cheque(d, 380, 1.0, 1.0, img)
    if t > 0.6:
        tag(d, 980, "two lines = safe route", th["accent"], pop(prog(t, 0.6, 0.4)), 52)


SCENES = [
    dict(say="Why draw two lines on a cheque's corner?", draw=s1),
    dict(say="These two lines make it a crossed cheque.", draw=s2),
    dict(say="It can't be paid in cash at the counter. It must go into a bank account.", draw=s3),
    dict(say="Write account payee between the lines, and it can go only into the named person's account.",
         show="Write “A/c Payee” between the lines, and it can go only into the named person's account.", draw=s4),
    dict(say="If it's lost, a stranger can't simply walk in and take cash.", draw=s5),
    dict(say="Two lines, and your money takes the safe route.", draw=s6),
]

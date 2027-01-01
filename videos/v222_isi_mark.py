from engine import font, text_c, ease, pop, prog

SERIES = "family"
TITLE = "What does the ISI mark mean?"
WHITE, DARK = (255, 255, 255), (25, 30, 45)
STEEL, HELMET = (190, 195, 210), (60, 120, 200)
# BIS "BIS Standard Mark": the mark carries the IS number; the licence number must be indicated with the Standard
# Mark, preferably below it, as "CM/L-XXXXXXXXXX". BIS Product Certification overview: certification is mainly
# voluntary; for some products the government makes the Standard Mark compulsory through Quality Control Orders.
# PIB (Ministry of Consumer Affairs), PRID 1847501: helmets, domestic pressure cookers, LPG stoves, LPG cylinders,
# packaged drinking water, toys etc. are under mandatory certification; buy them with the ISI mark. BIS Care app:
# "Verify Licence Details" fetches licensee details from the CM/L number. Numbers on screen are placeholders.


def tag(d, y, s, col, g=1.0, size=50, kind="bold"):
    f = font(int(size * g) + 1, kind)
    tw = d.textlength(s, font=f)
    d.rounded_rectangle([540 - tw / 2 - 40, y - 50, 540 + tw / 2 + 40, y + 50], 40, fill=col)
    text_c(d, (540, y), s, f, DARK)


def isi_mark(d, cx, cy, s=1.0, col=WHITE, top="IS XXXX", bottom="CM/L-XXXXXXXXXX", show_top=True,
             show_bottom=True):
    """A simple stylised standard mark: the letters ISI in a rounded box, IS number above, licence below."""
    w, h = 170 * s, 80 * s
    d.rounded_rectangle([cx - w, cy - h, cx + w, cy + h], int(30 * s), outline=col, width=max(3, int(10 * s)))
    text_c(d, (cx, cy), "ISI", font(int(110 * s) + 1), col)
    if show_top:
        text_c(d, (cx, cy - h - 50 * s), top, font(int(44 * s) + 1, "semi"), col)
    if show_bottom:
        text_c(d, (cx, cy + h + 50 * s), bottom, font(int(38 * s) + 1, "semi"), col)


def helmet(d, cx, cy, s=1.0):
    d.chord([cx - 230 * s, cy - 220 * s, cx + 230 * s, cy + 220 * s], 180, 360, fill=HELMET)
    d.rectangle([cx - 240 * s, cy - 10 * s, cx + 240 * s, cy + 30 * s], fill=(40, 90, 160))
    d.chord([cx - 60 * s, cy - 180 * s, cx + 200 * s, cy + 60 * s], 200, 330, fill=(150, 200, 240))


def cooker(d, cx, cy, s=1.0):
    d.rounded_rectangle([cx - 160 * s, cy - 110 * s, cx + 160 * s, cy + 140 * s], int(40 * s), fill=STEEL)
    d.rounded_rectangle([cx - 170 * s, cy - 140 * s, cx + 170 * s, cy - 100 * s], int(18 * s), fill=(160, 165, 180))
    d.rectangle([cx - 20 * s, cy - 200 * s, cx + 20 * s, cy - 140 * s], fill=(70, 70, 80))
    d.rounded_rectangle([cx + 160 * s, cy - 140 * s, cx + 360 * s, cy - 105 * s], int(16 * s), fill=(50, 50, 60))


def s1(img, d, t, T, th):
    helmet(d, 330, 700, 0.75)
    cooker(d, 720, 700, 0.75)
    if t > 0.8:
        g = pop(prog(t, 0.8, 0.4))
        isi_mark(d, 540, 960, 0.6 * g + 0.01, th["accent"], show_top=False, show_bottom=False)


def s2(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.5))
    isi_mark(d, 540, 560, 1.4 * g + 0.01, WHITE, show_top=False, show_bottom=False)
    if t > 1.0:
        tag(d, 850, "Bureau of Indian Standards", th["accent"], pop(prog(t, 1.0, 0.4)), 48)
    if t > 1.8:
        text_c(d, (540, 990), "certified to an Indian Standard", font(int(46 * pop(prog(t, 1.8, 0.4))) + 1, "semi"),
               WHITE)


def s3(img, d, t, T, th):
    isi_mark(d, 540, 620, 1.3, WHITE, show_top=t > 0.5, show_bottom=t > 1.8)
    if t > 0.5:
        d.line([(300, 450), (200, 400)], fill=th["accent"], width=6)
        text_c(d, (200, 350), "the standard", font(int(40 * pop(prog(t, 0.5, 0.4))) + 1, "semi"), th["accent"])
    if t > 1.8:
        tag(d, 1020, "licence number", th["accent"], pop(prog(t, 1.8, 0.4)), 50)


def s4(img, d, t, T, th):
    items = ["helmets", "pressure cookers", "LPG stoves", "toys"]
    for k, it in enumerate(items):
        st = 0.2 + 0.35 * k
        if t > st:
            g = pop(prog(t, st, 0.4))
            y = 400 + k * 150
            d.rounded_rectangle([200, y - 60, 880, y + 60], 30, fill=(255, 255, 255, 40))
            text_c(d, (540, y), it, font(int(56 * g) + 1, "semi"), WHITE)
    if t > 1.8:
        tag(d, 1060, "ISI mark compulsory", th["accent"], pop(prog(t, 1.8, 0.4)), 54)


def s5(img, d, t, T, th):
    # phone with the BIS Care app checking a licence number
    d.rounded_rectangle([290, 300, 790, 1140], 50, fill=(40, 44, 60))
    d.rounded_rectangle([312, 340, 768, 1100], 30, fill=(245, 247, 252))
    text_c(d, (540, 420), "BIS Care", font(50), DARK)
    text_c(d, (540, 500), "Verify licence details", font(30, "semi"), (110, 115, 130))
    d.rounded_rectangle([340, 580, 740, 670], 20, outline=(150, 155, 170), width=4)
    typed = "CM/L-XXXXXXXXXX"[:int(len("CM/L-XXXXXXXXXX") * ease(prog(t, 0.3, 1.0)))]
    text_c(d, (540, 625), typed, font(30, "semi"), DARK)
    if t > 1.5:
        g = pop(prog(t, 1.5, 0.4))
        d.rounded_rectangle([390, 720, 690, 810], 30, fill=th["accent"])
        text_c(d, (540, 765), "Go", font(int(44 * g) + 1), DARK)
    if t > 2.2:
        text_c(d, (540, 900), "who made it?", font(int(40 * pop(prog(t, 2.2, 0.4))) + 1, "semi"), DARK)


def s6(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.4))
    text_c(d, (540, 520), "1. the mark", font(int(80 * g) + 1), WHITE)
    if t > 0.8:
        text_c(d, (540, 660), "2. the number", font(int(80 * pop(prog(t, 0.8, 0.4))) + 1), th["accent"])


SCENES = [
    dict(say="Why do helmets and pressure cookers carry a small I.S.I. mark?",
         show="Why do helmets and pressure cookers carry a small ISI mark?", draw=s1),
    dict(say="It's the Bureau of Indian Standards mark: certified to meet an Indian Standard.",
         draw=s2),
    dict(say="The number above names the standard. Below, a licence number starting C.M. slash L.",
         show="The number above names the standard. Below, a licence number starting CM/L.", draw=s3),
    dict(say="For helmets, pressure cookers, L.P.G. stoves and toys, the mark is compulsory.",
         show="For helmets, pressure cookers, LPG stoves and toys, the mark is compulsory.", draw=s4),
    dict(say="Not sure it's real? Enter that licence number in the B.I.S. Care app.",
         show="Not sure it's real? Enter that licence number in the BIS Care app.", draw=s5),
    dict(say="Check the mark, then check the number.", draw=s6),
]

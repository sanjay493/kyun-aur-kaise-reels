from engine import font, text_c, ease, pop, prog

SERIES = "money"
TITLE = "A cheque is valid for 3 months"
WHITE, DARK = (255, 255, 255), (25, 30, 45)
PAPER, RED, GREEN = (235, 242, 250), (240, 90, 90), (90, 200, 120)
# RBI circular RBI/2011-12/251, DBOD.AML BC.No.47/14.01.001/2011-12, 4 Nov 2011, "Payment of Cheques / Drafts / Pay
# Orders / Banker's Cheques": with effect from 1 April 2012, banks should not make payment of cheques, drafts, pay
# orders or banker's cheques presented beyond three months from the date of the instrument (earlier six months);
# banks to print/stamp this on instruments. The cheque on screen is a labelled sample; names and amounts invented.
# "Deposit it before 5 April" for a 5 January cheque is our own calendar arithmetic.


def tag(d, y, s, col, g=1.0, size=50, kind="bold"):
    f = font(int(size * g) + 1, kind)
    tw = d.textlength(s, font=f)
    d.rounded_rectangle([540 - tw / 2 - 40, y - 50, 540 + tw / 2 + 40, y + 50], 40, fill=col)
    text_c(d, (540, y), s, f, DARK)


def cheque(d, cy, g=1.0, date="05-01-2027", stamp=None):
    w, h = 470 * g, 210 * g
    d.rounded_rectangle([540 - w, cy - h, 540 + w, cy + h], int(24 * g) + 1, fill=PAPER)
    f = font(int(30 * g) + 1, "semi")
    d.text((540 - w + 30 * g, cy - h + 25 * g), "SAMPLE BANK", font=font(int(34 * g) + 1), fill=(40, 70, 120))
    d.text((540 + w - 30 * g, cy - h + 30 * g), "Date " + date, font=f, fill=DARK, anchor="ra")
    d.text((540 - w + 30 * g, cy - 40 * g), "Pay  Riya", font=f, fill=DARK)
    d.line([(540 - w + 120 * g, cy + 5 * g), (540 + w - 60 * g, cy + 5 * g)], fill=(150, 160, 180), width=2)
    d.text((540 - w + 30 * g, cy + 40 * g), "Rupees One Thousand only", font=f, fill=DARK)
    d.rounded_rectangle([540 + w - 260 * g, cy + 100 * g, 540 + w - 30 * g, cy + 160 * g], 10, outline=DARK,
                        width=2)
    d.text((540 + w - 145 * g, cy + 130 * g), "₹1,000", font=font(int(30 * g) + 1, "sym"), fill=DARK, anchor="mm")
    d.text((540 - w + 30 * g, cy + 125 * g), "Valid for 3 months", font=font(int(24 * g) + 1, "reg"),
           fill=(110, 115, 130))
    if stamp:
        s, col = stamp
        d.rounded_rectangle([540 - 250, cy - 60, 540 + 250, cy + 60], 20, fill=PAPER, outline=col, width=10)
        text_c(d, (540, cy), s, font(64), col)


def months_bar(d, y, t, th, upto, lab=True, start=0.2):
    names = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
    for k, n in enumerate(names):
        x = 150 + k * 156
        on = k < upto and t > start + 0.25 * k
        d.rounded_rectangle([x - 65, y - 55, x + 65, y + 55], 18,
                            fill=(GREEN if on else (255, 255, 255, 40)))
        text_c(d, (x, y), n, font(40), DARK if on else WHITE)


def s1(img, d, t, T, th):
    cheque(d, 560, ease(prog(t, 0, 0.5)) * 0.2 + 0.8)
    if t > 0.9:
        g = pop(prog(t, 0.9, 0.4))
        text_c(d, (540, 870), "birthday cheque from Dadi", font(int(50 * g) + 1, "semi"), WHITE)
    if t > 1.6:
        tag(d, 1040, "deposit in June?", th["accent"], pop(prog(t, 1.6, 0.4)), 56)


def s2(img, d, t, T, th):
    text_c(d, (540, 380), "since 1 April 2012", font(50, "semi"), th["soft"])
    g = pop(prog(t, 0.2, 0.4))
    text_c(d, (540, 540), "valid for", font(int(60 * g) + 1), WHITE)
    text_c(d, (540, 690), "3 months", font(int(130 * g) + 1), th["accent"])
    if t > 1.0:
        text_c(d, (540, 860), "from the date on the cheque", font(int(48 * pop(prog(t, 1.0, 0.4))) + 1, "semi"),
               WHITE)


def s3(img, d, t, T, th):
    text_c(d, (540, 420), "before that:", font(56, "semi"), th["soft"])
    g = pop(prog(t, 0.3, 0.4))
    text_c(d, (540, 600), "6 months", font(int(120 * g) + 1), WHITE)
    if t > 0.8:
        k = ease(prog(t, 0.8, 0.4))
        d.line([(260, 600), (260 + 560 * k, 600)], fill=RED, width=7)


def s4(img, d, t, T, th):
    text_c(d, (540, 330), "dated 5 January", font(56), WHITE)
    months_bar(d, 520, t, th, 3)
    if t > 1.0:
        g = pop(prog(t, 1.0, 0.4))
        x = 150 + 3 * 156
        d.polygon([(x - 20, 640), (x + 20, 640), (x, 600)], fill=th["accent"])
        text_c(d, (540, 760), "deposit before 5 April", font(int(60 * g) + 1), th["accent"])


def s5(img, d, t, T, th):
    cheque(d, 560, 0.8, stamp=("NOT PAID", RED) if t > 0.5 else None)
    if t > 1.0:
        tag(d, 900, "too late: banks won't pay it", th["accent"], pop(prog(t, 1.0, 0.4)), 48)


def s6(img, d, t, T, th):
    items = ["cheques", "demand drafts", "pay orders"]
    for k, s in enumerate(items):
        st = 0.2 + 0.35 * k
        if t > st:
            g = pop(prog(t, st, 0.4))
            y = 420 + k * 160
            d.rounded_rectangle([230, y - 60, 850, y + 60], 30, fill=(255, 255, 255, 40))
            text_c(d, (540, y), s, font(int(56 * g) + 1), WHITE)
    if t > 1.4:
        tag(d, 960, "same 3-month rule", th["accent"], pop(prog(t, 1.4, 0.4)), 54)


def s7(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.4))
    text_c(d, (540, 520), "Check the date,", font(int(80 * g) + 1), WHITE)
    if t > 0.7:
        text_c(d, (540, 650), "deposit it soon.", font(int(80 * pop(prog(t, 0.7, 0.4))) + 1), th["accent"])


SCENES = [
    dict(say="Dadi's birthday cheque is dated fifth January. Can you still deposit it in June?",
         show="Dadi's birthday cheque is dated 5 January. Can you still deposit it in June?", draw=s1),
    dict(say="No. Since April twenty twelve, a cheque is valid for three months from its date.",
         show="No. Since April 2012, a cheque is valid for 3 months from its date.", draw=s2),
    dict(say="Before that, it was six months.", draw=s3),
    dict(say="Dated fifth January? Deposit it before fifth April.",
         show="Dated 5 January? Deposit it before 5 April.", draw=s4),
    dict(say="After that, banks won't pay it.", draw=s5),
    dict(say="The same rule covers demand drafts and pay orders.", draw=s6),
    dict(say="Got a cheque? Check the date, and deposit it soon.", draw=s7),
]

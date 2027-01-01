from engine import font, text_c, ease, pop, prog

SERIES = "safe"
TITLE = "A payment screenshot isn't payment"
WHITE, DARK = (255, 255, 255), (25, 30, 45)
GREEN, RED, PHONE, SCREEN = (70, 200, 110), (240, 90, 90), (40, 44, 60), (245, 247, 252)
# Pine Labs / Razorpay guides on fake payment screenshot fraud: fakes copy bank logos, transaction IDs and
# timestamps; verify in your own UPI app / bank. Airtel (Airtel Payments Bank): "Do not trust the screenshots that
# customers may show you"; check your own phone for the SMS / notification. Onmanorama, 1 Sep 2026: a fake Google
# Pay screen was used to take ₹16,000 of silver ornaments from a Muvattupuzha (Kerala) shop; no money was credited.
# All names, amounts and IDs on screen are made up.


def tag(d, y, s, col, g=1.0, size=50, kind="bold"):
    f = font(int(size * g) + 1, kind)
    tw = d.textlength(s, font=f)
    d.rounded_rectangle([540 - tw / 2 - 40, y - 50, 540 + tw / 2 + 40, y + 50], 40, fill=col)
    text_c(d, (540, y), s, f, DARK)


def phone(d, cx, top, s=1.0):
    w, h = 250 * s, 520 * s
    d.rounded_rectangle([cx - w, top, cx + w, top + 2 * h], int(50 * s), fill=PHONE)
    d.rounded_rectangle([cx - w + 22 * s, top + 40 * s, cx + w - 22 * s, top + 2 * h - 40 * s], int(30 * s),
                        fill=SCREEN)
    return cx - w + 22 * s, top + 40 * s, cx + w - 22 * s, top + 2 * h - 40 * s


def success_screen(d, box, s=1.0, amount="₹2,500"):
    x0, y0, x1, y1 = box
    cx = (x0 + x1) / 2
    d.ellipse([cx - 80 * s, y0 + 80 * s, cx + 80 * s, y0 + 240 * s], fill=GREEN)
    d.line([(cx - 40 * s, y0 + 160 * s), (cx - 10 * s, y0 + 195 * s), (cx + 45 * s, y0 + 125 * s)], fill=WHITE,
           width=max(3, int(16 * s)))
    text_c(d, (cx, y0 + 300 * s), "Payment successful", font(int(36 * s) + 1), DARK)
    text_c(d, (cx, y0 + 390 * s), amount, font(int(70 * s) + 1, "sym"), DARK)
    text_c(d, (cx, y0 + 470 * s), "Txn ID 0000 1234 5678", font(int(26 * s) + 1, "reg"), (110, 115, 130))
    text_c(d, (cx, y0 + 520 * s), "01 Jan, 10:42 am", font(int(26 * s) + 1, "reg"), (110, 115, 130))


def s1(img, d, t, T, th):
    box = phone(d, 540, 300 + 20 * (1 - ease(prog(t, 0, 0.5))), 0.85)
    success_screen(d, box, 0.85)
    if t > 1.6:
        g = pop(prog(t, 1.6, 0.4))
        tag(d, 1150, "money received?", th["accent"], g, 52)


def s2(img, d, t, T, th):
    box = phone(d, 540, 300, 0.85)
    success_screen(d, box, 0.85)
    if t > 0.5:
        g = pop(prog(t, 0.5, 0.4))
        # a photo frame around the screen: it's only a picture
        d.rectangle([box[0] - 30, box[1] - 30, box[2] + 30, box[3] + 30], outline=th["accent"],
                    width=int(12 * g) + 1)
        tag(d, 1150, "just a picture", th["accent"], g, 52)


def s3(img, d, t, T, th):
    # shop counter: goods leave, no money arrives
    d.rectangle([80, 900, 1000, 960], fill=(150, 100, 70))
    k = ease(prog(t, 0.3, 1.4))
    x = 480 + 420 * k
    d.rounded_rectangle([x - 110, 700, x + 110, 900], 20, fill=(200, 205, 220))
    text_c(d, (x, 800), "silver", font(40, "semi"), DARK)
    if t > 1.2:
        g = pop(prog(t, 1.2, 0.4))
        text_c(d, (540, 450), "₹16,000 of silver", font(int(70 * g) + 1, "sym"), th["accent"])
        text_c(d, (540, 560), "Kerala shop, 2026", font(int(44 * g) + 1, "semi"), WHITE)
        text_c(d, (540, 1060), "₹0 received", font(int(56 * g) + 1, "sym"), RED)


def s4(img, d, t, T, th):
    box = phone(d, 540, 290, 0.85)
    x0, y0, x1, y1 = box
    text_c(d, ((x0 + x1) / 2, y0 + 60), "YOUR bank app", font(36), DARK)
    rows = ["Credited ₹500 · 9:15 am", "Credited ₹120 · 9:40 am", "Credited ₹80 · 10:05 am"]
    for k, r in enumerate(rows):
        st = 0.3 + 0.3 * k
        if t > st:
            yy = y0 + 160 + k * 110
            d.rounded_rectangle([x0 + 20, yy - 45, x1 - 20, yy + 45], 20, fill=(225, 240, 230))
            text_c(d, ((x0 + x1) / 2, yy), r, font(24, "sym"), DARK)
    if t > 1.4:
        tag(d, 1150, "check YOUR phone", th["accent"], pop(prog(t, 1.4, 0.4)), 52)


def s5(img, d, t, T, th):
    box = phone(d, 540, 290, 0.85)
    x0, y0, x1, y1 = box
    text_c(d, ((x0 + x1) / 2, y0 + 60), "YOUR bank app", font(36), DARK)
    if t > 0.4:
        g = pop(prog(t, 0.4, 0.4))
        d.rounded_rectangle([x0 + 20, y0 + 200, x1 - 20, y0 + 330], 20, fill=(250, 225, 225))
        text_c(d, ((x0 + x1) / 2, y0 + 265), "no ₹2,500 here", font(int(40 * g) + 1, "sym"), RED)
    if t > 1.2:
        tag(d, 1150, "not credited = not paid", th["accent"], pop(prog(t, 1.2, 0.4)), 50)


def s6(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.4))
    text_c(d, (540, 520), "Trust your account,", font(int(74 * g) + 1), WHITE)
    if t > 0.8:
        text_c(d, (540, 650), "not their screen.", font(int(74 * pop(prog(t, 0.8, 0.4))) + 1), th["accent"])


SCENES = [
    dict(say="A customer flashes a payment screenshot. Has the money really reached you?", draw=s1),
    dict(say="Not necessarily. A screenshot is just a picture; fakes copy the logo, amount and "
             "transaction I.D.",
         show="Not necessarily. A screenshot is just a picture; fakes copy the logo, amount and "
              "transaction ID.", draw=s2),
    dict(say="In Kerala, a fake payment screen took sixteen thousand rupees of silver from a shop.",
         show="In Kerala, a fake payment screen took ₹16,000 of silver from a shop.", draw=s3),
    dict(say="Check your own phone: your bank's S.M.S. or your U.P.I. app's history.",
         show="Check your own phone: your bank's SMS or your UPI app's history.", draw=s4),
    dict(say="Not credited there? You haven't been paid.", draw=s5),
    dict(say="Trust your account, not their screen.", draw=s6),
]

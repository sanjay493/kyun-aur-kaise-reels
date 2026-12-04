from engine import font, text_c, ease, pop, prog, clamp, W

SERIES = "safe"
TITLE = "Free USB charging port at the station?"
WHITE, DARK = (255, 255, 255), (20, 30, 40)
RED, GREEN, BAR = (255, 95, 95), (90, 210, 120), (235, 240, 250)
GREY, BOLT = (120, 130, 145), (255, 215, 70)


def phone(d, x, y, w=300, h=520, battery=0.02):
    d.rounded_rectangle([x, y, x + w, y + h], 40, fill=DARK, outline=WHITE, width=6)
    d.rounded_rectangle([x + 18, y + 40, x + w - 18, y + h - 40], 20, fill=BAR)
    # battery icon
    bx, by = x + w / 2 - 70, y + h / 2 - 40
    d.rounded_rectangle([bx, by, bx + 130, by + 80], 12, outline=DARK, width=6)
    d.rectangle([bx + 130, by + 25, bx + 142, by + 55], fill=DARK)
    fw = max(4, 116 * battery)
    d.rectangle([bx + 7, by + 7, bx + 7 + fw, by + 73], fill=RED if battery < 0.2 else GREEN)


def usb_port(d, cx, cy, s=1.0):
    d.rounded_rectangle([cx - 150 * s, cy - 110 * s, cx + 150 * s, cy + 110 * s], int(26 * s), fill=(60, 70, 85),
                        outline=WHITE, width=5)
    d.rounded_rectangle([cx - 80 * s, cy - 24 * s, cx + 80 * s, cy + 24 * s], int(6 * s), fill=DARK)
    d.rectangle([cx - 60 * s, cy - 12 * s, cx + 60 * s, cy + 2 * s], fill=(200, 205, 215))
    text_c(d, (cx, cy - 70 * s), "FREE USB", font(int(36 * s) + 1, "bold"), BOLT)
    text_c(d, (cx, cy + 70 * s), "charging", font(int(30 * s) + 1, "semi"), WHITE)


def cross(d, cx, cy, k, r=55):
    if k <= 0:
        return
    r *= k
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=RED)
    text_c(d, (cx, cy), "✗", font(int(70 * k) + 1, "sym"), WHITE)


def tick(d, cx, cy, k, r=55):
    if k <= 0:
        return
    r *= k
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=GREEN)
    text_c(d, (cx, cy), "✓", font(int(70 * k) + 1, "sym"), WHITE)


def s1(img, d, t, T, th):
    phone(d, 120, 440, battery=0.02)
    text_c(d, (270, 1010), "2%", font(70, "bold"), RED)
    g = pop(prog(t, 0.6, 0.5))
    if g > 0:
        usb_port(d, 780, 700, g)
    if t > 1.6:
        g2 = pop(prog(t, 1.6, 0.4))
        text_c(d, (540, 340), "Plug in?", font(int(80 * g2) + 1, "bold"), th["accent"])


def s2(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.5))
    d.rounded_rectangle([140, 330, 940, 470], 40, fill=th["accent"])
    text_c(d, (540, 400), "CERT-In warns", font(int(66 * g) + 1, "bold"), DARK)
    text_c(d, (540, 520), "India's cyber security agency", font(40, "semi"), th["soft"])
    if t > 0.9:
        g2 = pop(prog(t, 0.9, 0.5))
        usb_port(d, 540, 760, 1.0)
        text_c(d, (540, 960), "Public USB ports are being", font(int(50 * g2) + 1, "bold"), WHITE)
        text_c(d, (540, 1035), "misused by criminals", font(int(50 * g2) + 1, "bold"), RED)


def s3(img, d, t, T, th):
    text_c(d, (540, 320), "A USB cable carries", font(60, "bold"), WHITE)
    # cable
    d.line([(120, 600), (960, 600)], fill=(220, 225, 235), width=26)
    k = (t * 0.6) % 1.0
    # power bolt moving right
    x = 140 + 780 * k
    d.polygon([(x, 540), (x - 28, 600), (x - 4, 600), (x - 20, 650), (x + 28, 585), (x + 4, 585)], fill=BOLT)
    text_c(d, (300, 470), "power", font(48, "bold"), BOLT)
    if t > 0.8:
        k2 = ((t - 0.8) * 0.6) % 1.0
        x2 = 940 - 780 * k2
        d.rounded_rectangle([x2 - 40, 580, x2 + 40, 620], 10, fill=(110, 215, 255))
        text_c(d, (780, 470), "+ DATA", font(52, "bold"), (110, 215, 255))
    if t > 1.8:
        g = pop(prog(t, 1.8, 0.5))
        d.rounded_rectangle([170, 780, 910, 1060], 40, fill=(255, 255, 255, 30), outline=RED, width=5)
        text_c(d, (540, 860), "A tampered port", font(int(52 * g) + 1, "bold"), WHITE)
        text_c(d, (540, 950), "can push MALWARE", font(int(58 * g) + 1, "bold"), RED)


def s4(img, d, t, T, th):
    text_c(d, (540, 320), "Safer", font(80, "bold"), GREEN)
    g = pop(prog(t, 0.2, 0.5))
    if g > 0:
        d.rounded_rectangle([110, 450, 520, 900], 36, fill=(255, 255, 255, 30), outline=WHITE, width=4)
        # wall socket (Indian 3-pin)
        d.rounded_rectangle([215, 520, 415, 720], 26, fill=BAR)
        for (px, py) in ((315, 580), (285, 655), (345, 655)):
            d.ellipse([px - 14, py - 14, px + 14, py + 14], fill=DARK)
        text_c(d, (315, 790), "Own charger", font(int(42 * g) + 1, "bold"), WHITE)
        text_c(d, (315, 845), "+ wall socket", font(int(38 * g) + 1, "semi"), th["soft"])
        tick(d, 470, 490, pop(prog(t, 0.5, 0.4)), 40)
    g2 = pop(prog(t, 0.9, 0.5))
    if g2 > 0:
        d.rounded_rectangle([560, 450, 970, 900], 36, fill=(255, 255, 255, 30), outline=WHITE, width=4)
        d.rounded_rectangle([680, 520, 850, 740], 26, fill=(70, 80, 100), outline=WHITE, width=4)
        for i in range(4):
            d.ellipse([705 + i * 34, 700, 725 + i * 34, 720], fill=GREEN)
        text_c(d, (765, 600), "⚡", font(int(60 * g2) + 1, "sym"), BOLT)
        text_c(d, (765, 820), "Power bank", font(int(42 * g2) + 1, "bold"), WHITE)
        tick(d, 920, 490, pop(prog(t, 1.2, 0.4)), 40)


def s5(img, d, t, T, th):
    d.rounded_rectangle([200, 380, 880, 900], 50, fill=BAR)
    text_c(d, (540, 470), "Allow access to", font(46, "bold"), DARK)
    text_c(d, (540, 530), "phone data?", font(46, "bold"), DARK)
    d.rounded_rectangle([250, 640, 520, 760], 30, fill=(200, 205, 215))
    text_c(d, (385, 700), "Allow", font(46, "bold"), GREY)
    g = pop(prog(t, 0.6, 0.5))
    d.rounded_rectangle([560, 640, 830, 760], 30, fill=GREEN if t > 0.6 else (200, 205, 215),
                        outline=WHITE, width=int(6 * g))
    text_c(d, (695, 700), "Deny", font(46, "bold"), WHITE if t > 0.6 else GREY)
    if t > 0.9:
        g2 = pop(prog(t, 0.9, 0.5))
        text_c(d, (540, 1010), "Tap DENY", font(int(76 * g2) + 1, "bold"), th["accent"])


def s6(img, d, t, T, th):
    d.rounded_rectangle([90, 420, W - 90, 1080], 50, fill=(255, 255, 255, 30), outline=th["accent"], width=6)
    g = pop(prog(t, 0.1, 0.5))
    text_c(d, (540, 600), "Own charger.", font(int(70 * g) + 1, "bold"), WHITE)
    text_c(d, (540, 700), "Wall socket.", font(int(70 * g) + 1, "bold"), WHITE)
    if t > 0.9:
        g2 = pop(prog(t, 0.9, 0.5))
        text_c(d, (540, 880), "Power, not data.", font(int(84 * g2) + 1, "bold"), th["accent"])


SCENES = [
    dict(say="Phone on two percent. A free U.S.B. charging port at the station?",
         show="Phone on 2%. A free USB charging port at the station?", draw=s1),
    dict(say="India's cyber agency, Cert-In, has warned that public U.S.B. ports are being misused by criminals.",
         show="India's cyber agency, CERT-In, has warned that public USB ports are being misused by criminals.",
         draw=s2),
    dict(say="A U.S.B. cable carries data, not just power, so a tampered port can push malware.",
         show="A USB cable carries data, not just power, so a tampered port can push malware.", draw=s3),
    dict(say="Safer: own charger in a wall socket, or a power bank.", draw=s4),
    dict(say="If your phone asks to share data, tap deny.", draw=s5),
    dict(say="Own charger, wall socket. Power, not data.", draw=s6),
]

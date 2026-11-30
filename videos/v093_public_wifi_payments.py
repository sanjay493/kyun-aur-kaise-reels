import math
from engine import font, text_c, ease, pop, prog, clamp, W

SERIES = "safe"
TITLE = "Is free public Wi-Fi safe for payments?"
WHITE, DARK = (255, 255, 255), (20, 30, 40)
RED, GREEN, BAR = (255, 95, 95), (90, 210, 120), (235, 240, 250)


def wifi(d, cx, cy, s=1.0, col=WHITE):
    for i, r in enumerate((150, 105, 60)):
        r *= s
        d.arc([cx - r, cy - r, cx + r, cy + r], 225, 315, fill=col, width=int(22 * s))
    d.ellipse([cx - 18 * s, cy - 18 * s, cx + 18 * s, cy + 18 * s], fill=col)


def phone(d, x, y, w=300, h=520):
    d.rounded_rectangle([x, y, x + w, y + h], 40, fill=DARK, outline=WHITE, width=6)
    d.rounded_rectangle([x + 20, y + 40, x + w - 20, y + h - 40], 20, fill=BAR)


def s1(img, d, t, T, th):
    # station sign + wifi
    d.rounded_rectangle([200, 340, 880, 450], 20, fill=(240, 200, 60))
    text_c(d, (540, 395), "RAILWAY STATION", font(54, "bold"), DARK)
    g = pop(prog(t, 0.2, 0.5))
    wifi(d, 540, 760, max(g, 0.05) * 1.3, th["accent"])
    text_c(d, (540, 830), "FREE WI-FI", font(60, "bold"), WHITE)
    if t > 1.0:
        g2 = pop(prog(t, 1.0, 0.5))
        text_c(d, (540, 1040), "Pay a bill on it?", font(int(64 * g2) + 1, "bold"), th["accent"])


def s2(img, d, t, T, th):
    text_c(d, (540, 330), "Often not secured", font(62, "bold"), WHITE)
    wifi(d, 300, 760, 1.0)
    # data packets flying, one gets grabbed
    for i in range(4):
        k = (t * 0.7 + i * 0.25) % 1.0
        x = 470 + 330 * k
        y = 680 - 120 * math.sin(k * math.pi)
        d.rounded_rectangle([x - 30, y - 22, x + 30, y + 22], 8, fill=th["accent"])
    # hacker silhouette
    if t > 0.6:
        g = pop(prog(t, 0.6, 0.5))
        r = 70 * g
        d.ellipse([790 - r, 820 - r, 790 + r, 820 + r], fill=(30, 30, 40), outline=RED, width=5)
        d.pieslice([700, 880, 880, 1060], 180, 360, fill=(30, 30, 40), outline=RED, width=5)
        text_c(d, (790, 1110), "hackers & scammers", font(42, "bold"), RED)


def s3(img, d, t, T, th):
    text_c(d, (540, 330), "CERT-In advises", font(62, "bold"), th["accent"])
    items = ("Banking", "Online shopping")
    for i, lab in enumerate(items):
        if t > 0.3 + i * 0.6:
            y = 560 + i * 220
            d.rounded_rectangle([170, y - 80, 910, y + 80], 40, fill=BAR)
            text_c(d, (480, y), lab, font(56, "bold"), DARK)
            k = ease(prog(t, 0.6 + i * 0.6, 0.3))
            if k > 0:
                cx = 800
                d.ellipse([cx - 55, y - 55, cx + 55, y + 55], fill=RED)
                text_c(d, (cx, y), "✗", font(int(70 * k) + 1, "sym"), WHITE)
    if t > 1.8:
        text_c(d, (540, 1060), "on public Wi-Fi", font(56, "bold"), WHITE)


def s4(img, d, t, T, th):
    text_c(d, (540, 330), "Even logins...", font(62, "bold"), WHITE)
    phone(d, 390, 420)
    for i, lab in enumerate(("Email", "Social media")):
        if t > 0.3 + i * 0.5:
            y = 560 + i * 150
            d.rounded_rectangle([420, y - 50, 660, y + 50], 20, fill=WHITE, outline=(170, 175, 190), width=4)
            text_c(d, (540, y), lab, font(30, "semi"), DARK)
    if t > 1.2:
        g = pop(prog(t, 1.2, 0.5))
        text_c(d, (540, 1060), "can be risky", font(int(60 * g) + 1, "bold"), RED)


def s5(img, d, t, T, th):
    text_c(d, (540, 330), "If you must use it", font(60, "bold"), WHITE)
    g = pop(prog(t, 0.2, 0.5))
    # shield for VPN
    sx, sy, s = 540, 560, max(g, 0.05)
    d.polygon([(sx - 110 * s, sy - 110 * s), (sx + 110 * s, sy - 110 * s), (sx + 110 * s, sy + 10 * s),
               (sx, sy + 130 * s), (sx - 110 * s, sy + 10 * s)], fill=GREEN, outline=WHITE)
    text_c(d, (sx, sy - 10), "VPN", font(int(56 * s) + 1, "bold"), DARK)
    text_c(d, (540, 760), "secure VPN", font(52, "bold"), GREEN)
    if t > 1.0:
        g2 = pop(prog(t, 1.0, 0.5))
        d.rounded_rectangle([200, 860, 880, 1000], 40, fill=BAR)
        text_c(d, (540, 930), "Autofill: OFF", font(int(56 * g2) + 1, "bold"), DARK)


def s6(img, d, t, T, th):
    d.rounded_rectangle([90, 330, W - 90, 1100], 50, fill=(255, 255, 255, 30), outline=th["accent"], width=6)
    wifi(d, 540, 600, 0.9, th["soft"])
    g = pop(prog(t, 0.1, 0.45))
    text_c(d, (540, 760), "Public Wi-Fi?", font(int(76 * g) + 1, "bold"), WHITE)
    if t > 0.6:
        g2 = pop(prog(t, 0.6, 0.45))
        text_c(d, (540, 900), "No money, no passwords.", font(int(60 * g2) + 1, "bold"), th["accent"])


SCENES = [
    dict(say="Free Wi-Fi at the railway station. Should you pay a bill on it?", draw=s1),
    dict(say="Many public Wi-Fi networks aren't properly secured. Hackers target them.", draw=s2),
    dict(say="India's cyber agency, C.E.R.T. In, advises: no banking or online shopping on public Wi-Fi.",
         show="India's cyber agency, CERT-In, advises: no banking or online shopping on public Wi-Fi.", draw=s3),
    dict(say="Even email or social media logins can be risky.", draw=s4),
    dict(say="If you must use it, a secure V.P.N. helps. So does switching off autofill.",
         show="If you must use it, a secure VPN helps. So does switching off autofill.", draw=s5),
    dict(say="Public Wi-Fi? Keep your money and passwords off it.", draw=s6),
]

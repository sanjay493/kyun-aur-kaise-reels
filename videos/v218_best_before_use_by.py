from engine import font, text_c, ease, pop, prog

SERIES = "family"
TITLE = "Best before or use by: what's the difference?"
WHITE, DARK = (255, 255, 255), (25, 30, 45)
PACK, PACK2, MILK, BLUE, REDX = (230, 160, 60), (200, 120, 40), (240, 245, 255), (60, 120, 200), (230, 70, 70)
# FSSAI FAQ, FSS (Packaging & Labelling) Regulations: "Best before" = end of the period, under any stated storage
# conditions, during which the food stays fully marketable; "beyond that date, the food may still be perfectly safe
# to consume, though its quality may have diminished". "Expiry date"/"Use by" = after it the food "probably will not
# have the quality and safety attributes normally expected ... and the food shall not be sold". Packs and dates on
# screen are made-up examples.


def tag(d, y, s, col, g=1.0, size=50, kind="bold"):
    f = font(int(size * g) + 1, kind)
    tw = d.textlength(s, font=f)
    d.rounded_rectangle([540 - tw / 2 - 40, y - 50, 540 + tw / 2 + 40, y + 50], 40, fill=col)
    text_c(d, (540, y), s, f, DARK)


def biscuits(d, cx, cy, s=1.0, label="BEST BEFORE", glow=0.0, accent=(255, 176, 90)):
    w, h = 260 * s, 170 * s
    d.rounded_rectangle([cx - w, cy - h, cx + w, cy + h], int(26 * s), fill=PACK)
    d.rectangle([cx - w, cy - h, cx - w + 40 * s, cy + h], fill=PACK2)
    d.rectangle([cx + w - 40 * s, cy - h, cx + w, cy + h], fill=PACK2)
    for k in range(3):
        x = cx - 120 * s + k * 120 * s
        d.ellipse([x - 50 * s, cy - 120 * s, x + 50 * s, cy - 20 * s], fill=(245, 215, 150))
    bx0, by0 = cx - 200 * s, cy + 10 * s
    d.rounded_rectangle([bx0, by0, cx + 200 * s, cy + 140 * s], 14, fill=WHITE,
                        outline=accent if glow else WHITE, width=int(3 + 7 * glow))
    text_c(d, (cx, by0 + 40 * s), label, font(int(32 * s) + 1, "semi"), DARK)
    text_c(d, (cx, by0 + 92 * s), "AUG 2026", font(int(44 * s) + 1), DARK)


def milk(d, cx, cy, s=1.0, glow=0.0, accent=(255, 176, 90)):
    d.polygon([(cx - 150 * s, cy - 220 * s), (cx + 150 * s, cy - 220 * s), (cx + 180 * s, cy + 200 * s),
               (cx - 180 * s, cy + 200 * s)], fill=MILK)
    d.rectangle([cx - 150 * s, cy - 240 * s, cx + 150 * s, cy - 215 * s], fill=BLUE)
    text_c(d, (cx, cy - 120 * s), "MILK", font(int(70 * s) + 1), BLUE)
    d.rounded_rectangle([cx - 140 * s, cy + 10 * s, cx + 140 * s, cy + 150 * s], 14, fill=WHITE,
                        outline=accent if glow else BLUE, width=int(3 + 7 * glow))
    text_c(d, (cx, cy + 50 * s), "USE BY", font(int(34 * s) + 1, "semi"), DARK)
    text_c(d, (cx, cy + 105 * s), "02 JAN", font(int(44 * s) + 1), DARK)


def s1(img, d, t, T, th):
    biscuits(d, 540, 600, 1.0, "BEST BEFORE", pop(prog(t, 0.5, 0.4)), th["accent"])
    if t > 1.0:
        g = pop(prog(t, 1.0, 0.4))
        text_c(d, (540, 960), "unsafe now?", font(int(72 * g) + 1), th["accent"])


def s2(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.4))
    text_c(d, (540, 420), "BEST BEFORE", font(int(90 * g) + 1), WHITE)
    if t > 0.5:
        tag(d, 620, "= quality", th["accent"], pop(prog(t, 0.5, 0.4)), 70)
    if t > 1.0:
        text_c(d, (540, 800), "FSSAI", font(int(56 * pop(prog(t, 1.0, 0.4))) + 1), th["soft"])


def s3(img, d, t, T, th):
    # fresh crisp biscuit vs a slightly soft one, still OK
    for k, (x, lab) in enumerate([(300, "before"), (780, "after")]):
        r = 130
        col = (245, 215, 150) if k == 0 else (215, 185, 130)
        g = pop(prog(t, 0.2 + 0.5 * k, 0.4))
        d.ellipse([x - r * g, 560 - r * g, x + r * g, 560 + r * g], fill=col)
        for j in range(5):
            px, py = x - 60 + j * 30, 540 + (j % 2) * 40
            d.ellipse([px - 8, py - 8, px + 8, py + 8], fill=(180, 130, 70))
        text_c(d, (x, 760), lab, font(46, "semi"), WHITE)
    if t > 1.3:
        tag(d, 920, "may be safe, just less fresh", th["accent"], pop(prog(t, 1.3, 0.4)), 48)


def s4(img, d, t, T, th):
    milk(d, 330, 620, 1.0, pop(prog(t, 0.2, 0.4)), th["accent"])
    if t > 0.6:
        g = pop(prog(t, 0.6, 0.4))
        d.rounded_rectangle([590, 420, 1010, 560], 30, fill=th["accent"])
        text_c(d, (800, 490), "= safety", font(int(64 * g) + 1), DARK)
    if t > 1.2:
        g = pop(prog(t, 1.2, 0.4))
        text_c(d, (800, 650), "after it:", font(int(44 * g) + 1, "semi"), WHITE)
        text_c(d, (800, 730), "✗ don't eat", font(int(46 * g) + 1, "sym"), REDX)
        text_c(d, (800, 810), "✗ can't be sold", font(int(46 * g) + 1, "sym"), REDX)


def s5(img, d, t, T, th):
    biscuits(d, 540, 520, 0.8, "BEST BEFORE")
    if t > 0.5:
        g = pop(prog(t, 0.5, 0.4))
        d.rounded_rectangle([180, 760, 900, 980], 30, fill=(255, 255, 255, 40))
        text_c(d, (540, 820), "Store in a cool,", font(int(48 * g) + 1, "semi"), WHITE)
        text_c(d, (540, 900), "dry place", font(int(48 * g) + 1, "semi"), WHITE)
    if t > 1.3:
        tag(d, 1100, "dates assume the right storage", th["accent"], pop(prog(t, 1.3, 0.4)), 44)


def s6(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.4))
    biscuits(d, 290, 560, 0.55, "BEST BEFORE")
    milk(d, 800, 560, 0.6)
    if t > 0.4:
        text_c(d, (290, 800), "quality", font(int(64 * g) + 1), th["accent"])
        text_c(d, (800, 800), "safety", font(int(64 * g) + 1), th["accent"])
    if t > 1.1:
        tag(d, 1000, "best before ≠ use by", th["accent"], pop(prog(t, 1.1, 0.4)), 56, "sym")


SCENES = [
    dict(say="Biscuits past their best before date. Are they unsafe now?", draw=s1),
    dict(say="Not necessarily. F.S.S.A.I. says best before is about quality.",
         show="Not necessarily. FSSAI says best before is about quality.", draw=s2),
    dict(say="After it, food may still be safe, just less fresh or crisp.", draw=s3),
    dict(say="Use by, or expiry, is about safety: after it, don't eat it, and shops can't sell it.", draw=s4),
    dict(say="Both dates assume the pack was stored as the label says.", draw=s5),
    dict(say="Best before is about quality; use by is about safety.", draw=s6),
]

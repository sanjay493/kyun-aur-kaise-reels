import math
from engine import font, text_c, ease, pop, prog, clamp, W

SERIES = "study"
TITLE = "Studying while chatting? The hidden switch cost"
WHITE, DARK = (255, 255, 255), (20, 30, 40)
PAPER, INK = (250, 246, 232), (40, 60, 120)
CHAT = (90, 200, 120)
RED = (255, 95, 95)


def book(d, cx, cy, s=1.0):
    d.rounded_rectangle([cx - 170 * s, cy - 120 * s, cx + 170 * s, cy + 120 * s], 16 * s, fill=PAPER)
    d.line([(cx, cy - 120 * s), (cx, cy + 120 * s)], fill=(190, 180, 160), width=int(5 * s))
    text_c(d, (cx - 85 * s, cy - 40 * s), "x² + 5x", font(int(36 * s), "bold"), INK)
    text_c(d, (cx - 85 * s, cy + 20 * s), "+ 6 = 0", font(int(36 * s), "bold"), INK)
    for i in range(4):
        y = cy - 60 * s + i * 40 * s
        d.line([(cx + 30 * s, y), (cx + 140 * s, y)], fill=(180, 180, 200), width=int(4 * s))


def phone(d, cx, cy, s=1.0, ping=0.0):
    d.rounded_rectangle([cx - 85 * s, cy - 160 * s, cx + 85 * s, cy + 160 * s], 24 * s, fill=(30, 35, 45), outline=WHITE, width=4)
    for i in range(3):
        y = cy - 100 * s + i * 70 * s
        w = (110 if i % 2 == 0 else 80) * s
        x0 = cx - 65 * s if i % 2 == 0 else cx + 65 * s - w
        d.rounded_rectangle([x0, y - 22 * s, x0 + w, y + 22 * s], 14 * s, fill=CHAT if i % 2 else (230, 230, 240))
    if ping > 0:
        r = 28 * s * ping
        d.ellipse([cx + 70 * s - r, cy - 160 * s - r, cx + 70 * s + r, cy - 160 * s + r], fill=RED)


def s1(img, d, t, T, th):
    text_c(d, (540, 330), "Maths + chats?", font(66, "bold"), WHITE)
    book(d, 330, 780, 1.0)
    ping = pop(prog(t % 1.2, 0.0, 0.4))
    phone(d, 790, 780, 1.0, ping)
    if t > 1.4:
        g = pop(prog(t, 1.4, 0.5))
        text_c(d, (540, 1080), "a hidden cost", font(int(66 * g) + 1, "bold"), th["accent"])


def s2(img, d, t, T, th):
    text_c(d, (540, 330), "Every switch:", font(64, "bold"), WHITE)
    text_c(d, (540, 410), "the brain reloads the rules", font(54, "bold"), th["accent"])
    # loading circle in the middle, book and phone either side
    book(d, 230, 800, 0.6)
    phone(d, 860, 800, 0.7)
    cx, cy, R = 545, 800, 90
    d.ellipse([cx - R, cy - R, cx + R, cy + R], outline=(255, 255, 255, 60), width=16)
    a0 = (t * 300) % 360
    d.arc([cx - R, cy - R, cx + R, cy + R], a0, a0 + 100, fill=th["accent"], width=16)
    # arrows back and forth
    text_c(d, (545, 1090), "loading...", font(48, "semi"), th["soft"])


def s3(img, d, t, T, th):
    text_c(d, (540, 330), "Tiny delays add up", font(64, "bold"), WHITE)
    # a stack of small blocks growing
    n = int(1 + 23 * ease(prog(t, 0.2, 2.2)))
    for i in range(n):
        col, row = i % 6, i // 6
        x = 300 + col * 96
        y = 1060 - row * 120
        d.rounded_rectangle([x - 40, y - 50, x + 40, y + 50], 12, fill=th["accent"] + (220,))
    text_c(d, (540, 420), "each switch: tenths of a second", font(44, "semi"), th["soft"])


def s4(img, d, t, T, th):
    text_c(d, (540, 330), "Psychologist David Meyer:", font(54, "bold"), WHITE)
    # bar showing productive time with 40% eaten up
    k = ease(prog(t, 0.4, 1.4))
    x0, x1, y = 160, 920, 760
    d.rounded_rectangle([x0, y - 70, x1, y + 70], 30, fill=(90, 200, 140))
    lost = x0 + (x1 - x0) * 0.4 * k
    if k > 0:
        d.rounded_rectangle([x0, y - 70, lost, y + 70], 30, fill=RED)
    text_c(d, (540, 600), "your study time", font(46, "semi"), WHITE)
    if t > 1.6:
        g = pop(prog(t, 1.6, 0.5))
        text_c(d, (540, 940), "up to 40% lost", font(int(80 * g) + 1, "bold"), th["accent"])
        text_c(d, (540, 1040), "to switching", font(int(56 * g) + 1, "bold"), WHITE)


def s5(img, d, t, T, th):
    text_c(d, (540, 330), "Harder tasks cost more", font(62, "bold"), WHITE)
    for k, (lab, h, col) in enumerate((("easy task", 160, (90, 200, 140)), ("maths problem", 420, RED))):
        x = 330 + 420 * k
        hh = h * ease(prog(t, 0.3 + 0.3 * k, 1.0))
        d.rounded_rectangle([x - 90, 1060 - hh, x + 90, 1060], 20, fill=col)
        text_c(d, (x, 1120), lab, font(46, "bold"), WHITE)
    text_c(d, (540, 430), "switch cost", font(48, "semi"), th["soft"])


def s6(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.5))
    text_c(d, (540, 340), "One task at a time", font(int(68 * g) + 1, "bold"), th["accent"])
    book(d, 540, 700, 1.1)
    if t > 0.9:
        g2 = pop(prog(t, 0.9, 0.5))
        phone(d, 540, 1010, 0.6 * g2 + 0.01)
        text_c(d, (850, 1010), "later", font(int(56 * g2) + 1, "bold"), WHITE)


SCENES = [
    dict(say="Solving maths while replying to chats? You're paying a hidden cost.", draw=s1),
    dict(say="Each switch makes your brain reload the rules of the new task.", draw=s2),
    dict(say="One switch costs only tenths of a second, but switches add up.", draw=s3),
    dict(say="Psychologist David Meyer estimates switching can eat up to forty percent of productive time.",
         show="Psychologist David Meyer estimates switching can eat up to 40% of productive time.", draw=s4),
    dict(say="Harder tasks cost more to switch.", draw=s5),
    dict(say="Finish the sum, then the chat. One task at a time is faster.", draw=s6),
]

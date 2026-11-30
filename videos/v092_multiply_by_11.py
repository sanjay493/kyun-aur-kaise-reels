from engine import font, text_c, ease, pop, prog, clamp, W

SERIES = "maths"
TITLE = "Multiply by 11 in two seconds"
WHITE, DARK = (255, 255, 255), (20, 30, 40)
PINK, GREEN = (255, 130, 170), (150, 235, 140)


def big(d, y, s, col, size=150):
    text_c(d, (540, y), s, font(size, "bold"), col)


def s1(img, d, t, T, th):
    g = pop(prog(t, 0.1, 0.5))
    big(d, 600, "23 × 11", WHITE, int(160 * g) + 1)
    if t > 0.8:
        g2 = pop(prog(t, 0.8, 0.4))
        big(d, 820, "= ?", th["accent"], int(140 * g2) + 1)
    if t > 1.4:
        text_c(d, (540, 1060), "in 2 seconds", font(54, "semi"), th["soft"])


def s2(img, d, t, T, th):
    text_c(d, (540, 340), "Split the digits", font(62, "bold"), WHITE)
    k = ease(prog(t, 0.1, 0.8))
    gap = 170 * k
    text_c(d, (540 - 60 - gap, 600), "2", font(170, "bold"), PINK)
    text_c(d, (540 + 60 + gap, 600), "3", font(170, "bold"), PINK)
    if t > 1.0:
        g = pop(prog(t, 1.0, 0.5))
        text_c(d, (540, 900), "2 + 3 = 5", font(int(110 * g) + 1, "bold"), th["accent"])


def s3(img, d, t, T, th):
    text_c(d, (540, 340), "Put it in the middle", font(62, "bold"), WHITE)
    k = ease(prog(t, 0.2, 0.8))
    text_c(d, (540 - 130, 640), "2", font(170, "bold"), PINK)
    text_c(d, (540 + 130, 640), "3", font(170, "bold"), PINK)
    y = 900 - 260 * k
    text_c(d, (540, y), "5", font(170, "bold"), th["accent"])
    if t > 1.2:
        g = pop(prog(t, 1.2, 0.5))
        text_c(d, (540, 950), "23 × 11 = 253", font(int(90 * g) + 1, "bold"), GREEN)


def s4(img, d, t, T, th):
    text_c(d, (540, 340), "Why?", font(70, "bold"), th["accent"])
    g = pop(prog(t, 0.2, 0.5))
    text_c(d, (540, 520), "× 11 = × 10 + × 1", font(int(76 * g) + 1, "bold"), WHITE)
    if t > 1.0:
        text_c(d, (720, 700), "230", font(100, "bold"), WHITE, anchor="rm")
        text_c(d, (720, 820), "+  23", font(100, "bold"), WHITE, anchor="rm")
        d.line([(400, 890), (740, 890)], fill=WHITE, width=6)
    if t > 1.8:
        g2 = pop(prog(t, 1.8, 0.4))
        text_c(d, (720, 970), "253", font(int(100 * g2) + 1, "bold"), GREEN, anchor="rm")
        # highlight the middle column where 3 + 2 meet
        d.rounded_rectangle([588, 640, 668, 1030], 30, outline=th["accent"], width=5)


def s5(img, d, t, T, th):
    text_c(d, (540, 340), "Sum is 10 or more?", font(62, "bold"), WHITE)
    text_c(d, (540, 470), "57 × 11", font(110, "bold"), WHITE)
    if t > 0.5:
        g = pop(prog(t, 0.5, 0.4))
        text_c(d, (540, 650), "5 + 7 = 12", font(int(90 * g) + 1, "bold"), th["accent"])
    if t > 1.2:
        g2 = pop(prog(t, 1.2, 0.4))
        text_c(d, (540, 800), "carry the 1:  5 + 1 = 6", font(int(58 * g2) + 1, "semi"), PINK)
    if t > 1.9:
        g3 = pop(prog(t, 1.9, 0.4))
        text_c(d, (540, 980), "627", font(int(140 * g3) + 1, "bold"), GREEN)


def s6(img, d, t, T, th):
    d.rounded_rectangle([90, 330, W - 90, 1100], 50, fill=(255, 255, 255, 30), outline=th["accent"], width=6)
    text_c(d, (540, 450), "× 11", font(90, "bold"), WHITE)
    for i, w in enumerate(("split,", "add,", "put it in the middle.")):
        if t > 0.2 + i * 0.4:
            g = pop(prog(t, 0.2 + i * 0.4, 0.4))
            text_c(d, (540, 640 + i * 150), w, font(int(76 * g) + 1, "bold"), th["accent"] if i == 2 else WHITE)


SCENES = [
    dict(say="Can you do twenty-three times eleven in two seconds?",
         show="Can you do 23 × 11 in two seconds?", draw=s1),
    dict(say="Split the digits: two and three. Add them: five.",
         show="Split the digits: 2 and 3. Add them: 5.", draw=s2),
    dict(say="Put the five in the middle: two hundred fifty-three.",
         show="Put the 5 in the middle: 253.", draw=s3),
    dict(say="Why? Times eleven is times ten plus times one: two hundred thirty plus twenty-three.",
         show="Why? × 11 is × 10 plus × 1: 230 + 23.", draw=s4),
    dict(say="If the middle is ten or more, carry the one: fifty-seven times eleven is six hundred twenty-seven.",
         show="If the middle is 10 or more, carry the 1: 57 × 11 = 627.", draw=s5),
    dict(say="Times eleven: split, add, put it in the middle.",
         show="× 11: split, add, put it in the middle.", draw=s6),
]

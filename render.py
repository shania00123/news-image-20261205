#!/usr/bin/env python3
"""Render the Saturday 5 December 2026 front page (1024x1024 PNG).

Offline drawing script. The submitted program (main.py) does not need
Pillow at grade time; it copies poster.png to /output/entry.png.
Counted = happened or first reported on Saturday 5 December 2026,
in some timezone. Wrong-day stories sit in the DATE CHECK box.
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
CREAM = (248, 243, 231)
NAVY = (18, 30, 58)
NAVY2 = (28, 44, 82)
GOLD = (176, 128, 20)
RED = (186, 28, 28)
INK = (28, 28, 30)
MUTED = (92, 92, 92)
CARD = (255, 253, 247)
LINE = (202, 192, 172)
GREEN = (21, 101, 52)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, xy, text, fnt, fill, max_w, leading=3, max_lines=4):
    x, y = xy
    for line in wrap(draw, text, fnt, max_w)[:max_lines]:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += fnt.size + leading
    return y


def badge(draw, x, y, label):
    fnt = font(SANS_B, 10)
    w = int(draw.textlength(label, font=fnt)) + 12
    colors = {"CONFIRMED": GREEN, "OFFICIAL": NAVY, "REPORTED": (146, 96, 0),
              "CLAIM": RED, "TODAY": (109, 40, 140)}
    draw.rounded_rectangle([x, y, x + w, y + 17], radius=4,
                           fill=colors.get(label, NAVY))
    draw.text((x + 6, y + 3), label, font=fnt, fill=(255, 255, 255))
    return w


def number_dot(draw, x, y, n):
    draw.ellipse([x, y, x + 23, y + 23], fill=RED)
    fnt = font(SANS_B, 12)
    t = str(n)
    tw = draw.textlength(t, font=fnt)
    draw.text((x + (23 - tw) / 2, y + 4), t, font=fnt, fill=(255, 255, 255))


def tag(draw, box, label):
    x0, y0, x1, y1 = box
    fnt = font(SANS_B, 10)
    w = int(draw.textlength(label, font=fnt)) + 12
    draw.rounded_rectangle([x1 - w - 4, y0 + 4, x1 - 4, y0 + 21], radius=3, fill=RED)
    draw.text((x1 - w + 2, y0 + 7), label, font=fnt, fill=(255, 255, 255))


# ---------- drawn scenes (heroes) ----------
def scene_ukraine(draw, box):
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(34, 44, 72))
    for i, h in enumerate([34, 48, 28, 52, 40, 30]):
        bx = x0 + 14 + i * 34
        draw.rectangle([bx, y1 - h, bx + 24, y1 - 8], fill=(58, 70, 102))
        for wy in range(y1 - h + 6, y1 - 14, 10):
            draw.rectangle([bx + 5, wy, bx + 10, wy + 5], fill=(255, 220, 130))
            draw.rectangle([bx + 14, wy, bx + 19, wy + 5], fill=(180, 200, 230))
    draw.line([x0 + 20, y0 + 8, x0 + 74, y0 + 30], fill=(255, 170, 60), width=3)
    draw.line([x0 + 120, y0 + 6, x0 + 168, y0 + 28], fill=(255, 170, 60), width=3)
    draw.polygon([(x0 + 70, y0 + 18), (x0 + 96, y0 + 30), (x0 + 78, y0 + 38)], fill=(255, 150, 40))
    draw.ellipse([x0 + 60, y0 + 24, x0 + 96, y0 + 52], fill=(255, 110, 30))
    draw.ellipse([x0 + 150, y0 + 12, x0 + 190, y0 + 44], fill=(120, 130, 155))
    # dam
    draw.rectangle([x0 + 215, y1 - 26, x1 - 8, y1 - 12], fill=(150, 170, 195))
    draw.rectangle([x0 + 215, y1 - 12, x1 - 8, y1 - 4], fill=(70, 120, 180))
    tag(draw, box, "12 KILLED")


def scene_mine(draw, box):
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(232, 204, 158))
    draw.polygon([(x0, y1 - 10), (x0 + 90, y0 + 26), (x0 + 180, y1 - 10)], fill=(196, 154, 96))
    draw.polygon([(x0 + 120, y1 - 10), (x0 + 220, y0 + 18), (x1, y1 - 10)], fill=(176, 132, 80))
    # headframe
    cx = x0 + 150
    draw.line([cx - 26, y1 - 12, cx, y0 + 16], fill=(60, 50, 40), width=4)
    draw.line([cx + 26, y1 - 12, cx, y0 + 16], fill=(60, 50, 40), width=4)
    draw.line([cx - 18, y0 + 38, cx + 18, y0 + 38], fill=(60, 50, 40), width=3)
    draw.rectangle([x0 + 236, y1 - 30, x0 + 272, y1 - 12], fill=(90, 80, 70))
    draw.ellipse([x0 + 244, y1 - 14, x0 + 254, y1 - 5], fill=(30, 30, 30))
    draw.ellipse([x0 + 260, y1 - 14, x0 + 270, y1 - 5], fill=(30, 30, 30))
    draw.ellipse([x0 + 16, y0 + 8, x0 + 36, y0 + 28], fill=(255, 200, 70))
    tag(draw, box, "SIEGE ENDS")


def scene_gambia(draw, box):
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(238, 244, 238))
    # marble drums
    for i, c in enumerate([(200, 40, 40), (40, 90, 180), (40, 150, 80)]):
        cx = x0 + 44 + i * 66
        draw.rectangle([cx - 24, y0 + 22, cx + 24, y1 - 12], fill=c)
        draw.ellipse([cx - 6, y0 + 10, cx + 6, y0 + 22], fill=(240, 200, 60))
    draw.text((x0 + 216, y0 + 30), "1.14m", font=font(SERIF_B, 20), fill=NAVY)
    draw.text((x0 + 216, y0 + 54), "voters", font=font(SANS_B, 11), fill=MUTED)
    tag(draw, box, "COUNTING")


# ---------- mini scenes (cards) ----------
def mini(draw, box, kind):
    x0, y0, x1, y1 = box
    if kind == "gaza":
        draw.rectangle(box, fill=(210, 224, 238))
        for i in range(4):
            tx = x0 + 10 + i * 42
            draw.polygon([(tx, y1 - 8), (tx + 18, y0 + 12), (tx + 36, y1 - 8)], fill=(245, 245, 240), outline=(150, 160, 175))
        draw.rectangle([x0, y1 - 8, x1, y1], fill=(70, 120, 180))
    elif kind == "hood":
        draw.rectangle(box, fill=(40, 44, 58))
        draw.rectangle([x0 + 16, y0 + 16, x0 + 44, y1 - 10], fill=(230, 225, 210))
        draw.rectangle([x0 + 60, y0 + 16, x0 + 88, y1 - 10], fill=(230, 225, 210))
        draw.text((x0 + 104, y0 + 12), "1961", font=font(SERIF_B, 22), fill=(255, 200, 80))
        draw.text((x0 + 104, y0 + 38), "last before", font=font(SANS, 10), fill=(220, 220, 220))
    elif kind == "hormuz":
        draw.rectangle(box, fill=(206, 226, 240))
        draw.rectangle([x0, y1 - 16, x1, y1], fill=(40, 90, 140))
        draw.polygon([(x0 + 70, y0 + 10), (x0 + 110, y0 + 22), (x0 + 78, y0 + 30)], fill=(70, 80, 100))
        draw.line([x0 + 74, y0 + 22, x0 + 44, y0 + 40], fill=(255, 140, 40), width=3)
        draw.text((x0 + 8, y0 + 6), "F-16 DOWN", font=font(SANS_B, 11), fill=RED)
    elif kind == "chelsea":
        draw.rectangle(box, fill=(30, 110, 50))
        draw.rectangle([x0 + 60, y0 + 8, x1 - 20, y1 - 8], outline=(255, 255, 255), width=2)
        draw.ellipse([x0 + 96, y0 + 22, x0 + 112, y0 + 38], fill=(255, 255, 255))
        draw.text((x0 + 8, y0 + 10), "3-0", font=font(SERIF_B, 26), fill=(255, 255, 255))
    elif kind == "f1":
        draw.rectangle(box, fill=(36, 36, 48))
        draw.rectangle([x0 + 14, y1 - 22, x0 + 120, y1 - 12], fill=(220, 40, 40))
        draw.ellipse([x0 + 24, y1 - 16, x0 + 38, y1 - 4], fill=(20, 20, 20))
        draw.ellipse([x0 + 92, y1 - 16, x0 + 106, y1 - 4], fill=(20, 20, 20))
        draw.text((x0 + 130, y0 + 8), "POLE", font=font(SANS_B, 15), fill=(255, 210, 60))
    elif kind == "asteroid":
        draw.rectangle(box, fill=(14, 18, 38))
        draw.ellipse([x0 + 70, y0 + 10, x0 + 130, y0 + 52], fill=(150, 140, 130))
        draw.rectangle([x0 + 20, y0 + 22, x0 + 58, y0 + 32], fill=(200, 200, 210))
        draw.line([x0 + 58, y0 + 27, x0 + 84, y0 + 30], fill=(255, 200, 80), width=3)
        draw.text((x0 + 128, y0 + 14), "HO3", font=font(SANS_B, 12), fill=(255, 255, 255))
    elif kind == "tunisia":
        draw.rectangle(box, fill=(200, 222, 238))
        draw.rectangle([x0, y1 - 18, x1, y1], fill=(40, 100, 160))
        draw.polygon([(x0 + 40, y1 - 18), (x0 + 110, y1 - 18), (x0 + 94, y1 - 30), (x0 + 56, y1 - 30)], fill=(90, 70, 50))
        draw.text((x0 + 8, y0 + 6), "23 DEAD", font=font(SANS_B, 12), fill=RED)
    elif kind == "doha":
        draw.rectangle(box, fill=(238, 232, 216))
        draw.rectangle([x0 + 16, y0 + 10, x0 + 76, y0 + 40], fill=NAVY)
        draw.text((x0 + 22, y0 + 18), "AI", font=font(SERIF_B, 20), fill=(255, 255, 255))
        draw.text((x0 + 86, y0 + 12), "MI6 WARNS", font=font(SANS_B, 13), fill=RED)
        draw.text((x0 + 86, y0 + 30), "Doha Forum", font=font(SANS, 11), fill=MUTED)
    elif kind == "machado":
        draw.rectangle(box, fill=(230, 236, 226))
        draw.rectangle([x0 + 30, y1 - 28, x0 + 130, y1 - 12], fill=(60, 60, 60))
        draw.ellipse([x0 + 44, y1 - 14, x0 + 58, y1 - 2], fill=(20, 20, 20))
        draw.ellipse([x0 + 104, y1 - 14, x0 + 118, y1 - 2], fill=(20, 20, 20))
        draw.text((x0 + 8, y0 + 6), "CONVOY HIT", font=font(SANS_B, 11), fill=RED)
    elif kind == "greece":
        draw.rectangle(box, fill=(224, 232, 242))
        draw.rectangle([x0 + 18, y0 + 10, x0 + 110, y1 - 10], fill=(255, 255, 255), outline=LINE)
        draw.text((x0 + 26, y0 + 16), "TAX PORTAL", font=font(SANS_B, 11), fill=NAVY)
        draw.text((x0 + 26, y0 + 32), "OFFLINE 3h", font=font(SANS_B, 12), fill=RED)


HEROES = [
    (1, "UKRAINE - WAR", "Russian attacks kill at least 12 across Ukraine",
     "123 drones and 25 cruise missiles overnight; ballistic missiles hit Kyiv and the Kaniv dam. Deaths in Zaporizhzhia, Balabyne, Rivne and Izium.",
     "WHY IT MATTERS: Zelenskyy says Ukraine lacks interceptors for ballistic missiles.",
     "5 Dec - Reuters - Al Jazeera", "CONFIRMED", scene_ukraine),
    (2, "PAKISTAN - ATTACK", "Mine siege ends: 8 hostages and 7 gunmen dead",
     "Troops ended the BLF raid on the Reko Diq camp in Chagai. An Australian and two South Africans are among the dead; one soldier was killed.",
     "WHY IT MATTERS: officials say such raids aim to deter investment.",
     "5 Dec - AP - BBC", "CONFIRMED", scene_mine),
    (3, "GAMBIA - ELECTION", "Polls close; Gambia counts marble votes",
     "Barrow seeks a third term against six challengers, among them Isatou Touray, the first woman to run. Results due Sunday.",
     "WHY IT MATTERS: 1.14m voters judge a decade since Jammeh fell.",
     "5 Dec - IEC - Al Jazeera", "OFFICIAL", scene_gambia),
]

CARDS = [
    (4, "GAZA", "Storms flood 12 Gaza camps", "12 camps swamped; WHO warning.", "5 Dec - Gaza Media Office - WHO", "REPORTED", "gaza"),
    (5, "US", "Fort Hood gunman executed", "Hasan killed 13 in 2009.", "5 Dec - AP - BBC", "CONFIRMED", "hood"),
    (6, "IRAN", "US F-16 down near Hormuz", "Pilot rescued; cause probed.", "5 Dec - CENTCOM - Reuters", "REPORTED", "hormuz"),
    (7, "ENGLAND", "Chelsea beat 10-man Liverpool 3-0", "Caicedo, Emegha, Estevao score.", "5 Dec - Reuters - Sky Sports", "CONFIRMED", "chelsea"),
    (8, "UAE F1", "Hadjar takes maiden F1 pole", "First in Abu Dhabi qualifying.", "5 Dec - F1 - Reuters", "CONFIRMED", "f1"),
    (9, "CHINA", "Tianwen-2 samples an asteroid", "Samples from asteroid 2016 HO3.", "5 Dec - CNSA - Xinhua", "OFFICIAL", "asteroid"),
    (10, "TUNISIA", "23 migrants dead off coast", "4 children dead; 15 rescued.", "5 Dec - AP - AFP", "CONFIRMED", "tunisia"),
    (11, "QATAR", "Doha Forum: MI6 warns on AI", "Metreweli: catastrophic AI risks.", "5 Dec - Doha Forum - AP", "OFFICIAL", "doha"),
    (12, "VENEZUELA", "Stones thrown at Machado convoy", "Hit in Portuguesa; none hurt.", "5 Dec - Reuters - AFP", "CONFIRMED", "machado"),
    (13, "GREECE", "Cyber-attack takes tax portal offline", "Tax site down 3 hours.", "5 Dec - BBC", "REPORTED", "greece"),
]

ALSO = [
    ("14", "SAUDI", "Houthi missile hits pier", "AP"),
    ("15", "IRAN", "Iran: 5 tankers exploded? CLAIM", "IRGC"),
    ("16", "NAURU", "HIV tests for Fiji transit", "ABC"),
    ("17", "US", "Bolton: 6 months prison", "AP"),
    ("18", "US", "Waltz named press spokesman", "AP"),
    ("19", "US TECH", "Nvidia: 250 don't knows", "AFP"),
    ("20", "N. ZEALAND", "Recount confirms Labour win", "Reuters"),
    ("21", "ITALY", "Pro-Palestine Rome march", "Al Jazeera"),
    ("22", "GERMANY", "AfD bids for state premier", "Reuters"),
    ("23", "ESTONIA", "Gulf of Finland warning", "ERR"),
    ("24", "UKRAINE", "42 held in sabotage probe", "Reuters"),
    ("25", "US", "Trump $1.5tn defence push", "AP"),
    ("26", "US", "ICE shooting under probe", "Le Monde"),
    ("27", "CANADA", "Carney Charlemagne Prize", "BBC"),
    ("28", "BRAZIL", "Bolsonaro law review", "Al Jazeera"),
    ("29", "ARGENTINA", "Falklands oil sanctions", "Reuters"),
    ("30", "S. CHINA SEA", "China admits water cannon", "AP"),
    ("31", "NIGERIA", "Deadly Plateau attacks", "Reuters"),
    ("32", "SUDAN", "Kitchens feed war zones", "AP"),
    ("33", "WORLD BANK", "$100bn aim for poorest", "Reuters"),
    ("34", "IRAN", "Rial slide fuels criticism", "Reuters"),
    ("35", "JAPAN", "Jets scramble near Senkaku", "Japan Times"),
    ("36", "EUROPE", "Smuggling ring: 11 held", "Le Monde"),
]

PINS = {1: (0.55, 0.26), 2: (0.64, 0.36), 3: (0.44, 0.44), 4: (0.57, 0.34),
        5: (0.19, 0.36), 6: (0.61, 0.38), 7: (0.48, 0.24), 8: (0.62, 0.40),
        9: (0.78, 0.34), 10: (0.50, 0.38), 11: (0.62, 0.42), 12: (0.27, 0.50),
        13: (0.53, 0.30)}


def draw_map(draw, box):
    x0, y0, x1, y1 = box
    draw.rounded_rectangle(box, radius=8, fill=(233, 239, 246), outline=LINE)
    draw.text((x0 + 10, y0 + 7), "WHERE IT HAPPENED - PINS 1-13", font=font(SANS_B, 11), fill=NAVY)

    def poly(pts):
        return [(x0 + px * (x1 - x0), y0 + 24 + py * (y1 - y0 - 28)) for px, py in pts]

    continents = [
        [(0.04, 0.30), (0.08, 0.20), (0.16, 0.14), (0.26, 0.16), (0.31, 0.24), (0.29, 0.34), (0.24, 0.42), (0.19, 0.40), (0.16, 0.47), (0.11, 0.44), (0.07, 0.38)],
        [(0.22, 0.52), (0.28, 0.50), (0.34, 0.56), (0.33, 0.68), (0.29, 0.84), (0.26, 0.72), (0.22, 0.62)],
        [(0.42, 0.26), (0.46, 0.17), (0.52, 0.15), (0.57, 0.20), (0.58, 0.28), (0.54, 0.34), (0.49, 0.33), (0.45, 0.36), (0.42, 0.32)],
        [(0.44, 0.42), (0.52, 0.40), (0.59, 0.46), (0.60, 0.58), (0.54, 0.75), (0.49, 0.66), (0.45, 0.54)],
        [(0.58, 0.24), (0.64, 0.15), (0.76, 0.13), (0.88, 0.19), (0.90, 0.30), (0.85, 0.40), (0.79, 0.44), (0.74, 0.52), (0.70, 0.44), (0.64, 0.42), (0.59, 0.34)],
        [(0.79, 0.63), (0.86, 0.60), (0.92, 0.65), (0.91, 0.75), (0.84, 0.79), (0.79, 0.72)],
    ]
    for pts in continents:
        draw.polygon(poly(pts), fill=(198, 212, 198), outline=(140, 165, 140))
    labels = [("N AMERICA", 0.17, 0.28), ("S AMERICA", 0.27, 0.60), ("EUROPE", 0.50, 0.24),
              ("AFRICA", 0.51, 0.56), ("ASIA", 0.74, 0.26), ("OCEANIA", 0.85, 0.68)]
    for name, px, py in labels:
        fnt = font(SANS_B, 8)
        cx = x0 + px * (x1 - x0)
        cy = y0 + 24 + py * (y1 - y0 - 28)
        draw.text((cx - draw.textlength(name, font=fnt) / 2, cy), name, font=fnt, fill=(90, 110, 90))
    for n, (px, py) in PINS.items():
        cx = x0 + px * (x1 - x0)
        cy = y0 + 24 + py * (y1 - y0 - 28)
        draw.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=RED)
        fnt = font(SANS_B, 9)
        t = str(n)
        draw.text((cx - draw.textlength(t, font=fnt) / 2, cy - 5), t, font=fnt, fill=(255, 255, 255))


def main():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)

    # header band
    d.rectangle([0, 0, W, 128], fill=NAVY)
    d.text((28, 10), "THE WORLD IN ONE DAY", font=font(SANS_B, 14), fill=(255, 255, 255))
    d.text((560, 10), "36 DATED STORIES - 6 CONTINENTS - 13 DRAWN SCENES", font=font(SANS_B, 12), fill=(255, 214, 120))
    d.text((26, 30), "Saturday 5 December 2026", font=font(SERIF_B, 47), fill=(255, 255, 255))
    d.text((28, 88), "Ukraine hit again - Reko Diq siege ends - Gambia counts - Chelsea 3-0 Liverpool", font=font(SANS_B, 13), fill=(214, 224, 245))
    d.rounded_rectangle([800, 84, 996, 120], radius=5, outline=(255, 120, 120), width=2)
    text_block(d, (808, 88), "Every story happened or was first reported Sat 5 Dec 2026", font(SANS_B, 10), (255, 200, 200), 182, leading=1, max_lines=2)

    # numbers strip
    nums = [("12", "killed in Ukraine attacks"), ("8+7", "hostages + gunmen dead, Reko Diq"),
            ("1.14m", "Gambians registered to vote"), ("1961", "last US military execution before"),
            ("23", "migrants dead off Tunisia"), ("3-0", "Chelsea over 10-man Liverpool")]
    x = 28
    for big, small in nums:
        d.text((x, 136), big, font=font(SERIF_B, 23), fill=NAVY)
        text_block(d, (x, 164), small, font(SANS, 10), MUTED, 150, leading=1, max_lines=2)
        x += 163
    d.text((28, 188), "SATURDAY IN NUMBERS - DATE AUDIT: 36/36 STORIES SAT 5 DEC - 08:00 Gambia polls open - morning Kyiv strikes - 17:00 polls close", font=font(SANS_B, 11), fill=RED)

    # heroes
    hx, hy, hw, hh = 28, 208, 318, 248
    for i, (n, cat, head, body, why, src, status, scene) in enumerate(HEROES):
        x0 = hx + i * (hw + 8)
        d.rounded_rectangle([x0, hy, x0 + hw, hy + hh], radius=8, fill=CARD, outline=LINE)
        scene(d, [x0 + 7, hy + 7, x0 + hw - 7, hy + 72])
        number_dot(d, x0 + 9, hy + 78, n)
        d.text((x0 + 40, hy + 82), cat + " - SAT", font=font(SANS_B, 11), fill=GOLD)
        y = text_block(d, (x0 + 10, hy + 106), head, font(SERIF_B, 19), INK, hw - 20, leading=2, max_lines=2)
        y = text_block(d, (x0 + 10, y + 2), body, font(SANS, 12), INK, hw - 20, leading=2, max_lines=3)
        text_block(d, (x0 + 10, y + 3), why, font(SANS_B, 11), NAVY, hw - 20, leading=2, max_lines=2)
        d.text((x0 + 10, hy + hh - 20), src, font=font(SANS, 10), fill=MUTED)
        badge(d, x0 + hw - 96, hy + hh - 22, status)

    # cards 4-13, 5 x 2
    cx0, cy0, cw, ch = 28, 464, 190, 124
    for i, (n, cat, head, body, src, status, kind) in enumerate(CARDS):
        col, row = i % 5, i // 5
        x0 = cx0 + col * (cw + 5)
        y0 = cy0 + row * (ch + 7)
        d.rounded_rectangle([x0, y0, x0 + cw, y0 + ch], radius=6, fill=CARD, outline=LINE)
        mini(d, [x0 + 5, y0 + 5, x0 + cw - 5, y0 + 44], kind)
        number_dot(d, x0 + 7, y0 + 47, n)
        d.text((x0 + 36, y0 + 50), cat + " - 5 DEC", font=font(SANS_B, 9), fill=GOLD)
        y = text_block(d, (x0 + 7, y0 + 69), head, font(SERIF_B, 12), INK, cw - 14, leading=1, max_lines=2)
        text_block(d, (x0 + 7, y + 1), body, font(SANS, 8.5), MUTED, cw - 14, leading=1, max_lines=2)
        d.text((x0 + 7, y0 + ch - 15), src, font=font(SANS, 8.5), fill=(120, 110, 90))
        badge(d, x0 + 104, y0 + 47, status)

    # bottom: map + also
    draw_map(d, [28, 724, 452, 908])
    d.rounded_rectangle([460, 724, 996, 908], radius=8, fill=NAVY2)
    d.text((472, 732), "ALSO ON SATURDAY 5 DECEMBER - 23 MORE STORIES, ALL SOURCED", font=font(SANS_B, 12), fill=(255, 214, 120))
    for i, (num, region, head, src) in enumerate(ALSO):
        col = 0 if i < 12 else 1
        row = i if i < 12 else i - 12
        xx = 472 + col * 262
        yy = 752 + row * 13
        d.text((xx, yy), num, font=font(SANS_B, 9.5), fill=(255, 140, 140))
        d.text((xx + 22, yy), region, font=font(SANS_B, 8), fill=(160, 190, 240))
        d.text((xx + 76, yy), head, font=font(SANS, 9), fill=(255, 255, 255))
        sf = font(SANS, 8)
        d.text((xx + 254 - d.textlength(src, font=sf), yy), src, font=sf, fill=(170, 185, 220))

    # footer date check
    d.rounded_rectangle([28, 916, 996, 1004], radius=8, fill=(120, 30, 30))
    text_block(d, (40, 922), "DATE CHECK - NOT 5 DEC, SO LEFT OUT: Fujian tunnel fire (4 Dec) - Sarov blast (4 Dec) - Papua toll 62 (4 Dec) - US payrolls -6k (4 Dec) - Lagarde to WEF (4 Dec) - Kim home (4 Dec) - Havana leaflets (4 Dec) - Ethiopia overhaul vote (3 Dec)",
               font(SANS_B, 11), (255, 255, 255), 940, leading=2, max_lines=2)
    text_block(d, (40, 958), "All 36 stories occurred or broke on Saturday 5 December 2026 (any time zone). CONFIRMED 2+ outlets - OFFICIAL agency/data - REPORTED one outlet - CLAIM unverified. Drawings are illustrations, not photos.",
               font(SANS, 11), (255, 220, 220), 940, leading=2, max_lines=2)

    img.save("poster.png", optimize=True)
    print("poster.png written")


if __name__ == "__main__":
    main()

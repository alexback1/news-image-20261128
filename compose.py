#!/usr/bin/env python3
"""Compose the news-image-20261128 broadsheet front page (1024x1024 PNG).

Drawn flat scenes in code, no photographs, no network. Deterministic:
fixed layout, fixed fonts, no randomness, no timestamps in pixels.
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
BG = (247, 242, 231)
INK = (20, 33, 61)
RED = (178, 34, 52)
CARD_BG = (255, 253, 248)
MUTED = (90, 90, 90)

FDIR = "/usr/share/fonts/truetype/dejavu/"
def font(name, size):
    return ImageFont.truetype(FDIR + name, size)

SERIF_B = "DejaVuSerif-Bold.ttf"
SERIF = "DejaVuSerif.ttf"
SANS = "DejaVuSans.ttf"
SANS_B = "DejaVuSans-Bold.ttf"

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

def text_w(s, f):
    return d.textbbox((0, 0), s, font=f)[2]

def centered(s, y, f, fill=INK):
    d.text(((W - text_w(s, f)) / 2, y), s, font=f, fill=fill)

def wrap(s, f, maxw):
    words, lines, cur = s.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if text_w(t, f) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

# ---- top bar ----
f_top = font(SANS_B, 11)
d.text((16, 10), "SATURDAY · WORLD NEWS", font=f_top, fill=INK)
r = "40 STORIES · 8 REGIONS · 13 DRAWN SCENES"
d.text((W - 16 - text_w(r, f_top), 10), r, font=f_top, fill=INK)
d.line([(16, 28), (W - 16, 28)], fill=INK, width=2)

# ---- masthead ----
centered("Saturday 28 November 2026", 34, font(SERIF_B, 55))
centered("Blast beside Afghan school kills 10 · Taiwan and Victoria vote · Russia claims 1,246 drones downed",
         98, font(SERIF, 15), fill=RED)

# ---- region chips ----
chips = [("EUROPE 9", (37, 99, 235)), ("MIDDLE EAST 5", (178, 34, 52)), ("AFRICA 5", (217, 119, 6)),
         ("ASIA 10", (22, 163, 74)), ("AMERICAS 3", (124, 58, 237)), ("LATIN AMERICA 6", (190, 24, 93)),
         ("OCEANIA 1", (8, 145, 178)), ("SPACE 1", (71, 85, 105))]
f_chip = font(SANS_B, 11)
x = 16
for label, col in chips:
    wch = text_w(label, f_chip) + 16
    d.rounded_rectangle([x, 122, x + wch, 142], radius=4, fill=col)
    d.text((x + 8, 126), label, font=f_chip, fill=(255, 255, 255))
    x += wch + 6

# ---- numbers strip ----
nums = [("10 · 110", "dead, hurt in Kunar blast"), ("1,246", "drones Russia claims"),
        ("53.7%", "KMT vote in Taipei"), ("12 yrs", "of Labor end in Victoria"),
        ("18–3", "sea tribunal ruling"), ("$13.1bn", "Black Friday takings")]
bw = (W - 32 - 5 * 6) / 6
f_num = font(SANS_B, 21)
f_numl = font(SANS, 9)
for i, (big, small) in enumerate(nums):
    x0 = 16 + i * (bw + 6)
    d.rounded_rectangle([x0, 150, x0 + bw, 196], radius=4, fill=INK)
    d.text((x0 + (bw - text_w(big, f_num)) / 2, 156), big, font=f_num, fill=(255, 255, 255))
    for j, ln in enumerate(wrap(small, f_numl, bw - 8)):
        d.text((x0 + (bw - text_w(ln, f_numl)) / 2, 180 + j * 11), ln, font=f_numl, fill=(210, 220, 240))

# ---- UTC strip ----
d.rounded_rectangle([16, 202, W - 16, 220], radius=3, fill=(31, 41, 55))
utc = "THE DAY IN UTC:  Kunar blast → Taiwan count → Victoria result → Crete rescues → Macy's parade → Qatar pole"
d.text((24, 205), utc, font=font(SANS_B, 10.5), fill=(255, 255, 255))

# ---- scenes ----
SKIES = [(186, 220, 245), (254, 240, 200), (30, 41, 82), (220, 242, 254), (254, 226, 226),
         (224, 242, 254), (243, 232, 255), (30, 41, 82), (224, 242, 254), (254, 243, 199),
         (229, 231, 235), (254, 226, 226), (15, 23, 42)]

def scene(idx, box):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    d.rectangle(box, fill=SKIES[idx])
    cx, cy = x0 + w / 2, y0 + h / 2
    if idx == 0:  # school + blast
        d.rectangle([cx - 40, cy - 4, cx + 40, cy + 18], fill=(180, 120, 80))
        d.polygon([(cx - 46, cy - 4), (cx, cy - 22), (cx + 46, cy - 4)], fill=(120, 70, 40))
        for a in range(0, 360, 45):
            import math
            d.line([(cx + 34, cy - 16), (cx + 34 + 16 * math.cos(math.radians(a)), cy - 16 + 16 * math.sin(math.radians(a)))], fill=(245, 158, 11), width=3)
        d.ellipse([cx + 28, cy - 22, cx + 40, cy - 10], fill=(245, 158, 11))
    elif idx == 1:  # ballot + tower
        d.rectangle([cx - 34, cy - 2, cx + 2, cy + 18], fill=(185, 28, 28))
        d.polygon([(cx - 22, cy - 16), (cx - 12, cy - 4), (cx - 2, cy - 18)], fill=(255, 255, 255))
        d.rectangle([cx + 22, cy - 24, cx + 30, cy + 18], fill=(20, 120, 110))
        d.polygon([(cx + 20, cy - 24), (cx + 26, cy - 32), (cx + 32, cy - 24)], fill=(20, 120, 110))
    elif idx == 2:  # drones night
        for dx, dy in [(-38, -12), (-8, -20), (24, -8), (40, -18)]:
            d.ellipse([cx + dx, cy + dy, cx + dx + 10, cy + dy + 6], fill=(203, 213, 225))
            d.line([(cx + dx - 4, cy + dy + 3), (cx + dx + 14, cy + dy + 3)], fill=(148, 163, 184), width=2)
        d.ellipse([cx - 46, cy + 8, cx + 46, cy + 20], fill=(15, 23, 42))
    elif idx == 3:  # ballot X
        d.rectangle([cx - 26, cy - 18, cx + 26, cy + 18], fill=(255, 255, 255), outline=INK, width=2)
        d.line([(cx - 14, cy - 8), (cx + 14, cy + 10)], fill=RED, width=4)
        d.line([(cx + 14, cy - 8), (cx - 14, cy + 10)], fill=RED, width=4)
    elif idx == 4:  # wedding tent + jet
        d.polygon([(cx - 34, cy + 16), (cx, cy - 14), (cx + 34, cy + 16)], fill=(255, 255, 255), outline=(150, 150, 150))
        d.polygon([(cx + 18, cy - 22), (cx + 44, cy - 16), (cx + 20, cy - 12)], fill=(70, 70, 70))
    elif idx == 5:  # scales
        d.line([(cx, cy - 20), (cx, cy + 14)], fill=(120, 90, 30), width=3)
        d.line([(cx - 30, cy - 14), (cx + 30, cy - 14)], fill=(120, 90, 30), width=3)
        for sx in (cx - 30, cx + 30):
            d.line([(sx, cy - 14), (sx - 8, cy + 2)], fill=(120, 90, 30), width=2)
            d.line([(sx, cy - 14), (sx + 8, cy + 2)], fill=(120, 90, 30), width=2)
            d.arc([sx - 10, cy - 2, sx + 10, cy + 10], 0, 180, fill=(120, 90, 30), width=3)
    elif idx == 6:  # two chairs
        for dx in (-30, 12):
            d.rectangle([cx + dx, cy - 14, cx + dx + 18, cy + 4], fill=(120, 80, 40))
            d.rectangle([cx + dx, cy + 4, cx + dx + 18, cy + 8], fill=(90, 60, 30))
            d.line([(cx + dx + 2, cy + 8), (cx + dx + 2, cy + 18)], fill=(90, 60, 30), width=3)
            d.line([(cx + dx + 16, cy + 8), (cx + dx + 16, cy + 18)], fill=(90, 60, 30), width=3)
    elif idx == 7:  # missile intercept
        d.arc([cx - 44, cy - 26, cx + 44, cy + 30], 200, 340, fill=(248, 113, 113), width=3)
        d.ellipse([cx + 6, cy - 16, cx + 20, cy - 2], fill=(245, 158, 11))
        d.polygon([(cx - 40, cy + 16), (cx - 28, cy - 2), (cx - 18, cy + 16)], fill=(100, 116, 139))
    elif idx == 8:  # boat waves
        d.polygon([(cx - 36, cy + 4), (cx + 36, cy + 4), (cx + 26, cy + 16), (cx - 26, cy + 16)], fill=(185, 28, 28))
        d.rectangle([cx - 8, cy - 12, cx + 10, cy + 4], fill=(255, 255, 255))
        for wy in (cy + 20,):
            d.arc([cx - 44, wy - 6, cx - 10, wy + 8], 0, 180, fill=(37, 99, 235), width=3)
            d.arc([cx - 8, wy - 6, cx + 26, wy + 8], 0, 180, fill=(37, 99, 235), width=3)
    elif idx == 9:  # parade balloon
        d.ellipse([cx - 18, cy - 24, cx + 18, cy + 6], fill=(220, 38, 38))
        d.text((cx - text_w("100", font(SANS_B, 13)) / 2, cy - 16), "100", font=font(SANS_B, 13), fill=(255, 255, 255))
        d.line([(cx, cy + 6), (cx, cy + 18)], fill=(100, 100, 100), width=2)
    elif idx == 10:  # flag half-mast
        d.line([(cx - 20, cy - 22), (cx - 20, cy + 20)], fill=(80, 80, 80), width=3)
        d.rectangle([cx - 20, cy - 12, cx + 24, cy + 2], fill=(0, 122, 61))
        d.rectangle([cx - 20, cy - 5, cx + 24, cy + 2], fill=(255, 184, 28))
    elif idx == 11:  # shopping tag
        d.polygon([(cx - 30, cy - 14), (cx + 12, cy - 14), (cx + 30, cy + 4), (cx + 12, cy + 18), (cx - 30, cy + 18)], fill=(220, 38, 38))
        d.ellipse([cx - 24, cy - 8, cx - 16, cy], fill=(255, 255, 255))
        d.text((cx - 8, cy - 8), "%", font=font(SANS_B, 15), fill=(255, 255, 255))
    else:  # space station
        d.rectangle([cx - 8, cy - 8, cx + 8, cy + 8], fill=(203, 213, 225))
        d.rectangle([cx - 44, cy - 4, cx - 12, cy + 4], fill=(59, 130, 246))
        d.rectangle([cx + 12, cy - 4, cx + 44, cy + 4], fill=(59, 130, 246))
        for sx, sy in [(-40, -18), (34, -20), (-26, 14), (42, 12)]:
            d.ellipse([cx + sx, cy + sy, cx + sx + 3, cy + sy + 3], fill=(255, 255, 255))

# ---- cards ----
cards = [
    ("ASADABAD · ASIA · DISASTER", "Blast beside Afghan school kills 10",
     "Mining-explosives depot beside a middle school in Kunar blew up; officials count 10 dead, about 110 hurt.", "Interior Ministry · AP · Reuters", "OFFICIAL"),
    ("TAIPEI · ASIA · ELECTION", "KMT holds Taipei as Taiwan votes",
     "Chiang Wan-an re-elected mayor with 53.7%; KMT 11, DPP 10 of 22 top posts; nuclear referendum passes.", "AP · CNA tally", "REPORTED"),
    ("KYIV · EUROPE · WAR", "Russia claims 1,246 drones downed",
     "Moscow says a near-record night; Ukraine reports nine killed, seven at an enterprise in Nizhyn.", "Reuters · AP", "CLAIM"),
    ("MELBOURNE · OCEANIA · ELECTION", "Victoria votes Labor out after 12 years",
     "Coalition wins a majority; Premier Carroll concedes and loses his seat; Jess Wilson to lead.", "ABC · AAP", "REPORTED"),
    ("MAGWAY · ASIA · WAR", "Myanmar airstrike hits a wedding",
     "Witnesses say about 20 dead at Moe Bye; the toll is unverified.", "AFP · BBC", "REPORTED"),
    ("FALKLANDS · LATIN AMERICA · LAW", "Tribunal rejects Argentina on Falklands oil",
     "Judges vote 18–3 not to halt UK drilling, clearing the Sea Lion project.", "Reuters · UN News", "OFFICIAL"),
    ("JERUSALEM · MIDDLE EAST · POLITICS", "Netanyahu offers rival Eisenkot first turn",
     "Rotating premiership proposed on X; Eisenkot has not accepted.", "Reuters · CNN", "REPORTED"),
    ("RIYADH · MIDDLE EAST · WAR", "Saudi intercepts Houthi missile",
     "A ballistic missile aimed at Riyadh was downed; strikes on Sanaa wounded at least 15.", "Reuters", "CLAIM"),
    ("CRETE · EUROPE · MIGRATION", "Greece rescues about 1,000 off Crete",
     "Two bodies retrieved and 41 rescued at Gavdos in a dozen operations.", "Coast guard · Reuters", "OFFICIAL"),
    ("NEW YORK · AMERICAS · CULTURE", "100th Macy's parade marches, two days late",
     "Delayed by Thursday's storm, a first postponement in 100 years; it stepped off Saturday.", "AP", "REPORTED"),
    ("PRETORIA · AFRICA · MEMORIAL", "South Africa buries Mlambo-Ngcuka",
     "State funeral for the first woman deputy president.", "Presidency", "OFFICIAL"),
    ("NEW YORK · AMERICAS · BUSINESS", "Black Friday online spend hits $13.1bn",
     "Adobe counts Friday's takings up 11.1%, beating its $12.9bn forecast.", "Adobe · Reuters", "REPORTED"),
    ("ORBIT · SPACE · SCIENCE", "Tiangong crews hand over in orbit",
     "Pakistan's Zeeshan Ali due home in days after the crew handover.", "Xinhua", "REPORTED"),
]

PILL = {"OFFICIAL": (22, 163, 74), "REPORTED": (217, 119, 6), "CLAIM": (178, 34, 52)}

def card(idx, box, big):
    x0, y0, x1, y1 = box
    place, head, summ, src, tag = cards[idx]
    d.rounded_rectangle(box, radius=5, fill=CARD_BG, outline=(200, 195, 180), width=1)
    sh = 62 if big else 46
    scene(idx, (x0 + 4, y0 + 4, x1 - 4, y0 + 4 + sh))
    # number badge
    d.ellipse([x0 + 8, y0 + 8, x0 + 26, y0 + 26], fill=RED)
    n = str(idx + 1)
    d.text((x0 + 17 - text_w(n, font(SANS_B, 10)) / 2, y0 + 11), n, font=font(SANS_B, 10), fill=(255, 255, 255))
    ty = y0 + 8 + sh
    d.text((x0 + 8, ty), place, font=font(SANS_B, 8), fill=(37, 99, 235))
    ty += 12
    fh = font(SERIF_B, 17 if big else 12.5)
    for ln in wrap(head, fh, x1 - x0 - 16)[:3]:
        d.text((x0 + 8, ty), ln, font=fh, fill=INK)
        ty += 20 if big else 15
    fs = font(SANS, 10 if big else 9)
    for ln in wrap(summ, fs, x1 - x0 - 16)[:3]:
        d.text((x0 + 8, ty), ln, font=fs, fill=(40, 40, 40))
        ty += 12 if big else 11
    d.text((x0 + 8, y1 - 16), src, font=font(SANS, 8), fill=MUTED)
    pw = text_w(tag, font(SANS_B, 8)) + 12
    d.rounded_rectangle([x1 - 8 - pw, y1 - 19, x1 - 8, y1 - 5], radius=4, fill=PILL[tag])
    d.text((x1 - 8 - pw + 6, y1 - 16), tag, font=font(SANS_B, 8), fill=(255, 255, 255))

cw3 = (W - 32 - 12) / 3
for i in range(3):
    card(i, (16 + i * (cw3 + 6), 226, 16 + i * (cw3 + 6) + cw3, 226 + 176), True)
cw5 = (W - 32 - 24) / 5
for i in range(5):
    card(3 + i, (16 + i * (cw5 + 6), 408, 16 + i * (cw5 + 6) + cw5, 408 + 150), False)
for i in range(5):
    card(8 + i, (16 + i * (cw5 + 6), 564, 16 + i * (cw5 + 6) + cw5, 564 + 150), False)

# ---- also list + map ----
also = [
    "Gulf of Aden — gunmen board ship, leave (UKMTO)",
    "Kyiv — Ukraine says refinery hit (Al Jazeera)",
    "Tirana — student protest turns violent (Reuters)",
    "Stockholm — Saab €450m Ukraine radars (Reuters)",
    "Brussels — EU delays hybrid CO2 rule (Reuters)",
    "Manchester — Brentford beat United 4–0 (Reuters)",
    "Bethlehem — Christmas season opens (AP)",
    "Lagos — Sen. Adeboyele dies at 56 (BusinessDay)",
    "Juba — voter sign-up extended (Eastleigh Voice)",
    "Saly — Senegal beat Ghana 4–2 beach soccer (CAF)",
    "Bhopal — India women win hockey title (Hockey India)",
    "Savar — garment workers back after unrest (TBS)",
    "Donghae — Lee breaks ground on AI hub (Yonhap)",
    "Tokyo — Malinin wins NHK Trophy (Reuters)",
    "Kamchatka — M6.7 quake, no damage (USGS)",
    "Dili — Timor-Leste marks 51 years (Presidency)",
    "Piura — rivers burst, Peru & Ecuador (AP)",
    "Tabasco — 3 Pemex platforms sail (Presidencia)",
    "Brasília — Lula defends finance pick (Correio)",
    "Algiers — councils elected; 21.9% (OFFICIAL)",
    "Los Angeles — M5.0 quake off beach (REPORTED)",
    "London — All Blacks beat England 26–8 (RTE)",
    "Lusail — Russell takes Qatar GP pole (Reuters)",
    "Taipei — voters back nuclear power (AP)",
    "Madrid — Spain pauses eve of vote (Reuters)",
    "Bogotá — raid on drone-bomb workshop (Reuters)",
    "Caracas — opposition ban repeal (Al Jazeera)",
]
d.text((16, 720), "ALSO ON SATURDAY 28 NOVEMBER — 27 MORE STORIES", font=font(SANS_B, 12), fill=INK)
f_list = font(SANS, 8)
f_ln = font(SANS_B, 9.5)
colw = 222
for i, s in enumerate(also):
    col, row = divmod(i, 9)
    x0 = 16 + col * (colw + 10)
    y0 = 740 + row * 16
    d.text((x0, y0), str(14 + i), font=f_ln, fill=RED)
    d.text((x0 + 22, y0 + 1), s, font=f_list, fill=(30, 30, 30))

# map box
mx0, my0, mx1, my1 = 722, 720, W - 16, 884
d.rounded_rectangle([mx0, my0, mx1, my1], radius=5, fill=(235, 244, 250), outline=(180, 195, 210))
d.text((mx0 + 10, my0 + 6), "WHERE IT HAPPENED", font=font(SANS_B, 10), fill=INK)
d.text((mx1 - 10 - text_w("pins = cards", font(SANS, 8)), my0 + 7), "pins = cards", font=font(SANS, 8), fill=MUTED)
# crude continents
LAND = (190, 205, 170)
d.polygon([(mx0+18,my0+52),(mx0+70,my0+38),(mx0+92,my0+58),(mx0+78,my0+86),(mx0+48,my0+92),(mx0+26,my0+74)], fill=LAND)  # N America
d.polygon([(mx0+58,my0+100),(mx0+84,my0+98),(mx0+92,my0+122),(mx0+72,my0+148),(mx0+58,my0+126)], fill=LAND)  # S America
d.polygon([(mx0+128,my0+44),(mx0+168,my0+40),(mx0+176,my0+62),(mx0+150,my0+72),(mx0+132,my0+62)], fill=LAND)  # Europe
d.polygon([(mx0+134,my0+76),(mx0+172,my0+76),(mx0+182,my0+108),(mx0+158,my0+138),(mx0+140,my0+110)], fill=LAND)  # Africa
d.polygon([(mx0+178,my0+40),(mx0+252,my0+38),(mx0+268,my0+66),(mx0+236,my0+92),(mx0+196,my0+84),(mx0+182,my0+62)], fill=LAND)  # Asia
d.polygon([(mx0+232,my0+116),(mx0+268,my0+112),(mx0+276,my0+134),(mx0+246,my0+144),(mx0+234,my0+130)], fill=LAND)  # Oceania
pins = {1: (208, 78), 2: (248, 72), 3: (168, 52), 4: (258, 128), 5: (228, 84), 6: (84, 138),
        7: (182, 66), 8: (188, 74), 9: (152, 62), 10: (66, 56), 11: (158, 124), 12: (74, 62), 13: (150, 34)}
for n, (px, py) in pins.items():
    d.ellipse([mx0 + px - 7, my0 + py - 7, mx0 + px + 7, my0 + py + 7], fill=RED)
    s = str(n)
    d.text((mx0 + px - text_w(s, font(SANS_B, 8)) / 2, my0 + py - 5), s, font=font(SANS_B, 8), fill=(255, 255, 255))

# ---- DATE CHECK footer ----
d.rounded_rectangle([16, 888, W - 16, 948], radius=4, outline=RED, width=2)
d.text((26, 893), "DATE CHECK", font=font(SANS_B, 12), fill=RED)
dc = ("Every story above happened or was first reported on Saturday 28 November 2026 (UTC). "
      "Left out because they belong to an earlier day: US disables Pacific Archer (Fri 27 Nov) · Kenya cult verdict (Fri 27 Nov) · "
      "Germany €556bn budget (Fri 27 Nov) · NZ coalition final count (Fri 27 Nov) · EU budget summit (Thu 26 Nov). "
      "Spain votes Sunday 29 Nov, still to come. Markets were closed Saturday: no closing prices shown.")
yy = 908
for ln in wrap(dc, font(SANS, 9.5), W - 52):
    d.text((26, yy), ln, font=font(SANS, 9.5), fill=(30, 30, 30))
    yy += 11

d.text((16, 952), "HOW SURE: OFFICIAL = an authority's own count or statement · REPORTED = carried by the wire named · CLAIM = one side's account, labelled as such. Scenes are drawn illustrations, not photographs.",
       font=font(SANS, 8.5), fill=MUTED)
centered("Saturday 28 November 2026: 40 stories, 8 regions, 13 drawn scenes, UTC wire times, source labels, map",
         968, font(SANS_B, 11))

img.save("entry.png", format="PNG", optimize=True)
print("saved entry.png")

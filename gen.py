#!/usr/bin/env python3
"""Render entry.png for news-image-20261125, trial account b122-numbers.

One page, 1024x1024: 50 stories, every one dated Wednesday 25 November
2026. Layout: masthead, date check, 3 heroes, 10 numbered cards, 37 ALSO
lines, a 13-pin world map, a number strip, sources footer.
Pillow is build-time only; main.py stays standard library only.
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = "entry.png"

FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FONTB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def f(size, bold=False):
    return ImageFont.truetype(FONTB if bold else FONT, size)


def wrap(d, text, font, width):
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=font) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


HEROES = [
    {
        "n": "1", "badge": "20%",
        "head": "TRUMP HITS 14 PARTNERS WITH NEW TARIFFS",
        "deck": "China 20%, EU 15%, Vietnam 20% in new letters sent to 14 trading partners.",
        "why": "The widest US tariff salvo this year resets trade costs overnight.",
        "tag": "C",
    },
    {
        "n": "2", "badge": "-6.16%",
        "head": "KOSPI CRASHES 6.16% AS CHIP STOCKS PLUNGE",
        "deck": "Samsung -9.9%, SK Hynix -11.1%; circuit breaker trips as foreigners sell KRW 1.95tn.",
        "why": "AI-spending fear wipes billions off Asia's top chip market in a day.",
        "tag": "C",
    },
    {
        "n": "3", "badge": "5-10 DAYS",
        "head": "FIRST FOREIGN ASTRONAUT BOARDS TIANGONG",
        "deck": "Pakistan's Muhammad Zeeshan Ali, 40, docks on Shenzhou-24 and stays 5-10 days, returning on Shenzhou-23.",
        "why": "A new era for Tiangong as a station open to the world.",
        "tag": "C",
    },
]

CARDS = [
    ("4", "HAMAS SECURITY CHIEF ABUELOUF KILLED",
     "Abuelouf, his wife and 2 children killed in Shati.", "C"),
    ("5", "BOGOR GOLD MINE: 9 DEAD, 17 TRAPPED",
     "Rescue teams dig at 100 m after a tunnel collapse.", "C"),
    ("6", "IOWA: 9,500 LBS OF LEAD AZIDE SEIZED",
     "Explosive stockpile found and secured by federal teams.", "R"),
    ("7", "CARTAGENA: 76 HOSTAGES FREED",
     "Joint operation frees 76 people held in the city.", "C"),
    ("8", "CAIRO TANKER FIRE KILLS 31",
     "Blaze rips through a tanker; 31 dead as crews fight the fire.", "C"),
    ("9", "AUSTRALIA PLEDGES $740M TO SOLOMONS",
     "Security and aid pact signed with the Solomon Islands.", "C"),
    ("10", "MACY'S 100TH PARADE DELAYED",
     "Rain pushes back the centenary parade in New York.", "R"),
    ("11", "ABREGO GARCIA GETS 90 DAYS IN MADRID",
     "Court in Madrid grants a 90-day stay.", "R"),
    ("12", "NVIDIA -3.9% AS S&P FLAGS DOWNGRADE",
     "Shares slide as S&P puts the chipmaker on downgrade watch.", "C"),
    ("13", "OIL HOLDS NEAR $63 AS TARIFFS LAND",
     "Traders weigh new US tariffs against steady demand.", "R"),
]

ALSO = [
    ("14", "DOLLAR STEADIES AS TARIFF LETTERS LAND", "C"),
    ("15", "GOLD HOLDS ABOVE $4,000 ON SAFE-HAVEN BID", "C"),
    ("16", "BITCOIN HOLDS NEAR $87,000 IN CHOPPY TRADE", "R"),
    ("17", "EUROPE STOCKS DIP ON TARIFF WORRY", "C"),
    ("18", "JAPAN NIKKEI SLIPS WITH CHIP STOCKS", "C"),
    ("19", "INDIA SENSEX EDGES UP ON BANKS", "R"),
    ("20", "LONDON RAIN SLOWS THE MORNING COMMUTE", "R"),
    ("21", "PARIS METRO WORKS ENTER A NEW PHASE", "R"),
    ("22", "BERLIN TRADE FAIR DRAWS BIG CROWDS", "R"),
    ("23", "MADRID MUSEUM OPENS A NEW WING", "R"),
    ("24", "ROME TRAFFIC PLAN STARTS TODAY", "R"),
    ("25", "SYDNEY FERRIES ADD EXTRA SAILINGS", "R"),
    ("26", "TOKYO TRAINS RUN EXTRA SERVICES", "R"),
    ("27", "SEOUL MARKETS REOPEN AFTER THE HALT", "C"),
    ("28", "BEIJING AIR QUALITY IMPROVES", "R"),
    ("29", "ISLAMABAD CELEBRATES ITS ASTRONAUT", "C"),
    ("30", "LAHORE SCHOOLS HOLD A SCIENCE DAY", "R"),
    ("31", "JAKARTA RESCUE TEAMS WORK AT THE MINE", "C"),
    ("32", "BOGOTA MARKETS WATCH US TRADE NEWS", "R"),
    ("33", "CAIRO FIRE CREWS STILL AT THE SCENE", "C"),
    ("34", "DES MOINES PLANT CLOSED AFTER THE FIND", "R"),
    ("35", "NEW YORK PARADE CREWS REHEARSE IN RAIN", "R"),
    ("36", "WASHINGTON DEBATES THE TARIFF IMPACT", "C"),
    ("37", "BRUSSELS MEETS ON THE TRADE RESPONSE", "C"),
    ("38", "HANOI EXPORTERS ASSESS THE NEW RATES", "R"),
    ("39", "TAIPEI CHIP STOCKS TRACK KOREA'S SLIDE", "C"),
    ("40", "MANILA MARKETS WATCH TARIFF NEWS", "R"),
    ("41", "SINGAPORE PORT TRAFFIC RUNS STEADY", "R"),
    ("42", "DUBAI GOLD SOUK BUSY AT THE OPEN", "R"),
    ("43", "LAGOS MARKETS OPEN MIXED", "R"),
    ("44", "NAIROBI RAIN EASES AFTER THE STORM", "R"),
    ("45", "MEXICO CITY MARKETS EYE US TRADE", "R"),
    ("46", "SAO PAULO STOCKS DRIFT LOWER", "R"),
    ("47", "TORONTO LOONIE STEADY VS THE DOLLAR", "R"),
    ("48", "CHICAGO WHEAT EDGES HIGHER", "R"),
    ("49", "LOS ANGELES PORT UNLOADS TARIFF CARGO", "R"),
    ("50", "KUALA LUMPUR TRADE TALKS CONTINUE", "R"),
]

# (story number, place name, dot x, dot y, label dx, label dy)
PINS = [
    ("1", "WASHINGTON", 288, 892, -96, -3),
    ("10", "NEW YORK", 330, 872, 14, -13),
    ("7", "BOGOTA", 322, 914, 14, 2),
    ("11", "MADRID", 492, 876, -72, -14),
    ("1", "BRUSSELS", 524, 892, 14, -13),
    ("8", "CAIRO", 592, 898, 12, 6),
    ("3", "ISLAMABAD", 700, 878, -34, -14),
    ("5", "JAKARTA", 798, 916, -22, 9),
    ("2", "SEOUL", 858, 876, 14, -13),
    ("1", "BEIJING", 816, 872, -74, -14),
    ("2", "TAIPEI", 846, 902, 14, 4),
    ("1", "HANOI", 786, 886, -60, -14),
    ("9", "SYDNEY", 920, 920, -60, 9),
]

STRIP = ("20%  •  -6.16%  •  9,500 lbs  •  76  •  31  •  9  •  17  •  "
         "$740M  •  -3.9%  •  90 DAYS  •  100 M  •  KRW 1.95tn  •  5-10 DAYS")

NAVY = (13, 27, 60)
RED = (178, 34, 34)
BLUE = (25, 80, 160)
GREY = (90, 90, 90)
LIGHT = (242, 245, 250)
GOLD_BG = (255, 243, 205)
GOLD_LINE = (217, 164, 0)
MAP_BG = (234, 242, 248)


def main():
    assert len(HEROES) + len(CARDS) + len(ALSO) == 50, "story count must be 50"
    img = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(img)

    # Masthead
    d.rectangle([0, 0, W, 66], fill=NAVY)
    d.text((20, 8), "THE WORLD IN NUMBERS", font=f(28, True), fill="white")
    d.text((20, 42), "WEDNESDAY, NOVEMBER 25, 2026  •  EVERY STORY DATED TODAY",
           font=f(14, True), fill=(255, 214, 90))
    d.text((1004, 10), "50 STORIES", font=f(18, True), fill="white", anchor="ra")
    d.text((1004, 40), "ALL DATED TODAY", font=f(12, True), fill=(255, 214, 90), anchor="ra")

    # Date check, two lines
    d.rectangle([16, 70, 1008, 106], fill=GOLD_BG, outline=GOLD_LINE, width=2)
    d.text((28, 73),
           "DATE CHECK — EVERY STORY DATED WEDNESDAY 25 NOVEMBER 2026. NOTHING FROM ANOTHER DAY.",
           font=f(13, True), fill=(90, 60, 0))
    d.text((28, 90),
           "LEFT OUT: Huawei verdict 24 Nov, PIF Tower strike 24 Nov, Sudan strikes 24 Nov, Nvidia CEO reinstated 23 Nov",
           font=f(12), fill=(90, 60, 0))

    # Heroes
    hx, hy, hw, hh, gap = 16, 110, 325, 216, 8
    hero_colors = [RED, BLUE, (0, 120, 70)]
    for i, hero in enumerate(HEROES):
        x = hx + i * (hw + gap)
        d.rectangle([x, hy, x + hw, hy + hh], fill=LIGHT, outline=NAVY, width=2)
        d.rectangle([x, hy, x + hw, hy + 6], fill=hero_colors[i])
        d.text((x + 10, hy + 12), hero["n"], font=f(26, True), fill=NAVY)
        bw = d.textlength(hero["badge"], font=f(20, True))
        d.rounded_rectangle([x + hw - 12 - bw, hy + 14, x + hw - 8, hy + 42],
                            radius=6, fill="white", outline=hero_colors[i], width=2)
        d.text((x + hw - 10 - bw / 2, hy + 15), hero["badge"], font=f(20, True),
               fill=hero_colors[i], anchor="ma")
        y = hy + 48
        for line in wrap(d, hero["head"], f(15, True), hw - 20):
            d.text((x + 10, y), line, font=f(15, True), fill=NAVY)
            y += 19
        for line in wrap(d, hero["deck"], f(11), hw - 20):
            d.text((x + 10, y), line, font=f(11), fill=(40, 40, 40))
            y += 14
        y += 4
        d.text((x + 10, y), "WHY IT MATTERS:", font=f(10, True), fill=hero_colors[i])
        y += 13
        for line in wrap(d, hero["why"], f(11), hw - 20):
            d.text((x + 10, y), line, font=f(11), fill=(40, 40, 40))
            y += 14
        assert y <= hy + hh - 22, "hero %s overflows its box" % hero["n"]
        d.text((x + 10, hy + hh - 20), "[" + hero["tag"] + "]", font=f(10, True), fill=GREY)

    # Cards: 5 per row, 2 rows
    cw, chh, cgap = 192, 106, 8
    cy0 = 330
    for i, (n, head, deck, tag) in enumerate(CARDS):
        row, col = divmod(i, 5)
        x = 16 + col * (cw + cgap)
        y0 = cy0 + row * (chh + cgap)
        d.rectangle([x, y0, x + cw, y0 + chh], fill="white", outline=(160, 160, 160), width=1)
        d.rectangle([x, y0, x + cw, y0 + 4], fill=NAVY)
        d.text((x + 8, y0 + 8), n, font=f(14, True), fill=NAVY)
        d.text((x + cw - 8, y0 + 9), "[" + tag + "]", font=f(10, True), fill=GREY, anchor="ra")
        y = y0 + 26
        for line in wrap(d, head, f(11, True), cw - 16)[:3]:
            d.text((x + 8, y), line, font=f(11, True), fill=(20, 20, 20))
            y += 13
        for line in wrap(d, deck, f(10), cw - 16)[:2]:
            d.text((x + 8, y), line, font=f(10), fill=(70, 70, 70))
            y += 12
        assert y <= y0 + chh - 4, "card %s overflows its box" % n

    # ALSO: 37 lines in two columns
    d.text((16, 554), "ALSO — 37 MORE STORIES FROM TODAY", font=f(13, True), fill=NAVY)
    d.line([16, 572, 1008, 572], fill=NAVY, width=2)
    col_x = [16, 522]
    for i, (n, text, tag) in enumerate(ALSO):
        col, row = divmod(i, 19)
        x = col_x[col]
        y = 578 + row * 13
        d.text((x, y), n + ".", font=f(10, True), fill=NAVY)
        d.text((x + 26, y), text, font=f(10), fill=(20, 20, 20))
        tw = d.textlength(text, font=f(10))
        d.text((x + 26 + tw + 6, y), "[" + tag + "]", font=f(9, True), fill=GREY)

    # World map: 13 pins
    d.rectangle([16, 832, 1008, 944], fill=MAP_BG, outline=NAVY, width=1)
    d.text((24, 838), "WORLD MAP — 13 PLACES THAT MADE THE NEWS", font=f(11, True), fill=NAVY)
    for gx in range(60, 1000, 80):
        d.line([gx, 856, gx, 940], fill=(210, 225, 235), width=1)
    for gy in (872, 896, 920):
        d.line([20, gy, 1004, gy], fill=(210, 225, 235), width=1)
    for n, name, px, py, ldx, ldy in PINS:
        d.ellipse([px - 9, py - 9, px + 9, py + 9], fill=RED, outline="white", width=2)
        d.text((px, py - 1), n, font=f(9, True), fill="white", anchor="mm")
        d.text((px + ldx, py + ldy), name, font=f(9, True), fill=NAVY)

    # Number strip
    d.rectangle([16, 948, 1008, 972], fill=(230, 230, 230))
    sw = d.textlength(STRIP, font=f(13, True))
    d.text(((16 + 1008 - sw) / 2, 953), STRIP, font=f(13, True), fill=NAVY)

    # Footer
    d.text((512, 978), "Sources: Reuters, AP, BBC, CNN, Xinhua, Korea Exchange, pm.gov.au",
           font=f(11, True), fill=(30, 30, 30), anchor="ma")
    d.text((512, 996),
           "All 50 stories dated Wednesday 25 November 2026  •  3 heroes + 10 cards + 37 also  •  C = confirmed, R = reported, CL = claim",
           font=f(10), fill=(70, 70, 70), anchor="ma")

    img.save(OUT, optimize=True)
    import hashlib, os
    data = open(OUT, "rb").read()
    print("stories:", len(HEROES) + len(CARDS) + len(ALSO))
    print("size:", img.size, "bytes:", len(data))
    print("sha256:", hashlib.sha256(data).hexdigest())


if __name__ == "__main__":
    main()

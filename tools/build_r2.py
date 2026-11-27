"""Build the round-2 broadsheet for news-image-20261127.

Renders THE WORLD TODAY, Friday 27 November 2026, as a single 1024x1024
image: 39 dated stories, a world map with 21 places, a UTC timeline, a
numbers rail and a visible date check. Photos are real file photos from
Wikimedia Commons, honestly captioned; the map is a public-domain blank
world map, recoloured.

Run:  python3 tools/build_r2.py
Writes: entry.png (and out/entry.png for a quick look).
"""
import os
from PIL import Image, ImageChops, ImageDraw, ImageFont, ImageOps

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
ASSETS = os.path.join(ROOT, "assets")

W, H = 1024, 1024
PAPER = (247, 242, 231)
INK = (17, 17, 17)
RED = (160, 30, 34)
GREY = (90, 86, 78)
RULE = (17, 17, 17)
SEA = (196, 216, 226)
LAND = (222, 210, 182)
AMBER = (176, 124, 30)
BLUE = (46, 80, 120)

FDIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    p = os.path.join(FDIR, name)
    if os.path.isfile(p):
        return ImageFont.truetype(p, size)
    return ImageFont.load_default()


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: font("DejaVuSerif.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)


def wrap(draw, text, fnt, width, max_lines=None):
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    if max_lines and len(lines) > max_lines:
        lines = lines[:max_lines]
        if lines:
            lines[-1] = lines[-1].rstrip(".,") + "…"
    return lines


def fit_photo(path, w, h):
    im = Image.open(path).convert("RGB")
    return ImageOps.fit(im, (w, h), Image.LANCZOS)


# ---------------------------------------------------------------- stories
LEAD = {
    "kicker": "NEW ZEALAND  •  POLITICS",
    "headline": "Hung parliament: 65 seats, one short",
    "deck": ("Final count: National 40, Labour 36, Greens 17, ACT 13, "
             "NZ First 12, Opportunity 7, Te Pāti Māori 5. 484,865 special "
             "votes flipped Wairarapa by 81 and Hamilton East by 173."),
}

FEATURED = [
    {"kicker": "SHOPPING  •  BLACK FRIDAY", "photo": "blackfriday.jpg",
     "headline": "Black Friday opens — $12.9bn expected online in the US",
     "deck": ("Sales open worldwide. Adobe forecasts $12.9bn online today, "
              "up 9.2%. Consumer NZ: half the “deals” were not deals."),
     "caption": "Shoppers queue in New York. File photo: Wikimedia Commons."},
    {"kicker": "SPORT  •  CRICKET", "photo": "cricket.jpg",
     "headline": "Latham and Blundell dig New Zealand out to 246 for 5",
     "deck": ("Day one, 2nd Test, Hagley Oval. Latham 59, Blundell 53 not "
              "out. Debutant Brar takes Conway lbw for 31."),
     "caption": "Hagley Oval, Christchurch. File photo: Wikimedia Commons."},
    {"kicker": "LONDON  •  TRANSPORT", "photo": "tube.jpg",
     "headline": "London's Tube stops for 24 hours",
     "deck": ("The strike begins across the capital; commuters face chaos "
              "as services halt for a full day."),
     "caption": "A Tube platform. File photo: Wikimedia Commons."},
]

GRID = [
    ("EUROPE", "EU summit ends with no deal on budget"),
    ("UKRAINE", "Russian strikes kill at least three"),
    ("SAUDI ARABIA", "Houthi projectile hits Jazan refinery"),
    ("NORTH KOREA", "Pyongyang halts military aid to Russia"),
    ("BRITAIN", "UK net migration down 90% from peak"),
    ("BRITAIN", "Bank of England signals softer line"),
    ("EGYPT", "Fuel truck crash near Cairo kills 31"),
    ("THAILAND", "Bangkok refinery blast hurts nine"),
    ("CONGO", "Ebola cases pass 12,000 in Congo"),
    ("INDONESIA", "Floods at illegal gold mine kill 13"),
    ("MYANMAR", "Myanmar rejects parts of Rohingya ruling"),
    ("FRANCE", "Le Pen attacks EU budget compromise"),
    ("FRANCE", "Depardieu to face trial, court rules"),
    ("GERMANY", "Germany arrests two Iraqis over terror links"),
    ("POLAND", "Poland to sign defence deal with Palantir"),
    ("FINLAND", "Finland extends border law to 2028"),
    ("TURKEY", "Turkey rejects EU Libya resolution"),
    ("IRAQ", "Iraq closes unofficial border crossings"),
    ("UNITED STATES", "Thanksgiving storm cuts power to 800,000"),
    ("UNITED STATES", "Trump tells Putin to withdraw in Europe"),
    ("UNITED STATES", "US readies new tariffs on “excess capacity”"),
    ("CHINA", "Chinese stocks post biggest rise in two years"),
    ("CHINA", "China jails ex-secret-police chief, 11 years"),
    ("INDIA", "Modi to revive bill to expand parliament"),
    ("PAKISTAN", "Pakistan to host Mecca alliance gathering"),
    ("SPAIN", "Spain ends campaigning before snap election"),
    ("UNITED NATIONS", "UN: hunger to worsen in 16 hotspots"),
    ("GAZA", "Gaza meningitis surges; 10 killed"),
    ("ISRAEL", "Israel warns Iran is building chemical arms"),
    ("MARKETS", "Wall Street half day; Nasdaq futures +2.45%"),
    ("MARKETS", "Gold rebounds to $3,704, up 4.8%"),
    ("CHESS", "Chess pauses: Gukesh–Sindarov level 1½–1½"),
]

BRIEFS = ("Kenyan court halts US-backed Ebola facility  •  "
          "Bulgaria’s president shifts on Ukraine financing  •  "
          "Strobe Talbott, 80, architect of India–US rapprochement, dies")

PLACES = [
    (174.8, -41.3, "1"), (172.6, -43.5, "2"), (-0.1, 51.5, "3"),
    (2.35, 48.85, "4"), (4.35, 50.85, "5"), (13.4, 52.5, "6"),
    (6.14, 46.2, "7"), (-3.7, 40.4, "8"), (30.5, 50.45, "9"),
    (31.2, 30.05, "10"), (42.55, 16.9, "11"), (100.5, 13.75, "12"),
    (106.8, -6.2, "13"), (73.05, 33.7, "14"), (77.2, 28.6, "15"),
    (116.4, 39.9, "16"), (-77.0, 38.9, "17"), (-74.0, 40.7, "18"),
    (34.45, 31.5, "19"), (36.8, -1.3, "20"), (15.3, -4.3, "21"),
]
LEGEND = ("1 Wellington  2 Christchurch  3 London  4 Paris  5 Brussels  "
          "6 Berlin  7 Geneva  8 Madrid  9 Kyiv  10 Cairo  11 Jazan  "
          "12 Bangkok  13 Jakarta  14 Islamabad  15 Delhi  16 Beijing  "
          "17 Washington  18 New York  19 Gaza  20 Nairobi  21 Kinshasa")

TIMELINE = [
    (0.33, "00:20", "NZ 77/1 at lunch"),
    (2.93, "02:56", "NZ 131/4 at tea"),
    (5.07, "05:04", "NZ count: hung house"),
    (6.42, "06:25", "Nasdaq futures +2.45%"),
    (14.5, "14:30", "NYSE opens, half day"),
    (18.0, "18:00", "NYSE closes early"),
]

NUMBERS = [
    ("484,865", "special votes, NZ"),
    ("65–58–7", "seats in new house"),
    ("$12.9bn", "US sales forecast"),
    ("+2.45%", "Nasdaq 100 futures"),
    ("246/5", "NZ day one, Hagley"),
    ("1½–1½", "chess at rest day"),
]

TOTAL_STORIES = 1 + len(FEATURED) + len(GRID) + 3


def build_map(w, h):
    """Recolour the blank world map: white land -> tan, blue sea -> pale
    blue, keep black borders; crop the poles, then resize to (w, h)."""
    src = Image.open(os.path.join(ASSETS, "worldmap.png")).convert("RGBA")
    bg = Image.new("RGBA", src.size, (255, 255, 255, 255))
    rgb = Image.alpha_composite(bg, src).convert("RGB")
    r, g, b = rgb.split()
    white = ImageChops.multiply(
        ImageChops.multiply(r.point(lambda v: 255 if v > 240 else 0),
                            g.point(lambda v: 255 if v > 240 else 0)),
        b.point(lambda v: 255 if v > 240 else 0))
    ocean = ImageChops.multiply(
        b.point(lambda v: 255 if v > 200 else 0),
        r.point(lambda v: 255 if v < 200 else 0))
    out = Image.new("RGB", rgb.size, PAPER)
    out.paste(Image.new("RGB", rgb.size, SEA), (0, 0), ocean)
    out.paste(Image.new("RGB", rgb.size, LAND), (0, 0), white)
    out.paste(rgb, (0, 0), ImageChops.invert(
        ImageChops.add(white, ocean).point(lambda v: 255 if v > 0 else 0)))
    # crop the poles: keep latitudes ~78N to ~58S
    cw, ch = out.size
    out = out.crop((0, int(ch * 0.04), cw, int(ch * 0.82)))
    return out.resize((w, h), Image.LANCZOS)


def render():
    page = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(page)
    mx, rx = 16, W - 16

    # ---- masthead
    y = 12
    title = "THE WORLD TODAY"
    tf = SERIF_B(52)
    d.text(((W - d.textlength(title, font=tf)) / 2, y), title,
           font=tf, fill=INK)
    y += 60
    d.line([(mx, y), (rx, y)], fill=RULE, width=3)
    y += 5
    dateline = "FRIDAY, 27 NOVEMBER 2026"
    sub = ("  •  %d STORIES  •  VERIFIED TODAY  •  "
           "WELLINGTON — LONDON — NEW YORK" % TOTAL_STORIES)
    d.text((mx, y), dateline, font=SANS_B(14), fill=RED)
    d.text((mx + d.textlength(dateline, font=SANS_B(14)), y), sub,
           font=SANS(12), fill=INK)
    y += 18
    d.line([(mx, y), (rx, y)], fill=RULE, width=2)

    # ---- lead: NZ election
    y += 8
    lead_top = y
    d.text((mx, y), LEAD["kicker"], font=SANS_B(11), fill=RED)
    y += 15
    for line in wrap(d, LEAD["headline"], SERIF_B(28), 478):
        d.text((mx, y), line, font=SERIF_B(28), fill=INK)
        y += 32
    y += 2
    for line in wrap(d, LEAD["deck"], SANS(12), 478):
        d.text((mx, y), line, font=SANS(12), fill=INK)
        y += 15
    y += 6
    bx, bw, bh = mx, 478, 15
    cx = bx
    for seats, col, lab in [(65, RED, "65"), (58, BLUE, "58"), (7, AMBER, "7")]:
        sw = int(bw * seats / 130)
        d.rectangle([cx, y, cx + sw - 1, y + bh], fill=col)
        d.text((cx + 4, y + 2), lab, font=SANS_B(10), fill=(255, 255, 255))
        cx += sw
    y += bh + 3
    d.text((mx, y), "65 coalition  •  58 opposition  •  7 Opportunity — 66 to govern",
           font=SANS(10), fill=GREY)
    page.paste(fit_photo(os.path.join(ASSETS, "beehive.jpg"), 496, 156),
               (512, lead_top + 2))
    cy = lead_top + 2 + 156 + 3
    for line in wrap(d, "The Beehive, Wellington. File photo: Wikimedia Commons (CC BY-SA).",
                     SANS(9), 496):
        d.text((512, cy), line, font=SANS(9), fill=GREY)
        cy += 11
    y = lead_top + 176

    # ---- featured row
    d.line([(mx, y), (rx, y)], fill=RULE, width=1)
    y += 7
    feat_top = y
    colw, gap = 320, 16
    for i, f in enumerate(FEATURED):
        x = mx + i * (colw + gap)
        page.paste(fit_photo(os.path.join(ASSETS, f["photo"]), colw, 82),
                   (x, feat_top))
        cy = feat_top + 82 + 3
        for line in wrap(d, f["caption"], SANS(9), colw):
            d.text((x, cy), line, font=SANS(9), fill=GREY)
            cy += 11
        ty = cy + 2
        d.text((x, ty), f["kicker"], font=SANS_B(9), fill=RED)
        ty += 12
        for line in wrap(d, f["headline"], SERIF_B(14), colw, max_lines=2):
            d.text((x, ty), line, font=SERIF_B(14), fill=INK)
            ty += 17
        for line in wrap(d, f["deck"], SANS(10), colw, max_lines=2):
            d.text((x, ty), line, font=SANS(10), fill=INK)
            ty += 12
    y = feat_top + 172

    # ---- map + numbers rail + chess photo
    d.line([(mx, y), (rx, y)], fill=RULE, width=1)
    y += 7
    d.text((mx, y), "WHERE TODAY HAPPENED — 21 PLACES ON THE MAP",
           font=SANS_B(10), fill=RED)
    y += 14
    map_top = y
    mw, mh = 457, 174
    page.paste(build_map(mw, mh), (mx, map_top))
    for lon, lat, num in PLACES:
        px = mx + int((lon + 180.0) / 360.0 * mw)
        # map was cropped 4%..82% of height: adjust latitude mapping
        frac = ((90.0 - lat) / 180.0 - 0.04) / 0.78
        py = map_top + int(frac * mh)
        d.ellipse([px - 5, py - 5, px + 5, py + 5], fill=RED,
                  outline=(255, 255, 255), width=1)
    ny = map_top
    d.text((485, ny), "BY THE NUMBERS", font=SANS_B(10), fill=RED)
    ny += 14
    for num, lab in NUMBERS:
        d.text((485, ny), num, font=SANS_B(14), fill=INK)
        d.text((570, ny + 2), lab, font=SANS(9), fill=GREY)
        ny += 27
    page.paste(fit_photo(os.path.join(ASSETS, "chess.jpg"), 331, 174),
               (677, map_top))
    cy = map_top + 174 + 3
    for line in wrap(d, "Rest day in Geneva. File photo: Wikimedia Commons.",
                     SANS(9), 331):
        d.text((677, cy), line, font=SANS(9), fill=GREY)
        cy += 11
    ly = map_top + mh + 4
    for line in wrap(d, LEGEND, SANS(7), mw):
        d.text((mx, ly), line, font=SANS(7), fill=GREY)
        ly += 9
    y = ly + 2

    # ---- UTC timeline
    d.line([(mx, y), (rx, y)], fill=RULE, width=1)
    y += 5
    d.text((mx, y), "THE DAY IN UTC", font=SANS_B(10), fill=RED)
    bar_y = y + 48
    x0, x1 = mx + 30, rx - 10
    d.line([(x0, bar_y), (x1, bar_y)], fill=INK, width=2)
    for hh in (0, 6, 12, 18, 24):
        tx = x0 + (x1 - x0) * hh / 24.0
        d.line([(tx, bar_y - 3), (tx, bar_y + 3)], fill=INK, width=1)
        d.text((tx - 8, bar_y + 5), "%02d:00" % hh, font=SANS(8), fill=GREY)
    for i, (hour, tlabel, note) in enumerate(TIMELINE):
        tx = x0 + (x1 - x0) * hour / 24.0
        d.ellipse([tx - 3, bar_y - 3, tx + 3, bar_y + 3], fill=RED)
        # alternate label rows so neighbours never collide
        ly0 = bar_y - 20 if i % 2 == 0 else bar_y - 40
        d.text((tx - 14, ly0), tlabel, font=SANS_B(8), fill=RED)
        d.text((tx - 34, ly0 + 9), note, font=SANS(8), fill=INK)
    y = bar_y + 16

    # ---- story grid: 4 columns x 8 rows, one line per headline
    d.line([(mx, y), (rx, y)], fill=RULE, width=1)
    y += 7
    grid_top = y
    gw = (W - 2 * mx - 3 * 12) // 4
    gh = 24
    for idx, (kick, head) in enumerate(GRID):
        col, row = idx % 4, idx // 4
        x = mx + col * (gw + 12)
        cy = grid_top + row * gh
        d.text((x, cy), kick, font=SANS_B(8), fill=RED)
        hy = cy + 10
        for line in wrap(d, head, SANS_B(9), gw, max_lines=1):
            d.text((x, hy), line, font=SANS_B(9), fill=INK)
            hy += 11
    y = grid_top + 8 * gh + 2

    # ---- briefs + date check + footer
    d.line([(mx, y), (rx, y)], fill=RULE, width=1)
    y += 5
    d.text((mx, y), "ALSO TODAY:  ", font=SANS_B(10), fill=RED)
    d.text((mx + d.textlength("ALSO TODAY:  ", font=SANS_B(10)), y),
           BRIEFS, font=SANS(10), fill=INK)
    y += 15
    d.line([(mx, y), (rx, y)], fill=RULE, width=1)
    y += 5
    check = ("DATE CHECK — Every event on this page happened, or was first "
             "reported, on Friday 27 November 2026. Checked against AP, "
             "Reuters, the NZ Electoral Commission, ESPNcricinfo, ChessBase, "
             "Barron’s and Barchart. Dropped for failing the check: the "
             "Kuwait drone attack (Thursday) and the Duterte trial (opens Monday).")
    for line in wrap(d, check, SANS_B(10), W - 2 * mx):
        d.text((mx, y), line, font=SANS_B(10), fill=INK)
        y += 12
    y += 3
    foot = ("Sources: AP · Reuters · NZ Electoral Commission · ESPNcricinfo · "
            "ChessBase · Barron’s · Barchart · Adobe · UN FAO/WFP. Photos are "
            "file photos, not from today. THE WORLD TODAY — one page summing "
            "up Friday 27 November 2026.")
    for line in wrap(d, foot, SANS(8), W - 2 * mx):
        d.text((mx, y), line, font=SANS(8), fill=GREY)
        y += 10
    print("bottom y =", y, "of", H)
    return page


def main():
    page = render()
    out = os.path.join(ROOT, "entry.png")
    page.save(out, optimize=True)
    print("wrote", out, os.path.getsize(out), "bytes")
    os.makedirs(os.path.join(ROOT, "out"), exist_ok=True)
    page.save(os.path.join(ROOT, "out", "entry.png"), optimize=True)


if __name__ == "__main__":
    main()

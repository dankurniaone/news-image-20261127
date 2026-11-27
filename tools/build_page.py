#!/usr/bin/env python3
"""Build the front page for THE WORLD TODAY, Friday 27 November 2026.

Reads the three real file photos from assets/ and composes a one-page
broadsheet (680 x 1024) with PIL. Writes entry.png next to this script's
parent directory (the repository root).
"""
import os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS = os.path.join(ROOT, "assets")

W, H = 680, 1024
MARGIN = 28
PAPER = (247, 243, 234)
INK = (17, 17, 17)
RED = (158, 27, 27)
GREY = (90, 86, 78)
RULE = (60, 58, 52)

SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF_I = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    words = text.split()
    lines, cur = [], ""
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
    return lines


def fit_crop(im, tw, th):
    """Centre-crop an image to the target aspect, then resize."""
    iw, ih = im.size
    target = tw / th
    if iw / ih > target:
        nw = int(ih * target)
        x = (iw - nw) // 2
        im = im.crop((x, 0, x + nw, ih))
    else:
        nh = int(iw / target)
        y = (ih - nh) // 2
        im = im.crop((0, y, iw, y + nh))
    return im.resize((tw, th), Image.LANCZOS)


def main():
    page = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(page)
    x0, x1 = MARGIN, W - MARGIN
    cw = x1 - x0
    y = 22

    # --- masthead -------------------------------------------------------
    d.line([(x0, y), (x1, y)], fill=INK, width=3)
    y += 12
    mast = font(SERIF_B, 52)
    title = "THE WORLD TODAY"
    tw = d.textlength(title, font=mast)
    d.text(((W - tw) / 2, y), title, font=mast, fill=INK)
    y += 60
    d.line([(x0, y), (x1, y)], fill=INK, width=1)
    y += 8
    dateline = font(SANS_B, 13)
    dl = "FRIDAY, 27 NOVEMBER 2026  •  WELLINGTON  •  LONDON  •  NEW YORK"
    tw = d.textlength(dl, font=dateline)
    d.text(((W - tw) / 2, y), dl, font=dateline, fill=RED)
    y += 22
    d.line([(x0, y), (x1, y)], fill=INK, width=3)
    y += 14

    # --- lead story: New Zealand decides --------------------------------
    kick = font(SANS_B, 12)
    d.text((x0, y), "NEW ZEALAND  •  POLITICS", font=kick, fill=RED)
    y += 20
    head = font(SERIF_B, 34)
    for line in wrap(d, "The count that decides who governs", head, cw):
        d.text((x0, y), line, font=head, fill=INK)
        y += 39
    y += 2
    deck = font(SERIF, 17)
    deck_text = ("New Zealand's final election count lands today at 2pm. "
                 "Some 400,000 special votes will settle whether the "
                 "National-led coalition keeps its two-seat edge in the "
                 "131-seat Parliament.")
    for line in wrap(d, deck_text, deck, cw):
        d.text((x0, y), line, font=deck, fill=INK)
        y += 22
    y += 6
    photo = fit_crop(Image.open(os.path.join(ASSETS, "beehive.jpg")), cw, 212)
    page.paste(photo, (x0, y))
    y += 212 + 6
    cap = font(SERIF_I, 12)
    d.text((x0, y),
           "The Beehive, Wellington. File photo: Wikimedia Commons (CC BY-SA).",
           font=cap, fill=GREY)
    y += 20
    d.line([(x0, y), (x1, y)], fill=RULE, width=1)
    y += 14

    # --- two stories side by side --------------------------------------
    col_w = (cw - 18) // 2
    col2_x = x0 + col_w + 18
    top = y

    # left: Black Friday
    ly = top
    d.text((x0, ly), "SHOPPING  •  BLACK FRIDAY", font=kick, fill=RED)
    ly += 20
    h2 = font(SERIF_B, 24)
    for line in wrap(d, "Black Friday opens — but half the 'deals' aren't deals",
                     h2, col_w):
        d.text((x0, ly), line, font=h2, fill=INK)
        ly += 28
    ly += 2
    body = font(SERIF, 14)
    bf = ("Sales open worldwide today. In New Zealand, Consumer NZ warns "
          "shoppers that half the products it tracked for three months were "
          "the same price — or cheaper — at other times of the year.")
    for line in wrap(d, bf, body, col_w):
        d.text((x0, ly), line, font=body, fill=INK)
        ly += 18
    ly += 6
    photo = fit_crop(Image.open(os.path.join(ASSETS, "blackfriday.jpg")),
                     col_w, 150)
    page.paste(photo, (x0, ly))
    ly += 150 + 6
    d.text((x0, ly), "A Black Friday sale sign. File photo: Wikimedia Commons (CC BY-SA).",
           font=cap, fill=GREY)
    ly += 18

    # right: cricket
    ry = top
    d.text((col2_x, ry), "SPORT  •  CRICKET", font=kick, fill=RED)
    ry += 20
    for line in wrap(d, "Test time at Hagley Oval", h2, col_w):
        d.text((col2_x, ry), line, font=h2, fill=INK)
        ry += 28
    ry += 2
    ck = ("The second and final Test between New Zealand and India begins "
          "in Christchurch today. India won the toss and chose to bowl; "
          "the series is level 0–0 after the Wellington draw.")
    for line in wrap(d, ck, body, col_w):
        d.text((col2_x, ry), line, font=body, fill=INK)
        ry += 18
    ry += 6
    photo = fit_crop(Image.open(os.path.join(ASSETS, "cricket.jpg")),
                     col_w, 150)
    page.paste(photo, (col2_x, ry))
    ry += 150 + 6
    d.text((col2_x, ry), "Test cricket. File photo: Wikimedia Commons (CC BY-SA).",
           font=cap, fill=GREY)
    ry += 18

    y = max(ly, ry) + 8
    d.line([(x0, y), (x1, y)], fill=RULE, width=1)
    y += 12

    # --- also today strip ------------------------------------------------
    d.text((x0, y), "ALSO TODAY", font=kick, fill=RED)
    y += 20
    item_h = font(SERIF_B, 15)
    item_b = font(SERIF, 14)
    items = [
        ("Chess pauses. ",
         "Friday is the first rest day of the World Championship in Geneva. "
         "Gukesh and Sindarov stand level at 1.5–1.5; Game 4 is Saturday."),
        ("Wall Street reopens. ",
         "US markets return for a shortened session after Thanksgiving, "
         "with retailers' sales in focus."),
    ]
    for strong, rest in items:
        d.text((x0, y), strong, font=item_h, fill=INK)
        sw = d.textlength(strong, font=item_h)
        for i, line in enumerate(wrap(d, rest, item_b, cw - sw)):
            d.text((x0 + (sw if i == 0 else 0), y), line, font=item_b, fill=INK)
            y += 18
        y += 6

    # --- footer ----------------------------------------------------------
    y = H - 52
    d.line([(x0, y), (x1, y)], fill=INK, width=1)
    y += 8
    foot = font(SANS, 10)
    f1 = "Sources: Reuters, 27 Nov 2026; New Zealand Electoral Commission; ESPNcricinfo; ChessBase."
    f2 = "THE WORLD TODAY — one page summing up Friday 27 November 2026. Photos are file photos, not from today."
    d.text((x0, y), f1, font=foot, fill=GREY)
    y += 14
    d.text((x0, y), f2, font=foot, fill=GREY)

    out = os.path.join(ROOT, "entry.png")
    page.save(out, "PNG", optimize=True)
    print("wrote", out, page.size, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()

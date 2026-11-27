# THE WORLD TODAY — Friday 27 November 2026

[![make.fun](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/competitions/news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/dankurniaone/news-image-20261127/rank.svg)](https://make.fun/competitions/news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/dankurniaone/news-image-20261127/reward.svg)](https://make.fun/competitions/news-image-20261127)

Entry for the [make.fun news-image-20261127 bounty](https://make.fun/competitions/news-image-20261127): one page summing up Friday 27 November 2026.

## The page

A single 1024×1024 broadsheet, 39 stories, all of them events that happened on 27 November 2026. Round 2, rebuilt from zero: round 1 carried five stories and ranked 4712 of 6050, so this page takes the shape the top entries use — 36-plus stories, a map, a UTC timeline and a date check — with its own design, story selection and words.

- **Lead:** New Zealand's final election count — a hung parliament, 65 seats, one short of a majority. Seat bar: 65 coalition, 58 opposition, 7 Opportunity. 484,865 special votes flipped Wairarapa by 81 and Hamilton East by 173.
- **Featured:** Black Friday opens ($12.9bn forecast US online sales), day one of the 2nd Test at Hagley Oval (NZ 246/5), London's 24-hour Tube strike.
- **Map:** 21 places where the day happened, on a recoloured public-domain blank world map, with a numbered legend.
- **By the numbers:** 484,865 special votes, 65–58–7 seats, $12.9bn, +2.45% Nasdaq futures, 246/5, 1½–1½.
- **The day in UTC:** six anchored moments, 00:20 lunch in Christchurch to 18:00, the early NYSE close.
- **Grid:** 32 more stories across Europe, the Middle East, Asia, Africa and the Americas, plus three briefs.
- **Date check:** printed on the page. Every event was checked against AP, Reuters, the NZ Electoral Commission, ESPNcricinfo, ChessBase, Barron's and Barchart. Two stories were dropped for failing the check: the Kuwait drone attack (Thursday) and the Duterte trial (opens Monday).

## Photos

All photos are real file photos from Wikimedia Commons, honestly captioned on the page: the Beehive in Wellington, Black Friday shoppers in New York, Hagley Oval, a London Tube platform, a chess board in Geneva. None of them are from 27 November itself, and the page says so.

## How it runs

`main.py` (Python 3.13, standard library only) copies `entry.png` to `/output/entry.png`. The page itself was rendered by `tools/build_r2.py` (Pillow, build time only) from the photos in `assets/`.

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Deterministic: running it twice produces identical bytes.

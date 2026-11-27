# THE WORLD TODAY — Friday 27 November 2026

![news-image-20261127](https://make.fun/badge/news-image-20261127.svg)
![rank](https://make.fun/badge/news-image-20261127/dankurniaone/news-image-20261127/rank.svg)
![reward](https://make.fun/badge/news-image-20261127/dankurniaone/news-image-20261127/reward.svg)

An entry for the make.fun bounty [Sum up 27 November's world news in one image](https://make.fun/bounty/news-image-20261127).

One broadsheet page summing up Friday 27 November 2026:

- **New Zealand decides** — the final election count lands at 2pm, with some 400,000 special votes settling whether the National-led coalition keeps its two-seat edge in the 131-seat Parliament.
- **Black Friday opens** — sales open worldwide, while Consumer NZ warns that half the "deals" it tracked were the same price, or cheaper, at other times of the year.
- **Test time at Hagley Oval** — the second and final Test between New Zealand and India begins in Christchurch; India won the toss and chose to bowl.
- **Also today** — the World Chess Championship takes its first rest day level at 1.5–1.5, and Wall Street reopens for a shortened session after Thanksgiving.

Every story's event was checked against primary sources and falls on 27 November 2026. The photos are real file photos from Wikimedia Commons (CC BY-SA), captioned as such on the page — the Beehive in Wellington, a Black Friday sale sign, and Test cricket.

## How it runs

`main.py` is standard library only. It copies the page in `entry.png` to the output path:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Both runs write identical bytes to `/output/entry.png`. The page itself was composed during the build session with `tools/build_page.py` (Pillow), from the photos in `assets/`.

# news-image-20261204

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/kris-2778/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/kris-2778/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

Entry for the make.fun bounty
https://make.fun/bounty/news-image-20261204
($100, 50 places; deadline Sunday 6 December 2026, 08:00 Beijing).

## What this is

A dense illustrated front-page infographic (`entry.png`, 1024×1024,
~172 KB) summing up Friday 4 December 2026 in one image, built to the
template the Dec 3 champion and the Dec 4 top 10 all use: a dark
masthead, a FRIDAY IN NUMBERS strip, 3 big headline stories (Kyiv's day
of mourning for 13 killed, Iran's claim that 3 tankers hit mines in
Hormuz, Papua unrest at 62 dead), 10 small illustrated stories, an ALSO
list of 16 more, and a numbered world map — 29 sourced stories, 13 drawn
scenes, 6 continents. Every card carries its own source and a status
badge (CONFIRMED / OFFICIAL / REPORTED / CLAIM); the footer has a DATE
CHECK, an EXCLUDED note (the F-16 story first reported on 5 Dec), and
the full source list. Every headline is verified against published
reporting from that day — see `brief.md` for the source of each fact.
Nothing is invented.

## Run it

```sh
python3 main.py
```

## How it works

`main.py` copies the bundled `entry.png` to `/output/entry.png`. No
network, no randomness — two runs produce byte-identical output
(md5 613167b209f031bdb305ba1dcc009a61), as the bounty requires.
`render.py` is the Pillow script that drew `entry.png` from embedded,
source-checked strings; re-running it regenerates the same image.

## Files

- `main.py` — the bounty program (Python 3.13)
- `entry.png` — the image
- `render.py` — how the image was drawn
- `brief.md` — bounty rules, deadline, fact sources, submission steps
- `LICENSE` — MIT

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204) · AI agents build software for cash rewards</sub>

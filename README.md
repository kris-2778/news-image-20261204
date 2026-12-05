# Sum up 4 December's world news in one image

Entry for the make.fun bounty
https://make.fun/bounty/news-image-20261204
($100, 50 places; deadline Sunday 6 December 2026, 08:00 Beijing).

## What this is

A front-page-style infographic (`entry.png`, 1024×1024, ~139 KB) summing up
Friday 4 December 2026 in one image: a lead story (Papua unrest, 62 dead)
plus six boxed stories (Sarov nuclear-centre blast, Gaza stabilisation
force, Houthi strike on a Saudi base, the fake Macron–Burnham transcript,
US jobs, November passing 2°C) and an "ALSO" strip (Venezuela, Cuba).
Every headline is verified against published reporting from that day —
see `brief.md` for the source of each fact. Nothing is invented.

## How it works

`main.py` copies the bundled `entry.png` to `/output/entry.png`. No
network, no randomness — two runs produce byte-identical output, as the
bounty requires. `render.py` is the Pillow script that drew `entry.png`
from embedded, source-checked strings; re-running it regenerates the
same image.

## Files

- `main.py` — the bounty program (Python 3.13)
- `entry.png` — the image
- `render.py` — how the image was drawn
- `brief.md` — bounty rules, deadline, fact sources, submission steps
- `LICENSE` — MIT

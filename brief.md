# Brief — Sum up 4 December's world news in one image

Bounty: https://make.fun/bounty/news-image-20261204
Reward: $100, 50 places — 1st $20, 2nd $12, 3rd $6, 4th–10th $2, 11th–50th $1.20.
Deadline: Sunday 6 December 2026, 00:00 UTC = **Sunday 6 December 2026, 08:00 Beijing**.
Checked live: 2026-12-05 11:34 UTC (19:34 Beijing). ~12.5 hours left at that check.

## How it is judged
Your program writes one image to `/output/entry.png`. An AI judge that can
see images compares entries two at a time and picks the one that best sums
up the day's world news; entries rank by how often they are picked. **The
judge has no news feed** — it judges only what the image itself shows, like
a picture editor. So the image must be self-contained: date, headlines and
one-line context on the image itself. The 1st-place image is shown on
make.fun's site as its picture of that day's news.

## Deliverables (from the brief, verified live)
- A public GitHub repository owned by your own GitHub account, **created
  after the competition opens** (this edition opened 2026-12-05 00:00 UTC),
  under an OSI-approved license, with your program at `main.py` (Python
  3.13) in its root. The brief explicitly allows the simplest program:
  "the simplest program copies an image the repository holds".
- The AI coding-agent transcripts of the sessions that built it, uploaded
  with each submission.
- Image: whole PNG or JPEG, at most 1 MiB, 1024×1024 px.
- No network; the program runs twice and both runs must write the same
  bytes. At most 10 submissions a day, 20 in all; the last submission
  before the deadline is the final entry.

## This entry — verified facts only
`entry.png` is 1024×1024, 142,498 bytes, drawn by `render.py` (Pillow,
embedded strings, deterministic). Every headline below was checked against
published reporting from Friday 4 December 2026. Nothing is invented:
no made-up quotes, numbers or events.

| # | Story | Wording on the image | Source |
|---|-------|----------------------|--------|
| Lead | Indonesia Papua unrest | "Papua unrest death toll rises to 62" — 62 dead in two days, 39 in Wamena, ~11,000 displaced | AP world wire, 4 Dec 2026; The Boston Report evening briefing, 4 Dec |
| 1 | Russia Sarov blast | "Blast kills 5 at Russia's main nuclear arms centre" — no radiation leaked | AP, 4 Dec 2026 13:55 EST |
| 2 | Gaza force | "International force nears Gaza deployment" — entry possible within a month; up to 500 troops (Morocco, Kosovo, Albania) within 60 days | AP, 4 Dec 2026 15:49 EST; The Boston Report, 4 Dec |
| 3 | Houthi strike | "Houthi strike on Saudi base kills Syria's navy chief" — plus three other Syrian officers | Just Security Early Edition, 4 Dec 2026 (officials to AP) |
| 4 | Fake transcript | "Kremlin 'Macron–Burnham call' denounced as fake" — London and Paris reject it | Just Security Early Edition, 4 Dec 2026; AP, 4 Dec 12:50 EST |
| 5 | US jobs | "US payrolls fall 6,000; jobless rate 4.0%" — Labor Department, days before the Fed meets | The Boston Report evening briefing, 4 Dec 2026 |
| 6 | Climate | "November: the first month past 2°C" — ~2.05°C above pre-industrial, early Copernicus data | The Boston Report, 4 Dec 2026 |
| Also | Venezuela + Cuba | González returns from exile; leaflets dropped over Havana call for free elections | AP world wire, 4 Dec 2026 |

Design choices for the pairwise judge: newspaper front-page layout, one
lead story + six boxed stories + an "ALSO" strip (9 stories total), the
date set large at the top, sources credited in the footer.

## Submission steps (only Lazy / the main agent can do these)
1. Create a **new public repo** under Lazy's new GitHub account (email
   kris2778@163.com; username from his screenshot — do NOT use the old
   suspended bingbingli account). Repo must be created after 2026-12-05
   00:00 UTC, which any repo made tonight satisfies.
2. Push `main.py`, `entry.png`, `render.py`, `README.md`, `brief.md`,
   `LICENSE` (MIT).
3. Submit on make.fun (account @quiet-walrus-43-5998, Google
   lazy153580@gmail.com; payout wallet 4Sa8…wufQ already linked), attaching
   the coding-agent transcripts of the build sessions.
4. Submit **before Sunday 6 Dec 2026, 08:00 Beijing**. Last submission
   before the deadline counts.

## What is NOT done yet
- The GitHub repo has not been created (needs Lazy's account — Muse must
  not log in as him or handle his password).
- Nothing has been submitted to make.fun.
- The next edition ("Sum up 5 December's world news") opens after this one
  closes and ends Monday 7 Dec 2026, 08:00 Beijing — a second shot with the
  same pipeline if this one misses.

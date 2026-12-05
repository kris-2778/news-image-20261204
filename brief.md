# Brief — Sum up 4 December's world news in one image

Bounty: https://make.fun/bounty/news-image-20261204
Reward: $100, 50 places — 1st $20, 2nd $12, 3rd $6, 4th–10th $2, 11th–50th $1.20.
Deadline: Sunday 6 December 2026, 00:00 UTC = **Sunday 6 December 2026, 08:00 Beijing**.

## How it is judged
Your program writes one image to `/output/entry.png`. An AI judge that can
see images compares entries two at a time and picks the one that best sums
up the day's world news; entries rank by how often they are picked. **The
judge has no news feed** — it judges only what the image itself shows, like
a picture editor. So the image must be self-contained: date, headlines and
one-line context on the image itself. The 1st-place image is shown on
make.fun's site as its picture of that day's news.
Judging order (from the bounty page): 1) is it that day's news, with the
date shown; 2) selection and breadth across regions and fields; 3) readable
from the image alone; 4) faithful, no hype; 5) clean composition readable at
~300px. "Detail for detail's sake doesn't score."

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

## This entry — v2 winner-template rebuild (29 stories)
`entry.png` is 1024×1024, **169,188 bytes**, md5
**9372943dc5497fb5d9d71117366d9392**, drawn by `render.py` (Pillow,
embedded strings, deterministic — two runs byte-identical, verified
2026-12-05). `main.py` copies it to `/output/entry.png` (verified: same
md5 after running `main.py`).

Winner-template research (live on make.fun, 2026-12-05 20:41–42): the
Dec 3 champion won with 29 stories / 13 drawn scenes (83.27% final); the
Dec 4 top 10 all use the same dense illustrated front-page template
(off-white paper, dark masthead, 3 big cards + 10–15 small cards, ALSO
list, numbers strip, numbered world map, per-story sources + status
badges, DATE CHECK footer). This rebuild follows that template exactly:
29 stories, 13 drawn scenes, 6 continents, FRIDAY IN NUMBERS strip (7
numbers), ALSO list (16 items), world map with pins 1–13, per-story
source + badge + WHY IT MATTERS on the big cards, footer DATE CHECK /
EXCLUDED / ALL SOURCES / badge legend.

Every headline below was checked against published reporting from
Friday 4 December 2026. Nothing is invented: no made-up quotes, numbers
or events. Status badges: CONFIRMED = verified by officials or several
outlets; OFFICIAL = government/company statement; REPORTED = reported by
a named outlet; CLAIM = one side's claim, not independently verified.

### Big cards (1–3)
| # | Story | Wording on the image | Source | Badge |
|---|-------|----------------------|--------|-------|
| 1 | Kyiv day of mourning | "Kyiv falls silent for its 13 dead" — flags at half-mast; 13 civilians killed in Russian strikes on Dec 2–3; prosecutors later put the toll at 14, with 88 hurt | Kyiv City / Reuters; Ukraine MFA, 4 Dec | CONFIRMED |
| 2 | Hormuz tankers | "Iran says 3 tankers hit mines in Hormuz" — Guards say three tankers hit mines since Thursday night and caught fire; no ships named; Reuters and AP could not verify | IRGC via Reuters / Xinhua, 4 Dec | CLAIM |
| 3 | Papua unrest | "Papua unrest death toll rises to 62" — 62 dead in two days, 39 in Wamena, ~11,000 displaced | AP world wire, 4 Dec; The Boston Report evening briefing, 4 Dec | CONFIRMED |

### Small cards (4–13)
| # | Story | Wording on the image | Source | Badge |
|---|-------|----------------------|--------|-------|
| 4 | Russia Sarov blast | "Blast kills 5 at Russia's nuclear arms centre" — powder blast; radiation normal | Reuters / BBC, 4 Dec | OFFICIAL |
| 5 | Gaza force | "International force nears Gaza deployment" — up to 500 troops (Morocco, Kosovo, Albania) within 60 days | The Boston Report, 4 Dec | REPORTED |
| 6 | Houthi strike | "Houthi strike kills Syria's navy chief" — Houthis hit a Saudi base; navy chief + three officers dead | AP via Just Security Early Edition, 4 Dec | REPORTED |
| 7 | Fake transcript | "Kremlin call transcript denounced as fake" — London and Paris reject a transcript Moscow read out | Politico / AP, 4 Dec | CONFIRMED |
| 8 | US jobs | "US payrolls fall 6,000; jobless rate 4.0%" — Labor Department | Labor Dept. via The Boston Report, 4 Dec | OFFICIAL |
| 9 | Climate | "November: the first month past 2°C" — ~2.05°C above pre-industrial | Copernicus via The Boston Report, 4 Dec | REPORTED |
| 10 | Lebanon | "Hezbollah backers block Beirut roads in clashes" — PM Salam vows no tolerance | The Boston Report, 4 Dec | REPORTED |
| 11 | Anthropic | "Anthropic joins the Nasdaq-100 on Dec. 21" — index funds may buy ~$6bn | Nasdaq via The Boston Report, 4 Dec | OFFICIAL |
| 12 | Shipping climate | "Shipping carbon-price talks end with no deal" — U.N. talks collapse; any price slips to 2029 | Reuters, 4 Dec | REPORTED |
| 13 | Canada | "Carney unveils emissions plan — and a pipeline" — clean-energy incentives + Alberta oil pipeline | Wall Street Journal, 4 Dec | OFFICIAL |

### ALSO list (14–29)
| # | Story | Source |
|---|-------|--------|
| 14 | Venezuela: Edmundo González returns from exile | AP, 4 Dec |
| 15 | Cuba: leaflets dropped over Havana call for free vote | The Boston Report, 4 Dec |
| 16 | US: Rubio tells NATO allies Russia is "not serious" about a peace deal | Wall Street Journal, 4 Dec |
| 17 | Russia: satellite images show bases growing on NATO's north-east flank | Reuters, 4 Dec |
| 18 | Poland: army chief warns NATO lacks air defences after missile incursion | Reuters, 4 Dec |
| 19 | Senegal: TikTok pulls migration posts as hundreds die en route to Canary Islands | Reuters, 4 Dec |
| 20 | Haiti: Haitian and Salvadoran troops retake gang-held coast guard base | Reuters, 4 Dec |
| 21 | US/Iran: Bessent hails sanctions campaign as Iran cuts state salaries 30% | AP / The Hill, 4 Dec |
| 22 | Cyber: Iran-linked hackers stole US inmate data, sent bomb threats to jails | Reuters, 4 Dec |
| 23 | US: Democrats take 260th House seat, biggest majority since 1990 | AP, 4 Dec |
| 24 | US: Trump super PAC spent $471m in midterms, left with $3.5m | NYT / Politico (FEC filings), 4 Dec |
| 25 | Tech: Bill Gates says major cyberattacks will make headlines every week | Axios, 4 Dec |
| 26 | Tech: Nvidia chief grilled in Senate over affair with alleged spy | Axios, 4 Dec |
| 27 | Business: Hershey agrees $2.8bn cash deal for Built Brands | The Boston Report, 4 Dec |
| 28 | Brazil: top court weighs law that could cut Bolsonaro's sentence | The Boston Report, 4 Dec |
| 29 | Hormuz: US says it struck an Iranian mine-laying drone in the strait | CENTCOM via Anadolu / The Hindu, 4 Dec |

Full texts (headlines, summaries, WHY IT MATTERS lines) are embedded in
`render.py`; every fact above is traceable to the sources named. Main
sources consulted: Just Security Early Edition, 4 Dec 2026
(https://www.justsecurity.org/166927/early-edition-december-4-2026/);
The Boston Report Evening Briefing, 4 Dec 2026
(https://thebostonreport.com/2026/12/04/evening-briefing-december-4-2026/);
AP world wire, 4 Dec; Reuters, 4 Dec; Xinhua, 4 Dec.

## What changed vs v1 (9 stories)
- 9 stories → 29 (3 big + 10 small + 16 ALSO), matching the Dec 3
  champion's sweet spot. 45–48-story versions lost to the 29-story
  champion, so the count was capped at 29.
- Headline order follows the Dec 4 top-10 consensus: Kyiv mourning
  first, Hormuz second, Papua third (v1 led with Papua alone).
- Added: FRIDAY IN NUMBERS strip (62, 13, 3, 5, −6,000, +2.05°C,
  $6bn est.), numbered world map with pins 1–13, per-story source +
  status badge on every card, WHY IT MATTERS on the big cards, DATE
  CHECK / EXCLUDED / ALL SOURCES footer, badge legend.
- v1's 9 stories are all kept (Papua, Sarov, Gaza, Houthi, fake
  transcript, US jobs, 2°C, Venezuela, Cuba).

## Verification notes — read before submitting
- **Hormuz is a CLAIM, not a fact.** The IRGC said three tankers hit
  mines and exploded; Reuters and AP could not independently verify it,
  no vessels were named, and a near-identical IRGC claim on Tuesday was
  called false by a US official (OilPrice/ABC, 4 Dec). The image says
  "Iran says…" and badges it CLAIM. Do not upgrade it to CONFIRMED.
- **Kyiv 13 vs 14.** Mayor Klitschko declared the day of mourning when
  13 were known dead; the Kyiv City Prosecutor's Office said on the
  morning of 4 Dec that the toll was 14 dead, 88 injured. The image
  states both numbers with that timing. The Dec 4 development is the
  day of mourning itself, which is why the story belongs in this
  edition despite the attacks happening on 2–3 Dec.
- **F-16 near Hormuz EXCLUDED.** Reports of a US F-16 going down near
  the Strait of Hormuz first appeared on 5 Dec (The Boston Report
  Morning Briefing, Dec 5), so it is not a Dec 4 story. The footer
  says so explicitly.
- **Climate map pin.** Story 9 (November past 2°C) is global, so its
  map pin is placed in the mid-Atlantic as a stylised "global" marker,
  not at a real location. The continents on the map are simplified
  outlines, not survey-grade.
- **Cut for space (verified Dec 4, but not in the 29):** Ulta Beauty
  Q3 sales +7.8% to $3.1bn; California AG won't defend the death
  penalty; Washington judge blocks the trans-athlete ban; Nevada pays
  ~$1.3m to sex offenders; ICE arrests of Jacob Hillhouse and the
  release order for Princeton PhD candidate Eva Yi Xie; three UK men
  charged over Sheffield Forgemasters; the cislunar-security
  conference; Ardelyx cuts ~20% of staff; Jeffries–Trump first
  post-midterm call. Any of these could replace an ALSO item if a slot
  opens, but the 29-story cap should stay.
- **Line-fit check:** every headline/summary was measured against its
  box (script-checked 2026-12-05); nothing is truncated or overlaps.
  The image was read at full size and at 300px: masthead date, numbers
  strip and big headlines stay readable at thumbnail size.
- **What was NOT verified:** the winners' GitHub repos / main.py are
  private on make.fun ("Private to its entrant"), so the template was
  copied from the finished images only, not from their code.

## Submission steps (only Lazy / the main agent can do these)
1. Repo **already created** by Lazy himself on his phone, 2026-12-05:
   https://github.com/kris-2778/news-image-20261204 (public). Four
   files are already in it from the v1 upload: `main.py`, `README.md`,
   `brief.md`, `LICENSE` (MIT).
2. **Re-upload the four changed files** (the v1 versions in the repo
   are stale — the repo's brief.md/README.md still describe 9 stories):
   `entry.png` (v2, md5 9372943dc5497fb5d9d71117366d9392), `render.py`
   (v2), `brief.md` (this file, v2), `README.md` (v2). `main.py` and
   `LICENSE` are unchanged and need no re-upload. (Note: the first
   attempt to upload entry.png/render.py failed 3× with
   `input_grant_size_mismatch` — the file grants broke; re-grant fresh
   versions and upload the v2 files.)
3. Submit on make.fun (account @quiet-walrus-43-5998, Google
   lazy153580@gmail.com; payout wallet 4Sa8…wufQ already linked), attaching
   the coding-agent transcripts of the build sessions.
4. Submit **before Sunday 6 Dec 2026, 08:00 Beijing**. Last submission
   before the deadline counts.

## What is NOT done yet
- The v2 files (entry.png, render.py, brief.md, README.md) have not
  been uploaded to the repo yet (see step 2 above).
- Nothing has been submitted to make.fun.
- The next edition ("Sum up 5 December's world news") opens after this one
  closes and ends Monday 7 Dec 2026, 08:00 Beijing — a second shot with the
  same pipeline if this one misses.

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

## This entry — v7 Azure Kernel redesign (29 stories, content unchanged from v6)
`entry.png` is 1024×1024, **171,532 bytes**, md5
**613167b209f031bdb305ba1dcc009a61**, drawn by `render.py` (Pillow,
embedded strings, deterministic — two runs byte-identical, verified
2026-12-05). `main.py` copies it to `/output/entry.png` (verified: same
md5 after running `main.py`).

## What changed in v7 (redesign to the #1-ranked "Azure Kernel"
architecture — no story, headline, number or source changed)
- **Airy grid, not crowded boxes:** the v6 fully-bordered cards are
  gone. Every card sits on the cream paper with generous inner padding,
  separated by whitespace and clean 1px charcoal dividers (#2A2D34);
  no shared border lines run cards together, and a clear gutter sits
  between the two secondary rows.
- **Masthead like Azure Kernel:** dark charcoal banner, kicker
  left-aligned ("ONE DAY · ONE PAGE · THE WORLD'S NEWS OF"), large bold
  white serif "Friday, 4 December 2026" left-aligned, and a right-side
  stats block ("29 stories" gold / "6 CONTINENTS · 13 PICTURED" /
  "ALL DATED 4 DEC · TIMES UTC"). Directly under the banner, a red
  ticker line: "Kyiv mourns 13 · Papua toll hits 62 · Hormuz tankers
  hit · US jobs −6,000 · Sarov blast kills 5".
- **FRIDAY IN NUMBERS strip:** crimson label block, 7 metric columns
  with large bold CHARCOAL tabular numbers (62 / 13 / 3 / 5 / −6,000 /
  +2.05°C / $6bn). **The v5 typo is fixed: the label reads "Kyiv
  mourned"** (guarded by an assert in render.py; the literal typo string
  appears nowhere in the rendered data — verified by runtime string
  checks against brief.md).
- **Three hero cards:** red circular number badges (1/2/3) top-left of
  each 16:9 illustration, black chips top-right ("DAY OF MOURNING" /
  "3 TANKERS HIT" / "62 DEAD"). Illustrations in Azure Kernel's crisp
  flat-vector style: half-mast Ukrainian flag + 13 glowing candles;
  aerial Hormuz map with three tankers + red mine starbursts; Papua
  valley at dusk now with small red-roofed houses, smoke plumes and a
  low sun. Source line + pill badge at bottom-right of each hero.
- **Ten secondary cards:** black chips top-right of each
  mini-illustration carrying the key figure ("5 KILLED", "500 TROOPS",
  "3 OFFICERS", "FAKE", "−6,000", "+2.05°C", "10", "$6BN", "2029",
  "PIPELINE") — the big red in-box figures from v5 are gone; icons are
  centred left of the chip so nothing overlaps.
- **Lower split SWAPPED vs v6, like Azure Kernel:** world map on the
  LEFT ("WHERE THE NEWS HAPPENED · PINS 1–13", red pins 1–3, charcoal
  pins 4–13, legend "red = the three lead stories"), dark charcoal
  ALSO box on the RIGHT ("ALSO ON FRIDAY 4 DECEMBER · 14–29", 16 items
  in 2 columns of 8, gold numbers, cream text).
- **DATE CHECK box:** thin crimson border, exact text (DATE CHECK +
  EXCLUDED + ALL SOURCES inside the box).
- **Footer key bar:** coloured chips with definitions in one horizontal
  line — [OFFICIAL] authority's own word | [CONFIRMED] 2+ outlets |
  [REPORTED] one source's account | [CLAIM] one side, unverified —
  and the right-aligned italic note "Drawings are illustrations, not
  photos · sources as labelled".
- **Verification:** no truncation warnings; visual check at full size,
  300px thumbnail, and 2× crops (masthead/ticker, hero 1, hero 2,
  secondary grid, map, ALSO, DATE CHECK box, footer key bar) — no
  clipped or overlapping text anywhere, all 13 map pins readable,
  masthead date / numbers / big headlines readable at 300px, footer
  ends at y=998 inside the frame. Runtime string checks confirmed all
  13 headlines, the numbers strip, the ticker, all chips and all 16
  ALSO items word-for-word against brief.md.

## What changed in v6 (full rebuild to the user's exact museum-grade brief — no story, headline, number or source changed)
- **New visual system (Economist / Monocle data-journalism front page):** warm archival newsprint cream `#F6F3EC`, razor-sharp 1px charcoal dividers `#2A2D34`, generous padding everywhere; Liberation Serif Bold headlines (classic editorial serif), Liberation Sans for numbers/summaries/badges; cohesive muted palette — charcoal `#181A1F`, crimson `#B92B27`, slate teal `#2B5B6C`, sage `#2E7D32`, muted amber `#C88A1E`.
- **Masthead:** dark charcoal banner with small gold tracked kicker "ONE DAY · ONE PAGE · THE WORLD'S NEWS OF", large bold white serif "Friday, 4 December 2026", and a light-cream subtitle band below ("29 SOURCED STORIES · 13 DRAWN SCENES · 6 CONTINENTS · ALL TIMES UTC").
- **Numbers strip:** crimson "FRIDAY IN NUMBERS" block, 7 metric columns with large bold crimson tabular numbers (62 / 13 / 3 / 5 / −6,000 / +2.05°C / $6bn).
- **Three hero illustrations, rich 16:9 flat-vector scenes (313×176), each with a clean circular number badge:** (1) half-mast blue-and-yellow Ukrainian flag against a somber twilight gradient sky, 13 glowing memorial candles in a row; (2) aerial stylised Strait of Hormuz map — three dark oil tankers in deep teal water, red mine starbursts near the hulls, tan land top and bottom; (3) Papua mountain valley at dusk — layered ridge silhouettes, rising smoke plumes, low amber sun. Headlines/summaries/sources word-for-word from the brief (Why-it-matters lines inline in the summaries).
- **Ten secondary cards (2 rows × 5, fully bordered, clear gutter between rows):** each with a crisp minimalist mini-illustration + its data figure in bold crimson (5 factory, 500 shield, 3 radar, FAKE waveform doc, −6,000 bars, +2.05°C thermometer + vector up-arrow, 10 barricade, $6bn rising chart, 2029 ship + calendar, 13 pipeline + leaf); badge colours per the brief — CONFIRMED sage, OFFICIAL slate teal, REPORTED amber, CLAIM crimson. Arrows are drawn as vector shapes, never font glyphs.
- **Lower split:** dark charcoal ALSO box (gold header "ALSO ON FRIDAY 4 DECEMBER · 14–29", gold numbers, cream text, 16 items in 2 columns of 8) + light world map ("WHERE THE NEWS HAPPENED · PINS 1–13", legend "red = the three lead stories") with red pins 1–3 for the leads and charcoal pins 4–13 for the secondary stories.
- **Footer:** DATE CHECK + EXCLUDED as one flowing paragraph, ALL SOURCES on one line, badge legend strip (CONFIRMED / OFFICIAL / REPORTED / CLAIM with definitions), right-aligned italic note "All pictures are hand-drawn editorial illustrations, not photographs. Figures as reported on the day; nothing invented."
- **Two defects caught and fixed on visual check:** (a) the small cards' source lines were clipped by the bottom frame edge — rows re-spaced to a 140px pitch with the frame at +134 and the text block moved up, so every source line now sits fully inside its frame; (b) the Europe/Gulf map pins piled on one another (pins 7/10/12 unreadable) — leader offsets re-spread (no two pin centres closer than ~13px) and pin radius reduced 6→5.
- Visual check (full size, 300px thumbnail, 2x crops of masthead, hero 1, card 4, ALSO + map, footer): no clipped or overlapping text anywhere, no truncation warnings from the script, masthead date / numbers / big headlines readable at 300px, footer ends at y=996 inside the frame.

## What changed in v5 (visual richness + contrast only — no story, headline, number or source changed)
User feedback on v4 (picture too sparse/simple, contrast not strong
enough, the two small-card rows ran together in the middle):
- **Every illustration now carries its story's number/arrow.**
  A bold red annotation with a white halo sits inside each of the 13
  illustration boxes, at the left, with the motif shifted right into
  the remaining space: 1 Kyiv "13" (candles), 2 Hormuz "3" (tanker +
  explosion star), 3 Papua "62" (mountains), 4 Sarov "5" (atom),
  5 Gaza "500" (shield), 6 Houthi "3" (missile), 7 Kremlin "FAKE"
  (crossed-out chat bubble), 8 US jobs "-6,000" (down-trend chart
  with red arrow), 9 climate "+2.05°C ↑" (thermometer), 10 Lebanon
  red no-entry disc (blocked road), 11 Anthropic "$6bn" (up-trend
  chart with red arrow), 12 shipping "2029" (ship), 13 Carney "→"
  (leaf). Every figure already appears in that story's headline or
  summary — nothing new invented. Annotations never touch the headline
  text; they live inside the illustration boxes only.
- **Stronger contrast overall.** Every illustration background is
  saturation-boosted (saturation raised to at least 0.22, value pulled
  down slightly), so the boxes read vivid — deeper blues, stronger
  greens/ochres — against the paper. The FRIDAY IN NUMBERS figures
  are now red, like the winners'. Masthead dark bar, red label block,
  badge chips, dark ALSO block and light map are unchanged; small body
  text stays dark on light paper.
- **The two small-card rows are separated.** Row pitch 128 → 137px,
  so the rows no longer share a border line in the middle — a clear
  8px paper gutter now sits between the two rows' frames. The 8px was
  reclaimed by shaving the big illustration boxes 88 → 80px (their
  text still ends well above the divider rule); no text shrank, no
  story dropped.
- Visual check (full size, 300px thumbnail, 2x crops of the big
  illustrations, the row gutter, and small-card row 2): all 13
  annotations clear with nothing clipped or overlapping text, the
  gutter reads as a clean white gap, masthead date / red numbers /
  big headlines stay readable at 300px, footer and map unchanged.

## What changed in v4 (layout/palette only — no story, headline, number or source changed)
User feedback on v3 (three tweaks):
- Every small card (stories 4–13) now has a thin dark 2px border
  around its whole block — illustration + headline + summary + source
  line — so each small story reads as one boxed card. The border is
  drawn 2px OUTSIDE the text box on purpose: the text keeps its full
  184px wrap width (cards 10 and 13 already fill it exactly at 2
  lines — measured: any narrower box would push them to 3 lines and
  truncate them), so the frame must not eat into the text. Rows share
  the middle line exactly; columns keep a 6px gap. First attempt drew
  the border inside the text box and clipped the first letters of the
  tag/headline/summary/source lines — caught on a 2x zoom check and
  fixed by moving the border outward.
- The "WHERE THE NEWS HAPPENED" map panel is back to LIGHT (the v3
  dark navy is out): light beige panel, tan land, dark outlines, dark
  header text, red pins with white numbers.
- The ALSO block (stories 14–29, bottom-left beside the map) is now
  a dark panel in the masthead's near-black `#111418`: header and item
  numbers in gold, item text in cream, at unchanged sizes — padding
  came from the white gutters (panel edges 24/660/742/878), not from
  the text. Top and bottom of the page are now both anchored by dark
  bars (masthead + ALSO block), like the winners.
- Everything else from v3 is unchanged: dark masthead bar with gold
  kicker + cream date, FRIDAY IN NUMBERS red label block, badge chips,
  red region tags, paper background, DATE CHECK footer (stays light).
- Visual check (full size, 300px thumbnail, 2x zoom crops of cards 4,
  9, 10, 13, the ALSO block and the map): every small card shows a
  complete border with nothing clipped, the map is light with all 13
  pins readable, the ALSO dark block's white text is fully legible
  with no overflow, masthead date/numbers/big headlines stay readable
  at 300px.

## What changed in v3 (palette only — no story, headline, number or source changed)
User feedback after seeing the top-3 winners' images (their contrast is
much stronger: one long dark top bar, dark bottom-right, popping font
colours):
- Masthead is now one full-width near-black bar `#111418`, with the
  kicker "THE WORLD IN ONE IMAGE" in gold, the date "Friday, 4 December
  2026" in large cream serif, the count line in light grey, and a 3px
  red rule under the bar.
- "FRIDAY IN NUMBERS" label is now a solid red block with white text;
  the 7 numbers stay dark ink, captions a darker grey.
- Every card's status badge is now a solid colour chip with white text
  at the right of the tag line (CONFIRMED green, OFFICIAL blue,
  REPORTED ochre, CLAIM red); the source line underneath keeps "Fri 4
  Dec · source" in grey.
- The "WHERE THE NEWS HAPPENED" map panel is now dark navy `#16283f`
  with tan land, light leader lines and red pins with white numbers —
  a dark block anchoring the bottom-right, like the winners.
- ALSO header is red with a dark rule under it; ALSO item numbers are
  red bold. Footer labels (DATE CHECK / EXCLUDED / ALL SOURCES) are
  red bold, and the legend's badge words carry their chip colours.
- Paper background, flat hand-drawn illustrations and all text
  positions are unchanged; small body text stays dark on light paper.
- Visual check (full size, 300px thumbnail, zoomed crops of the
  numbers strip, map and footer): dark bars solid and even, white text
  on dark fully legible, all 13 map pins readable, footer fits inside
  the frame, nothing clipped or overlapping.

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
2. **Re-upload the three changed files** (the repo currently holds the
   v2 files from commit 7827fee): `entry.png` (v7, md5
   613167b209f031bdb305ba1dcc009a61), `render.py` (v7), `brief.md`
   (this file, v7). `main.py`, `README.md` and `LICENSE` are unchanged
   from v2 and need no re-upload. (Note: the first attempt to upload
   entry.png/render.py failed 3× with `input_grant_size_mismatch` —
   the file grants broke; re-grant fresh versions and upload the v7
   files.)
3. Submit on make.fun (account @quiet-walrus-43-5998, Google
   lazy153580@gmail.com; payout wallet 4Sa8…wufQ already linked), attaching
   the coding-agent transcripts of the build sessions.
4. Submit **before Sunday 6 Dec 2026, 08:00 Beijing**. Last submission
   before the deadline counts.

## What is NOT done yet
- The v7 files (entry.png, render.py, brief.md) have not been uploaded
  to the repo yet — the repo currently holds the v2 files (commit
  7827fee, 2026-12-05 20:52). Re-upload the three v7 files (see step 2
  above) before submitting.
- Nothing has been submitted to make.fun.
- The next edition ("Sum up 5 December's world news") opens after this one
  closes and ends Monday 7 Dec 2026, 08:00 Beijing — a second shot with the
  same pipeline if this one misses.

# news-image-20261129 — Sunday 29 November 2026 World Frontpage

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/Chapo1245/news-image-20261129-chapo124574/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/Chapo1245/news-image-20261129-chapo124574/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

A front page of one day's news — Sunday 29 November 2026, in any
time zone. **25 date-checked stories across 7 regions**, led by
Spain's snap general election, with a UTC timeline, a 12-pin world
map and a date-check audit. Built for the
[make.fun bounty news-image-20261129](https://make.fun/bounty/news-image-20261129).

![Sunday 29 November 2026 world front page](entry.png)

## What's on the page

- **Hero:** SPAIN VOTES TODAY — snap election, 38.6m voters,
  350 seats, PP ~31.5% / PSOE ~29–30% / Vox ~18%; polls 09:00–20:00
  CET, exit polls 20:00, results briefing ~22:30 CET.
- **Stat strip:** M5.0 quake off Los Angeles · OPEC+ meets today
  (Brent $95.44) · Davis Cup final Italy v Spain · Chess World
  Championship Game 5, Sindarov–Gukesh 2–2.
- **Grid (13):** Netanyahu–Eisenkot unity talks · Qatar GP ·
  Camilla's first open letter · Gaza ceasefire violations ·
  Tbilisi protests · Sweden Democrats quit Tidö · Centre Party
  vote · Gripen jets for Ukraine · Sixers WBBL final · India–NZ
  Test Day 3 · Venezuela analysis · India VC · Portadown.
- **Also in brief (7)** · **World map, 12 pins** (every pin
  asserted on land before drawing) · **UTC timeline** 08:00–21:30 ·
  **Region chips** (sum asserted = 25) · **Date-check audit:**
  Kunar blast, Russia's 1,246 drones, Taiwan elections, Gaza MSF
  strike and the Macy's parade are all 28 Nov — not pictured.

## Entry

- `entry.png` — the 1024×1024 front page, rendered with PIL at
  build time (159,579 bytes).
- `main.py` — copy-program: copies `entry.png` to
  `$MAKEFUN_OUTPUT_DIR`. Stdlib only, no rendering at grade time,
  with empty-file and 1 MiB guards.

## How it was built

Research was done live on 29 Nov 2026 (~00:00–00:30 UTC) from
Reuters, BBC, AP, Guardian, Al Jazeera, Euronews, Wafa, Flashscore,
ChessDada, Autosport, Sveriges Radio, Deccan Chronicle, NY Post,
NewMedia Sydney and BW Businessworld. Every pictured story was
date-checked against its original outlet: an item counts if it
happened, or was first reported, on 29 Nov 2026 in any time zone.
The day was only ~30 minutes old in UTC at build time, so the
honest verifiable set is 25 stories — the entry ships 25 verified
stories rather than padding with 28-Nov cards (see `RESEARCH.md`
in the build notes for the full date-check list; Africa has no
verifiable 29-Nov item). Three hero variants were rendered and
self-graded on the kit rubric; the Spain lead won
(24.0/25 vs 23.0 and 22.0).

---

Made for make.fun — https://make.fun/bounty/news-image-20261129
Referral: wtacm6ft

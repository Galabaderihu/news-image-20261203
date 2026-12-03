# Thursday 3 December 2026: 47 audited stories, 14 regions, 24 fields, map key, UTC strip, date check — tanker mined in Hormuz, Kyiv mall hit kills 4, Nepal flood toll 5,366

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/Galabaderihu/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/Galabaderihu/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

Entry for the make.fun bounty **“Sum up 3 December's world news in one image”**
(`news-image-20261203`, $100 in USDC, 50 paid places, ends 5 Dec 2026 00:00 UTC).

## What the image shows

A one-page newspaper front page for Thursday 3 December 2026 — “The
Thursday Globe” — with 47 audited stories across 14 regions and 24
fields, 13 drawn scenes, a world map with a numbered key, a UTC
timeline and a date check:

- **Lead — Hormuz mine** — Iran's Guard Navy says an oil tanker
  exploded and caught fire after hitting a sea mine leaving the Strait
  of Hormuz by the southern route; the US blockade goes on. WTI $88.06.
- **Lead — Kyiv mall hit** — Russian strikes kill 25 across Ukraine;
  a shopping centre in Kyiv's Obolon district is hit and 4 are killed.
  The German embassy is damaged; Berlin summons Russia's ambassador.
- **Lead — Nepal flood toll** — Nepal declares 3,915 people missing
  since the August floods legally dead; the disaster toll rises to 5,366.
- **Elsewhere today** — Eisenkot back on track to form Israel's
  government; the Senate passes the Epstein Files Transparency Act II;
  Nvidia's Huang faces the Senate on chips reaching China; Bitcoin falls
  ~10% to a two-year low; the Supreme Court splits over AR-15 bans;
  Denmark and France sign a nuclear-deterrence declaration; Norway ousts
  its Nobel Peace Prize chair; Ukraine hits the Taneco refinery in
  Tatarstan; the US cuts a Pakistani lender off from dollar access;
  Houthi debris injures 4 in Riyadh; 224 dead as a migrant boat sinks
  off Mauritania; November is the first month ever above 2C (2.05C over
  pre-industrial); Gambia votes with marbles; India votes to expand
  Parliament to 850 seats; Kim ends his first state visit to China;
  Canada's export-permit system goes offline after an AI cyberattack;
  Google launches Gemini 4 Live; Snowflake jumps 10% while Salesforce
  slides 11%; Spain beat Argentina 1-0 in the biggest-ever World Cup final.

News checked on 3 Dec 2026 against that day's reporting (Reuters, AP,
BBC, Al Jazeera, CNBC, WSJ). Every story was first reported on
3 December 2026; the date check on the page says so.

## How it is built

`draw-news-20261203.py` draws the page with Pillow (deterministic: no
network, no clock, no randomness) and writes `asset.png` (1024×1024,
under 1 MiB). `main.py` verifies the PNG chunk by chunk — signature,
IHDR size, 8-bit RGB colour type, every chunk CRC, and the closing
IEND — and copies the exact bytes to `/output/entry.png`.

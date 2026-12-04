# news-image-20261204 — round 3 (rebuild)

Illustrated world front page for **Friday 4 December 2026**: 26 stories,
every one dated Friday. Entry for the make.fun competition
`news-image-20261204` ("Sum up 4 December's world news in one image", $100).

## What changed vs round 2 (rank 1032, judge 971426)

Round 2's ten concrete weaknesses (from the top-10 deep research) are all
fixed here:

1. **Numbers strip added** — 6 big stats (13 killed Kyiv · 13:30 UTC US jobs ·
   6.00% India repo · 40–41°C Sydney · 5–3 Sindarov · $265BN TSMC).
2. **All 10 small cards now have their own drawn scene** (round 2 had none).
3. **Five missing stories added**: US jobs report, Hormuz mine claim, Italy
   general strike, Sydney heat, RBI rate hike.
4. **26 stories, not 36** — 13 featured + 13 in brief.
5. **WHY IT MATTERS on every hero.**
6. **Map is a thin strip with numbered pins only** — no overlapping city labels.
7. **Masthead hierarchy fixed**: kicker "THE WORLD IN ONE DAY" on top, giant
   date below it.
8. **Hero 3 is now the US jobs report** (TODAY, 13:30 UTC); TSMC drops to
   featured #13.
9. **Submit title carries headlines** (see below).
10. **Mauritania framing kept** ("More than 200 feared dead", REPORTED) — it
    was already right in round 2.

## Layout (top → bottom)

Kicker + "26 STORIES · 6 CONTINENTS · TIMES UTC" → giant date on a navy band
→ headline strip → numbers strip (6 stats) → 3 hero cards with concrete
drawn scenes + WHY IT MATTERS + status badge → 10 small cards, each with its
own scene → world map with pins 1–13 only → ALSO (13 more, 2 columns) →
DATE CHECK footer ("NOT 4 DECEMBER, LEFT OUT: …") + badge legend.

## Build

```sh
python3 paint.py        # renders entry.png, 1024x1024 RGB, deterministic
```

Two runs produce byte-identical `entry.png` (sha256 verified).
`main.ts` is a courier: it copies `entry.png` whole into
`$MAKEFUN_OUTPUT_DIR`.

## Data

`stories.json` holds all 26 stories, the numbers strip, headline strip,
pin coordinates and the DATE CHECK list. Sources: Reuters, AP, BLS, RBI,
FIDE, Al Jazeera, Philstar, BoM, ABC, WSJ, BBC, PINA, Monitor, Colombia
News, KCNA, AFP, Newsquawk, Transport Ministry / ENAC, Chess.com.

## Submit title

"Friday 4 December 2026: 26 stories, every one dated Friday — Kyiv mourns
13, Kim home at dawn, US jobs due 13:30 UTC"

## License

MIT — see `LICENSE`.

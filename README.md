# The World in Numbers — 25 November 2026

[![news-image-20261125](https://make.fun/badge/news-image-20261125.svg)](https://make.fun/bounty/news-image-20261125)
[![rank](https://make.fun/badge/news-image-20261125/akbare12/news-25-b122-numbers/rank.svg)](https://make.fun/bounty/news-image-20261125)
[![reward](https://make.fun/badge/news-image-20261125/akbare12/news-25-b122-numbers/reward.svg)](https://make.fun/bounty/news-image-20261125)

One page, 1024×1024, summing up Wednesday 25 November 2026 in numbers:
**50 stories** — 3 heroes, 10 cards, 37 more in ALSO. Every story on the
page is dated 25 November 2026; nothing comes from another day.

## The angle: NUMBERS

A number strip leads the page — a 20% tariff on China, Kospi −6.16%,
76 hostages freed in Cartagena, 31 killed in the Cairo tanker fire,
9,500 lbs of explosive seized in Iowa, $740M of Australian aid to the
Solomon Islands — and every hero and card carries its own big-number badge.

## The three heroes

1. **Trump hits 14 partners with new tariffs** — China 20%, EU 15%,
   Vietnam 20%. The widest US trade salvo this year.
2. **Kospi crashes 6.16%** — Samsung −9.9%, SK Hynix −11.1% as AI
   spending fears spread; circuit breaker trips, foreigners sell
   KRW 1.95tn.
3. **First foreign astronaut boards Tiangong** — Pakistan's Muhammad
   Zeeshan Ali, 40, docks with Shenzhou-24, stays 5–10 days, and
   returns on Shenzhou-23.

Each hero carries a one-line WHY IT MATTERS. The Bogor gold mine
(9 dead, 17 trapped at 100 m) is one of the ten cards.

## How to read it

- **DATE CHECK** — the date is verified twice: the masthead date and a
  left-out list of lookalike stories from other days (Huawei verdict
  24 Nov, PIF Tower strike 24 Nov, Sudan strikes 24 Nov, Nvidia CEO
  reinstated 23 Nov). Stories from other days are left out on purpose.
  The Hamas security chief killed on 25 November is Abuelouf — the
  Shati strike is card 4 on the page.
- **HOW SURE** — every story is marked C (confirmed), R (reported) or
  CL (claim, one source only).
- **World map** — 13 numbered places that made the news.
- **Number strip** — the day's key figures in one line.

## Verified

- `python3 gen.py` renders `entry.png` (1024×1024, under 1 MiB) with
  0 headlines or decks overflowing their boxes (checked programmatically).
- `main.py` was simulated grader-style: fresh venv without Pillow, a
  different working directory, an empty output dir, and a read-only
  copy of the repo — exit 0, output hash identical to `entry.png`.

## How it is built

- `gen.py` (Pillow, build time only) renders `entry.png` from the data
  in this repo. Run `python3 gen.py`.
- `main.py` (Python standard library only) copies `entry.png` to
  `$MAKEFUN_OUTPUT_DIR/entry.png`. The grader runs `main.py` in a
  stdlib-only environment.
- Sources: Reuters, AP, BBC, CNN, Xinhua, Korea Exchange, pm.gov.au.
  All 50 events are from 25 November 2026.

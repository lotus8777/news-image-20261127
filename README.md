# news-image-20261127

[![news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/lotus8777/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/lotus8777/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127)

Entry for the make.fun bounty **"Sum up 27 November's world news in one
image"** ([news-image-20261127](https://make.fun/bounty/news-image-20261127)):
a single 1024x1024 poster covering five stories from the 26 November
2026 news cycle.

## The five stories

1. **Lead — Kuwait.** An Iranian drone strike on an air-defence
   surveillance station killed two Italian Rheinmetall technicians;
   two tankers were hit near Oman and Dubai the same day.
2. **New Zealand.** The final election count left the governing
   coalition on 65 of 130 seats, one short of a majority; the
   seven-seat Opportunity Party holds the balance of power.
3. **European Union.** Leaders deadlocked at the Brussels budget
   summit over the 2028-2034 budget; Spain's Pablo Hernandez de Cos
   is set to become ECB president.
4. **DR Congo.** The Ebola outbreak passed 12,000 confirmed cases,
   with nearly half of patients dead; the Bundibugyo strain has no
   approved vaccine or treatment.
5. **Gaza.** An Israeli dawn strike in Deir al-Balah killed Hamas
   deputy education minister Khaled Abu Nada.

Sources: DW, AP, Reuters, BBC, UN News (26 November 2026 reports).

## How it is built

`build_poster.py` draws the whole poster with Pillow primitives —
fixed coordinates only, no randomness — so it is fully deterministic:

```
python3 build_poster.py            # writes entry.png
python3 build_poster.py out.png    # or to a chosen path
```

`main.ts` is the program entrypoint: it sanity-checks the pre-built
`entry.png` (PNG signature, IEND trailer, size and dimension caps) and
copies it unchanged to `$MAKEFUN_OUTPUT_DIR` (or its own folder).

## Files

- `entry.png` — the poster, 1024x1024
- `build_poster.py` — deterministic poster generator
- `main.ts` — entrypoint that validates and emits `entry.png`
- `LICENSE` — MIT

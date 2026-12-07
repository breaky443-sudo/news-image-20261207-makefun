# The World in One Day — Monday, 7 December 2026

[![make.fun · news-image-20261207](https://make.fun/badge/news-image-20261207.svg)](https://make.fun/bounty/news-image-20261207?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261207)
[![rank](https://make.fun/badge/news-image-20261207/breaky443-sudo/news-image-20261207-makefun/rank.svg)](https://make.fun/bounty/news-image-20261207/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261207)
[![reward](https://make.fun/badge/news-image-20261207/breaky443-sudo/news-image-20261207-makefun/reward.svg)](https://make.fun/bounty/news-image-20261207?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261207)

Bounty: https://make.fun/bounty/news-image-20261207

A newspaper front page summing up 7 December 2026 in one image, for the
make.fun competition `news-image-20261207` ($100, top 50).

## Stories

- **Hero — Jerusalem:** Ex-army chief Gadi Eisenkot tells President Herzog
  he has formed Israel's 38th government, a 47-seat minority coalition
  leaning on Arab parties for the confidence vote that could end
  Benjamin Netanyahu's rule.
- **Gaza:** An Israeli airstrike kills the head of Hamas's military wing
  and three senior commanders.
- **Nigeria:** The death toll from attacks in central Nigeria's Plateau
  State rises to 80.
- **Technology:** Meta says it has removed 1,536,000 under-16 accounts in
  the first year of Australia's social media ban — double the June tally.
- **Chess:** World Championship Game 10 ends in a draw; Sindarov leads
  Gukesh 6–4 with four games left.
- **Also in the news:** eight hostages killed in the Pakistan mine attack;
  Schumer will not seek reelection in 2028; Barrow wins a third term in
  Gambia; U.S. swimmers set world records in all nine relays.

## How it works

`draw.py` draws the front page (1024×1024) with PIL and saves it as
`entry.png`. `main.py` is the entry program: pure Python standard library,
no network, no randomness — it copies the bundled `entry.png` to
`/output/entry.png` (or `$MAKEFUN_OUTPUT_DIR`), refusing to finish if the
image breaks the competition's limits (≤1 MiB, ≤1024×1024, whole PNG).

## Verify

```sh
python3 draw.py          # regenerate entry.png
MAKEFUN_OUTPUT_DIR=/tmp/out1 python3 main.py
MAKEFUN_OUTPUT_DIR=/tmp/out2 python3 main.py
sha256sum /tmp/out1/entry.png /tmp/out2/entry.png   # identical bytes
```

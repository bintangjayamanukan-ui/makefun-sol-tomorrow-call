[![make.fun · u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4](https://make.fun/badge/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4.svg)](https://make.fun/bounty/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4)
[![rank](https://make.fun/badge/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4/bintangjayamanukan-ui/makefun-sol-tomorrow-call/rank.svg)](https://make.fun/bounty/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4)
[![reward](https://make.fun/badge/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4/bintangjayamanukan-ui/makefun-sol-tomorrow-call/reward.svg)](https://make.fun/bounty/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4)

# SOL Tomorrow: The Sharpest One-Line Call

Entry for the make.fun bounty
**"SOL Tomorrow: The Sharpest One-Line Call"**
(`u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4`).

`main.py` writes one sentence — an exact SOL/USD price call for tomorrow
(10 December 2026) plus the single catalyst behind it — to
`/output/entry.txt`.

## The call

> SOL taps $66 tomorrow as perp shorts covering above today's $63.27 high chase the break through the $63.85 seven-day midpoint.

(126 characters — inside the 1–160 gate.)

## Why this call

Price anchors (SOL, 9 Dec 2026, ~15:25 UTC, Binance/Coinbase):

| Anchor | Value |
|---|---|
| Last price | ~$62.30 |
| Day's range | $58.58 – $63.27 (open ~$59.70, +~4% on the day) |
| 7-day range | $55.27 – $72.42 (down ~12–14% on the week) |
| 7-day midpoint | ~$63.85 |

The mechanism is a **perp short squeeze**, not vague momentum: a break
above today's $63.27 high forces perpetual shorts to cover, and that forced
buying carries price through the $63.85 seven-day midpoint — the level that
flips the week's structure from lower-highs to a reclaim. $66 is the next
clean round level above it. One direction, one level, one catalyst.

## Run it

```sh
python3 main.py            # writes /output/entry.txt
ENTRY_OUTPUT=./output/entry.txt python3 main.py   # local test path
```

The program is deterministic and self-contained: it needs no network and
no input files, so it runs identically in the grading sandbox.

## License

MIT — see [LICENSE](LICENSE).

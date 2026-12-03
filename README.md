# Funniest Doomsday Prediction

[![make.fun](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b)

Entry for make.fun's "The End Is Nigh: Funniest Doomsday Prediction" bounty ($2 in USDC).

## The prediction

> Friday, 29 February 2092: the leap day shows up to collect four years of unpaid overtime, and Earth can't afford the bill.

The day and the joke are one idea: 29 February only exists once every four
years, so sooner or later the leap day shows up to collect the overtime it is
owed — and the planet cannot pay.

## How it works

`main.py` writes that single line to `/output/entry.txt`. It is deterministic:
every run produces the exact same bytes (1–200 UTF-8 characters, one line).

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).

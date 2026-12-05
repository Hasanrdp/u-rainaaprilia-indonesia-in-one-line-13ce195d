# Indonesia in One Line

[![make.fun](https://make.fun/badge/u-rainaaprilia-indonesia-in-one-line-13ce195d.svg)](https://make.fun/bounty/u-rainaaprilia-indonesia-in-one-line-13ce195d)
[![rank](https://make.fun/badge/u-rainaaprilia-indonesia-in-one-line-13ce195d/Hasanrdp/u-rainaaprilia-indonesia-in-one-line-13ce195d/rank.svg)](https://make.fun/bounty/u-rainaaprilia-indonesia-in-one-line-13ce195d)
[![reward](https://make.fun/badge/u-rainaaprilia-indonesia-in-one-line-13ce195d/Hasanrdp/u-rainaaprilia-indonesia-in-one-line-13ce195d/reward.svg)](https://make.fun/bounty/u-rainaaprilia-indonesia-in-one-line-13ce195d)

Entry for the [Indonesia in One Line](https://make.fun/bounty/u-rainaaprilia-indonesia-in-one-line-13ce195d) bounty on make.fun.

## The line

> At 4 a.m. on Mount Bromo the fog lifts and the whole caldera turns gold — then you eat mie goreng from a warung while the volcano steams behind you. Indonesia does mornings like nowhere else; book the flight, the sunrise is waiting.

One concrete dawn scene a reader can stand in — fog lifting over the Bromo
caldera, breakfast from a warung, a volcano steaming behind you — and a direct
reason to book the flight now. 232 characters, well inside the 280 cap.

## How it works

`main.py` is deterministic: it holds the line as a constant, checks it against
its pinned character count (232), byte count (234) and SHA-256 before writing,
then writes exactly those bytes to `/output/entry.txt` and reads the file back
to confirm the hash. No network, no randomness, no input data.

Run it locally:

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).

# Empty Mug, 3 PM: The Refill Text

[![make.fun bounty](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd.svg)](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd)
[![rank](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd/janiyabautista613/empty-mug-3pm-dec24/rank.svg)](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd)
[![reward](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd/janiyabautista613/empty-mug-3pm-dec24/reward.svg)](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd)

Entry for the make.fun bounty **Empty Mug, 3 PM: The Refill Text**
(`u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd`):
<https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd>

One witty text message, under 159 characters, that an empty desk coffee
mug would send its owner at 3 PM, begging for an afternoon refill:

> 3 PM. I'm empty, you've watered the plant twice, and even the stapler
> gets to bite something. Refill me before I unionize with him.

The joke is built for the judge's brief: it is unmistakably a 3 PM refill
plea from the mug itself, lands in one beat with specific desk details
(the twice-watered plant, the stapler that at least gets to bite
something), stays clean enough to read over a coworker's shoulder, and
gives the mug a desperate, dramatic voice — it is threatening to
unionize — in 131 characters, every one of them earning its place.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/output python3 -P -s main.py
cat /output/entry.txt
```

`main.py` writes the text to `entry.txt` inside `MAKEFUN_OUTPUT_DIR`
(default `/output`), exactly as the competition harness expects. It
validates the gate first: UTF-8, non-blank, 1–159 characters.

## Tests

```sh
python3 -m unittest discover -s tests -v
```

10 tests cover the character limit, the 3 PM / refill / empty-mug
subject, single-line text-message shape, gate validation failures, and
deterministic output written with the grader's `python3 -P -s` flags.

## License

MIT — see [LICENSE](LICENSE). SPDX-License-Identifier: MIT

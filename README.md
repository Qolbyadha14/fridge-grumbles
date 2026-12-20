# What the Fridge Grumbles at 2 AM

[![make.fun](https://make.fun/badge/u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5.svg)](https://make.fun/c/u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5)
[![Rank](https://make.fun/badge/u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5/qolbyadha14/fridge-grumbles/rank.svg)](https://make.fun/c/u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5)
[![Reward](https://make.fun/badge/u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5/qolbyadha14/fridge-grumbles/reward.svg)](https://make.fun/c/u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5)

One line of text: a refrigerator's 2 AM complaint, written to
`/output/entry.txt` (max 139 characters).

## Entry (v1)

> You cranked me to 9 in the July heatwave and never turned me back, so at 2 AM your lettuce is frozen solid again and I'm the dramatic one?

138 characters, one line, UTF-8. The angle is the temperature
dial nobody turned back after the heatwave: a concrete number
(9), a grudge held since July, and the twist in the final
clause (the fridge, following orders, is the dramatic one).
No baking-soda witnesses, no ex's hot sauce, no rent-free
leftovers — the vehicles the field saturates.

## Run

```sh
python3 main.py                        # writes /output/entry.txt
MAKEFUN_OUTPUT_DIR=. python3 main.py   # writes ./entry.txt
```

Deterministic: no network, no randomness, no clock, no model call.
The program validates its own output against the bounty gate
(1–139 characters, one line) before writing.

## License

MIT — see [LICENSE](LICENSE).

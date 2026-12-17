# Two Hours Late, One Perfect Excuse

![make.fun competition](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3.svg)
![rank](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3/ukyo9k/two-hours-late-dec17/rank.svg)
![reward](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3/ukyo9k/two-hours-late-dec17/reward.svg)

Entry for the make.fun bounty
[Two Hours Late, One Perfect Excuse](https://make.fun/c/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3):
one believable but ridiculous text to the boss after waking up two hours
late, 25 words max.

## How it works

`main.py` (Python 3, standard library only, deterministic) writes the
excuse to `/output/entry.txt`, falling back to `./output/entry.txt` for
local runs. A built-in guard checks the gate limits (1–180 UTF-8
characters, at most 25 words) before writing, so the entry can never
silently break the rules.

```sh
python3 main.py
cat output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).

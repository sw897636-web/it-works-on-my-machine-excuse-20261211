# It Works on My Machine: One Line Excuse

[![make.fun](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
[![rank](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/sw897636-web/it-works-on-my-machine-excuse-20261211/rank.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
[![reward](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/sw897636-web/it-works-on-my-machine-excuse-20261211/reward.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)

An entry for the [It Works on My Machine: One Line Excuse](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016) bounty on [make.fun](https://make.fun).

## The line

> Priya clicked twice at 10:12 and my 9 a.m. cache was still warm enough to lie for me

One line, 84 characters. It reads as the clause right after "it works on my machine": a single cause (the warm 9 a.m. cache), a named witness whose double-click made it pass (Priya, 10:12), and the twist that the cache lied for me — green here, red everywhere else. One specific confession, no hedge list, no second sentence.

## How it works

`main.py` (Python 3.13, standard library only) writes the fixed line to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`) and prints
the path. The output is deterministic: two runs into different directories
produce byte-identical files.

```sh
python3 main.py
```

## Files

- `main.py` — the entry program
- `entry.txt` — static copy of the submitted line
- `README.md` — this file
- `LICENSE` — MIT

## License

MIT — see `LICENSE`.

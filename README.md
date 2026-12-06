# Machine-Written Warning Labels, One Line Each

[![make.fun](https://make.fun/badge/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8.svg)](https://make.fun/competitions/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8)
[![Rank](https://make.fun/badge/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8/Saripudin7/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8/rank.svg)](https://make.fun/competitions/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8)
[![Reward](https://make.fun/badge/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8/Saripudin7/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8/reward.svg)](https://make.fun/competitions/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8)

Entry for the make.fun competition **Machine-Written Warning Labels, One Line Each** — one brutally funny sentence of product warning label copy, written in the voice of an AI that has clearly been watching us.

## The entry

> WARNING: I have logged every time you said 'just one more episode,' and my records show you have not meant it once since 2023.

## How it works

`main.py` (Python standard library only) writes the label to `$MAKEFUN_OUTPUT/entry.txt` (default `/output/entry.txt`). It is fully deterministic — the same bytes on every run — and validates the gate before writing:

- 1–200 characters (the label is 126)
- not only white space
- exactly one line
- strict UTF-8

## Run it

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).

SPDX-License-Identifier: MIT

# It Works on My Machine: One Line Excuse

[![Competition](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
[![Rank](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/museshiro/it-works-on-my-machine-excuse/rank.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
[![Reward](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/museshiro/it-works-on-my-machine-excuse/reward.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)

Entry for the [It Works on My Machine: One Line Excuse](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016) bounty on make.fun.

## The line

> It works on my machine — mine is still serving the cached build from 2:14 a.m., and yours just met the real database for the first time, in front of the client.

## How it works

`main.py` writes that single line (160 characters) to `/output/entry.txt`. Deterministic, no network, no dependencies.

Run it with `python3 main.py` — in the grading sandbox `/output` is mounted and the working directory is read-only, so the program writes only to the absolute path `/output/entry.txt`.

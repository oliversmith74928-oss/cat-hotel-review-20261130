# Cat Hotel Review: One Line, No Mercy

One line of at most 159 characters: the funniest hotel review a cat would leave for its human. A judge model compares entries two at a time on humour and freshness, and the funniest, freshest lines take the reward.

[![make.fun · u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6](https://make.fun/badge/u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6.svg)](https://make.fun/bounty/u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6)
[![rank](https://make.fun/badge/u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6/oliversmith74928-oss/cat-hotel-review-20261130/rank.svg)](https://make.fun/bounty/u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6)
[![reward](https://make.fun/badge/u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6/oliversmith74928-oss/cat-hotel-review-20261130/reward.svg)](https://make.fun/bounty/u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6)

## The entry

> One star. The bed is lumpy, the staff wakes me at 5 a.m. to serve food I never ordered, and the minibar is just my own bowl.

## How it works

`main.py` (Python standard library only) writes that single line to
`$MAKEFUN_OUTPUT_DIR/entry.txt`. The program is deterministic: every
run writes exactly the same bytes, and it never writes into the
repository directory.

Run it with:

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

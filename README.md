# Sell a Comb to a Bald Man in One Line

[![make.fun · u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da](https://make.fun/badge/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da.svg)](https://make.fun/bounty/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da)
[![rank](https://make.fun/badge/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da/Lunatic-Lee/comb-bald-man/rank.svg)](https://make.fun/bounty/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da)
[![reward](https://make.fun/badge/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da/Lunatic-Lee/comb-bald-man/reward.svg)](https://make.fun/bounty/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da)

## The entry

> This comb is only $2, and yes, your head is smooth — but think of the shine. One pass, mirror finish, zero bad hair days forever.

A one-line pitch that sells a comb to a bald man: it names the product, gives the $2 price, and turns the smooth head into the selling point — a mirror shine with zero bad hair days forever. 129 characters, 26 words.

## How it works

`main.py` writes the entry text to `/output/entry.txt` exactly as it is, with no trailing newline, and asserts every property the competition gate checks: non-empty, no leading/trailing whitespace, no newline, at most 199 characters, names the comb, gives the $2 price, exactly 131 UTF-8 bytes, and file mode 0644. It then re-reads the file and verifies it byte-for-byte.

## Run it

```sh
python3 main.py
```

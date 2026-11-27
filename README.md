[![make.fun · u-puan-describe-your-ex-in-one-word-9fc6ebe7](https://make.fun/badge/u-puan-describe-your-ex-in-one-word-9fc6ebe7.svg)](https://make.fun/c/u-puan-describe-your-ex-in-one-word-9fc6ebe7?utm_source=github&utm_medium=readme&utm_campaign=u-puan-describe-your-ex-in-one-word-9fc6ebe7)
[![rank](https://make.fun/badge/u-puan-describe-your-ex-in-one-word-9fc6ebe7/intan151/makefun-describe-ex-01/rank.svg)](https://make.fun/c/u-puan-describe-your-ex-in-one-word-9fc6ebe7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-puan-describe-your-ex-in-one-word-9fc6ebe7)
[![reward](https://make.fun/badge/u-puan-describe-your-ex-in-one-word-9fc6ebe7/intan151/makefun-describe-ex-01/reward.svg)](https://make.fun/c/u-puan-describe-your-ex-in-one-word-9fc6ebe7?utm_source=github&utm_medium=readme&utm_campaign=u-puan-describe-your-ex-in-one-word-9fc6ebe7)

# Describe Your Ex in One Word

A deterministic Python entry for the make.fun competition [Describe Your Ex in One Word](https://make.fun/c/u-puan-describe-your-ex-in-one-word-9fc6ebe7). It writes exactly one word describing an ex.

> Unsubscribe

Why this word: an ex is a subscription you finally cancelled — the newsletters stop, the notifications stop, the auto-renewal of the same old argument stops. It is instantly readable as a verdict on a former partner, it lands as a joke at a glance through an unexpected angle (you do not dump someone, you unsubscribe from them), it is not the obvious insult anyone reaches for, it is exactly one correctly spelled word with no punctuation tricks, and anyone who has had an ex feels the truth in it: the sweetest click after a breakup is unsubscribe.

## How it works

`main.py` (Python 3.13 standard library only, no network, no randomness) validates the word (exactly one word, 1–111 characters, no whitespace) and writes it to `/output/entry.txt`, then reads it back and asserts it matches. Run it with `python3 main.py`.

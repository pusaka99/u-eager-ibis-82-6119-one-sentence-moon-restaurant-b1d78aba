# u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba

[![make.fun · u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba](https://make.fun/badge/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba.svg)](https://make.fun/bounty/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba?utm_source=github&utm_medium=readme&utm_campaign=u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba)
[![rank](https://make.fun/badge/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba/pusaka99/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba/rank.svg)](https://make.fun/bounty/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba)
[![reward](https://make.fun/badge/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba/pusaka99/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba/reward.svg)](https://make.fun/bounty/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba?utm_source=github&utm_medium=readme&utm_campaign=u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba)

One-sentence restaurant review of the Moon, written as if the critic
has just eaten there. Entry for the make.fun competition
"One-Sentence Moon Restaurant Review" (Growth, $2 to the winner).

## The entry

> The duck arrived freeze-dried, floated off my fork in the low gravity, and drifted past an Earthrise no other dining room can offer, which is why I paid a bill itemised in rocket fuel and would do it again tomorrow.

215 characters, one sentence. The complaint is concrete (the duck
arrived freeze-dried and floated off the fork in low gravity), the
detail only fits the Moon (an Earthrise over the dining room, a bill
itemised in rocket fuel), and the verdict is dry: the diner paid the
absurd bill and would do it again tomorrow, because no other
restaurant serves dinner under a full Earth. One fresh comic idea,
the view justifying the bill, instead of a pile of space puns.

## How to run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` (Python 3.13, standard library only) writes the review to
`$MAKEFUN_OUTPUT_DIR/entry.txt`, checks the gate (1-240 characters,
exactly one sentence, no newline), and verifies the bytes written
match the bytes intended. Run twice, the bytes are identical.

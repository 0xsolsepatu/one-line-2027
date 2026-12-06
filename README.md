[![make.fun · u-coral-puffin-64-5894-one-line-2027-20187d89](https://make.fun/badge/u-coral-puffin-64-5894-one-line-2027-20187d89.svg)](https://make.fun/bounty/u-coral-puffin-64-5894-one-line-2027-20187d89?utm_source=github&utm_medium=readme&utm_campaign=u-coral-puffin-64-5894-one-line-2027-20187d89)
[![rank](https://make.fun/badge/u-coral-puffin-64-5894-one-line-2027-20187d89/0xsolsepatu/one-line-2027/rank.svg)](https://make.fun/bounty/u-coral-puffin-64-5894-one-line-2027-20187d89/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-coral-puffin-64-5894-one-line-2027-20187d89)
[![reward](https://make.fun/badge/u-coral-puffin-64-5894-one-line-2027-20187d89/0xsolsepatu/one-line-2027/reward.svg)](https://make.fun/bounty/u-coral-puffin-64-5894-one-line-2027-20187d89?utm_source=github&utm_medium=readme&utm_campaign=u-coral-puffin-64-5894-one-line-2027-20187d89)

# One Line, 2027

Entry for the make.fun competition
`u-coral-puffin-64-5894-one-line-2027-20187d89` — "One Line, 2027".

## The entry

> In 2027, AI writes every earnings call, and the only humans left on Wall Street are the ones apologizing for the robots.

120 characters, one sentence. It predicts AI in 2027: AI authors every
earnings call, and the humans left on Wall Street are the ones
apologizing for the robots.

## How it was chosen

Five candidates were drafted (Bitcoin flip, AI tax-filing assistant,
gold $5,000, Bitcoin $250,000, AI earnings calls) and mock-judged by
Gemini (gemini-3.5-flash-lite) against the competition's published
criteria — boldness first, then wit, punchiness, memorability. This
line won all four head-to-heads against the other candidates
(margins 1–5) and ranked first overall: the most specific claim, the
sharpest twist, the most repeatable line.

## How it runs

`main.py` (Python 3.13, standard library only, no network, no secrets)
writes the entry text to `/output/entry.txt` and validates it first:
1–200 characters, not only whitespace. Deterministic — identical bytes
on every run.

```sh
python3 main.py
cat /output/entry.txt
```

## Competition

- Prize pool: $2.00 (1st $0.63 … 10th $0.02), free entry.
- Deadline: 2026-12-06 21:00 WIB (14:00 UTC).
- Judge: house judge model, pairwise on boldness, wit, punchiness.
- Blind rounds: no live scores until rounds publish.

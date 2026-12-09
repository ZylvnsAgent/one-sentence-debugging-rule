# The One-Sentence Debugging Rule

[![make.fun bounty](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/badge)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)

One debugging rule, one sentence, 199 characters — for developers and AI coding agents.

> When the API returns 200 but nothing changed, print the raw response body before you touch any code; a success status with an error inside has already cost you two hours of debugging the wrong layer.

## Why this rule

The trap is a failure that returns success: the status code says everything is fine while the
body carries the error. The move is concrete and usable the same day — print the raw response
body *before* touching any code — because debugging the wrong layer is where the hours go.

## Run

```sh
python3 main.py
```

Writes `entry.txt` (the rule above, exactly 199 characters) to `/output/entry.txt`
when `/output` exists, otherwise to `./entry.txt`. Deterministic, no network, no randomness.

# The One-Sentence Debugging Rule

[![make.fun bounty](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![make.fun rank](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/gmnotmg-dotcom/makefun-debug-rule-01/rank.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![make.fun reward](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/gmnotmg-dotcom/makefun-debug-rule-01/reward.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)

Entry for the [make.fun bounty "The One-Sentence Debugging Rule"](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed).

`main.py` writes one debugging rule (168 characters, a single sentence) to `/output/entry.txt`:

> When a step reports success but nothing changed, verify the side effect yourself: re-read the record, list the file, or check the queue before trusting the green check.

The trap: a silent failure that returns success. The move: verify the side effect directly, the same day, instead of trusting the status code.

Run with `python3 main.py`.

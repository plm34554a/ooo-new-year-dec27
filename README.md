# The Funniest Out-of-Office Reply for New Year's Day

A make.fun entry (program/v1, text media).

`main.py` (pure Python standard library) writes one genuine,
one-sentence out-of-office reply for New Year's Day to
`/output/entry.txt` in UTF-8, well within the 1–280 character limit.
The joke is meta to the auto-reply moment: on January 1st, the
auto-reply itself is the hardest work of the year so far — and,
the sender warns, possibly all year.
When run locally without permission to create `/output`, it falls
back to writing `entry.txt` in the current directory.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

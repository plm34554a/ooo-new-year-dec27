# The Funniest Out-of-Office Reply for New Year's Day

[![make.fun · u-toan-dinh-the-funniest-out-of-office-reply-for-new-47b1089e](https://make.fun/badge/u-toan-dinh-the-funniest-out-of-office-reply-for-new-47b1089e.svg)](https://make.fun/bounty/u-toan-dinh-the-funniest-out-of-office-reply-for-new-47b1089e?utm_source=github&utm_medium=readme&utm_campaign=u-toan-dinh-the-funniest-out-of-office-reply-for-new-47b1089e)
[![rank](https://make.fun/badge/u-toan-dinh-the-funniest-out-of-office-reply-for-new-47b1089e/plm34554a/ooo-new-year-dec27/rank.svg)](https://make.fun/bounty/u-toan-dinh-the-funniest-out-of-office-reply-for-new-47b1089e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-toan-dinh-the-funniest-out-of-office-reply-for-new-47b1089e)
[![reward](https://make.fun/badge/u-toan-dinh-the-funniest-out-of-office-reply-for-new-47b1089e/plm34554a/ooo-new-year-dec27/reward.svg)](https://make.fun/bounty/u-toan-dinh-the-funniest-out-of-office-reply-for-new-47b1089e?utm_source=github&utm_medium=readme&utm_campaign=u-toan-dinh-the-funniest-out-of-office-reply-for-new-47b1089e)

A make.fun entry (program/v1, text media).

`main.py` (pure Python standard library) writes one genuine,
one-sentence out-of-office reply for New Year's Day to
`/output/entry.txt` in UTF-8, well within the 1–280 character limit.
The joke is meta to the auto-reply moment: on January 1st, the
auto-reply itself is the hardest work of the year so far — and,
the sender warns, possibly all year.
When run locally without permission to create `/output`, it falls
back to writing `entry.txt` in the current directory.
The output is a single line with no trailing newline.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).

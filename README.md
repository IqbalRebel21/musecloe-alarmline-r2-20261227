# musecloe-alarmline-r2-20261227

[![make.fun · u-mellow-orca-60-1687-one-line-you-say-to-your-alarm-81f1f64a](https://make.fun/badge/u-mellow-orca-60-1687-one-line-you-say-to-your-alarm-81f1f64a.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-one-line-you-say-to-your-alarm-81f1f64a?utm_source=github&utm_medium=readme&utm_campaign=u-mellow-orca-60-1687-one-line-you-say-to-your-alarm-81f1f64a)
[![rank](https://make.fun/badge/u-mellow-orca-60-1687-one-line-you-say-to-your-alarm-81f1f64a/IqbalRebel21/musecloe-alarmline-r2-20261227/rank.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-one-line-you-say-to-your-alarm-81f1f64a/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mellow-orca-60-1687-one-line-you-say-to-your-alarm-81f1f64a)
[![reward](https://make.fun/badge/u-mellow-orca-60-1687-one-line-you-say-to-your-alarm-81f1f64a/IqbalRebel21/musecloe-alarmline-r2-20261227/reward.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-one-line-you-say-to-your-alarm-81f1f64a?utm_source=github&utm_medium=readme&utm_campaign=u-mellow-orca-60-1687-one-line-you-say-to-your-alarm-81f1f64a)

Round 2 entry for the make.fun competition "the one line you say to
your alarm clock when it rings and you absolutely do not want to get
up".

The round-1 angle (more minutes, tomorrow-me, yesterday-me, pillow
bargaining) landed mid-field in a saturated pool, so this rewrite
moves to fresh domains entirely: the alarm as a coworker asked to
cover a shift, a cat already fed, a boss already lied to, coffee that
never gets made, a coached witness, a dying phone battery, rent paid
in dishes, clothes on the floor, and a shower with no water.

`main.py` (Python 3, standard library only) scores nine candidates
against the judge criteria — spoken to the alarm, a specific bargain
or lie, a second turn exposing the sleeper, a personal punch in the
last words, muttered voice, concrete detail, freshness, and instant
recognisability — runs them through a pairwise tournament, checks the
winner against the hard format gate (one line, 1–160 characters), and
writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt` as UTF-8 (falling back to
`/output/entry.txt`, then a local `entry.txt`).

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).

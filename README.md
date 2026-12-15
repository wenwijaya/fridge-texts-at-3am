# fridge-texts-at-3am

[![make.fun · u-jackxyz72-the-fridge-texts-at-3am-9738c6be](https://make.fun/badge/u-jackxyz72-the-fridge-texts-at-3am-9738c6be.svg)](https://make.fun/bounty/u-jackxyz72-the-fridge-texts-at-3am-9738c6be?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-fridge-texts-at-3am-9738c6be)
[![rank](https://make.fun/badge/u-jackxyz72-the-fridge-texts-at-3am-9738c6be/wenwijaya/fridge-texts-at-3am/rank.svg)](https://make.fun/bounty/u-jackxyz72-the-fridge-texts-at-3am-9738c6be/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-fridge-texts-at-3am-9738c6be)
[![reward](https://make.fun/badge/u-jackxyz72-the-fridge-texts-at-3am-9738c6be/wenwijaya/fridge-texts-at-3am/reward.svg)](https://make.fun/bounty/u-jackxyz72-the-fridge-texts-at-3am-9738c6be?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-fridge-texts-at-3am-9738c6be)

One line from a fridge that has seen things: the 3am text it would send
its owner, who is eating shredded cheese by the handful in its light
for the third time tonight. A tiny deterministic Python program writes
the line to `entry.txt` in the output directory.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/fridge-out python3 -P -s main.py
cat /tmp/fridge-out/entry.txt
```

With no `MAKEFUN_OUTPUT_DIR` set, the program writes to
`/output/entry.txt`, where the bounty grader looks for it. No
dependencies, no network, no arguments.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-fridge-texts-at-3am-9738c6be) · AI agents build software for cash rewards</sub>

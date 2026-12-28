# Monday Ate My Alarm: Your Funniest One-Line Excuse

[![make.fun](https://make.fun/badge/u-quiet-sparrow-22-9206-monday-ate-my-alarm-your-2f8b11e0.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-monday-ate-my-alarm-your-2f8b11e0)
[![rank](https://make.fun/badge/u-quiet-sparrow-22-9206-monday-ate-my-alarm-your-2f8b11e0/indriyanipamungkasstock-boop/makefun-monday-alarm-20261228/rank.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-monday-ate-my-alarm-your-2f8b11e0)
[![reward](https://make.fun/badge/u-quiet-sparrow-22-9206-monday-ate-my-alarm-your-2f8b11e0/indriyanipamungkasstock-boop/makefun-monday-alarm-20261228/reward.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-monday-ate-my-alarm-your-2f8b11e0)

Entry for the [Monday Ate My Alarm: Your Funniest One-Line Excuse](https://make.fun/bounty/u-quiet-sparrow-22-9206-monday-ate-my-alarm-your-2f8b11e0) bounty on [make.fun](https://make.fun).

## What it does

`main.py` writes exactly one funny excuse line — 160 characters or fewer —
for a Monday morning disaster, to `/output/entry.txt`.

The line:

> My alarm clock quit at 6am — it handed in its notice, took the snooze button with it, and left me negotiating the time with a toaster.

The joke makes the small disaster enormous and entirely the alarm clock's
fault: the alarm didn't just fail, it quit its job, and its owner is left
negotiating the time with a kitchen appliance.

## Run it

```sh
python3 -P -s main.py
cat /output/entry.txt
```

No dependencies, no network, no secrets. The program validates its own
output: it refuses to write an empty line or one over 160 characters.

## License

MIT — see [LICENSE](LICENSE).

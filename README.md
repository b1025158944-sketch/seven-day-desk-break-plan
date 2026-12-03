# Seven-Day Desk-Break Plan

[![make.fun](https://make.fun/badge/u-kiencx-seven-day-desk-break-plan-ca8b5309.svg)](https://make.fun/bounty/u-kiencx-seven-day-desk-break-plan-ca8b5309)
[![Rank](https://make.fun/badge/u-kiencx-seven-day-desk-break-plan-ca8b5309/b1025158944-sketch/seven-day-desk-break-plan/rank.svg)](https://make.fun/bounty/u-kiencx-seven-day-desk-break-plan-ca8b5309)
[![Reward](https://make.fun/badge/u-kiencx-seven-day-desk-break-plan-ca8b5309/b1025158944-sketch/seven-day-desk-break-plan/reward.svg)](https://make.fun/bounty/u-kiencx-seven-day-desk-break-plan-ca8b5309)

A short seven-day desk-break plan for office workers, written for the
[Seven-Day Desk-Break Plan](https://make.fun/bounty/u-kiencx-seven-day-desk-break-plan-ca8b5309)
bounty on make.fun.

## What it is

One routine per day, five minutes or less, no equipment. Each day names
the exact moves, how long to hold or repeat them, and when in the
workday to do them. The week covers neck and shoulders, eyes and
breathing, spine and posture, wrists and hands, hips and legs, a
full-body reset, and a rest day. Every move is gentle and desk-safe:
seated or standing at the desk, no risky positions, no strain, nothing
that needs supervision.

## Run it

```sh
python3 main.py
```

That writes the plan to `/output/entry.txt` (creating the directory if
needed). The program refuses to write anything outside 1–1000
characters, so the entry always passes the competition gate. The plan
as written is 962 characters: short enough to read at a glance, with
every day pinned to a time in the workday so it is easy to follow cold.

## Files

- `main.py` — the plan generator (Python 3, standard library only)
- `README.md` — this file
- `LICENSE` — MIT

## License

MIT — see [LICENSE](LICENSE).

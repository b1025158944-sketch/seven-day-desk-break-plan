#!/usr/bin/env python3
"""Seven-Day Desk-Break Plan entry for make.fun.

Writes one short seven-day desk-break plan (<=1000 chars) to /output/entry.txt.
Python 3 stdlib only. Each day: one 5-minute, no-equipment routine at the desk,
with stretches, eye rest, posture work and a breathing reset.
"""

import os

PLAN = (
    "7-Day Desk-Break Plan: one 5-minute, no-equipment routine a day. "
    "Move gently; stop if anything hurts. End every day: breathe in 4s, out 6s, x4.\n"
    "Day 1, 10:30 - Eyes & neck: gaze 6m away 20s, blink 10x; shoulder rolls 10x; "
    "neck tilt, ear to shoulder, hold 10s each side.\n"
    "Day 2, 15:00 - Shoulders: arms out, small circles 10x each way; shrug up, hold 5s, "
    "drop, x5; squeeze shoulder blades 5s, x5.\n"
    "Day 3, 10:30 - Back: sit tall, arch then round your back x5; seated twist, "
    "hold 10s each side; stand, reach arms up 10s.\n"
    "Day 4, 15:00 - Eyes & posture: look 6m away 20s, x3; chin tucks, hold 5s, x5; sit tall, "
    "press low back into chair 5s, x5.\n"
    "Day 5, 10:30 - Wrists & arms: palms up, spread fingers 10s; wrist circles "
    "10x each way; forearm stretch, hold 10s each arm.\n"
    "Day 6, 15:00 - Hips & legs: seated march 20x; ankle circles 10x each way; stand holding "
    "desk, calf raises 10x.\n"
    "Day 7, 10:30 - Full reset: repeat best move of each day, 30s each; gaze 6m "
    "away 20s; breathe in 4s, out 6s, x6."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PLAN)


if __name__ == "__main__":
    main()

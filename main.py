"""Seven-day desk-break plan generator.

Writes one short seven-day desk-break plan for office workers to
/output/entry.txt: one routine per day, five minutes or less, no
equipment. Each day names the exact moves, how long to hold or repeat
them, and when in the workday to do them. All moves are gentle,
seated or standing at the desk, and need no supervision.
"""

import os
import sys

PLAN = """Seven-Day Desk-Break Plan: 5 minutes a day, no equipment.

Monday — Neck and shoulders (9:30): shoulder rolls back x10; ear to shoulder, hold 15s each side; chin tucks x8.
Tuesday — Eyes and breath (10:30): look 20 feet away 20s, x3; blink slowly x10; breathe in 4, out 6, x5.
Wednesday — Spine and posture (11:00): sit tall, squeeze shoulder blades 5s, x8; seated twist 15s each side; stand, reach up, hold 10s.
Thursday — Wrists and hands (2:00): fingers wide, hold 5s, x8; wrist circles x10 each way; palms together, press gently, hold 15s.
Friday — Hips and legs (3:00): march in place 30s; seated knee lifts x8 each leg; calf raises holding the desk x10.
Saturday — Full-body reset (10:00): neck rolls x5 each way; shoulder rolls x10; side bends, hold 10s each side; slow breathing, in 4, out 6, x5.
Sunday — Rest and reset (evening): neck stretch 15s each side; eye rest, look far away 20s, x3; breathing, in 4, out 6, x5; sit tall, drop shoulders, relax.
"""

MIN_CHARS = 1
MAX_CHARS = 1000
OUTPUT_PATH = "/output/entry.txt"


def build_plan():
    """Return the plan text, stripped of leading and trailing blank lines."""
    return PLAN.strip() + "\n"


def publish(text, path=OUTPUT_PATH):
    """Write text to path, refusing anything outside 1-1000 characters."""
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            "entry must be %d-%d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, len(text))
        )
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    return path


def main():
    text = build_plan()
    path = publish(text)
    print("wrote %d characters to %s" % (len(text), path))
    return 0


if __name__ == "__main__":
    sys.exit(main())

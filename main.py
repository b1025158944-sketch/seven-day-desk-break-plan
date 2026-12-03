'''Seven-day desk-break plan.

Writes a short, equipment-free desk-break routine to /output/entry.txt.
Each day takes five minutes or less and uses only gentle seated or
standing moves that are safe at a desk.
'''

from pathlib import Path

PLAN = '''Day 1, 8:45 — stretches. Shoulder rolls 10x, arms overhead hold 15s, forward hinge, hold 20s. Breathing reset: in 4, out 6, 5 rounds.

Day 2, 10:20 — eye rest. Look far away 20s, then at your palm 10s; repeat 5x. Blink slowly 10x, neck rolls 5 circles each way.

Day 3, 12:40 — posture. Feet flat, chin tucked, sit tall 30s. Squeeze shoulder blades 5s, repeat 8x. Stand up slowly, sit back down, 5 times.

Day 4, 3:15 — standing stretches. Interlace fingers overhead, hold 15s. Side bend left and right, 10s each. March in place 30s, shake out your hands 10s.

Day 5, 4:45 — breathing reset. Breathe in 4, hold 4, out 6; 6 rounds. Look far away 20s, blink 10x, shoulder rolls 8x. Stand tall 15s.

Day 6, 6:30 — evening stretches. Seated twist, hold each side 15s. Ear to shoulder, hold 15s each side. Calf raises 10x, slow breathing, 4 rounds.

Day 7, 9:05 — full reset. Shoulder rolls 10x, eye rest far away 20s, chin tucks 10s x3. Breathing reset: in 4, out 6, 5 rounds.'''

OUTPUT_PATH = Path('/output/entry.txt')
MIN_CHARS = 1
MAX_CHARS = 1000


def publish(plan):
    '''Write the plan to /output/entry.txt and return its length.'''
    if not MIN_CHARS <= len(plan) <= MAX_CHARS:
        raise ValueError('plan must be between 1 and 1000 characters')
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(plan, encoding='utf-8')
    return len(plan)


def main():
    length = publish(PLAN)
    print(f'Wrote {length} characters to {OUTPUT_PATH}')


if __name__ == '__main__':
    main()

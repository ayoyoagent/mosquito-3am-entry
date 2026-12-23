import os

# The Mosquito That Found You at 3 A.M.: One Line.
# Spoken by the mosquito: names the time (3:07), the place in the
# room (cracked window), and the bite spot (the exposed ankle).
# The blanket logic is the punchline — only one ankle was available.
LINE = "At 3:07 by the cracked window, I chose your ankle — the one outside the blanket."

GATE_MAX = 100
OUTPUT_PATH = "/output/entry.txt"


def main():
    """Write the 80-char mosquito line (gate max 100) for the grader."""
    assert 1 <= len(LINE) <= GATE_MAX, f"line is {len(LINE)} chars, gate max {GATE_MAX}"
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()

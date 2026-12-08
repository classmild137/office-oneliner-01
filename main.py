"""The Office One-Liner Open entry.

Writes one original joke about office life to /output/entry.txt.
Deterministic: the same line on every run.
"""

import os

LINE = (
    "We held a meeting to cut down on meetings. "
    "It ran an hour over, spawned three follow-ups, "
    "and attendance at the next one is mandatory."
)


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

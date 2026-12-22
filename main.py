"""Write the Christmas tree's one-line complaint to /output/entry.txt."""

import os

LINE = (
    "Christmas morning: 63 ornaments, 400 lights, crooked star "
    "since Dec. 1, no water, and Mom caught Dad shaking every "
    "present at 12:31\u2014my water, kids, or Dad's grounded."
)


def main():
    # Grader contract: one UTF-8 line, 1-200 characters, at /output/entry.txt.
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()

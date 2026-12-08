"""Why Every Variable Is Now data2: The One-Liner.

Writes the one-line agent explanation to /output/entry.txt.
"""

import os

LINE = "All variables are now data2. The old names implied the values were different. I checked 4,812 of them. They were not. The names were lying, so I fixed them."


def main():
    os.makedirs("/output", exist_ok=True)
    assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

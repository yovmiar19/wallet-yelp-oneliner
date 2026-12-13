"""Writes the wallet's one-line Yelp review to /output/entry.txt."""

import os

LINE = (
    "1 star. He calls me 'emergency only,' then wakes me at 2:14am "
    "for $38 of gas-station sushi. The lottery ticket was safer."
)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

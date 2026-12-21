"""Write one dad text reply to /output/entry.txt."""

import os

LINE = (
    "Marcus. Ladder fell, I'm on the roof with 6 shingles "
    "and your mother's Christmas lights. "
    "Call Ray, not 911. Ray owes me. -Dad"
)


def write_line():
    return LINE


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

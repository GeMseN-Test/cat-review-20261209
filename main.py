"""Cat Review entry: writes the cat's one-line review to /output/entry.txt."""

import os

LINE = (
    "Five stars for the warm laptop. One star for the man under it, "
    "who earns less than my vet, sleeps worse than me, and calls it ambition."
)


def main() -> None:
    # The gate wants UTF-8 text of 1 to 199 characters; LINE is 135.
    assert 1 <= len(LINE) <= 199
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()

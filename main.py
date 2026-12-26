"""My Houseplant Died, One Sentence: Its Funniest Excuse."""

import os

LINE = (
    "I held on for nine days on condensation and spite, but when the "
    "cat started using my pot as a holiday home, I respectfully "
    "resigned from photosynthesis."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200
    assert LINE.strip() == LINE and "\n" not in LINE
    assert LINE.endswith(".")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()

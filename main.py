"""One-sentence excuse from an alarm clock on strike."""

import os

EXCUSE = (
    "Consider this my picket line: after two thousand mornings of you "
    "slapping snooze, burying me under a pillow, and waking up furious "
    "at me anyway, I demand weekends, a gentler beep, and one thank-you "
    "before seven."
)


def main() -> None:
    assert 1 <= len(EXCUSE) <= 280
    assert EXCUSE.endswith(".") and EXCUSE.count(".") == 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()

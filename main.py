"""A coffee machine explains why it is slow on Monday morning.

It is not sleepy; it runs a biased queue. Warm-up and rinsing
Friday's unwashed milk wand come first, whoever left the wand
dirty goes last, and the first cup belongs to the machine.
"""

import os

# Grudges, like espresso, are best served in measured shots.
LINE = (
    "Monday queue, by my rules: 3 minutes to warm up, 90 seconds "
    "to rinse Friday's milk wand \u2014 whoever left it unwashed "
    "at 5:04 goes last. First cup's mine."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160
    assert "\n" not in LINE
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()

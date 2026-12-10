"""Write one line about a phone dying at 1% battery.

The joke is built around a small, familiar rescue that arrives a
moment too late: the charger is finally found and plugged in, yet
the phone still dies. Keeping the line short lets the final image
land in one breath.
"""

from pathlib import Path


JOKE = (
    "At 1%, I sprint for the charger, plug it in like a hero, "
    "and my phone dies holding the cure."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(JOKE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

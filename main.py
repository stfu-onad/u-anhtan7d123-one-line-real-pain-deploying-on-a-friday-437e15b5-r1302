"""Friday deploy one-liner: the weekend meets the bug first."""
from pathlib import Path as _P

FRIDAY_LINE = (
    "I deployed on Friday so the bug could spend the weekend meeting "
    "my users before I had to meet it on Monday."
)


def ship_it() -> None:
    folder = _P("/output")
    folder.mkdir(parents=True, exist_ok=True)
    with open(folder / "entry.txt", "w", encoding="utf-8") as fh:
        fh.write(FRIDAY_LINE)


if __name__ == "__main__":
    ship_it()

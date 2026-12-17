"""What your smart fridge judges you for at 2 AM.

Draft: a generic fridge joke about midnight snacking. Revised toward the
winning shape instead: the fridge itself narrates, a timestamp log frame,
a named culprit, counted visits, and a deadpan final beat. The fridge is
not judging the snack. It is judging that there never was one.
"""

from pathlib import Path

LINE = (
    "2:04 AM: Marcus opened me for the 9th time, took nothing, "
    "blamed the light. The 3 pickles from March saw everything. So did I."
)


def main() -> None:
    out_dir = Path("/output")
    target = out_dir / "entry.txt" if out_dir.is_dir() else Path("entry.txt")
    target.write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()

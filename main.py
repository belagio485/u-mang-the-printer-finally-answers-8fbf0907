from pathlib import Path

LINE = "You thump me, curse my error codes, then ask for 200 copies at 4:59 p.m. — I jam because even I need boundaries."


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()

from pathlib import Path

ENTRY = "Sorry I'm late—I popped into the barber's for directions, but he'd already put the cape on me."


def main() -> None:
    Path("/output/entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()

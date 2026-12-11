from pathlib import Path

OUTPUT_DIR = Path("/output")
ENTRY_FILE = OUTPUT_DIR / "entry.txt"
IDEA = (
    "Make each daily check-in mint a streak badge that unlocks a team quest, "
    "so missing a day breaks the team's streak and friends pull you back tomorrow."
)


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    ENTRY_FILE.write_text(IDEA + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

from pathlib import Path

OUTPUT_DIR = Path("/output")
ENTRY_FILE = OUTPUT_DIR / "entry.txt"
MESSAGE = (
    "Your session has expired, along with my unsaved work, my patience, "
    "and my faith in autosave. Please log in again, hero."
)


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    ENTRY_FILE.write_text(MESSAGE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

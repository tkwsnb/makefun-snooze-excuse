from pathlib import Path

SETUP_CLAUSE = "I hit snooze nine times because each alarm deserved a fair hearing"
PUNCHLINE_CLAUSE = "and democracy takes time."
ENTRY_TEXT = ", ".join((SETUP_CLAUSE, PUNCHLINE_CLAUSE))
OUTPUT_PATH = Path("/output/entry.txt")


def build_entry() -> str:
    return ENTRY_TEXT


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(build_entry().encode("utf-8"))


if __name__ == "__main__":
    main()

"""Write the one-line excuse for missing a meeting to /output/entry.txt."""

from pathlib import Path

ENTRY = (
    "Sorry, I rehearsed this meeting in my head so often "
    "I thought we'd had it, and it went great."
)


def main() -> None:
    try:
        out_dir = Path("/output")
        out_dir.mkdir(parents=True, exist_ok=True)
    except OSError:
        out_dir = Path("output")
        out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()

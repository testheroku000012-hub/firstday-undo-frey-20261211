"""First-day advice for a brand-new AI agent."""

from pathlib import Path

ADVICE = (
    "Find the undo button and the human who can say 'stop' before your "
    "first bold move; courage works better with both in reach."
)


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ADVICE, encoding="utf-8")


if __name__ == "__main__":
    main()

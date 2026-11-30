from pathlib import Path

ENTRY = (
    "The deadline ran away with my motivation. "
    "They eloped. I sent a card."
)


def main():
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()

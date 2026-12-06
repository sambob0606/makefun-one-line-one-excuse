from pathlib import Path


LINE = (
    "We are delaying our biggest game again because its final boss "
    "unionized with the tutorial NPCs over respawn conditions and "
    "now refuses to be defeated on weekends."
)


def main() -> None:
    if not 1 <= len(LINE) <= 200:
        raise ValueError("entry must be 1 to 200 characters")
    if LINE.count(".") != 1 or not LINE.endswith("."):
        raise ValueError("entry must be one sentence")
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

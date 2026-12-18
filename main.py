from pathlib import Path

ENTRY = (
    "I didn't make you late; I was holding your head hostage until "
    "your dreams signed the peace treaty."
)


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

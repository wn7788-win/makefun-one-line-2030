from pathlib import Path

TEXT = "In 2030, AI will write our emails, robots will fold our laundry, and humans will still reply “per my last email” with feeling."


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()

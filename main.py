"""Per My Last Email, 2030 — one-line world prediction entry.

Writes the single approved prediction line to /output/entry.txt,
where the sealed scorer reads it (UTF-8, 1-180 characters).
"""

from pathlib import Path

TEXT = "In 2030, AI will write our emails, robots will fold our laundry, and humans will still reply “per my last email” with feeling."


def main() -> None:
    assert 1 <= len(TEXT) <= 180, "entry must be 1-180 characters"
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()

"""One Sentence, One Unpopular Truth: write the single line to /output/entry.txt."""

import os

# The audience is everyone; the motive is one person.
LINE = "You post the photo for everyone, but you check the likes for one person."


def main() -> None:
    assert 1 <= len(LINE) <= 200 and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()

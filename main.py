"""Write the one-line Wi-Fi router confession to /output/entry.txt."""

import os

TEXT = (
    "I don't drop your 9:03 call; I mute the version of you who says "
    "'quick question,' then shares his screen for 41 minutes."
)
MAX_CHARS = 280


def main() -> None:
    assert "\n" not in TEXT
    assert TEXT == TEXT.strip() and TEXT.isascii()
    assert 1 <= len(TEXT) <= MAX_CHARS
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

"""Last Cookie Excuse: a one-line comedy entry."""

import os

ENTRY = (
    "I ate it before we spent all Christmas "
    "politely circling it like sharks."
)


def main() -> None:
    if "\n" in ENTRY or not 1 <= len(ENTRY) <= 120:
        raise ValueError(
            f"Entry must be one line of 1-120 characters, got {len(ENTRY)}"
        )

    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as file:
        file.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

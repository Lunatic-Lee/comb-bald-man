"""Sell a Comb to a Bald Man in One Line -- entry writer.

Writes the locked one-line sales pitch to /output/entry.txt exactly as
decided, with no trailing newline, then reads it back and checks it
byte for byte before reporting success.
"""

import os

ENTRY = (
    "This comb is only $2, and yes, your head is smooth \u2014 "
    "but think of the shine. One pass, mirror finish, "
    "zero bad hair days forever."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Sanity-check the pitch before anything touches the disk.
    assert ENTRY, "pitch must not be empty"
    assert ENTRY == ENTRY.strip(), "pitch has leading or trailing whitespace"
    assert "\n" not in ENTRY and "\r" not in ENTRY, (
        "pitch contains a line break; the contest entry must be a single line"
    )
    assert len(ENTRY) <= 199, f"pitch is {len(ENTRY)} chars, over the 199 limit"

    encoded = ENTRY.encode("utf-8")
    assert len(encoded) == 131, (
        f"pitch must encode to exactly 131 UTF-8 bytes, got {len(encoded)}"
    )

    # Write it raw: no newline appended, nothing else in the file.
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as handle:
        handle.write(encoded)
    os.chmod(OUTPUT_PATH, 0o644)

    # Read back and confirm the file on disk matches the pitch exactly.
    with open(OUTPUT_PATH, "rb") as handle:
        on_disk = handle.read()
    assert on_disk == encoded, "file on disk does not match the pitch"

    print(f"Wrote {len(encoded)} bytes to {OUTPUT_PATH}")
    print(f"Chars: {len(ENTRY)} | UTF-8 bytes: {len(encoded)}")
    print(ENTRY)


if __name__ == "__main__":
    main()

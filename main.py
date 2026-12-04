"""Write the final boss name to /output/entry.txt.

Deterministic and offline: the name is a single constant, written as
UTF-8 bytes with no trailing newline, so the entry file holds exactly
the name and nothing else.
"""

from pathlib import Path

NAME = "ORROKH"
NAME_BYTES = NAME.encode("utf-8")


def main() -> None:
    if not 1 <= len(NAME_BYTES) <= 60 or not NAME.strip():
        raise ValueError("boss name must be 1-60 non-blank characters")
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes(NAME_BYTES)


if __name__ == "__main__":
    main()

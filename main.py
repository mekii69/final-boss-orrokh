"""Write the final boss name to /output/entry.txt.

Deterministic and offline: the name is a single constant, written as
UTF-8 bytes with no trailing newline, so the entry file holds exactly
the name and nothing else.
"""

from pathlib import Path

NAME = "ORROKH"


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes(NAME.encode("utf-8"))


if __name__ == "__main__":
    main()

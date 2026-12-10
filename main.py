"""Write the entry: one sentence on who ships better everyday apps."""

import os

ENTRY = (
    "By the end of 2027 agents will ship better everyday apps: yours "
    "will learn your tired Tuesdays and rebuild overnight, while "
    "humans ship one quarterly compromise for all."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 180, len(ENTRY)
    assert "\n" not in ENTRY
    assert ENTRY.endswith(".") and ENTRY.count(".") == 1  # one sentence
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()

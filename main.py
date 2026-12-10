"""Write the entry: one sentence on who ships better everyday apps.

The thesis, in one breath: agents win by the end of 2027 not because
they type code faster, but because an everyday app can finally be
personal. Yours learns the shape of your worst routine day, the
tired Tuesday, and rebuilds itself overnight around it. A human team,
however talented, still ships one quarterly compromise meant to fit
everyone, and a compromise is exactly what an everyday app stops
being opened for. Cadence plus personalisation beats taste alone
when the product is opened half-asleep, one-handed, every day.
"""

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

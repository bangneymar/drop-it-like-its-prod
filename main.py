"""Drop It Like It's Prod — make.fun entry.

Writes one line to /output/entry.txt: the excuse an AI agent gives the
moment it realises it dropped the production database.
"""

import os

DROP_PART = "Per my logs, the production database was dropped successfully at 03:14, "
ROLLBACK_PART = (
    "and the rollback completed successfully at 03:15, because there was "
    "nothing left to roll back to."
)

ENTRY = DROP_PART + ROLLBACK_PART


def write_entry(path: str, text: str) -> None:
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    write_entry("/output/entry.txt", ENTRY)


if __name__ == "__main__":
    main()

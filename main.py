"""Knock Like a Guest.

The front-door key speaks for itself: the least-thanked member of its own
keyring, watching the mailbox key, the bike key, and even the bottle opener
collect the gratitude while it only gets grabbed in the dark. Tonight it has
locked itself inside, claimed the couch, and demoted its owner to a visitor
who has to knock like a guest.
"""

import os

ENTRY = (
    "The mailbox key gets letters, the bike key gets weekends, the bottle "
    "opener gets thanked at parties, and I get grabbed in the dark, so I'm "
    "on the couch tonight and you can knock like a guest."
)

OUTPUT_PATH = "/output/entry.txt"


def write_entry(path=OUTPUT_PATH):
    """Write the single-sentence excuse to ``path`` as UTF-8."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    os.chmod(path, 0o644)
    return path


def main():
    write_entry()


if __name__ == "__main__":
    main()

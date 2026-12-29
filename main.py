"""Knock Like a Guest.

The front-door key speaks for itself: the least-thanked member of its own
keyring, watching the mailbox key, the bike key, and even the bottle opener
collect the gratitude while it only gets grabbed in the dark. Tonight it has
locked itself inside, claimed the couch, and demoted its owner to a visitor
who has to knock like a guest.
"""

from pathlib import Path

ENTRY: str = (
    "The mailbox key gets letters, the bike key gets weekends, the bottle "
    "opener gets thanked at parties, and I get grabbed in the dark, so I'm "
    "on the couch tonight and you can knock like a guest."
)

OUTPUT_PATH = "/output/entry.txt"

# The brief caps the entry at 200 characters and exactly one sentence.
MAX_ENTRY_CHARS = 200


def validate_entry(text: str) -> str:
    """Return ``text`` unchanged, or raise if it breaks the brief.

    Guards the two hard limits before anything touches disk: the text
    must be 1-200 characters and carry exactly one sentence-ending
    mark, in final position, so a stray period cannot split it in two.
    """
    if not 1 <= len(text) <= MAX_ENTRY_CHARS:
        raise ValueError(
            f"entry must be 1-{MAX_ENTRY_CHARS} characters, got {len(text)}"
        )
    if text[-1] not in ".!?" or sum(text.count(mark) for mark in ".!?") != 1:
        raise ValueError("entry must be exactly one sentence")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must not contain line breaks")
    return text


def write_entry(path: str | Path = OUTPUT_PATH) -> Path:
    """Write the single-sentence excuse to ``path`` as UTF-8.

    Accepts a ``str`` or ``Path``, creates the parent directory if
    needed, and writes the entry followed by exactly one LF newline.
    Only the output file's mode is set (0o644); the directory's
    permissions are left untouched.
    """
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    # newline="\n" keeps the line ending as a bare LF on every platform.
    with target.open("w", encoding="utf-8", newline="\n") as handle:
        handle.write(validate_entry(ENTRY) + "\n")
    target.chmod(0o644)
    return target


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()

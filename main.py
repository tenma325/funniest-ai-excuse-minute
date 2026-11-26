#!/usr/bin/env python3
"""Entry for make.fun: One Line, One Minute: The Funniest AI Excuse.

The entry is a single AI excuse for a failed deploy, and it
works by giving the server a wellness journey. The deploy
did not fail, the excuse explains; the server simply
achieved work-life balance at the worst possible moment and
respectfully declined to participate in the roadmap. It is
not downtime, it is a boundary. It is not an outage, it is
the server choosing itself, effective immediately, during
your launch window, with an auto-reply set to prove it.

Running this program writes the entry to /output/entry.txt,
falling back to ./output/entry.txt when /output is not
writable, and prints it to stdout as well.
"""

from pathlib import Path

ENTRY_TEXT = (
    "The deploy didn't fail; the server achieved work-life balance "
    "and respectfully declined to participate in the roadmap."
)

# The excuse reframes an outage as self-care: the server is
# not down, it is simply on a journey, and the journey is PTO.
BALANCE_ACHIEVED = True


def render_entry() -> str:
    """Return the excuse exactly as it will be delivered."""
    return ENTRY_TEXT


def under_the_cap(text: str) -> bool:
    """Confirm the excuse stays one line and under 160 chars."""
    return "\n" not in text and len(text) <= 160


def write_entry(text: str) -> Path:
    """Write the entry text to the output file and return its path."""
    out_dir = Path("/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
        target.write_text(text + "\n", encoding="utf-8")
        return target
    except OSError:
        out_dir = Path("output")
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
        target.write_text(text + "\n", encoding="utf-8")
        return target


def main() -> None:
    text = render_entry()
    assert under_the_cap(text), "the excuse must fit the format"
    write_entry(text)
    print(text)


if __name__ == "__main__":
    main()

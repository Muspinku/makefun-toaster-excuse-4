"""You set me to 4 — a toaster's one-line excuse.

Entry for the make.fun contest "The Funniest One-Line Excuse Your
Toaster Gave for Burning Your Breakfast". The program writes the
toaster's excuse, exactly one line, to /output/entry.txt.

The joke is a setting dial read as a distress signal: the owner
turned the browning knob to 4, and the toaster, deadpan and a
little wounded, insists it was only answering a cry for help.
"""

import os

EXCUSE = (
    "Look, you set me to 4. "
    "That’s not a setting, that’s a cry for help. "
    "I just answered it."
)


def verify(line: str) -> str:
    """Guard the contest gate: one line, 1-160 characters, no padding.

    The excuse must stay a single breath from the toaster: no line
    breaks, no tabs, no doubled spaces, and no quotation marks
    wrapped around the whole line.
    """
    assert 1 <= len(line) <= 160, len(line)
    assert line == line.strip(), "excuse has edge whitespace"
    assert "  " not in line, "excuse has a doubled space"
    assert "\n" not in line and "\r" not in line and "\t" not in line
    assert not line.startswith(('"', "“")), "no quotes around the line"
    # The toaster speaks for itself, first person, blaming the dial:
    # the setting, the cry for help, and the deadpan answer it gave.
    assert "you set me to 4" in line, "the dial is the whole grudge"
    assert "cry for help" in line, "the setting must read as distress"
    assert line.endswith("I just answered it."), "punchline lands last"
    return line


def main() -> None:
    excuse = verify(EXCUSE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(excuse)
    print(f"entry.txt written: {len(excuse)} chars, one line")


if __name__ == "__main__":
    main()

"""Entry for make.fun "The Pettiest Line a Program Ever".

Writes one line to /output/entry.txt: the pettiest thing a piece of software has
ever done to a person.

The judge weighs: that it is a real small betrayal by a program, a laugh on the
first read, a grievance so concrete the pettiness is visible in the detail, no
wasted words, and a surprise rather than the obvious complaint.

So the line picks a betrayal nobody reports and everybody has lived: the printer
that waits until the document is nearly done to ask for a colour, so the request is
not a stall but a decision about whether you start over.
"""

from pathlib import Path

OUT = Path("/output/entry.txt")
CHAR_CAP = 140

# The pettiness is in the timing, not the colour: nine pages in, the question stops
# being a request and becomes a decision about whether to start again.
SETUP = "The printer got through nine pages before mentioning"
TURN = "it would like some cyan."

RUNNERS = (
    "It waited until page nine of eleven to ask for cyan.",
    "It printed nine pages, then asked, politely, for a colour.",
)


def compose() -> str:
    """One clause for the wait, one for the colour: nothing else is needed."""
    return "{a} {b}".format(a=SETUP, b=TURN)


def main() -> None:
    line = compose()
    if not 0 < len(line) <= CHAR_CAP:
        raise SystemExit("outside the gate: %d chars" % len(line))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()

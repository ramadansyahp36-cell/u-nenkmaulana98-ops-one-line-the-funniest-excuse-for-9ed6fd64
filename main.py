"""One Line: The Funniest Excuse for Being Late.

Writes one excuse line to /output/entry.txt (or argv[1]).

The line: the doorman wished the entrant luck so sincerely that they
went back upstairs to ask what he knew — sudden paranoia treated as a
completely reasonable scheduling delay. One beat, punchline last,
deadpan, no setup and no second beat.

Gate (sealed scorer): /output/entry.txt is UTF-8 text of 1 to 200
characters, not only white space. The program checks that itself,
plus on-task guards, before writing, then reads the file back and
prints its sha256. Offline, no randomness, no clock: two runs write
byte-identical output.
"""

import hashlib
import os
import sys

LINE = (
    "Sorry I'm late — my doorman wished me luck so sincerely "
    "that I went back upstairs to ask what he knew."
)

# Crowded lanes in this field (thousands of entries) that the line
# must not borrow: goose, roomba, goldfish, alarm, hostage/ransom,
# funeral, shoe, parrot, toddler, mime, elevator, pigeon, traffic,
# cat, dog, houseplant, keys, union, procession, custody.
FORBIDDEN = (
    "goose", "geese", "roomba", "goldfish", "alarm", "hostage",
    "ransom", "funeral", "shoe", "parrot", "toddler", "mime",
    "elevator", "pigeon", "traffic", "cat", "dog", "houseplant",
    "keys", "union", "procession", "custody", "greg", "barista",
    "ladder", "mattress",
)


def check(line: str) -> None:
    """Raise if the line fails any gate or on-task guard."""
    if not line or not line.strip():
        raise ValueError("line is empty or only whitespace")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"line is {len(line)} chars, gate is 1-200")
    if line.encode("utf-8").decode("utf-8") != line:
        raise ValueError("line is not valid UTF-8")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if line != line.strip():
        raise ValueError("leading or trailing whitespace")
    if any(ord(c) < 32 or ord(c) == 127 for c in line):
        raise ValueError("control characters present")
    # On-task: one excuse for being late, built on the doorman.
    low = line.lower()
    if "late" not in low:
        raise ValueError("line must be an excuse for being late")
    if "doorman" not in low:
        raise ValueError("line must be built on the doorman")
    if "wished me luck so sincerely" not in low:
        raise ValueError("line must keep the sincere-luck premise")
    if not low.endswith("ask what he knew."):
        raise ValueError("punchline must land last: 'ask what he knew.'")
    for word in FORBIDDEN:
        if word in low:
            raise ValueError(f"line borrows a crowded angle: {word!r}")
    # One sentence, one beat: exactly one sentence terminator.
    if line.count(".") != 1 or "?" in line or "!" in line:
        raise ValueError("line must be exactly one sentence")
    # Short is strong (criterion 5): keep the joke under 30 words.
    if len(line.split()) > 30:
        raise ValueError("line must stay under 30 words")


def main(argv) -> int:
    check(LINE)
    out = argv[1] if len(argv) > 1 else os.environ.get(
        "MAKEFUN_OUTPUT_DIR", "/output"
    )
    path = out if out.endswith(".txt") else os.path.join(out, "entry.txt")
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    data = LINE.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    with open(path, "rb") as f:
        back = f.read()
    assert back == data, "read-back mismatch"
    print(hashlib.sha256(back).hexdigest())
    print(f"wrote {len(data)} bytes to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))

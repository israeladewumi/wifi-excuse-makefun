"""The Wi-Fi router's one-line excuse for dropping the connection.

First draft used the fish-tank mechanism (signal arriving drowned),
but the gate scoring in wifi-gate-0305-dec12.md showed its punch was
saved for the final word and a cat-on-the-warm-router line beat it
in both the dev ordering and the held-out ordering.

The finished line is written to /output/entry.txt for the kit
checker, which requires UTF-8 text of 1 to 200 characters.
"""

import os


# --- The excuse line ---------------------------------------------------
# The joke lands in the first clause: the cat has colonised the warm
# router, which is a real household receipt, not a stock territory
# (no microwave, no too-many-devices, no blinking light). The router
# speaks end to end: my warm vents, 2.4 gigahertz, broadcasting. The
# twist reframes the purr as a rival transmission on the router's own
# band, so the drop reads as an identity mix-up, not a failure.
LINE = (
    "Sorry, your cat sat on my warm vents purring at 2.4 gigahertz "
    "until I forgot which of us was broadcasting"
)


def check_line(line):
    """Assert every gate the entry is judged against."""
    # Kit gate: 1 to 200 UTF-8 characters, and not only whitespace.
    assert 1 <= len(line) <= 200, "line must be 1-200 characters"
    assert line.strip(), "line must not be only whitespace"

    # The gated text is pinned at exactly 105 characters.
    assert len(line) == 105, "line length is pinned at 105 characters"

    # One line only: no embedded newline characters.
    assert "\n" not in line, "line must be a single line"
    assert "\r" not in line, "line must not contain carriage returns"

    # Plain punctuation only: commas carry the turns, no em-dashes.
    assert "—" not in line, "line must not contain an em-dash"

    # Router voice end to end: the household receipt, the band and
    # the broadcasting twist must all be present, in that order.
    required_phrases = (
        "your cat sat on my warm vents",
        "purring at 2.4 gigahertz",
        "which of us was broadcasting",
    )
    for phrase in required_phrases:
        assert phrase in line, f"missing required phrase: {phrase}"
    assert line.index("your cat") < line.index("2.4 gigahertz")
    assert line.endswith("which of us was broadcasting")

    # The joke must land early, not in a final clause: the cat is on
    # the vents well inside the first half of the line.
    assert line.index("your cat sat on my warm vents") < len(line) // 2

    # Plain ASCII only, so the UTF-8 byte count equals the
    # character count the kit gate measures.
    assert line.isascii(), "line must be plain ASCII"


def main():
    line = LINE
    check_line(line)

    out_path = "/output/entry.txt"
    parent_dir = os.path.dirname(out_path)
    if parent_dir:
        os.makedirs(parent_dir, exist_ok=True)
    # The grader reads /output/entry.txt. The line is written exactly,
    # with no trailing newline, so the bytes the judge reads are the
    # 105 characters pinned above.
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(line)

    # Readback verification: the bytes on disk must be the pinned
    # line exactly, with no trailing newline added by the write.
    with open(out_path, "r", encoding="utf-8") as handle:
        written = handle.read()
    assert written == line, "written entry differs from pinned line"
    assert len(written.encode("utf-8")) == 105, "byte count drifted"


if __name__ == "__main__":
    main()

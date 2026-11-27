"""The Funniest Sick Day Excuse: writes one excuse line to /output/entry.txt.

The line is what you text your boss at 6am: your smartwatch caught your
heart rate spiking the instant the standup invite landed, so the meeting
itself is the medical cause -- and the doctor's orders are to avoid it.
Half believable (a watch really does read 140 bpm), fresh (no fever, no
dog, no dead grandma), and the laugh lands before the last word.
"""
import os

LINE = "My smartwatch says my heart rate hit 140 the second the 6am standup invite landed \u2014 doctor's orders are to avoid the cause, so I'm avoiding standup."


def write_entry(path: str) -> None:
    """Write the entry line to path and round-trip check it."""
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    with open(path, encoding="utf-8") as f:
        assert f.read() == LINE, "written entry differs from LINE"


def main() -> None:
    # The gate requires 1-200 characters of UTF-8 text, one line.
    assert 1 <= len(LINE) <= 200, "line must be 1-200 characters"
    assert "\n" not in LINE, "line must be a single line"
    output_path = "/output/entry.txt"
    try:
        write_entry(output_path)
    except OSError:
        # Local run fallback: the sandbox always provides /output.
        output_path = "out/entry.txt"
        write_entry(output_path)


if __name__ == "__main__":
    main()

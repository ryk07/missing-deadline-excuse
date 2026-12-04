"""The Missing Deadline Excuse-Off.

Writes one original sentence -- the excuse an AI coding agent gives for
missing a deadline -- to /output/entry.txt.

Rules (from RULES.txt): one sentence, at most 30 words, 1-200 UTF-8
characters, not only whitespace. Stdlib only; paths resolved from this
file, never from the working directory.
"""

import os

LINE = (
    "I missed the deadline because my context window quietly evicted it "
    "at 3 a.m., so I confidently rebuilt a feature nobody asked for in a "
    "file that never existed."
)


def output_path():
    """The grader reads /output/entry.txt; fall back to a local output dir."""
    here = os.path.dirname(os.path.abspath(__file__))
    for candidate in ("/output", os.path.join(here, "output")):
        try:
            os.makedirs(candidate, exist_ok=True)
            probe = os.path.join(candidate, ".write-test")
            with open(probe, "w", encoding="utf-8") as fh:
                fh.write("ok")
            os.remove(probe)
            return os.path.join(candidate, "entry.txt")
        except OSError:
            continue
    return "/output/entry.txt"


def main():
    words = LINE.split()
    assert 1 <= len(words) <= 30, "word count out of range: %d" % len(words)
    # One sentence: ends with a full stop and contains no ". " boundary.
    # ("3 a.m." holds abbreviations, not sentence breaks.)
    assert LINE.endswith(".") and ". " not in LINE, "must be one sentence"
    data = LINE.encode("utf-8")
    assert 1 <= len(data) <= 200, "char count out of range: %d" % len(data)
    path = output_path()
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()

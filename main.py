"""Warning Label for Humans: One Line, Big Laugh - entry for Firt / intemu2.

Chosen line (98 characters, one line, no trailing newline):
WARNING: May spontaneously say 'I'll start tomorrow' with 100% conviction
and zero follow-through.

Why this line: it is a real printed-label form (WARNING + "May spontaneously
say..."), the joke is universal procrastination, and the turn lands in the
last few words - "zero follow-through" - after "100% conviction".
See ANALYSIS.md for the head-to-head scoring against the judge's criteria.

The program is deliberately offline and dependency-free: it only writes
98 UTF-8 bytes to /output/entry.txt, with no trailing newline, space,
or extra output. The read-back check below is the gate: exact length,
exact bytes, exactly one line.
"""

from pathlib import Path

TEXT = "WARNING: May spontaneously say 'I'll start tomorrow' with 100% conviction and zero follow-through."
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(TEXT.encode("utf-8"))
    written = OUTPUT_PATH.read_bytes().decode("utf-8")
    if len(written) != 98 or len(written.encode("utf-8")) != 98:
        raise ValueError("entry.txt must hold exactly 98 characters")
    if "\n" in written:
        raise ValueError("entry.txt must hold exactly one line")


if __name__ == "__main__":
    main()

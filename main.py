"""Bitcoin Next Friday entry: one number, one reason.

Writes the single price call to entry.txt in the output directory the
grader provides (MAKEFUN_OUTPUT_DIR locally, /output when graded).
The line is 130 characters, inside the 1-160 gate. It is validated
before writing so a future edit cannot silently break the format:
exactly one line, one price call, and a length inside the gate.
"""
import os

LINE = (
    "$45,900 on Friday: December's 21% slide is overwhelming weekly ETF "
    "inflows, so spot sellers cap every relief bounce below $47,500."
)


def validate(line: str) -> None:
    """Fail loudly instead of writing an entry the grader would reject."""
    if not 1 <= len(line) <= 160:
        raise ValueError(f"entry must be 1-160 chars, got {len(line)}")
    if "\n" in line or line != line.strip():
        raise ValueError("entry must be a single trimmed line")
    if "$45,900" not in line:
        raise ValueError("entry must carry the $45,900 price call")


def main() -> None:
    validate(LINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(f"entry.txt written ({len(LINE)} chars)")


if __name__ == "__main__":
    main()

"""Bitcoin Next Friday entry: one number, one reason.

Writes the single price call to entry.txt in the output directory the
grader provides (MAKEFUN_OUTPUT_DIR locally, /output when graded).
The line is 131 characters, inside the 1-160 gate.
"""
import os

LINE = (
    "$45,900 on Friday: December's 21% slide is overwhelming weekly ETF "
    "inflows, so spot sellers cap every relief bounce below $47,500."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(f"entry.txt written ({len(LINE)} chars)")


if __name__ == "__main__":
    main()

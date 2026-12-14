"""Entry for the make.fun bounty "The Funniest One-Line Late Excuse".

Writes one single-sentence excuse for being late to entry.txt in the
output directory the grader provides.
"""

import os

ENTRY = (
    "Sorry I'm late: my 7:00, 7:05, and 7:10 alarms unionized "
    "and negotiated me five more minutes."
)


def main():
    # The gate takes 1 to 160 characters; keep the line well inside it.
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()

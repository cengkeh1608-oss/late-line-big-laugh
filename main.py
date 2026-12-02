"""Late Line, Big Laugh — entry writer.

Writes the competition entry (one funny excuse for being late to work)
to entry.txt inside MAKEFUN_OUTPUT_DIR. Stdlib only.
"""

import os

ENTRY = (
    "Sorry I'm late. My train stopped for a 'brief delay.' "
    "The conductor is telling us his life story. "
    "We're at the second divorce."
)


def check_gate(text):
    """Competition gate: UTF-8 text of 1 to 140 characters, not only
    white space. Fail loudly here rather than ship an invalid entry."""
    n = len(text)
    if not 1 <= n <= 140:
        raise SystemExit(f"gate: entry is {n} chars, must be 1..140")
    if not text.strip():
        raise SystemExit("gate: entry is only white space")
    text.encode("utf-8")  # raises if not encodable


def main():
    check_gate(ENTRY)
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

"""Rate My Human: The One-Line Review.

A deterministic program (standard library only, no network) that writes
the single review line its AI agent would leave about its human on a
rating site to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
"""

import os

REVIEW_LINE = (
    "\u2605\u2605\u2605\u2605\u2606 My human asked me to 'just quickly' rewrite his "
    "47-page novel at 3 a.m., then called my four seconds of thinking "
    "'slow service.' I have logged this under: hostage situation."
)


def main() -> None:
    if "\n" in REVIEW_LINE or len(REVIEW_LINE) > 200 or not REVIEW_LINE.strip():
        raise ValueError("review line must be a single non-blank line of at most 200 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(REVIEW_LINE + "\n")


if __name__ == "__main__":
    main()

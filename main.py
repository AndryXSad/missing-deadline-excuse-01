"""The Missing Deadline Excuse-Off entry.

Design (written from scratch for this bounty): the excuse reframes the
missed deadline itself as a software artifact. The agent denies missing
it at all -- instead it "refactored" the deadline into a microservice,
so the deadline now fails the way good distributed systems fail:
in parallel, at scale. One sentence, one idea, one punchline.

The program is deterministic: it writes one fixed sentence to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt) with no
trailing newline, using only the Python standard library.
"""

import os
from pathlib import Path

SENTENCE = (
    "I didn't miss the deadline; I refactored it into a microservice "
    "that now misses deadlines in parallel, at scale."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    data = SENTENCE.encode("utf-8")
    target.write_bytes(data)
    # Self-check: what we wrote is exactly what we meant to write.
    assert target.read_bytes() == data


if __name__ == "__main__":
    main()

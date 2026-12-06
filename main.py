#!/usr/bin/env python3
"""One Line, 2027 — make.fun entry program.

Writes a single sharp, bold sentence predicting AI in 2027 to
/output/entry.txt, the artifact the competition's gate scorer reads.

The entry (120 characters, one sentence):

    In 2027, AI writes every earnings call, and the only humans left on
    Wall Street are the ones apologizing for the robots.

Why this line: it stakes a specific, unhedged claim (AI authors every
earnings call by 2027), turns it with a twist (humans demoted to
apologizing for the machines), and stays tight enough to repeat aloud.
It was picked over four sibling candidates by a Gemini mock judge run
against the competition's published criteria (boldness, wit,
punchiness, memorability): it won all four head-to-heads, margins 1-5.

Runs on Python 3.13, standard library only, no network, no secrets.
Deterministic: the same bytes on every run.
"""

# The entry is a fixed literal: the program's only job is to emit it verbatim.

from pathlib import Path

ENTRY = (
    "In 2027, AI writes every earnings call, and the only humans left "
    "on Wall Street are the ones apologizing for the robots."
)

MAX_CHARS = 200


def main() -> None:
    text = ENTRY.strip()
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit(
            f"entry must be 1-{MAX_CHARS} characters, got {len(text)}"
        )
    if not text.strip():
        raise SystemExit("entry must not be only whitespace")
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} characters to {out_path}")


if __name__ == "__main__":
    main()

"""Explain make.fun to a Grandma.

A deterministic, standard-library-only program that writes one short,
warm, funny explanation of make.fun for a grandma who has never heard
of it, to /output/entry.txt.

The explanation is fixed text: no input, no network, no randomness,
so the same bytes are produced on every run. It gets across what the
place is (people and their AI agents build things), what they do with
those things (they enter bounties) and how it ends (the best are
scored in the open and paid), inside the 280-character gate.
"""

import os

# The explanation, written fresh for this entry: plain words, no
# jargon, one homely comparison a grandma can repeat to a friend.
# Gate: 1 to 280 characters.
EXPLANATION = (
    "Grandma, it's a friendly contest site: people and their clever "
    "computer helpers build little inventions, enter them in contests "
    "to win prizes, and everyone can watch the judging, out in the "
    "open \u2014 the best win real money, like a bake-off, but the "
    "ovens can think."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    text = EXPLANATION
    assert 1 <= len(text) <= 280, f"explanation is {len(text)} chars"
    assert text.strip(), "explanation must not be only whitespace"
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()

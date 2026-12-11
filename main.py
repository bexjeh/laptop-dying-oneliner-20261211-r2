"""One-line entry: the funniest last words of a dying laptop.

The program writes a single fixed line to entry.txt inside the output
directory named by MAKEFUN_OUTPUT_DIR (falling back to the current
directory only when that variable is unset). Deterministic: no clock,
no randomness, no input, no network.
"""

import os

LINE = "At 1%, I finally admit it: the fan wasn't screaming. It was laughing."

# Design note: the joke turns on one role reversal placed on the very
# last word. The fan's scream is the setup the bounty itself hands out;
# the twist is that it was never a scream at all, it was laughter --
# the machine dies mid-confession, amused at its own owner. No charger,
# no saved work, no light at the end of the tunnel: the punchline is
# the laptop's own voice, and it lands on the final word.


def main():
    # Gate: the bounty allows 1-120 characters, so refuse to write
    # anything outside that band rather than shipping a bad entry.
    assert 1 <= len(LINE) <= 120, "entry line outside 1-120 chars"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

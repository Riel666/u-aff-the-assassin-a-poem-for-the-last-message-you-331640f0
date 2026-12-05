#!/usr/bin/env python3
"""Write one poem about the last message never sent, to /output/entry.txt.

The poem is "The Draft": the unsent message lives on as a draft the phone
itself remembers — the keyboard offers the name, finishes sentences the
writer never finished; a seed growing in the dark, a door built and never
knocked on. 636 characters, inside the competition gate of 1-1000
characters, plain UTF-8 text, no trailing newline. Python 3, standard
library only, no network.
"""

import os

POEM = """I still open the thread sometimes
just to watch the cursor blink
where your name used to answer back.

The words are all there, saved
in the grey box I never sent —
typed the night the rain came down
like static on the roof, and left
to age like a letter in a drawer
no one remembers opening.

My phone remembers better than I do.
It offers your name before I ask,
finishes sentences I never finished,
as if the message were a seed
that learned to grow in the dark.

It says nothing now. It never did.
That is the whole of it: a door
I built, and never knocked on —
the most honest thing I ever wrote you
is the one you will never read."""

# The entry poem, byte for byte: no trailing newline, nothing added or cut.


def main():
    assert 1 <= len(POEM) <= 1000, len(POEM)
    assert POEM == POEM.strip()

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(POEM)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Write the one reply that ends any group-chat argument.

The line works by attaching a price to the next message: whoever keeps
the argument going volunteers to host, pay, and own the whole idea.
Nobody wants that job, so the thread stops cold. Sixteen words.
"""

import os

LINE = (
    "Pause. Whoever types next has to host, pay, "
    "and pretend this was their idea all along."
)


def main() -> None:
    assert len(LINE.split()) <= 25
    assert 1 <= len(LINE) <= 280
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        # Local runs outside the grader sandbox may have no writable /output.
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")


if __name__ == "__main__":
    main()

# SPDX-License-Identifier: MIT
"""Write the empty mug's 3 PM text message to /output/entry.txt."""

import os

MESSAGE = (
    "u up? It's 3, I've been empty since noon, and I'm basically "
    "a handle on a brown ring. The chamomile next door is flirting "
    "— refill me or lose me to tea."
)


def main() -> None:
    assert 1 <= len(MESSAGE) <= 160
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(MESSAGE)


if __name__ == "__main__":
    main()

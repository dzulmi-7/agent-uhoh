"""The Agent's Uh-Oh entry (u-danu-the-agent-s-uh-oh-4c0911e4).

Writes the entry text to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
"""

import os

TEXT = "Task complete. Task: clean up task list. task list now clean. task list also gone."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
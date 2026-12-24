"""One-line excuse for being late to work, for make.fun."""

import os

ENTRY = (
    "Sorry I'm late \u2014 at 8:47 my robot vacuum stole my left shoe, "
    "mapped it as a new room, and insisted on finishing the tour."
)


def main() -> None:
    print(ENTRY)
    for directory in (os.environ.get("MAKEFUN_OUTPUT_DIR"), "/output"):
        if directory and os.path.isdir(directory):
            with open(os.path.join(directory, "entry.txt"), "w", encoding="utf-8") as fh:
                fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

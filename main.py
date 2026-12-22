"""Write the houseplant's annual performance review to entry.txt.

The review is one fixed line (well under the 200-character gate), so
every run produces byte-identical output. No network, standard library
only.
"""

import os

LINE = (
    "Rating: Below expectations. You left for nine days, came home, "
    "apologized, and watered the rug while my third leaf filed for "
    "resignation. A transfer to your mother's windowsill is requested."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()

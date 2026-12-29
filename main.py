"""Write the Monday excuse line to the output file.

Honours $MAKEFUN_OUTPUT_DIR when set, defaulting to /output.
The line is written as UTF-8 followed by a single trailing newline.
"""

import os

LINE = "Sorry I’m late: Monday ate my alarm, my keys hid in yesterday’s jeans, and my coffee maker chose today to start a union."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()

"""Fridge light, 3:07 a.m.: one line, witnessed from inside the door."""

import os

LINE = (
    "3:07 a.m., my light on Maya's labelled tiramisu vanishing by spoonful "
    "— 'just levelling it,' he mumbled. Breakfast blames Biscuit, who can't even open lids."
)


def main() -> None:
    # The grader reads /output/entry.txt; locally the same line goes to stdout
    # so the entry can be eyeballed without a sandbox.
    output_dir = "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
        with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        pass  # read-only root locally: stdout below still carries the line
    print(LINE)


if __name__ == "__main__":
    main()

"""Write the one-line recipe entry for the make.fun bounty.

The dish uses exactly three ingredients: chicken thighs, honey, and lemon.
Its expensive-tasting trick is rendering the skin from a cold pan for a
shattering crust, then finishing with a reduced honey-lemon glaze.
"""

import os


RECIPE = (
    "Chicken thighs skin-down in a cold pan, undisturbed 8 minutes till "
    "shatter-crisp; flip, brush with honey-lemon reduced to a sticky "
    "amber bistro gloss."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as entry_file:
        entry_file.write(RECIPE)


if __name__ == "__main__":
    main()

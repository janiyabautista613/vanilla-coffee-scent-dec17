# SPDX-License-Identifier: MIT
"""Write the luxury vanilla-coffee room scent recipe to /output/entry.txt."""

import os

ENTRY = """Velvet Vanilla Espresso
750 ml water; 30 g medium-roast coffee beans, cracked; 1 vanilla pod (3 g), split, scraped; 8 g demerara sugar; 2 g cocoa; 3 g cinnamon stick; 4 g orange zest (no pith); 0.5 g salt.
1. Toast beans and cinnamon in a dry pan, medium-low, 90 seconds, till fragrant, not smoking.
2. Add water, sugar, cocoa, zest and salt; stir, heat to steaming (about 85C), never boiling.
3. Lower heat, add vanilla seeds and pod; simmer uncovered 25 minutes. Top up 100 ml water every 20 minutes; use within 2 hours.
Scent: salt-tamed espresso folded into creamy vanilla, cocoa and amber sugar, lifted by orange and cinnamon - a hotel lounge after dessert, neither note dominating.
Room scent only: never drink or apply to skin. Ventilate, never leave unattended, keep from children/pets.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

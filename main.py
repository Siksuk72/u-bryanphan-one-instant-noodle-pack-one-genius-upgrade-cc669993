#!/usr/bin/env python3
"""Write the entry sentence for the instant-noodle upgrade bounty.

The program writes exactly one plain-text sentence (max 180 characters)
to /output/entry.txt: a single real-world upgrade that turns one packet
of instant noodles into a restaurant-grade bowl.
"""

from pathlib import Path

# Second-pass note: the upgrade is one pot, one spoon, no extra shopping.
SENTENCE = "Melt a knob of butter and a spoonful of miso into the just-made broth and watch it turn glossy, savoury and silk-smooth \u2014 a ramen-shop bowl from one packet."

def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(SENTENCE, encoding="utf-8")

if __name__ == "__main__":
    main()

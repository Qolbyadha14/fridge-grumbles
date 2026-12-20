"""What the Fridge Grumbles at 2 AM - entry v2.

Angle-switch after v1 (temperature dial left at 9) placed
#861/4,088 in Round 1: a fresh saturation scan of 6,975 field
titles showed cheese/pickle/leftover/cake families saturated,
while the wobble/shim vehicle was nearly untouched (shim 1,
wobble 0, tilt 0). This entry keeps the fridge's own petty,
years-long grudge voice: shimmed with a folded pizza menu in
2019, still rocking at 2 AM, with the concrete count of rocks
and the twist saved for the final clause.
"""

import os

ENTRY = (
    "You shimmed my front-left foot with a folded pizza menu "
    "in 2019, so at 2 AM I still rock three times, sigh once, "
    "and tip your milk over."
)

TITLE = "Shimmed With a Pizza Menu"


def main() -> None:
    assert 1 <= len(ENTRY) <= 139, len(ENTRY)
    assert "\n" not in ENTRY
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    with open(path, encoding="utf-8") as fh:
        written = fh.read()
    assert written == ENTRY + "\n"
    print(TITLE)
    print(ENTRY)
    print(f"{len(ENTRY)}/139 chars, one line")


if __name__ == "__main__":
    main()

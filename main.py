# SPDX-License-Identifier: MIT
import os

ENTRY = "I didn't vanish \u2014 three ribs snapped, my tip rusted off in your trunk, and when the wind offered me a promotion to kite, I didn't even ask about dental."

def main():
    # One line only, in the umbrella's own voice, inside the 280-char gate.
    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    assert "\n" not in ENTRY
    assert ENTRY.strip() == ENTRY
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()

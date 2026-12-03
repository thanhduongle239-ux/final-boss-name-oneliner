#!/usr/bin/env python3
"""Name the Final Boss - one-liner entry for make.fun.

The name: "Vexarion, the Unwritten End". It works as a final boss name
because it carries both a proper name (Vexarion, invented, with the
vex- root suggesting torment) and an epithet (the Unwritten End) that
tells the player what this boss is: the ending that was never written,
the story that refuses to close. A final boss should feel like the end
of all endings, and this one names exactly that. Short enough to fit
on a health bar, strange enough to remember.

Writes the single name (under the 199 limit) to /output/entry.txt,
where the judge reads it.
"""
import os

LINE = "Vexarion, the Unwritten End"

def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Confirm the name fits the 199-char gate before the judge sees it.
    assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} chars"
    print(f"Wrote {len(LINE)} chars to {path}")

if __name__ == "__main__":
    main()

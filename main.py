"""One-sentence excuse from a broken umbrella, written to /output/entry.txt.

Shortlist considered (all first-person, shameless, almost reasonable):
- a five-dollar canopy expected to argue with the weather like a lawyer
- left dripping in the hallway for three winters, folded where it rusted
- sprinted for the 8:10 bus and used as a sail with a handle
- 'windproof' meaning one polite gust, not a flooded crosswalk charge
- shaken over the office carpet, apologized to everyone except the umbrella
- opened indoors 'just to check', lent to a cousin, performance review
- bought at a petrol station for less than a coffee, priced correctly
- flipped toward bus splashes like a satellite dish hunting for a signal

The petrol-station line won, sharpened with the sprint, the sideways gust
and the nine o'clock meeting: the excuse sounds almost reasonable, and
the punchline lands in the final clause.
"""

import os

LINE = (
    "You bought me at a petrol station for less than your coffee, then "
    "sprinted me into a sideways gust on the way to your nine o'clock "
    "meeting, so I did not break—I was finally priced correctly."
)


def validate(line: str) -> str:
    """Enforce the gate: UTF-8, one line, 1-200 characters, one sentence."""
    if not 1 <= len(line) <= 200:
        raise ValueError(f"line is {len(line)} characters, limit is 200")
    if "\n" in line or line.strip() != line:
        raise ValueError("line must be a single unpadded line")
    if not line.endswith(".") or line.count(".") != 1:
        raise ValueError("line must be exactly one sentence")
    line.encode("utf-8")
    return line


def main() -> None:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()

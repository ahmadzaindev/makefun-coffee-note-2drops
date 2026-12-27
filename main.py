#!/usr/bin/env python3
"""Two Drops Left: The Passive-Aggressive Coffee Machine Note — best line."""
import os

MAX_LEN = 180

CANDIDATES = [
    "Thank you to whoever left exactly two drops: the pot is technically not empty, which I assume was the entire goal.",
    "To the kind soul who left two drops, I used one for coffee and saved the other for the next victim.",
    "A heartfelt thanks for the two drops: I split them between my mug and my will to live.",
    "Please know your two drops are being preserved as an office heirloom, since nobody can drink a museum exhibit.",
    "Whoever left two drops, congratulations: the pot is now a hydration station for one very small ant.",
]

CONCRETE = ["two drops", "pot", "mug", "heirloom", "museum", "ant",
            "next victim"]
TWIST = ["entire goal", "next victim", "will to live", "museum exhibit",
         "small ant"]
FILLER = ["really", "very", "just", "kind soul"]
POLITE = ["thank you", "heartfelt thanks", "please know"]


def score(line):
    s = 0.0
    low = line.lower()
    s += 3 * sum(w in low for w in CONCRETE)
    s += 2 * sum(ch.isdigit() for ch in line)
    tail = low[len(low) * 2 // 3:]
    s += 6 * sum(w in tail for w in TWIST)
    s -= 2 * sum(w in low.split() for w in FILLER)
    if ":" in line:  # polite setup, then the sting
        s += 4
    s += 5 * sum(w in low for w in POLITE)  # impeccably polite surface
    s += min(len(line), MAX_LEN) / 20.0
    if len(line) > MAX_LEN:
        s -= 100
    return s


def main():
    best = max(CANDIDATES, key=score)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(best + "\n")
    try:
        with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt"),
                  "w", encoding="utf-8") as f:
            f.write(best + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()

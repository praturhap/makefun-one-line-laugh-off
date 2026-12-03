"""The One-Line Laugh-Off entry.

Writes a single deterministic joke line (no trailing newline) to
/output/entry.txt. Stdlib only; no randomness, network, or time.
"""
import os

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

ENTRY = "My fern didn't die of neglect. It quit, and I mistook its two weeks' notice for a few brown leaves."

os.makedirs(OUTPUT_DIR, exist_ok=True)
with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
    f.write(ENTRY)

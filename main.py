import os

ENTRY = "My fern didn't die of neglect. It quit, and I mistook its two weeks' notice for a few brown leaves."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(ENTRY)

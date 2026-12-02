import os

LINE = "Mercury leaves retrograde on Tuesday. Your production bug, unfortunately, just got tenure."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")

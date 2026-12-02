import os

LINE = "Day nine without water: I am wilting in the good light so you have to watch."

assert 1 <= len(LINE) <= 140 and LINE.strip()

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
    f.write(LINE)

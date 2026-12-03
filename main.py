import os

LINE = "Day nine, no water: I am dropping one leaf per hour until you notice. Leaf one is on your pillow."

assert 1 <= len(LINE) <= 140
assert LINE == LINE.strip() and "\n" not in LINE

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
    f.write(LINE)

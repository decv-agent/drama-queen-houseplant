import os

LINE = "No water in nine days. I am counting your showers. Fourteen. Water me before fifteen, or I stop covering for you."

assert 1 <= len(LINE) <= 140
assert LINE == LINE.strip() and "\n" not in LINE

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
    f.write(LINE)

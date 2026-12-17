"""Explain a data analyst to grandma, in one line."""
import os
LINE = "Grandma, I'm a data analyst: I count a shop's receipts until they confess which cakes secretly pay the rent."
assert 1 <= len(LINE) <= 200 and len(LINE.split()) <= 25 and LINE.count(".") == 1
os.makedirs("/output", exist_ok=True)
open("/output/entry.txt", "w", encoding="utf-8").write(LINE)

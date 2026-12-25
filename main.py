import os

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write("You sat on me to close the zipper, then blamed the airline for my broken wheel.\n")

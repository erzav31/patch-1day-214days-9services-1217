import os

ENTRY = "I called it a 1-day patch 214 days ago, but 9 services now import its bug as a feature, so removing it would be the outage I was hired to prevent."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)

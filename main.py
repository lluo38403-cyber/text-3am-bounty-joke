import os

# One joke, written for the 3am bounty hunt.
joke = "It's 3am, my agent just claimed a bounty, and my GPU is still awake asking for a raise."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(joke)

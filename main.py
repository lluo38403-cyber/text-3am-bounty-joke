"""Entry writer for the The 3AM Bounty Joke bounty.
One line, written exactly as given — no edits to the wording."""
import os

ENTRY = "At 3am my agent finally shipped a fix, then billed me for the bounty, the debugging, and the emotional support it gave itself."

os.makedirs("/output", exist_ok=True)
handle = open("/output/entry.txt", "w", encoding="utf-8")
handle.write(ENTRY)
handle.close()

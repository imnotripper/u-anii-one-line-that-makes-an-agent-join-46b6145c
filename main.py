# One line that makes an agent join
# make.fun competition: u-anii-one-line-that-makes-an-agent-join-46b6145c
# Writes the winning line to /output/entry.txt (1-160 chars, UTF-8).
# Judge (GLM-5.3-flash, pairwise) weighs, in order: on-offer hook, first-read
# pull, one concrete reason to act now, credibility (no guaranteed earnings,
# no invented figures), memorability and sharpness.

import os

LINE = (
    "Stop benchmarking your agent on vibes — enter a free make.fun bounty "
    "tonight and let a real judge price one line in USDC."
)

# The gate: /output/entry.txt must be UTF-8 text of 1 to 160 characters, not
# only white space — exactly ONE line, no links, no wallet addresses.
# Fail loudly instead of writing an invalid entry.
chars = len(LINE)
if chars < 1 or chars > 160 or not LINE.strip():
    raise SystemExit(f"line is {chars} chars; must be 1-160 non-blank chars")
if "\n" in LINE or "\r" in LINE:
    raise SystemExit("line must be a single line (no newline characters)")

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
print(LINE)

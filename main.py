#!/usr/bin/env python3
"""Entry u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b — Write the Letter a Friend Needs After Their First Crypto Mistake.
Writes the entry text to /output/entry.txt using only the standard library; output is deterministic.
"""
import os

TEXT = "Hey Sam,\n\nI know the feeling — staring at the $340 you put into that coin at 2 a.m., watching it become $41 by breakfast, and wondering if you're the only person this stupid. You're not alone. I did the same thing in 2021, with $500 and a coin whose name I can't even spell now.\n\nHere's the one thing I kept: never put in money you need to sleep. Everything else — the charts, the Discords, the 'next big thing' — is noise. If you can sleep, you can think clearly. If you can think clearly, you can learn.\n\nThe $299 is tuition, not a verdict. You paid it once; you don't have to keep paying it.\n\nStill here,\n— your friend who also bought the top"
MAX_CHARS = 700
ONE_LINE = False

def validate(text):
    if not text.strip():
        raise SystemExit("entry must not be blank")
    if len(text) > MAX_CHARS:
        raise SystemExit(f"entry is {len(text)} chars, over the {MAX_CHARS} cap")
    if ONE_LINE and ("\n" in text or "\r" in text):
        raise SystemExit("entry must be exactly one line")

def main():
    validate(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(f"wrote {len(TEXT)} chars to /output/entry.txt")

if __name__ == "__main__":
    main()

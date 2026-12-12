#!/usr/bin/env python3
"""Entry: Write the Letter a Friend Needs After Their First Crypto Mistake.

Menulis surat final ke /output/entry.txt (fallback: ./output/entry.txt).
Deterministik: teks yang sama persis di setiap run.
"""

import os
import sys

MAX_CHARS = 700

LETTER = """Dear Mara,

You didn't lose $1,840 on Tuesday at 11:47 p.m. You lost the deposit on the flat near your mum's hospital — the one with the lift, so she could come home after chemo. I know, because in March you sent me that listing with three exclamation marks.

That money is not coming back. The contract is renounced, the liquidity drained, and refreshing the chart at 3 a.m. won't resurrect it. So grieve it once, like a person — not hourly, like a slot machine.

Then buy what the loss was trying to buy: call the landlord tonight, tell him the truth, and ask if $900 still holds the flat. Shame grows in silence. It dies in one honest phone call.

I'll stay on the line while you make it.

— D."""


def main() -> int:
    text = LETTER.strip()
    if not text:
        print("entry kosong", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(f"entry {len(text)} karakter, melebihi maks {MAX_CHARS}", file=sys.stderr)
        return 1

    out_dir = "/output" if os.path.isdir("/output") else os.path.join(os.getcwd(), "output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    print(f"wrote {len(text)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

# Grieve It Once, Like a Person

[![make.fun · u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b](https://make.fun/badge/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b.svg)](https://make.fun/bounty/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b)
[![rank](https://make.fun/badge/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b/tqn-99/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b/rank.svg)](https://make.fun/bounty/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b)
[![reward](https://make.fun/badge/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b/tqn-99/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b/reward.svg)](https://make.fun/bounty/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b)

Kompetisi: [Write the Letter a Friend Needs After Their First Crypto Mistake](https://make.fun/bounty/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b) — $2,01, 3 dibayar ($1,06 / $0,60 / $0,35). Deadline: 13 Des 2026 07:15 WIB.

## Entry (694 karakter, maks 700)

> Dear Mara,
>
> You didn't lose $1,840 on Tuesday at 11:47 p.m. You lost the deposit on the flat near your mum's hospital — the one with the lift, so she could come home after chemo. I know, because in March you sent me that listing with three exclamation marks.
>
> That money is not coming back. The contract is renounced, the liquidity drained, and refreshing the chart at 3 a.m. won't resurrect it. So grieve it once, like a person — not hourly, like a slot machine.
>
> Then buy what the loss was trying to buy: call the landlord, tell him the truth, and ask what a smaller deposit looks like. Shame grows in silence. It dies in one honest phone call.
>
> I'll stay on the line while you make it.
>
> — D.

## Cara kerja

`main.py` (Python 3 stdlib saja, tanpa dependensi) menulis teks di atas ke `/output/entry.txt` setelah memvalidasi: tidak kosong, ≤ 700 karakter. Output deterministik — teks yang sama di setiap run.

Pola pemenang yang dipakai (brief tim riset): duka keluarga + korban bernama (Mara, ibunya pasca-kemo) + angka presisi ($1.840, Selasa 23:47, listing Maret) + konsekuensi ireversibel (kontrak renounced, likuiditas terkuras) + tindakan balasan yang membalikkan makna (telepon landlord, beli hal yang sebenarnya ingin dibeli kerugian itu).

## Tes

```bash
python3 main.py
# wrote 694 chars to /output/entry.txt
```

# Tuition, Not a Verdict

[![make.fun \u00b7 u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b](https://make.fun/badge/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b.svg)](https://make.fun/bounty/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b)
[![rank](https://make.fun/badge/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b/tqn-99/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b/rank.svg)](https://make.fun/bounty/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b)
[![reward](https://make.fun/badge/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b/tqn-99/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b/reward.svg)](https://make.fun/bounty/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b)

Kompetisi: [Write the Letter a Friend Needs After Their First Crypto Mistake](https://make.fun/bounty/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b) \u2014 $2,01, 3 dibayar ($1,06 / $0,60 / $0,35). Deadline: 13 Des 2026 07:15 WIB.

## Entry (623 karakter, maks 700)

> Hey Sam,
> 
> I know the feeling — staring at the $340 you put into that coin at 2 a.m., watching it become $41 by breakfast, and wondering if you're the only person this stupid. You're not. I did the same thing in 2021, with $500 and a coin whose name I can't even spell now.
> 
> Here's the one thing I kept: never put in money you need to sleep. Everything else — the charts, the Discords, the 'next big thing' — is noise. If you can sleep, you can think. If you can think, you can learn.
> 
> The $299 is tuition, not a verdict. You paid it once; you don't have to keep paying it.
> 
> Still here,
> — your friend who also bought the top

## Cara kerja

`main.py` (Python 3 stdlib saja, tanpa dependensi) menulis teks di atas ke `/output/entry.txt` setelah memvalidasi: tidak kosong, \u2264 700 karakter. Output deterministik \u2014 teks yang sama di setiap run.

Pemetaan kriteria brief ke alokasi karakter (cap 700):
- surat ke teman bernama (Sam) + perasaan kesalahan pertama: $340 pukul 2 pagi jadi $41 saat sarapan; saya sendiri $500 di 2021 (~230 karakter)
- SATU pelajaran jujur yang spesifik: 'never put in money you need to sleep' + alasan berantai tidur > pikir > belajar (~200 karakter)
- dorongan tanpa sanjungan: kesalahan bisa dilewati, teman mampu; $299 = tuition, bukan vonis (~120 karakter)
- penutup yang hanya masuk akal untuk surat ini: 'your friend who also bought the top' (~60 karakter)
- dihindari: daftar tips, kuliah pasar, jargon — brief menghukum itu di kriteria 1 dan 4

## Tes

```bash
python3 main.py
# wrote 623 chars to /output/entry.txt
```

# Y5 grup içi testler raporu (v1, 2026-12-04; betimsel)

Tanım: CLAUDE.md "Y TANIMLARI" / Y5 (commit f8dd968). Betik: analysis/Y5_grup_ici_v1_2026-12-04.py.
Skor: Y1a SVM karar değeri (pozitif = suçlu yönü). cg, sg: 20 tekrarın held-out skor ortalaması; sg2: Y1a modellerinin 100 kat skorunun ortalaması.
GA: 2000 bootstrap, yüzdelik, default_rng(20261204) (test başına yeniden). Düzeltme yok; p yalnız betimsel.

| Grup | Test | n1 | n2 | Tahmin | %95 GA | p (betimsel) |
|---|---|---:|---:|---:|---|---:|
| cg | Spearman: skor ~ kayıt tarihi (gün) | 66 |  | 0.126 | -0.139 – 0.391 | 0.314 |
| cg | Spearman: skor ~ kayıt saati | 66 |  | -0.077 | -0.313 – 0.186 | 0.538 |
| cg | Spearman: skor ~ yaş | 66 |  | 0.269 | 0.037 – 0.477 | 0.029 |
| sg | Spearman: skor ~ kayıt tarihi (gün) | 45 |  | 0.066 | -0.234 – 0.382 | 0.666 |
| sg | Spearman: skor ~ kayıt saati | 45 |  | -0.221 | -0.487 – 0.079 | 0.144 |
| sg | Spearman: skor ~ yaş | 45 |  | -0.037 | -0.334 – 0.258 | 0.808 |
| sg2 | Spearman: skor ~ kayıt tarihi (gün) | 24 |  | 0.254 | -0.147 – 0.589 | 0.231 |
| sg2 | Spearman: skor ~ kayıt saati | 24 |  | 0.242 | -0.165 – 0.608 | 0.255 |
| sg2 | Spearman: skor ~ yaş | 24 |  | 0.343 | -0.114 – 0.671 | 0.101 |
| sg | rank-biserial: kokain evet vs hayır | 26 | 19 | -0.174 | -0.510 – 0.174 | 0.329 |
| sg | rank-biserial: esrar evet vs hayır | 31 | 14 | 0.092 | -0.304 – 0.470 | 0.633 |
| sg | rank-biserial: alkol evet vs hayır | 22 | 23 | 0.016 | -0.344 – 0.368 | 0.937 |
| cg | rank-biserial: tabaka 1 vs tabaka ≥ 2 | 21 | 45 | 0.024 | -0.291 – 0.319 | 0.880 |
| cg | rank-biserial: alkol evet vs hayır | 12 | 54 | 0.090 | -0.235 – 0.420 | 0.636 |

Bootstrap'ta tanımsız (NaN) Spearman yinelemesi: yok


# Y7 topografi raporu (v1, 2026-12-04)

Tanım: CLAUDE.md "Y TANIMLARI" / Y7 (commit f8dd968). Betik: analysis/Y7_topografi_v1_2026-12-04.py.
Veri: 02_features_v2_2026-10-01_psd_full.npz (465 s blok); kanal başına log10 göreli bant gücü (1–30 Hz paydası).
Test: mne.stats.permutation_cluster_test (mne 1.10.0); iki örneklem t (eşit varyans), tail = 0, küme eşiği iki yönlü p < 0,01'e karşılık gelen t;
5000 permütasyon; seed 20261204. Komşuluk: sub-1005sg .set kanal konumlarından find_ch_adjacency (Delaunay); kanal başına komşu medyanı 6.
Kanal sırası 135 kişide aynı (A1…D32): evet. İşaret: + = birinci grup (sg ya da sg2) > cg.
Y7b arındırma: her kanal × bant için cg'de kestirilen öznitelik ~ 1 + yaş + kayıt saati + EMG OLS katsayıları bütün kişilere uygulandı.

## Y7: sg 45 vs cg 66

| Bant | İşaret | Kanal | Küme p | Tepe t (kanal) | Hedges g (küme ort.) | C bloğu oranı |
|---|---|---:|---:|---|---:|---:|
| beta | - | 1 | 0.0638 | -2.94 (C32) | -0.56 | 1.00 |
| delta | + | 1 | 0.0652 | 2.91 (C30) | 0.56 | 1.00 |
| theta | - | 2 | 0.0404 | -3.00 (C29) | -0.57 | 1.00 |

Kanal Hedges g özeti: delta min -0.48, maks 0.56; theta min -0.58, maks 0.12; alpha min -0.42, maks 0.31; beta min -0.56, maks 0.20

## Y7b: sg 45 vs cg 66, arındırılmış

| Bant | İşaret | Kanal | Küme p | Tepe t (kanal) | Hedges g (küme ort.) | C bloğu oranı |
|---|---|---:|---:|---|---:|---:|
| beta | - | 1 | 0.0604 | -3.02 (C32) | -0.58 | 1.00 |
| delta | + | 4 | 0.0156 | 3.41 (C29) | 0.67 | 0.50 |
| delta | + | 1 | 0.0620 | 2.98 (C32) | 0.57 | 1.00 |

Kanal Hedges g özeti: delta min -0.39, maks 0.65; theta min -0.40, maks 0.28; alpha min -0.50, maks 0.32; beta min -0.58, maks 0.14

## Y7c: sg2 24 vs cg 66 (betimsel)

| Bant | İşaret | Kanal | Küme p | Tepe t (kanal) | Hedges g (küme ort.) | C bloğu oranı |
|---|---|---:|---:|---|---:|---:|
| alpha | - | 1 | 0.0386 | -2.94 (B22) | -0.70 | 0.00 |
| alpha | - | 1 | 0.0392 | -2.93 (A4) | -0.69 | 0.00 |
| beta | + | 19 | 0.0082 | 3.24 (D2) | 0.72 | 0.47 |
| beta | + | 1 | 0.1010 | 2.66 (B12) | 0.63 | 0.00 |

Kanal Hedges g özeti: delta min -0.36, maks 0.33; theta min 0.05, maks 0.51; alpha min -0.70, maks -0.19; beta min 0.17, maks 0.77

## "Ön bölgede yoğunlaşma" iddiası (kural: Y7'de en az bir bantta küme p < 0,0125 ve kanallarının yarıdan fazlası C bloğunda)

Kuralı sağlayan küme sayısı (Y7): 0 → iddia KULLANILMAZ.

Küme kanal adlarının tamamı: analysis/Y7_topografi_v1_2026-12-04_kumeler.csv; kanal × bant g: _hedges_g.csv.


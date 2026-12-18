# Y-F doğrulama raporu (v1, 2026-12-04)

Tanım: CLAUDE.md "Y TANIMLARI" / Y-F (commit f8dd968). Betik: analysis/YF_ozellik_v1_2026-12-04.py.

## Öznitelikler

- Dosya: analysis/YF_ozellik_v1_2026-12-04_features.npz; 135 kişi (sg 45, sg2 24, cg 66; 02 psd_full sırası = alfabetik), kişi başına 4 satır.
- LB_B: uzun blok göreli güç (07de.longblock_B içe aktarıldı). LB_A: uzun blok log10 mutlak güç (07de'de A fonksiyonu yok;
  aynı kesit, Welch ve bantlarla bu betikte hesaplandı; formül 07.subject_features'taki A).
- EP_A, EP_B: acq-epochs C1, O1, C2, O2 (07.subject_features içe aktarıldı). Sütun = bant × 128 + kanal.
- Kanal sırası (preprocessed .set chanlocs) 135 kişide ilk kişiyle aynı: 135/135 (ilk/son: A1 … D32).

## Öznitelik doğrulaması (eşik maks |fark| ≤ 1e-10)

| Kayıtlı dosya | Anahtar | Ortak kişi | Kayıtlı kişi | Maks \|fark\| | Birebir eşit değer |
|---|---|---:|---:|---:|---:|
| 07de_longblock_features | B → LB_B | 100 | 100 | 0.00e+00 | 204800/204800 |
| 07f_sg2_longblock_features | B → LB_B | 24 | 24 | 0.00e+00 | 49152/49152 |
| 07_features | A → EP_A | 100 | 100 | 0.00e+00 | 204800/204800 |
| 07_features | B → EP_B | 100 | 100 | 0.00e+00 | 204800/204800 |
| 07de_sg2_features | A → EP_A | 24 | 25 | 0.00e+00 | 49152/49152 |
| 07de_sg2_features | B → EP_B | 24 | 25 | 0.00e+00 | 49152/49152 |

**Sonuç: GEÇTİ**

## Yöntem doğrulaması (CTV)

CTV (analysis/Y_ctv_v1_2026-12-04.py, kind = "svc" = M7.nested'deki P) 07e'nin 100 kişisiyle (kayıtlı 07de uzun blok
npz'si, 07 kişi sırası, kişi indeksi grup) ve hedef 07f'nin 24 sg2'siyle, tohum M7.SEED + r (r = 0–19) çalıştırıldı.
Süre: 13 s (15 işçi).

| Kontrol | Karşılaştırılan | Maks \|fark\| | Eşik | Sonuç |
|---|---:|---:|---:|---|
| (1) kat transfer AUC = 07f ckpt_tr_real auc_sg2_24 | 100 kat | 0.00e+00 | 1e-12 | GEÇTİ |
| (2) tekrar kişi AUC'si = 07de ckpt_real 07e | 20 tekrar | 0.00e+00 | 1e-12 | GEÇTİ |

Gerçek değerler: kaynak AUC ortalaması 0.7455 (kayıtlı 0.7455); transfer AUC ortalaması 0.5817 (kayıtlı 0.5817).

**Sonuç: (1) ve (2) GEÇTİ. CTV, M7.nested ve M7C.transfer ile aynı modelleri üretiyor.**

Ek kontrol (Y6 kanal–SVM–elemesiz hücresi = Y1a) Y6 çalıştırmasında yapılır ve Y6 raporuna yazılır.


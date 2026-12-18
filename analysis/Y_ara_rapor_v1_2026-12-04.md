# Y ara rapor (v1, 2026-12-04): gerçek çalıştırmalar, permütasyonsuz

Tanım: CLAUDE.md "Y TANIMLARI" (commit f8dd968). Betikler: Y_calistir_v1_2026-12-04.py (--stage real), Y_rapor_v1_2026-12-04.py (--mode ara).
AUC = tekrar ortalaması kişi AUC'si (20 tekrar; tohum M7.SEED + r). GA: sınıf içi tabakalı kişi bootstrap'ı, 2000, default_rng(20261204);
her yinelemede 20 tekrarın AUC'si aynı yeniden örneklemle; model yeniden eğitilmez (GA model eğitimi oynaklığını içermez).
Ek metrikler: kişi düzeyi, eşik 0, pozitif = suçlu; tekrar ortalaması. p değerleri permütasyonlardan sonra son raporda.

## Y1, Y2, Y4, Y8

| Analiz | Tanım | n+ / n− | AUC (tekrar ort.) | %95 GA | Tekrar aralığı | Ort. skordan AUC | BA | Duyarlılık | Özgüllük | F1 | GD |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Y1a | sg vs cg; S111; uzun blok B | 45 / 66 | 0.766 | 0.690–0.832 | 0.717–0.808 | 0.811 | 0.658 | 0.456 | 0.861 | 0.548 | 0.609 |
| Y1b | sg vs cg; S111; göz kapalı epoklar (C1 + C2) B | 45 / 66 | 0.686 | 0.612–0.751 | 0.635–0.751 | 0.763 | 0.602 | 0.414 | 0.790 | 0.479 | 0.679 |
| Y1c | sg vs cg; S111; göz açık epoklar (O1 + O2) B | 45 / 66 | 0.732 | 0.652–0.801 | 0.648–0.784 | 0.780 | 0.660 | 0.529 | 0.791 | 0.575 | 0.592 |
| Y1d | sg vs cg; S111; bütün epoklar B | 45 / 66 | 0.758 | 0.686–0.818 | 0.699–0.818 | 0.818 | 0.656 | 0.454 | 0.858 | 0.545 | 0.611 |
| Y1e | sg vs cg; S111; uzun blok A | 45 / 66 | 0.836 | 0.756–0.901 | 0.800–0.862 | 0.849 | 0.719 | 0.573 | 0.865 | 0.647 | 0.509 |
| Y2 | (sg + sg2) vs cg; S135; uzun blok B | 69 / 66 | 0.661 | 0.584–0.730 | 0.608–0.720 | 0.688 | 0.608 | 0.596 | 0.621 | 0.608 | 0.629 |
| Y4a | yalnız yaş + saat + EMG; L2 LR | 45 / 66 | 0.658 | 0.553–0.751 | 0.627–0.699 | 0.654 | 0.592 | 0.330 | 0.853 | 0.426 | 0.712 |
| Y4b | uzun blok B + üç değişken (her zaman içeride); SVC | 45 / 66 | 0.754 | 0.679–0.817 | 0.712–0.793 | 0.810 | 0.647 | 0.450 | 0.843 | 0.535 | 0.622 |
| Y4c | uzun blok B, kontrollerde arındırılmış (pipeline içinde); SVC | 45 / 66 | 0.745 | 0.674–0.807 | 0.695–0.818 | 0.830 | 0.661 | 0.493 | 0.829 | 0.564 | 0.596 |
| Y8a | uzun blok B; C bloğu çıkarılmış (384) | 45 / 66 | 0.708 | 0.624–0.784 | 0.666–0.746 | 0.731 | 0.623 | 0.418 | 0.827 | 0.499 | 0.657 |
| Y8b | uzun blok B; yalnız A bloğu (128) | 45 / 66 | 0.550 | 0.465–0.632 | 0.514–0.627 | 0.564 | 0.518 | 0.254 | 0.781 | 0.317 | 0.799 |

## Y3 (Y1a modelleri; hedef sg2 24) ve Y3b (kaynak sg2 vs cg; hedef sg 45)

| Analiz | S̄ (GA) | T̄ (GA) | Δ = S̄ − T̄ (GA) | Bootstrap p (Δ ≤ 0) | TRR (GA) |
|---|---|---|---|---:|---|
| Y3 | 0.769 (0.704–0.831) | 0.586 (0.466–0.699) | 0.183 (0.071–0.303) | 0.0020 | 0.319 (-0.130–0.731) |
| Y3b | 0.568 (0.477–0.661) | 0.523 (0.454–0.595) | 0.045 (-0.052–0.143) | 0.193 | 0.344 (-3.676–3.814) |

Y3b iç içe AUC (sg2 vs cg): 0.567 (0.478–0.662).

## Y4 eşleştirilmiş farklar (tekrar bazında; GA aynı yeniden örneklemle)

| Fark | Ortalama | %95 GA | Tekrar aralığı |
|---|---:|---|---|
| Y4b − Y4a | 0.096 | -0.002–0.197 | 0.039–0.136 |
| Y4b − Y1a | -0.012 | -0.035–0.011 | -0.058–0.027 |

## Y6 çözünürlük

| Analiz | Tanım | n+ / n− | AUC (tekrar ort.) | %95 GA | Tekrar aralığı | Ort. skordan AUC | BA | Duyarlılık | Özgüllük | F1 | GD |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Y6_kanal_svc_yok | çözünürlük kanal, SVC, kanal eleme yok | 45 / 66 | 0.766 | 0.690–0.832 | 0.717–0.808 | 0.811 | 0.658 | 0.456 | 0.861 | 0.548 | 0.609 |
| Y6_kanal_lr_yok | çözünürlük kanal, LR, kanal eleme yok | 45 / 66 | 0.763 | 0.681–0.834 | 0.711–0.809 | 0.796 | 0.683 | 0.537 | 0.830 | 0.600 | 0.561 |
| Y6_kanal_svc_var | çözünürlük kanal, SVC, kanal eleme var | 45 / 66 | 0.746 | 0.669–0.811 | 0.658–0.792 | 0.786 | 0.651 | 0.462 | 0.839 | 0.543 | 0.615 |
| Y6_kanal_lr_var | çözünürlük kanal, LR, kanal eleme var | 45 / 66 | 0.718 | 0.637–0.796 | 0.636–0.785 | 0.746 | 0.652 | 0.500 | 0.804 | 0.559 | 0.606 |
| Y6_bolge_svc_yok | çözünürlük bolge, SVC, kanal eleme yok | 45 / 66 | 0.669 | 0.579–0.752 | 0.597–0.717 | 0.687 | 0.605 | 0.492 | 0.717 | 0.515 | 0.659 |
| Y6_bolge_lr_yok | çözünürlük bolge, LR, kanal eleme yok | 45 / 66 | 0.592 | 0.494–0.682 | 0.554–0.632 | 0.605 | 0.538 | 0.340 | 0.736 | 0.393 | 0.755 |
| Y6_bolge_svc_var | çözünürlük bolge, SVC, kanal eleme var | 45 / 66 | 0.690 | 0.605–0.771 | 0.631–0.732 | 0.712 | 0.614 | 0.496 | 0.733 | 0.523 | 0.649 |
| Y6_bolge_lr_var | çözünürlük bolge, LR, kanal eleme var | 45 / 66 | 0.584 | 0.485–0.676 | 0.513–0.630 | 0.597 | 0.529 | 0.342 | 0.717 | 0.389 | 0.761 |
| Y6_global_svc_yok | çözünürlük global, SVC, kanal eleme yok | 45 / 66 | 0.663 | 0.571–0.751 | 0.613–0.710 | 0.670 | 0.591 | 0.391 | 0.792 | 0.460 | 0.694 |
| Y6_global_lr_yok | çözünürlük global, LR, kanal eleme yok | 45 / 66 | 0.488 | 0.385–0.585 | 0.419–0.541 | 0.483 | 0.489 | 0.069 | 0.908 | 0.114 | 0.902 |
| Y6_global_svc_var | çözünürlük global, SVC, kanal eleme var | 45 / 66 | 0.672 | 0.583–0.763 | 0.599–0.709 | 0.684 | 0.609 | 0.418 | 0.801 | 0.488 | 0.670 |
| Y6_global_lr_var | çözünürlük global, LR, kanal eleme var | 45 / 66 | 0.486 | 0.385–0.583 | 0.407–0.544 | 0.487 | 0.492 | 0.070 | 0.914 | 0.116 | 0.901 |
| Y6_ref_roi14_lr | referans: 14 ROI özniteliği (02 v3) + L2 LR | 45 / 66 | 0.562 | 0.469–0.653 | 0.495–0.611 | 0.589 | 0.527 | 0.297 | 0.757 | 0.356 | 0.777 |

Ek kontrol Y6 kanal–SVC–elemesiz = Y1a: tekrar AUC maks |fark| 0.00e+00, kişi skoru maks |fark| 0.00e+00 → GEÇTİ.
Kanal − bölge (elemesiz): SVC 0.096, LR 0.171.

Y6 NaN hücre sayısı (öznitelik matrisi): {('kanal', 'yok'): 0, ('kanal', 'var'): 7872, ('bolge', 'yok'): 0, ('bolge', 'var'): 0, ('global', 'yok'): 0, ('global', 'var'): 0}.

Y5 ve Y7 ayrı raporlarda (Y5_grup_ici_rapor, Y7_topografi_rapor). Y9 gerçek çalıştırması Y9 son raporunda.


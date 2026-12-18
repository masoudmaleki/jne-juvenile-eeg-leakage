# Y10 raporu (v1, 2026-12-05): doğrulama düzeyi

Tanım: CLAUDE.md "Y EK TANIMLARI" (commit 82aa163; betimsel, karar kuralı yok). Betik: Y10_seviye_v1_2026-12-05.py.
Kesim düzeyi: aynı kişinin 4 parçası eğitim ve test katlarına dağılabilir (grup bilgisi kullanılmadı); P'nin adımları ve ızgarası aynı.

| Düzey | Ölçüt | Değer | Tekrar aralığı | %95 GA | Karıştırılmış etiket ort. (2,5–97,5) | N |
|---|---|---:|---|---|---|---:|
| kesim (Y10; satır düzeyi bölme) | kişi AUC | 1.000 | 1.000–1.000 | — | 0.999 (0.980–1.000) | 200 |
| kesim (Y10; satır düzeyi bölme) | satır AUC | 0.999 | 0.998–1.000 | — | 0.992 (0.977–0.998) | 200 |
| kişi (Y1a; kişi düzeyi bölme) | kişi AUC | 0.766 | 0.717–0.808 | 0.690–0.832 | 0.486 | 1000 |
| kohort (Y3 T̄; held-out cg vs sg2) | T̄ | 0.586 | — | 0.466–0.699 | 0.507 | 1000 |

Y1a ve Y3 satırları kayıtlı CSV'lerden okundu (yeniden hesaplanmadı). Y1a sıfır ortalaması: 1000 permütasyonun tekrar ortalaması AUC'si; Y3 sıfırı: Y1a permütasyonlarındaki T̄. Y10'un karıştırılmış etiket dağılımı betimseldir (test değil); %95 GA hesaplanmadı (tanımda yok).
Gözlem: M7.perm_labels etiketleri kişi düzeyinde karıştırır; bir kişinin 4 parçası aynı (karıştırılmış) etiketi taşır. Kesim düzeyi bölmede aynı kişinin parçaları eğitim ve testte bulunabildiği için karıştırılmış etiketle de AUC tavana yakındır.

Y10'da iç döngünün seçtiği (k, C), 100 kat:

| k | C | Kat |
|---:|---:|---:|
| 500 | 10 | 100 |

Süre: gerçek tekrar başına ort. 7.7 s; permütasyon başına ort. 8.0 s (15 işçi altında).

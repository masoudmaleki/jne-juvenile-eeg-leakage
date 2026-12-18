# Analysis definitions

The three blocks below are the analysis definitions as they were committed to the analysis log of the authors' working repository (file `CLAUDE.md`) before the analyses they define were run. They are reproduced unchanged, in the original Turkish, including the first and last line of each block; an English guide and a glossary are in `README.md` in this folder.

Committed in the working repository as f8dd968 on 2026-12-04T21:14:31+03:00

```text
===== Y TANIMLARI (2026-12-04; sonuçlardan önce yazıldı) =====

ORTAK
- Kesitler: uzun göz kapalı blok (3. kapalı işareti + 5 s; 465 s; 4 × 116,25 s
  örtüşmesiz parça; preprocessed .set) ve epoklar (C1, O1, C2, O2; acq-epochs).
  Öznitelik fonksiyonları 07de (uzun blok) ve 07 (epoklar) betiklerinden içe aktarılır.
- B = göreli bant gücü (delta 1–4, teta 4–8, alfa 8–13, beta 13–30 Hz; payda 1–30 Hz;
  Welch 4 s Hann, %50 örtüşme); 128 kanal × 4 bant = 512 öznitelik.
  A = log10 mutlak bant gücü (07'deki tanım).
- Örneklemler: S111 = sg 45 + cg 66 (uzun bloğu olan bütün sg ve cg).
  S135 = S111 + sg2 24. Kısa kayıtlı 4 sg (1009, 1013, 1020, 1021) ve sub-1084sg2 yok.
- Pipeline P (M7.nested ile aynı): StandardScaler → SelectKBest(f_classif;
  k ∈ {10, 50, 100, 500}; k öznitelik sayısından büyükse hepsi) → SVC(RBF;
  C ∈ {0,1; 1; 10}); dış StratifiedGroupKFold(5, shuffle) × 20 tekrar, tohum M7.SEED + r;
  iç StratifiedGroupKFold(5); satır = kişi × parça; kişi skoru = satır karar
  değerlerinin ortalaması.
- CTV fonksiyonu yeni modülde: analysis/Y_ctv_v1_2026-12-04.py. Her dış katta P'yi
  eğitir; held-out kaynak kişilerini ve hedef kohortun bütün kişilerini skorlar;
  kat no, kişi kimliği, grup ve skoru döndürür. Y1, Y2, Y3, Y3b, Y4, Y6 ve Y8 bu
  fonksiyonla çalışır (hedef kohort yoksa yalnız kaynak).
- Ana istatistik: tekrar ortalaması kişi AUC'si (her tekrarda bütün dış kat
  skorlarından tek AUC; 20 tekrarın ortalaması).
- %95 GA: gerçek çalıştırma skorlarıyla sınıf içi tabakalı kişi bootstrap'ı;
  2000 yineleme; rng = default_rng(20261204). Her yinelemede 20 tekrarın AUC'si
  aynı yeniden örneklemle hesaplanıp ortalanır; yüzdelik GA. Model yeniden
  eğitilmez (sınırlılık olarak yazılır).
- Permütasyon: kişi düzeyinde etiket karıştırma (M7.perm_labels(y, g, i)); her
  permütasyonda 20 tekrar, tohum M7.SEED + 900000 + 50·i + r; istatistik gözlenenle
  aynı; p = (k+1)/(N+1).
- Ek metrikler (kişi düzeyi; eşik 0; pozitif sınıf suçlu): dengeli doğruluk,
  duyarlılık, özgüllük, F1, GD (analysis/metrics_gd.py). Ortalama skordan AUC
  yalnız ek sütun.
- Gerçek çalıştırmalarda her tekrar ve kat için kişi skorları npz'de saklanır
  (Y<no>_scores_v1_2026-12-04.npz). Çoklu karşılaştırma düzeltmesi yok;
  Y1a dışındaki p'ler betimsel.

Y-F ÖZNİTELİK VE DOĞRULAMA
- S135 için uzun blok B ve A; S111 ve sg2 24 için epok B ve A.
- Öznitelik doğrulaması: kayıtlı dosyalarla ortak kişilerde en büyük mutlak fark
  ≤ 1e-10 olmalı (07de_longblock_features: 100 kişi, B; 07f_sg2_longblock_features:
  24 kişi, B; 07_features: 100 kişi, A ve B; 07de_sg2_features: sg2, A ve B).
  Tutmazsa DUR.
- Yöntem doğrulaması: CTV, 07e'nin 100 kişisiyle (hedef: 07f'nin 24 sg2'si) ve
  M7.SEED + r tohumlarıyla çalıştırılır.
  (1) Her katın transfer AUC'si 07f ckpt_tr_real'deki auc_sg2_24 ile
      |fark| ≤ 1e-12 olmalı. Tutmazsa DUR.
  (2) Her tekrarın kişi AUC'si 07de ckpt_real'deki 07e değeriyle |fark| ≤ 1e-12
      olmalı. (1) tutar ama (2) tutmazsa CTV, 07abc transfer fonksiyonunun eğitim
      yolunu izler; kaynak AUC'si aynı modellerden alınır, 07e ile fark raporlanır
      ve çalışma sürer.
- Ek kontrol: Y6'nın kanal–SVM–elemesiz hücresi Y1a ile birebir aynı olmalı
  (|fark| ≤ 1e-12).

Y1 ANA MODEL
- Y1a: sg vs cg; S111; uzun blok B; N = 1000.
- Duyarlılık (S111; N = 200): Y1b göz kapalı epoklar (C1 + C2); Y1c göz açık
  epoklar (O1 + O2); Y1d bütün epoklar; Y1e uzun blok A.

Y2 BÜTÜN SUÇLULAR
- (sg + sg2 = 69) vs cg (66); S135; uzun blok B; N = 1000.

Y3 CTV (Y1a ile aynı çalıştırma; hedef kohort sg2, 24 kişi)
- S_k = kat k'de held-out cg ile held-out sg arasındaki AUC.
  T_k = kat k'de held-out cg ile bütün sg2 arasındaki AUC.
  S̄ ve T̄ = 100 katın ortalaması. TRR = (T̄ − 0,5)/(S̄ − 0,5). Δ = S̄ − T̄.
- Ortak bootstrap: 2000 yineleme, default_rng(20261204). cg 66, sg 45 ve sg2 24
  için çok terimli ağırlıklar (07g'deki ağırlıklı AUC formülü); aynı ağırlıklar
  bütün katlarda. T̄, S̄, Δ ve TRR için yüzdelik GA; Δ > 0 için tek yönlü bootstrap
  p = pay(Δ_b ≤ 0). Ağırlık toplamı 0 olan kat o yinelemede dışarıda kalır.
- T̄'nin permütasyon p'si: Y1a'nın permütasyonlarında aynı modellerle hesaplanan
  T̄ sıfırından (eğitim etiketleri karıştırılmış; gerçek held-out cg ile sg2;
  07c yöntemi; N = 1000).
- Y3b: kaynak sg2 (24) vs cg (66), hedef sg (45). İç içe doğrulama AUC'si
  (sg2 vs cg) ve kat bazında held-out cg vs bütün sg AUC'si (ters transfer); N = 200.

Y4 KARIŞTIRICILAR (S111; sg vs cg; Y1a'nın tohumları)
- Değişkenler: yaş (participants.tsv); kayıt saati (01_data_audit_v2, preprocessed
  satırı; saat + dakika/60); EMG indeksi (02_features_v2_subject_qc,
  emg_slope_median_all).
- Y4a: yalnız bu üç değişken; StandardScaler → L2 LogisticRegression
  (C ∈ {0,01; 0,1; 1; 10}; iç 5 kat).
- Y4b: EEG B + üç değişken; üç değişken her zaman modele girer (SelectKBest yalnız
  EEG sütunlarında); SVC P. Tekrar bazında eşleştirilmiş farklar Y4b − Y4a ve
  Y4b − Y1a; ortalama ve bootstrap GA.
- Y4c: arındırma pipeline'ın ilk adımıdır. Eğitim verisindeki kontrollerde her
  öznitelik için öznitelik ~ yaş + saat + EMG doğrusal regresyonu kestirilir;
  katsayılar bütün satırlara uygulanır; artıklar P'ye girer; iç katlarda da yeniden
  kestirilir. Permütasyonda "kontrol" karıştırılmış etikete göre belirlenir. N = 200.

Y5 GRUP İÇİ TESTLER (betimsel)
- Skorlar: Y1a'da 20 tekrarın ortalaması; sg2 için Y3'teki bütün kat ve tekrarların
  ortalaması.
- Her grupta (cg 66, sg 45, sg2 24) skor ile kayıt tarihi (2021-01-01'den gün):
  Spearman ρ.
- sg içinde kokain, esrar ve alkol kullananlar ile kullanmayanlar; cg içinde
  sosyoekonomik tabaka 1 ile ≥ 2, alkol kullananlar ile kullanmayanlar:
  rank-biserial r.
- Her grupta skor ile kayıt saati ve skor ile yaş: Spearman ρ.
- Hepsinde 2000 bootstrap ile %95 GA; düzeltme yok.

Y6 ÇÖZÜNÜRLÜK (S111; uzun blok; Y1a'nın tohumları; permütasyon yok; GA ortak yöntemle)
- Çözünürlük: kanal (512); bölge = BioSemi'nin 32 kanallık A, B, C, D blokları
  (4 × 4 = 16; bloktaki kanalların B değerlerinin ortalaması); global (128 kanal
  ortalaması; 4).
- Sınıflandırıcı: SVC P; L2 lojistik regresyon (StandardScaler → SelectKBest aynı
  k ızgarası → LogisticRegression, C ∈ {0,01; 0,1; 1; 10}).
- Kanal eleme: yok / var (02'nin kişi bazındaki kuralı: FOOOF R² < 0,9 ya da
  EMG robust z > 3). Kanal düzeyinde dışlanan kanallar pipeline içinde eğitim
  medyanıyla doldurulur (SimpleImputer); bölge ve global düzeyde yalnız tutulan
  kanallar ortalanır.
- Referans satır: 02_features_v3_roi.csv'deki 14 ROI özniteliği (posterior ve
  global × 7; segment full, model primary) + L2 lojistik regresyon.
- 3 × 2 × 2 = 12 hücre + referans satırı.

Y7 TOPOGRAFİ (02_features_v2_psd_full.npz; 465 s blok)
- Kanal başına log10 göreli bant gücü (B tanımı); sg 45 ile cg 66. Her bant için
  bağımsız iki örneklem t ile küme tabanlı permütasyon testi
  (mne.stats.permutation_cluster_test; tail = 0; küme eşiği iki yönlü p < 0,01'e
  karşılık gelen t; 5000 permütasyon; seed 20261204).
- Komşuluk: bir kişinin .set dosyasındaki kanal konumlarından
  mne.channels.find_ch_adjacency. 135 kişide kanal sırası aynı (A1…D32) olmalı;
  değilse DUR.
- Y7b: aynı test; öznitelikler, kontrollerde kestirilen yaş + saat + EMG
  regresyonuyla arındırılmış.
- Y7c: sg2 24 ile cg 66 (betimsel).
- Çıktı: küme listesi (bant, işaret, kanal sayısı ve adları, küme p, tepe t,
  Hedges g, C bloğundaki kanal oranı) ve kanal × bant Hedges g tablosu.

Y8 ÖN BÖLGE (S111; uzun blok B; P; N = 200)
- Y8a: C bloğu (C1–C32) çıkarılmış (384 öznitelik).
- Y8b: yalnız A bloğu (128 öznitelik).

Y9 SIZINTI (04-B, primary varyant; 04b fonksiyonları içe aktarılır)
- N1 ve N2 hücreleri satır bazlı 5 katla (eskisi 10 kat); RF ve SVM; 10 tekrar;
  kişi ve satır AUC'si.
- Aynı tasarımda karıştırılmış etiket performansı: 200 permütasyon × 1 tekrar
  (betimsel; test değil). Diğer hücreler değişmez.

DEVAM/BIRAK (sonuçlardan önce sabit; özet raporda mekanik olarak uygulanır)
1. Y1a AUC < 0,65 ya da Y1a p > 0,05 → BIRAK (yalnız yöntem makalesi).
2. Değilse ve Y1a AUC ≥ 0,70 ve p ≤ 0,01 ise: Y4c AUC ≥ 0,65 → DEVAM;
   Y4c AUC < 0,65 → KAYMA (ana katkı CTV ve karıştırıcı ayrıştırması).
3. Diğer bütün durumlar (0,65 ≤ Y1a < 0,70 ya da 0,01 < p ≤ 0,05) → KAYMA.
- "Bölge ortalaması örüntüyü siliyor" iddiası: Y6'nın kanal elemesiz sütununda
  kanal çözünürlüğü, iki sınıflandırıcıda da bölge çözünürlüğünü en az 0,10 AUC
  geçerse kullanılır.
- "Ön bölgede yoğunlaşma" iddiası: Y7'de en az bir bantta küme p < 0,0125
  (4 bant için Bonferroni) olan ve kanallarının yarıdan fazlası C bloğunda bulunan
  bir küme varsa kullanılır.
===== Y TANIMLARI SONU =====
```

Committed in the working repository as 82aa163 on 2026-12-05T16:25:41+03:00

```text
===== Y EK TANIMLARI (2026-12-05; Y1–Y9 sonuçları görüldükten sonra yazıldı; betimsel, karar kuralı yok) =====
Y5b ALT KÜME AUC'LERİ (yeniden eğitim yok)
- Y1a'nın kayıtlı held-out kişi skorları (20 tekrar). İstatistik: tekrar ortalaması kişi AUC'si; tekrar aralığı;
  %95 GA = Y_ctv.boot_rep_mean_auc (2000; default_rng(20261204)).
- (a) sg içinde Cocaine = No ve Marijuana = No olanlar vs bütün cg;
  (b) sg içinde Cocaine = Yes ya da Marijuana = Yes olanlar vs bütün cg;
  (c) yaş ortak desteği: 15–18 yaş sg vs 15–18 yaş cg.
  Kişi sayıları rapora yazılır (beklenen 14/66, 31/66, 39/64).
Y10 DOĞRULAMA DÜZEYİ (kesim düzeyinde bölme)
- Veri: S111, uzun blok B (LB_B; kişi başına 4 parça), Y1a ile aynı satırlar.
- Pipeline: P'nin adımları ve ızgarası aynen (StandardScaler → SelectKBest(f_classif; k ∈ {10, 50, 100, 500}) → SVC RBF; C ∈ {0,1; 1; 10}).
- Bölme satır (parça) düzeyinde, grup bilgisi kullanılmadan: dış StratifiedKFold(5, shuffle=True, random_state=M7.SEED + r);
  iç StratifiedKFold(5, shuffle=True, random_state=M7.SEED + r + 17·f); 20 tekrar (r = 0–19).
- Satır skoru = held-out karar değeri; kişi skoru = kişinin 4 parçasının held-out karar değerlerinin ortalaması.
  Tekrar başına kişi AUC'si (ana) ve satır AUC'si; 20 tekrarın ortalaması ve tekrar aralığı.
- Karıştırılmış etiket: y_p = M7.perm_labels(y, g, i); 200 permütasyon × 1 tekrar; dış tohum M7.SEED + 900000 + 50·i,
  iç tohum bunun + 17·f. Betimsel (test değil): ortalama, 2,5 ve 97,5 yüzdelikleri.
- Raporda yan yana: kesim düzeyi (Y10), kişi düzeyi (Y1a, Y1_sonuc) ve kohort düzeyi (Y3 T̄, Y3_sonuc).
Y-EK DÖKÜMLER (yeni model yok; yalnız kayıtlı dosyalar okunur)
- Y3b iç içe AUC satırı CSV olarak (Y3 raporundaki tablo).
- Y3 ve Y3b kat tabloları: tekrar, kat, held-out cg sayısı, held-out pozitif sayısı, S_k, T_k.
- Y1a ve Y4c'de 100 katta iç döngünün seçtiği (k, C) sıklıkları.
- Y9 karşılaştırması: 04-B P hücreleri (primary varyant; RF ve SVM) 04b sonuç CSV'sinden, kaynak satırıyla.
- Tablo 1 (S135: sg 45, sg2 24, cg 66).
- Ortam sürümleri ve EMG indeksinin tanımı.
===== Y EK TANIMLARI SONU =====
```

Committed in the working repository as b960ab0 on 2026-12-05T16:53:29+03:00

```text
===== Y ŞEKİL VE TABLO TANIMLARI (2026-12-05; yeni model yok) =====
- Üç özet CSV (yalnız kayıtlı dosyalardan):
  (1) Y4c − Y1a eşleştirilmiş farkı: tekrar bazında fark ortalaması, tekrar aralığı, %95 GA = Y_ctv.boot_paired_diff(S_Y4c, y, S_Y1a, y)
      (2000; default_rng(20261204)). Sohbet tarafının değeri: ortalama −0,020539, GA −0,073098 ile 0,029271, tekrar aralığı −0,077104 ile 0,031650; herhangi birinde |fark| > 1e-6 ise DUR.
  (2) Y3 ve Y3b kat özeti: kat sayısı, T_k < S_k olan kat sayısı, S_k, T_k ve S_k − T_k için en küçük ve en büyük. Sohbet: Y3'te 97/100.
  (3) Y7 Hedges g özeti: test (Y7, Y7b, Y7c) × bant için ortalama g, en küçük g, en büyük g, |g| ≥ 0,4 olan kanal sayısı; test başına
      en büyük |g|, en büyük 10 ve 20 |g| içinde C bloğundaki kanal sayısı. Sohbet: Y7'de en büyük |g| 0,575650, ilk 10'da C 9, ilk 20'de C 13.
- Tablolar (İngilizce, LaTeX booktabs) ve şekiller (matplotlib/MNE) yalnız CSV'lerden ve checkpoint'lerden okunur.
===== Y ŞEKİL VE TABLO TANIMLARI SONU =====
```

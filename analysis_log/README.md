# Analysis log

## How the log was kept

Every analysis reported from this repository was defined in writing in the analysis log before it was run, and the definition was committed on its own; the results were committed afterwards in separate commits. The definitions are reproduced unchanged, in the original Turkish, in [`analysis_log_definitions.md`](analysis_log_definitions.md), and all commits from the opening of this part of the log to the last output are listed in [`commit_record.csv`](commit_record.csv). Commit hashes and times refer to the authors' working repository. The log file in that repository is named `CLAUDE.md`; this is the name under which the definitions refer to it (for example, `CLAUDE.md "Y TANIMLARI"` in script headers).

Earlier exploratory analyses of the same dataset (October 2026) informed the choice of the long eyes-closed block and of channel-level relative power. Their scripts and outputs are included here only where the reported analyses reuse them; the earlier part of the analysis log and the complete version history are kept in the authors' working repository and are available to editors and reviewers on request.

## The three definition blocks

**1. Y definitions (Y TANIMLARI; f8dd968, 2026-12-04T21:14:31+03:00; written before any result).**
Common settings: two data sections, the long eyes-closed block (465 s from 5 s after the third eyes-closed marker, cut into four non-overlapping pieces of 116.25 s) and the four published epochs (C1, O1, C2, O2); feature set B, relative band power in delta, theta, alpha and beta (1–30 Hz denominator; 128 channels × 4 bands = 512 features), and feature set A, log10 absolute band power; samples S111 (sg 45 + cg 66) and S135 (S111 + sg2 24); pipeline P (standardization, univariate selection of k features, RBF support vector machine; subject-wise nested cross-validation with 5 outer folds × 20 repetitions and 5 inner folds); the CTV function; the main statistic (participant-level AUC per repetition, averaged over the 20 repetitions); 95% confidence intervals from a within-class stratified participant bootstrap (2000 iterations, without retraining); participant-level label permutation tests with p = (k + 1)/(N + 1); additional threshold metrics including the Golden Distance. Then: Y-F (features and their verification against saved files, with stop rules), Y1 main model (Y1a: sg vs cg, S111, long block B, 1000 permutations; sensitivity models Y1b–Y1e), Y2 (all offenders vs controls), Y3 CTV (S̄, T̄, Δ, TRR with a joint multinomial bootstrap over controls, source and target participants; permutation p for T̄; Y3b with source and target cohorts reversed), Y4 confounders (age, recording time of day, EMG index; Y4a confounders only, Y4b EEG plus confounders, Y4c residualization on the confounders inside the pipeline), Y5 within-group tests (descriptive), Y6 spatial resolution × classifier × channel exclusion, Y7 cluster-based permutation tests of the topography, Y8 models without the frontal channel block, Y9 leakage cells with the dataset's own features.

Decision rules fixed before the results (part "DEVAM/BIRAK"):
1. Y1a AUC < 0.65 or Y1a p > 0.05 → STOP (BIRAK; a methods paper only).
2. Otherwise, if Y1a AUC ≥ 0.70 and p ≤ 0.01: Y4c AUC ≥ 0.65 → CONTINUE (DEVAM); Y4c AUC < 0.65 → SHIFT (KAYMA; main contribution CTV and the confounder decomposition).
3. All other cases (0.65 ≤ Y1a AUC < 0.70 or 0.01 < p ≤ 0.05) → SHIFT.

Two claim rules: the claim "region averaging erases the pattern" is used only if, in the no-exclusion column of Y6, channel resolution exceeds region resolution by at least 0.10 AUC with both classifiers; the claim "concentration in the frontal region" is used only if Y7 has, in at least one band, a cluster with p < 0.0125 (Bonferroni for 4 bands) more than half of whose channels are in the C block.

Outcome when the rules were applied mechanically (`analysis/Y_ozet_v1_2026-12-04.md`): Y1a AUC 0.766, permutation p 0.0010 (N = 1000); Y4c AUC 0.745 → rule 2 → **CONTINUE** (DEVAM). Region-averaging claim: channel − region AUC = 0.096 (SVC) and 0.171 (LR); threshold ≥ 0.10 with both → not used. Frontal claim: 0 qualifying cluster(s) in Y7 → not used. Values read from `analysis/Y1_sonuc_v1_2026-12-04.csv`, `Y4_sonuc`, `Y6_sonuc` and `Y7_topografi_v1_2026-12-04_kumeler.csv`.

**2. Supplementary definitions (Y EK TANIMLARI; 82aa163, 2026-12-05T16:25:41+03:00; written after the Y1–Y9 results had been seen; descriptive, no decision rule).** Y5b subset AUCs from the saved held-out scores of Y1a (no retraining); Y10 validation level (the same data and pipeline with segment-level instead of subject-level splitting, with shuffled-label runs); supplementary dumps from saved files (nested AUC of Y3b, fold tables of Y3 and Y3b, selected hyperparameters, comparison with the earlier leakage cells, Table 1 of the S135 sample, software versions and the definition of the EMG index).

**3. Figure and table definitions (Y ŞEKİL VE TABLO TANIMLARI; b960ab0, 2026-12-05T16:53:29+03:00; no new model).** Three summary CSVs computed only from saved files, each checked against values recomputed independently from the saved outputs ("sohbet tarafı") with a stop tolerance; tables (English, LaTeX booktabs) and figures (matplotlib/MNE) read only from CSV files and checkpoints.

## Deviations from the definitions

Translated item by item from the section "Tanımdan sapmalar ve yorum gerektiren uygulama ayrıntıları" of `analysis/Y_ozet_v1_2026-12-04.md`:

1. Y1e long block A: 07de has no function for A. A was computed in the YF script with the same section, Welch settings and bands as 07de.longblock_B, using the formula in 07.subject_features (log10 band power) (B was imported from 07de and is identical to the saved files).
2. Y9 5 folds: 04b.run_simple takes the number of folds from the module constant NAIVE_FOLDS; in the worker processes this constant was set to 5 in the imported module. The 04b file was not changed and no code was copied.
3. Y9 shuffling: the M7.perm_labels(y, g, i) and the seed M7.SEED + 900000 + 50 i of the common definition were used (the earlier 04b null distribution used a different generator); SVM and RF see the same shuffle.
4. Y6 exclusion cells: SimpleImputer(median) was added at the start of the pipeline in every exclusion cell (channel, region, global); it has no effect when the region/global matrices contain no NaN (NaN counts in the Y6 report).
5. Y6 reference row: because the 14 ROI features can contain NaN (iaf_fooof), SimpleImputer(median) was added; the classifier is the L2 LR definition of Y6 (StandardScaler → SelectKBest with the same k grid → LR, C ∈ {0.01; 0.1; 1; 10}); one row per participant. The class_weight='balanced' and the C grid of 03 were not used.
6. L2 LogisticRegression: max_iter = 10000 (not specified in the definition); the other parameters are the scikit-learn 1.7.1 defaults (lbfgs).
7. Y3b CI: the method was not specified in the definition; the joint multinomial bootstrap of Y3 (cg 66, sg2 24, target sg 45) was applied.
8. Y4b: StandardScaler on all columns (EEG + three variables), then SelectKBest on the EEG columns only (EEGSelect); Y4c: Residualizer → StandardScaler → SelectKBest → SVC.
9. Y5 rank-biserial r = 2U₁/(n₁n₂) − 1; positive = the scores of the first subgroup (users; stratum 1) are higher. In the Spearman bootstrap participant pairs were resampled; in the rank-biserial bootstrap the two subgroups were resampled separately.
10. Y7: equal-variance two-sample t (mne.stats.ttest_ind_no_p); the cluster Hedges g is computed from each participant's mean over the cluster channels; the same seed for every band and comparison. Y7c with features that were not residualized (the definition specifies residualization only for Y7b).
11. Participant order alphabetical (the order of 02 psd_full); group = participant index. The method verification was done in the participant order of 07 (the folds depend on the participant order).
12. Bootstrap implementation: in each iteration, within-class indices were drawn with rng.choice and converted to count weights (the same resample for the 20 repetitions).
13. The run-time measurement (stage 2) was made with permutation i = 0 while all families were running at the same time; the measured results were not written to the permutation checkpoints.
14. After the permutations had finished (2026-12-05 08:25) the computer froze and was forcibly restarted. All checkpoints were checked line by line (JSON parsing, NUL bytes, completeness of the last line, duplicate or missing permutations, non-finite values): no corrupted line, counts complete (Y1a and Y2 1000; Y1b–e, Y3b, Y4c, Y8a–b 200; Y9 200 × 1; real runs 25 analyses × 20 repetitions). No permutation was recomputed.

## Glossary of Turkish terms in the definitions

| Turkish | English |
|---|---|
| kesit | data section (long block or epochs) |
| uzun (göz kapalı) blok | long (eyes-closed) block |
| göz kapalı / göz açık | eyes closed / eyes open |
| epok | epoch |
| parça | piece (non-overlapping segment of the long block) |
| göreli bant gücü | relative band power |
| mutlak bant gücü | absolute band power |
| öznitelik | feature |
| kişi | participant |
| satır | row (participant × piece or epoch) |
| tekrar | repetition (of the outer cross-validation) |
| kat (dış kat / iç kat) | fold (outer fold / inner fold) |
| tohum | seed |
| permütasyon | permutation |
| sıfır (dağılımı) | null (distribution) |
| GA (güven aralığı) | CI, confidence interval |
| karıştırıcı | confounder |
| arındırma | residualization (removal of the confounders) |
| kayıt saati / kayıt tarihi | recording time of day / recording date |
| kanal eleme | channel exclusion |
| çözünürlük (kanal, bölge, global) | resolution (channel, region, global) |
| sızıntı | leakage |
| betimsel | descriptive |
| iddia | claim |
| DEVAM / BIRAK / KAYMA | CONTINUE / STOP / SHIFT (outcomes of the decision rule) |
| DUR | stop (the run stops if a check fails) |
| sohbet tarafı | recomputation of the results from the saved outputs with separate code |
| sg, sg2, cg | offenders recorded in the first period, offenders recorded in the second period, controls |

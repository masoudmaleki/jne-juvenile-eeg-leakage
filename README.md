# Cohort-transfer validation (CTV) of resting-state EEG classification

Code, time-stamped analysis log and result files for an analysis of resting-state EEG of juvenile offenders and controls (OpenNeuro ds006923).

## Overview

Machine-learning studies of electroencephalography (EEG) usually validate their models on participants who were recorded together with the training data. Cohort-transfer validation (CTV) adds a cohort-level test to subject-wise nested cross-validation: in every outer fold, the model trained on a source cohort and the controls scores the held-out source participants and, in addition, every participant of a second cohort that never entered training, against the same held-out controls. CTV reports the mean source AUC, the mean transfer AUC, the transfer gap and the transfer retention ratio, with intervals from a joint participant bootstrap that accounts for the shared controls, together with a drift check of the model score against the recording date within each cohort. This repository applies CTV to open 128-channel resting-state EEG of male juvenile offenders, recorded in two periods, and controls, and contains everything needed to reproduce the reported numbers, tables and figures.

## Key results

1. Main model (Y1a; offenders of the first period vs controls; long eyes-closed block, relative band power; subject-wise nested cross-validation): AUC 0.77 (95% CI 0.69–0.83), permutation p < 0.001 (1000 permutations). Source: `analysis/Y1_sonuc_v1_2026-12-04.csv`.
2. Cohort transfer (Y3; the same models applied to the offenders of the second period, against the same held-out controls): mean source AUC 0.77, mean transfer AUC 0.59, transfer gap 0.18 (95% CI 0.07–0.30). Source: `analysis/Y3_sonuc_v1_2026-12-04.csv`.
3. Validation level (Y10; the same data and pipeline with a segment-level split): subject AUC 1.00; with shuffled labels the mean was 1.00 (2.5–97.5th percentiles 0.98–1.00; 200 runs). Source: `analysis/Y10_seviye_v1_2026-12-05_sonuc.csv`.

Group codes used throughout the code and files: `sg` = offenders recorded in the first period (45 in the analysis sample), `sg2` = offenders recorded in the second period (24), `cg` = controls (66).

## Data

Polo A, León-Becerra E, Pino M, Viloria-Porto J. Dataset of Electroencephalograms of Juvenile Offenders. OpenNeuro ds006923, version 1.0.0, CC0, https://doi.org/10.18112/openneuro.ds006923.v1.0.0.

The data are not distributed in this repository. The code expects the dataset, unchanged, in a folder named `v1.0.0/` at the repository root (`v1.0.0/participants.tsv`, `v1.0.0/sub-*/eeg/...`, `v1.0.0/code/...`). The analyses read these dataset files (all read-only):

| Dataset files | Read by |
|---|---|
| `participants.tsv` | Y_calistir, Y5, Y7, Y_ek, 04a |
| `sub-*/eeg/sub-*_task-restingstate_desc-preprocessed_eeg.set (+ .fdt where the data are stored externally)` | 02_features_v2, 02_features_v3, 07de, 07f, YF_ozellik, Y7 and Y_sekiller (sub-1005sg only), 01 |
| `sub-*/eeg/sub-*_task-restingstate_acq-epochs_eeg.set` | 07, 07abc, 07de, YF_ozellik, 04a, 01 |
| `sub-*/eeg/*_eeg.json (sidecars)` | 01 |
| `code/CAR_FREC_DATS.mat` | 04a, 04b, Y9_sizinti, 11 |
| `code/FR_Dats_band_*_EP_*_can_*.xlsx (2048 files)` | 04a, 11 |
| `all files (size and SHA-256 only)` | 11 |

Our local copy was obtained from the NEMAR mirror of the dataset (https://doi.org/10.82901/nemar.on006923). Its 3034 files were compared by size and SHA-256 with the OpenNeuro 1.0.0 release; the comparison is in `analysis/11_integrity_v1_2026-10-03_results.csv` (file list: `analysis/ds006923_v1.0.0_manifest.csv`; re-downloaded files: `analysis/11_integrity_v1_2026-10-03_redownload.csv`).

Download with [openneuro-py](https://github.com/hoechenberger/openneuro-py) (not needed for anything else, so it is not in `requirements.txt`):

```
pip install openneuro-py
openneuro-py download --dataset ds006923 --tag 1.0.0 --target-dir v1.0.0
```

## Requirements

Python 3.13.3 and the packages pinned in `requirements.txt` (the packages the scripts import and their dependencies, at the versions of the analysis environment):

```
git clone https://github.com/masoudmaleki/jne-juvenile-eeg-leakage.git ctv-eeg
cd ctv-eeg
python -m venv .venv
.venv\Scripts\activate            # Windows; on Linux or macOS: source .venv/bin/activate
python -m pip install -r requirements.txt
```

The analyses were run on Windows 11 on a laptop processor with 16 logical cores (Intel Core i7-11800H), with 15 parallel worker processes (joblib; `N_JOBS = 15` or `n_jobs=15` in the scripts, `--workers 8` for `02_features_v2`). Each worker uses one BLAS/OpenMP thread, every inner grid search runs single-threaded (`n_jobs=1`), and every repetition and permutation has its own seed (for example `M7.SEED + r` for repetition r and `M7.SEED + 900000 + 50 i + r` for permutation i), so the number of workers changes only the order in which jobs finish, not the results.

## Repository layout

| Path | Contents |
|---|---|
| `analysis/` | Scripts and their saved outputs (results, scores, folds, checkpoints, logs, reports), with the file names of the authors' working repository |
| `analysis_log/` | The analysis definitions as committed before the analyses were run, the commit record and an English guide |
| `outputs/tables/` | Tables (LaTeX and CSV) generated from the saved results |
| `outputs/figures/` | Figures (PDF and PNG) generated from the saved results |
| `MANIFEST.csv` | Every file with its size, SHA-256 and the commit that last changed it in the working repository |
| `PROVENANCE.md` | How this repository was derived from the working repository |

In `analysis/`, scripts with the prefix `Y` implement the analyses defined on 2026-12-04/05 (`analysis_log/`); scripts with the prefixes `01`–`07` and `11` are earlier steps whose functions or outputs these analyses reuse (data audit, feature extraction, dataset-feature audit, leakage cells, saved features and the integrity check). `analysis/metrics_gd.py` implements the Golden Distance metric, https://doi.org/10.1007/s40998-025-00870-x.

## Reproducing the results

### (a) Saved results → tables and figures

This takes minutes. No model is trained. Besides the saved files in `analysis/`, two dataset files are needed: `v1.0.0/participants.tsv` (read when the analysis specifications are rebuilt by `Y_ozet_ek`) and `v1.0.0/sub-1005sg/eeg/sub-1005sg_task-restingstate_desc-preprocessed_eeg.set` (channel positions for the topographic maps). From the repository root:

```
python analysis/Y_ozet_ek_v1_2026-12-05.py
python analysis/Y_tablolar_v1_2026-12-05.py
python analysis/Y_sekiller_v1_2026-12-05.py
```

`Y_ozet_ek` rewrites the three summary CSVs (`analysis/Y4_ek_fark_v1_2026-12-05.csv`, `analysis/Y3_kat_ozet_v1_2026-12-05.csv`, `analysis/Y7_g_ozet_v1_2026-12-05.csv`) and stops with exit code 3 if they differ from the values fixed in the analysis log. `Y_tablolar` writes `outputs/tables/`, `Y_sekiller` writes `outputs/figures/`. With the package versions of `requirements.txt`, the CSV, LaTeX and PNG files are reproduced byte for byte, and the PDF files differ only in their creation date (`/CreationDate`). In two runs in a fresh clone on the machine described under Requirements, the three scripts took 10–12 s, under 1 s and 6–8 s.

### (b) Full pipeline from the raw data

All scripts are run from the repository root with the dataset in `v1.0.0/`. The order below follows the dependencies between the files and the order of the runs recorded in the logs and in `analysis_log/commit_record.csv`. Run times are from the progress logs on the machine described above (15 workers); "not logged" means the run time was not recorded.

| Step | Command | Writes (in `analysis/`) | Run time |
|---|---|---|---|
| 1 | `python analysis/01_data_audit_v2_2026-10-01.py` | `01_data_audit_v2_2026-10-01.csv` (recording metadata, event markers) | not logged |
| 2 | `python analysis/02_features_v2_2026-10-01.py --workers 8` | `02_features_v2_2026-10-01_{psd_full.npz, channels.csv, subject_qc.csv, roi.csv, skipped.csv, ...}` | not logged |
| 3 | `python analysis/02_features_v3_roi_2026-10-01.py` | `02_features_v3_2026-10-01_roi.csv` | not logged |
| 4 | `python analysis/04a_excel_audit_v1_2026-10-01.py` | `04a_excel_audit_v1_2026-10-01_*.csv` (identity check of the dataset features; `ids.csv`) | not logged |
| 5 | `python analysis/04b_leakage_v1_2026-10-01.py --jobs 15` | `04b_leakage_v1_2026-10-01_{results.csv, reps.csv, null.npz}` | not logged |
| 6 | `python analysis/07_amplitude_decomp_v1_2026-10-02.py --jobs 15` | `07_amplitude_decomp_v1_2026-10-02_features.npz` (and the step's own checkpoints) | about 16 min after feature extraction |
| 7 | `python analysis/07de_transfer_longblock_v1_2026-10-02.py` | `07de_transfer_longblock_v1_2026-10-02_{longblock_features.npz, sg2_features.npz, ckpt_real.jsonl, ...}` | about 29 min |
| 8 | `python analysis/07f_longblock_transfer_v1_2026-10-02.py` | `07f_longblock_transfer_v1_2026-10-02_{sg2_longblock_features.npz, ckpt_tr_real.jsonl, ...}` | about 8 min |
| 9 (optional) | `python analysis/11_integrity_v1_2026-10-03.py` | `11_integrity_v1_2026-10-03_*.csv`; files that do not match the manifest are downloaded again into `_redownload/` (outside `v1.0.0/`) | not logged |
| 10 | `python analysis/YF_ozellik_v1_2026-12-04.py` | `YF_ozellik_v1_2026-12-04_features.npz`, feature and method verification (`YF_dogrulama_v1_2026-12-04.md`) | about 1 min (features 0.7 min, method verification 13 s) |
| 11 | `python analysis/Y_calistir_v1_2026-12-04.py --stage timing` (optional), `--stage real`, `--stage perm` (optionally `--only Y1a,Y2`) | `Y_sure_olcum_v1_2026-12-04.csv`; `Y_gercek_ckpt_v1_2026-12-04.jsonl`; `Y*_perm_ckpt_v1_2026-12-04.jsonl` | timing about 3 min; real runs about 4 min; permutations about 10.8 h |
| 12 | `python analysis/Y9_sizinti_v1_2026-12-04.py --stage real`, then `--stage perm` | `Y9_sizinti_v1_2026-12-04_reps.csv`, `Y9_perm_ckpt_v1_2026-12-04.jsonl` | about 1 min; about 7 min |
| 13 | `python analysis/Y5_grup_ici_v1_2026-12-04.py` and `python analysis/Y7_topografi_v1_2026-12-04.py` | `Y5_grup_ici_*`, `Y7_topografi_*` | Y5 not logged; Y7 about 11 s |
| 14 | `python analysis/Y_rapor_v1_2026-12-04.py --mode final` (`--mode ara`: interim report without permutations) | `Y{1,2,3,4,6,8,9}_sonuc_*.csv`, reports, score files, `Y_ozet_v1_2026-12-04.md` | not logged |
| 15 | `python analysis/Y_ek_v1_2026-12-05.py` | supplementary dumps, `Y5b_altkume`, `Tablo1_S135`, `Y_ortam` | not logged |
| 16 | `python analysis/Y10_seviye_v1_2026-12-05.py --stage timing` (optional), `--stage run`, `--stage report` | `Y10_seviye_v1_2026-12-05_*` | about 2 min |
| 17 | the three commands of (a) | summary CSVs, `outputs/` | see (a) |

Steps 6–8 also run the earlier analyses of those scripts; the Y analyses use only the files listed. Checkpoints: the long steps append every finished repetition or permutation to a `*_ckpt*.jsonl` file and skip finished entries when restarted, so an interrupted run continues where it stopped by running the same command again. Because the saved checkpoints and results are part of this repository, a script run in a fresh clone finds its work already done; to recompute a step from scratch, work in a copy and delete that step's checkpoint and result files first.

## Using the CTV function

`analysis/Y_ctv_v1_2026-12-04.py` contains the CTV function:

```
ctv(X, y, groups, seed, kind="svc", Xt=None, gt=None) -> list of folds
```

- `X` (rows × features) and `y` (row labels, 1 = case, 0 = control) are the source-cohort rows (cases and controls); several rows per participant are allowed. `groups` gives the participant index of each row (integers 0…n−1).
- `Xt` and `gt` are the rows and participant indices (0…m−1) of the second (target) cohort; with `Xt=None` only the source participants are scored.
- `seed` fixes the outer `StratifiedGroupKFold(5, shuffle=True)`; the inner `StratifiedGroupKFold(5)` uses `seed + 17·fold`. `kind="svc"` is the pipeline used for the main model: `StandardScaler` → `SelectKBest(f_classif, k ∈ {10, 50, 100, 500})` → RBF `SVC(C ∈ {0.1, 1, 10})`; other values of `kind` are listed in `make_search`.
- Each returned fold is a dict with `fold`, `src` and `s_src` (held-out source participants and their scores: the mean decision value of their rows), `tgt` and `s_tgt` (all target participants and their scores) and `best` (the selected hyperparameters).

Per-fold AUCs are computed with `fold_auc` (`S_k`: held-out controls vs held-out source cases; `T_k`: the same held-out controls vs all target cases). `joint_transfer` in `analysis/Y_rapor_v1_2026-12-04.py` takes the folds of 20 repetitions and returns S̄ and T̄ (means of `S_k` and `T_k` over all folds), Δ = S̄ − T̄, TRR = (T̄ − 0.5)/(S̄ − 0.5) and their 95% intervals from the joint participant bootstrap (2000 iterations; multinomial weights for controls, source cases and target cases, applied to every fold with the weighted AUC `wauc`). `boot_rep_mean_auc` and `boot_paired_diff` give the intervals of the repetition-mean AUC and of paired AUC differences.

A short example with synthetic data (run from the repository root; it takes about half a minute):

```python
import importlib, sys
sys.path.insert(0, "analysis")
import numpy as np
YC = importlib.import_module("Y_ctv_v1_2026-12-04")      # ctv, fold_auc, wauc, bootstrap helpers
YR = importlib.import_module("Y_rapor_v1_2026-12-04")    # joint_transfer: S-bar, T-bar, Delta, TRR and joint bootstrap

rng = np.random.default_rng(0)
n_neg, n_pos, n_tgt, n_seg, p = 40, 30, 20, 4, 60          # controls, source cases, target cases, rows per participant, features
effect = np.zeros(p); effect[:6] = 1.0
y_subj = np.r_[np.zeros(n_neg, int), np.ones(n_pos, int)]
mu = rng.normal(size=(n_neg + n_pos, p)) + y_subj[:, None] * effect
X = np.repeat(mu, n_seg, axis=0) + rng.normal(scale=0.5, size=(len(mu) * n_seg, p))
y = np.repeat(y_subj, n_seg)                                # row labels
g = np.repeat(np.arange(len(mu)), n_seg)                    # participant index of each row (0..n-1)
mu_t = rng.normal(size=(n_tgt, p)) + 0.4 * effect           # second cohort with a weaker effect
Xt = np.repeat(mu_t, n_seg, axis=0) + rng.normal(scale=0.5, size=(n_tgt * n_seg, p))
gt = np.repeat(np.arange(n_tgt), n_seg)

folds_by_rep = {r: YC.ctv(X, y, g, seed=20261001 + r, kind="svc", Xt=Xt, gt=gt) for r in range(20)}
res, S_k, T_k = YR.joint_transfer(dict(y_subj=y_subj, tids=list(range(n_tgt))), folds_by_rep, final=False, fam=None)
for name, key, ci in [("S-bar", "S_bar", "S"), ("T-bar", "T_bar", "T"), ("Delta", "Delta", "D"), ("TRR", "TRR", "TRR")]:
    print(f"{name:6s} {res[key]:.3f}  95% CI {res[ci + '_lo']:.3f} to {res[ci + '_hi']:.3f}")
print("folds:", res["n_folds"], "  folds with T_k < S_k:", int((T_k < S_k).sum()))
```

Output:

```
S-bar  0.934  95% CI 0.885 to 0.976
T-bar  0.708  95% CI 0.585 to 0.828
Delta  0.226  95% CI 0.101 to 0.353
TRR    0.479  95% CI 0.193 to 0.758
folds: 100   folds with T_k < S_k: 100
```

## Analysis log and provenance

Every analysis was defined in the analysis log and committed before it was run, and its results were committed separately; the definitions, the commit record and an English guide are in [`analysis_log/`](analysis_log/README.md). [`PROVENANCE.md`](PROVENANCE.md) describes how this repository was selected from the authors' working repository and which three files differ from it.

## File-name glossary

File names and code comments are in Turkish. Words used in file names: sonuc = results, rapor = report, katlar = folds, skorlar = scores, calistir = run, ozellik = features, dogrulama = verification, grup_ici = within-group, topografi = topography, sizinti = leakage, seviye = validation level, ek = supplementary, ozet = summary, tablolar = tables, sekiller = figures, hiperparametre = hyperparameters, altkume = subsets, ic_ice = nested, gercek = observed run, sure = run time, ortam = environment, Tablo = Table. A glossary of the Turkish terms in the analysis definitions is in `analysis_log/README.md`.

## Software and AI assistance

The analysis code was written and executed by an AI coding agent (Claude Code, Anthropic; model Claude Opus 5.5) under the direction of the authors, who specified every analysis, decision rule and interpretation.

## Intended use

The results describe group differences under research conditions and do not support any use of EEG to classify individuals as offenders.

## How to cite

Please cite this repository using the metadata in CITATION.cff ('Cite this repository' on GitHub). A reference to the associated peer-reviewed article will be added here when it is published.

## License

The code is released under the MIT License (`LICENSE`). The dataset is released under CC0 by its authors and is not distributed here.

## Contact

Negin Melek (negin.melek@gumushane.edu.tr).

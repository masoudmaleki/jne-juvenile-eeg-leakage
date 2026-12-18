# Provenance

This repository is a selected release from the authors' working repository, in which the analyses were developed, run and logged. It was assembled on 2026-12-18 from the working-repository commit 58d5789.

## What was taken

The smallest complete set of files needed to reproduce every reported number, table and figure:

- the scripts of the analyses defined on 2026-12-04/05 (prefix `Y`), every module they import, and the earlier scripts that produced the files they read (prefixes `01`–`07` and `11`);
- every file these scripts read (features, quality-control tables, earlier checkpoints, the dataset file manifest) and every file the `Y` scripts wrote (results, scores, folds, checkpoints, progress and console logs, reports);
- the files on which statements about the data and the verification steps rest (for example the integrity check of the local copy of the dataset and the audit of the features distributed with the dataset);
- the generated tables and figures, now in `outputs/tables/` and `outputs/figures/` (in the working repository they were written to another folder);
- the analysis definitions, taken from the working repository's log file at the commits in which they were first committed (`analysis_log/`).

The selection was made by following the imports of the `Y` scripts (Python AST, including `importlib.import_module`), the file names they read and write, and the producers of the files they read, recursively. Every file, its size, SHA-256, the commit that last changed it in the working repository and whether it was modified are listed in `MANIFEST.csv`.

## What was not taken

Writing notes and drafts of the article text, internal audit notes, planning notes, reports of the exploratory phase (October 2026) and their figures and tables, scripts and outputs of that phase that the reported analyses do not reuse, exports of the commit history, archives, and the dataset itself (CC0; see `README.md`). The console log `analysis/YF_ozellik_v1_2026-12-04_stdout.log` was not taken because it contains local folder names of the working machine; the information it records is also in the corresponding progress log and verification report.

## Identity with the working repository

Every file in `analysis/`, `outputs/tables/` and `outputs/figures/` is a byte-for-byte copy of the file in the working repository (same SHA-256 as recorded in `MANIFEST.csv` together with the last commit that changed it), with exactly three exceptions, described below. For these three scripts and for the files in `outputs/`, `MANIFEST.csv` gives the path in this repository as the source path. The result files written by the three scripts were not regenerated and are identical to those in the working repository.

In three scripts (Y_tablolar_v1_2026-12-05.py, Y_sekiller_v1_2026-12-05.py, 11_integrity_v1_2026-10-03.py) only string constants were changed: the output folder path was set to outputs/, and the wording of a docstring and of one report heading was shortened. The abstract syntax trees of the original and the released scripts differ only in these string constants; no computation changed.

| Script | SHA-256 of the original | SHA-256 of the released script |
|---|---|---|
| `analysis/11_integrity_v1_2026-10-03.py` | `7c7253469e4675ec89fcf39da737a56db44125a999061b3356029919ad31f911` | `f85eabd910de24a07829a6509572d6f75106b4488c40ccd0ec34bf1e45cc9fea` |
| `analysis/Y_sekiller_v1_2026-12-05.py` | `68cfb7334efa8d980204e44109cb52068f7520e9e399758f4f3745209892e59c` | `03f1e3e31adfb9e90855cead750f844c35ed65e7d40108e512d47d599f0067f3` |
| `analysis/Y_tablolar_v1_2026-12-05.py` | `96d53bcedf322936b9b2ece4cfaed748f5c87474634837c62851f6f8944cc01b` | `7ae9cb56e51e37de116d2663f5504c6ceb81a24e9bbb6dbb18bdfc76fcd6ab8a` |

## Analysis log

The three definition blocks in `analysis_log/analysis_log_definitions.md` were extracted from the log file (`CLAUDE.md`) of the working repository at the commits in which each block first appeared (f8dd968, 82aa163, b960ab0), and are byte-for-byte identical to the same blocks in the current version of that file. `analysis_log/commit_record.csv` lists every commit from e040d4c to 58d5789 with an English description.

## Full history

The complete version history of the working repository, including the earlier part of the analysis log, is available from the authors on request.

Date: 2026-12-18.

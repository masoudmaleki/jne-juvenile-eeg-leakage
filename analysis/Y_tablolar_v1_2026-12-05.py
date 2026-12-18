"""Tables (v1, 2026-12-05). Tanım: CLAUDE.md "Y ŞEKİL VE TABLO TANIMLARI" (commit b960ab0). Yeni model yok.
Her sayı kayıtlı CSV'lerden ya da checkpoint'lerden okunur; elle sayı yazılmaz.

Okur:  analysis/Tablo1_S135_v1_2026-12-05.csv, Y1_sonuc, Y2_sonuc, Y3_sonuc, Y4_sonuc, Y6_sonuc, Y8_sonuc, Y9_sonuc (v1_2026-12-04),
       Y5_grup_ici_v1_2026-12-04_sonuc.csv, Y7_topografi_v1_2026-12-04_kumeler.csv, Y5b_altkume, Y3b_ic_ice_sonuc, Y9_P_karsilastirma,
       Y10_seviye_v1_2026-12-05_{sonuc,reps}.csv, Y_hiperparametre_v1_2026-12-05.csv, Y1a_perm_ckpt_v1_2026-12-04.jsonl
Yazar: outputs/tables/{Table1..Table4, TableS2..TableS5}_v1_2026-12-05.{tex,csv}
"""
from pathlib import Path
import json, re, sys
import numpy as np, pandas as pd

A = Path(__file__).resolve().parent; ROOT = A.parent
OUTD = ROOT / "outputs" / "tables"; OUTD.mkdir(parents=True, exist_ok=True)
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
V = "v1_2026-12-05"
DASH = "–"


def rd(name):
    return pd.read_csv(A / name)


def f2(x):
    return DASH if pd.isna(x) else f"{x:.2f}"


def ci(lo, hi):
    return DASH if pd.isna(lo) else f"{lo:.2f}{DASH}{hi:.2f}"


def aci(a, lo, hi):
    return f"{f2(a)} ({ci(lo, hi)})" if not pd.isna(lo) else f2(a)


def fp(p):
    return DASH if pd.isna(p) else ("<0.001" if p < 0.001 else f"{p:.3f}")


def fpn(p, n):
    return DASH if pd.isna(p) else f"{fp(p)} ({int(n)})"


def tex(s):
    s = str(s)
    rep = [("\\", r"\textbackslash{}"), ("&", r"\&"), ("%", r"\%"), ("_", r"\_"), ("#", r"\#")]
    for a, b in rep: s = s.replace(a, b)
    s = re.sub(r"(?<![\w.])-(?=\d)", "$-$", s)
    for a, b in [("–", "--"), ("−", "$-$"), ("<", r"$<$"), ("≥", r"$\geq$"), ("≤", r"$\leq$"), ("→", r"$\rightarrow$"),
                 ("S̄", r"$\bar{S}$"), ("T̄", r"$\bar{T}$"), ("Δ", r"$\Delta$"), ("²", r"$^{2}$"), ("’", "'"), ("×", r"$\times$"), ("∈", r"$\in$")]:
        s = s.replace(a, b)
    s = re.sub(r"\^([ab])(?!\w)", r"$^{\1}$", s)
    return s


def write(name, label, caption, df, notes, colspec=None, groups=None, sizecmd=r"\small"):
    r"""groups: {satır indeksi: alt başlık} - o satırdan önce \midrule + alt başlık satırı."""
    df.to_csv(OUTD / f"{name}_{V}.csv", index=False, encoding="utf-8-sig")
    nc = df.shape[1]
    colspec = colspec or ("l" * nc)
    L = [r"\begin{table}[htbp]", r"\centering", sizecmd, rf"\caption{{{tex(caption)}}}", rf"\label{{tab:{label}}}",
         r"\resizebox{\textwidth}{!}{%", rf"\begin{{tabular}}{{{colspec}}}", r"\toprule",
         " & ".join(tex(c) for c in df.columns) + r" \\", r"\midrule"]
    for i, row in enumerate(df.itertuples(index=False)):
        if groups and i in groups:
            if i > 0: L.append(r"\midrule")
            L.append(rf"\multicolumn{{{nc}}}{{l}}{{\textit{{{tex(groups[i])}}}}} \\")
        L.append(" & ".join(tex(x) for x in row) + r" \\")
    L += [r"\bottomrule", r"\end{tabular}}", r"\par\smallskip", r"\begin{minipage}{\textwidth}\footnotesize"]
    L += [tex(n) + (r"\\" if k < len(notes) - 1 else "") for k, n in enumerate(notes)]
    L += [r"\end{minipage}", r"\end{table}"]
    (OUTD / f"{name}_{V}.tex").write_text("\n".join(L) + "\n", encoding="utf-8")
    print(f"== {name}\n" + df.to_string(index=False) + "\n" + "\n".join(notes) + "\n")


# ---------------------------------------------------------------- Table 1
def table1():
    t = rd(f"Tablo1_S135_{V}.csv"); cols = list(t.columns)
    sgc, sg2c, cgc = cols[1], cols[2], cols[3]
    n_of = {c: int(re.search(r"n=(\d+)", c).group(1)) for c in (sgc, sg2c, cgc)}
    names = ["Age (years)", "Years of education", "Socioeconomic stratum (1–3)", "School dropout", "Gang membership", "Domestic violence",
             "Displaced by violence", "Psychoactive substance use", "Alcohol", "Cannabis", "Cocaine", "Age at first use (users)",
             "Violent primary offence (offenders)", "Repeat offence (offenders)", "Recording period (first–last month)",
             "Recording clock time (h)", "Recording after 14:00", "Muscle index (30–40 Hz slope)", "Excluded channels per participant"]
    assert len(t) == len(names)

    def cell(v, n_col):
        v = str(v)
        if ";" in v:                       # "ort ± SS; medyan [Ç1–Ç3] (n=..)" → yalnız medyan [Ç1–Ç3]; n farklıysa eklenir
            med = v.split(";")[1].strip(); m = re.match(r"(.*?) \(n=(\d+)\)$", med)
            return m.group(1) + ("" if int(m.group(2)) == n_col else f" (n = {m.group(2)})")
        return v.replace(" – ", "–") if re.match(r"\d{4}-\d{2} – \d{4}-\d{2}", v) else v
    rows = []
    for nm, r in zip(names, t.itertuples(index=False)):
        r = dict(zip(cols, r))
        sup = {"Mann–Whitney U": "^a", "Fisher kesin": "^b"}.get(r["test"], "")
        rows.append({"Variable": nm + sup, "sg (n = 45)": cell(r[sgc], n_of[sgc]), "sg2 (n = 24)": cell(r[sg2c], n_of[sg2c]),
                     "cg (n = 66)": cell(r[cgc], n_of[cgc]), "p, sg vs cg": fp(r[cols[4]]), "p, sg2 vs cg": fp(r[cols[5]]),
                     "p, sg vs sg2": fp(r[cols[6]])})
    assert n_of == {sgc: 45, sg2c: 24, cgc: 66}
    df = pd.DataFrame(rows)
    notes = ["Continuous and ordinal variables: median [Q1–Q3]; n shown when it differs from the group size. Binary variables: n/N (%).",
             "^a Mann–Whitney U test; ^b Fisher's exact test.",
             "p values are two-sided and unadjusted. Recording date and clock time from the file time stamps (local time of the recording computer); "
             "muscle index and excluded channels from the 465-s segment; all other variables from the participants file of the dataset."]
    write("Table1", "Table1", "Characteristics of the analysis sample.", df, notes, colspec="llllrrr")


# ---------------------------------------------------------------- Table 2
def table2():
    s = pd.concat([rd("Y1_sonuc_v1_2026-12-04.csv"), rd("Y2_sonuc_v1_2026-12-04.csv"), rd("Y4_sonuc_v1_2026-12-04.csv"),
                   rd("Y8_sonuc_v1_2026-12-04.csv")], ignore_index=True).set_index("analysis")
    b = rd(f"Y5b_altkume_{V}.csv")
    spec = [("Y1a", "Long eyes-closed block, relative power"), ("Y1b", "Eyes-closed epochs"), ("Y1c", "Eyes-open epochs"),
            ("Y1d", "All four epochs"), ("Y1e", "Absolute power"), ("Y2", "sg + sg2 vs cg"),
            ("Y4a", "Age, clock time and muscle index only"), ("Y4b", "EEG + age, clock time and muscle index"),
            ("Y4c", "EEG with age, clock time and muscle index removed"),
            ("Y5b_a", "Offenders without cocaine or cannabis use"), ("Y5b_b", "Offenders with cocaine or cannabis use"),
            ("Y5b_c", "Ages 15–18 in both groups"), ("Y8a", "Without the C block"), ("Y8b", "A block only")]
    rows = []
    for k, nm in spec:
        if k.startswith("Y5b"):
            r = b[b.subset.str.startswith(k[-1] + ":")].iloc[0]
            rows.append({"Analysis": nm, "n (offenders/controls)": f"{r.n_pos}/{r.n_neg}", "AUC (95% CI)": aci(r.auc, r.ci_low, r.ci_high),
                         "Range over repetitions": ci(r.rep_min, r.rep_max), "Balanced accuracy": DASH, "Sensitivity": DASH,
                         "Specificity": DASH, "F1": DASH, "GD": DASH, "p (N)": DASH})
        else:
            r = s.loc[k]
            rows.append({"Analysis": nm, "n (offenders/controls)": f"{int(r.n_pos)}/{int(r.n_neg)}", "AUC (95% CI)": aci(r.auc, r.ci_low, r.ci_high),
                         "Range over repetitions": ci(r.rep_min, r.rep_max), "Balanced accuracy": f2(r.BA), "Sensitivity": f2(r.Sensitivity),
                         "Specificity": f2(r.Specificity), "F1": f2(r.F1), "GD": f2(r.GD), "p (N)": fpn(r.p_perm, r.n_perm)})
    df = pd.DataFrame(rows)
    groups = {0: "Primary", 1: "Sensitivity", 6: "Nuisance variables", 9: "Subsets (no retraining)", 12: "Spatial"}
    notes = ["AUC: subject-level AUC averaged over 20 repetitions of subject-wise nested cross-validation (5 outer folds); 95% CI from a "
             "class-stratified participant bootstrap (2000 resamples) without refitting. Threshold-based metrics at decision value 0, "
             "offenders positive, averaged over repetitions. GD: Golden Distance. p: label permutation at the participant level, "
             "p = (k + 1)/(N + 1); N in parentheses; unadjusted, only the primary analysis is confirmatory.",
             "Subsets reuse the held-out scores of the primary model (no retraining); threshold metrics and p are not reported."]
    write("Table2", "Table2", "Classification results.", df, notes, colspec="lllllllllr", groups=groups)


# ---------------------------------------------------------------- Table 3
def table3():
    s = rd("Y3_sonuc_v1_2026-12-04.csv").set_index("analysis"); n3 = rd(f"Y3b_ic_ice_sonuc_{V}.csv").iloc[0]
    rows = []
    for k, nm in [("Y3", "sg → sg2"), ("Y3b", "sg2 → sg")]:
        r = s.loc[k]
        rows.append({"Transfer": nm, "Source AUC S̄ (95% CI)": aci(r.S_bar, r.S_lo, r.S_hi), "Transfer AUC T̄ (95% CI)": aci(r.T_bar, r.T_lo, r.T_hi),
                     "p for T̄ (N)": fpn(r.T_p_perm, r.T_n_perm), "Transfer gap Δ (95% CI)": aci(r.Delta, r.D_lo, r.D_hi),
                     "Bootstrap p (Δ ≤ 0)": fp(r.p_boot_Delta),
                     "Retention ratio TRR (95% CI)": aci(r.TRR, r.TRR_lo, r.TRR_hi) if k == "Y3" else DASH})
    df = pd.DataFrame(rows)
    notes = ["S̄: mean over 100 folds of the AUC between held-out source offenders and held-out controls; T̄: mean AUC between all target "
             "offenders (never used in training) and the same held-out controls; Δ = S̄ − T̄; TRR = (T̄ − 0.5)/(S̄ − 0.5). 95% CI from a joint "
             "participant bootstrap with shared weights for controls, source and target offenders (2000 resamples); p for T̄ from the "
             "label permutations of the source model.",
             "TRR is not interpretable when the source AUC is close to 0.5.",
             f"For sg2 → sg, the nested AUC of the source model was {f2(n3.auc)} ({ci(n3.ci_low, n3.ci_high)}), p = {fp(n3.p_perm)} ({int(n3.n_perm)})."]
    write("Table3", "Table3", "Cohort-transfer validation.", df, notes, colspec="lllllll")


# ---------------------------------------------------------------- Table 4
def table4():
    s = rd("Y6_sonuc_v1_2026-12-04.csv").set_index("analysis")
    c = lambda k: aci(s.loc[k, "auc"], s.loc[k, "ci_low"], s.loc[k, "ci_high"])
    rows = []
    for res, nm in [("kanal", "Channel (512 features)"), ("bolge", "Region (16)"), ("global", "Global (4)")]:
        rows.append({"Resolution": nm, "SVM, no exclusion": c(f"Y6_{res}_svc_yok"), "SVM, with exclusion": c(f"Y6_{res}_svc_var"),
                     "LR, no exclusion": c(f"Y6_{res}_lr_yok"), "LR, with exclusion": c(f"Y6_{res}_lr_var")})
    rows.append({"Resolution": "Reference: 14 region-of-interest features (logistic regression)", "SVM, no exclusion": DASH,
                 "SVM, with exclusion": DASH, "LR, no exclusion": c("Y6_ref_roi14_lr"), "LR, with exclusion": DASH})
    dsvc = s.loc["Y6_kanal_svc_yok", "auc"] - s.loc["Y6_bolge_svc_yok", "auc"]; dlr = s.loc["Y6_kanal_lr_yok", "auc"] - s.loc["Y6_bolge_lr_yok", "auc"]
    df = pd.DataFrame(rows)
    notes = ["AUC (95% CI) as in Table 2 (subject-wise nested cross-validation, 20 repetitions; participant bootstrap). Region: mean of the "
             "channels in each 32-channel BioSemi block (A–D) per band; global: mean of all channels per band. Exclusion: channels with "
             "FOOOF R² < 0.9 or muscle-index robust z > 3 (median imputation inside the pipeline at channel level; mean of kept channels "
             "at region and global level). LR: L2 logistic regression.",
             f"Prespecified criterion for stating that region averaging removes the pattern: channel minus region ≥ 0.10 with both "
             f"classifiers (no exclusion); observed {dsvc:.3f} (SVM) and {dlr:.3f} (LR)."]
    write("Table4", "Table4", "AUC by spatial resolution, classifier and channel exclusion.", df, notes, colspec="lllll")


# ---------------------------------------------------------------- Table S2
def tableS2():
    s = rd("Y5_grup_ici_v1_2026-12-04_sonuc.csv")
    tmap = {"Spearman: skor ~ kayıt tarihi (gün)": "Spearman: score vs recording date",
            "Spearman: skor ~ kayıt saati": "Spearman: score vs clock time", "Spearman: skor ~ yaş": "Spearman: score vs age",
            "rank-biserial: kokain evet vs hayır": "Rank-biserial: cocaine users vs non-users",
            "rank-biserial: esrar evet vs hayır": "Rank-biserial: cannabis users vs non-users",
            "rank-biserial: alkol evet vs hayır": "Rank-biserial: alcohol users vs non-users",
            "rank-biserial: tabaka 1 vs tabaka ≥ 2": "Rank-biserial: socioeconomic stratum 1 vs ≥ 2"}
    rows = []
    for r in s.itertuples():
        n = str(int(r.n1)) if pd.isna(r.n2) else f"{int(r.n1)} vs {int(r.n2)}"
        rows.append({"Cohort": r.group, "Test": tmap[r.test], "n": n, "Estimate (95% CI)": aci(r.estimate, r.ci_low, r.ci_high),
                     "p (descriptive)": fp(r.p_descriptive)})
    assert len(rows) == 14
    df = pd.DataFrame(rows)
    notes = ["Model score: held-out decision value of the primary model averaged over repetitions (sg2: transfer scores averaged over all "
             "folds and repetitions). Recording date in days from 2021-01-01. Rank-biserial r > 0: higher scores in the first-named subgroup. "
             "95% CI from 2000 bootstrap resamples; p values descriptive and unadjusted."]
    write("TableS2", "TableS2", "Within-cohort associations of the model score.", df, notes, colspec="lllll")


# ---------------------------------------------------------------- Table S3
def tableS3():
    k = rd("Y7_topografi_v1_2026-12-04_kumeler.csv")
    cmap = {"Y7": "sg vs cg", "Y7b": "sg vs cg, adjusted", "Y7c": "sg2 vs cg"}
    rows = [{"Comparison": cmap[r.test], "Band": r.band, "Sign": r.sign.replace("-", "−"), "Channels (n)": int(r.n_channels),
             "Channel labels": r.channels.replace(";", ", "), "Cluster p": fp(r.cluster_p), "Peak t (channel)": f"{r.peak_t:.2f} ({r.peak_channel})",
             "Hedges' g": f2(r.hedges_g_clustermean), "Fraction in C block": f2(r.frac_C_block)} for r in k.itertuples()]
    df = pd.DataFrame(rows)
    notes = ["Cluster-based permutation tests per band (two-sample t, cluster-forming threshold at two-sided p < 0.01, 5000 permutations). "
             "Adjusted: features residualised on age, clock time and muscle index estimated in controls. Hedges' g: on the per-participant mean "
             "over the cluster channels (offenders − controls). Fraction in C block: share of cluster channels in the BioSemi C block. "
             "All clusters found are listed; the prespecified criterion for a frontal concentration claim was cluster p < 0.0125 with more "
             "than half of the channels in the C block."]
    write("TableS3", "TableS3", "Cluster-based permutation tests.", df, notes, colspec="lllrp{5cm}rlrr")


# ---------------------------------------------------------------- Table S4
def tableS4():
    y10 = rd(f"Y10_seviye_{V}_sonuc.csv"); y1 = rd("Y1_sonuc_v1_2026-12-04.csv").set_index("analysis").loc["Y1a"]
    y3 = rd("Y3_sonuc_v1_2026-12-04.csv").set_index("analysis").loc["Y3"]
    P = pd.DataFrame([json.loads(l) for l in (A / "Y1a_perm_ckpt_v1_2026-12-04.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()])
    assert len(P) == 1000
    q = lambda v: f"{f2(np.mean(v))} ({ci(np.percentile(v, 2.5), np.percentile(v, 97.5))})"
    seg_s = y10[y10.metric == "kişi AUC"].iloc[0]; seg_r = y10[y10.metric == "satır AUC"].iloc[0]
    sec = lambda m, s: f"{f2(m)} ({ci(*s)})"
    rows = [{"Validation": "Segment-level split", "Classifier": "SVM", "Row AUC": f2(seg_r.value), "Subject AUC": f2(seg_s.value),
             "Shuffled row AUC (2.5–97.5)": sec(seg_r.shuf_mean, (seg_r.shuf_p2_5, seg_r.shuf_p97_5)),
             "Shuffled subject AUC (2.5–97.5)": sec(seg_s.shuf_mean, (seg_s.shuf_p2_5, seg_s.shuf_p97_5))},
            {"Validation": "Subject-level split", "Classifier": "SVM", "Row AUC": DASH, "Subject AUC": aci(y1.auc, y1.ci_low, y1.ci_high),
             "Shuffled row AUC (2.5–97.5)": DASH, "Shuffled subject AUC (2.5–97.5)": q(P.auc)},
            {"Validation": "Cohort-level (sg → sg2, T̄)", "Classifier": "SVM", "Row AUC": DASH, "Subject AUC": aci(y3.T_bar, y3.T_lo, y3.T_hi),
             "Shuffled row AUC (2.5–97.5)": DASH, "Shuffled subject AUC (2.5–97.5)": q(P["T"])}]
    y9 = rd("Y9_sonuc_v1_2026-12-04.csv"); pp = rd(f"Y9_P_karsilastirma_{V}.csv")
    lab = {"N1": "Row-wise 5-fold, selection on all data (N1)", "N2": "Row-wise 5-fold, selection within folds (N2)"}
    for r in y9.itertuples():
        rows.append({"Validation": lab[r.cell], "Classifier": r.model, "Row AUC": f2(r.row_auc), "Subject AUC": f2(r.subj_auc),
                     "Shuffled row AUC (2.5–97.5)": sec(r.shuf_row_auc, (r.shuf_row_auc_p2_5, r.shuf_row_auc_p97_5)),
                     "Shuffled subject AUC (2.5–97.5)": sec(r.shuf_subj_auc, (r.shuf_subj_auc_p2_5, r.shuf_subj_auc_p97_5))})
    for r in pp.itertuples():
        rows.append({"Validation": "Subject-wise (P)", "Classifier": r.model, "Row AUC": f2(r.row_auc),
                     "Subject AUC": f"{f2(r.subj_auc)} [{ci(r.rep_min, r.rep_max)}]", "Shuffled row AUC (2.5–97.5)": DASH,
                     "Shuffled subject AUC (2.5–97.5)": DASH if pd.isna(r.null_mean) else f2(r.null_mean)})
    df = pd.DataFrame(rows)
    groups = {0: "Features of this study (relative band power, 465-s eyes-closed block, 4 segments per participant)",
              3: "Features distributed with the dataset (04-B primary variant; 112 participants, 448 rows)"}
    notes = ["Segment-level split: the four segments of a participant can fall into training and test folds (no grouping); subject AUC from "
             "the mean held-out score of the four segments; 20 repetitions; shuffled labels: 200 participant-level permutations × 1 repetition "
             "(descriptive). Subject-level split: primary analysis (Table 2); shuffled: 1000 permutations. Cohort-level: transfer AUC T̄ "
             "(Table 3); shuffled: T̄ under the same 1000 permutations. 95% CI in parentheses where available.",
             "Dataset features: N1 and N2 with row-wise 5-fold cross-validation, 10 repetitions; shuffled: 200 permutations × 1 repetition "
             "(descriptive). Subject-wise P: 20 repetitions, range over repetitions in brackets; shuffled subject AUC mean from the earlier "
             "permutation run (SVM only)."]
    write("TableS4", "TableS4", "Validation levels and leakage.", df, notes, colspec="llllll", groups=groups)


# ---------------------------------------------------------------- Table S5
def tableS5():
    h = rd(f"Y_hiperparametre_{V}.csv")
    r10 = rd(f"Y10_seviye_{V}_reps.csv")
    b = pd.DataFrame([x for s in r10.best for x in json.loads(s)])
    h10 = b.groupby(["sel__k", "m__C"]).size().reset_index(name="n_folds").rename(columns={"sel__k": "k", "m__C": "C"})
    h10.insert(0, "analysis", "Y10")
    h = pd.concat([h, h10], ignore_index=True)
    assert (h.groupby("analysis").n_folds.sum() == 100).all()
    name = {"Y1a": "Primary (relative power)", "Y4c": "Nuisance variables removed", "Y10": "Segment-level split"}
    df = pd.DataFrame({"Analysis": h.analysis.map(name), "k": h.k.astype(int), "C": h.C.map(lambda c: f"{c:g}"), "Number of folds": h.n_folds.astype(int)})
    notes = ["Parameters selected by the inner 5-fold grid search (k ∈ {10, 50, 100, 500} features by ANOVA F; RBF-SVM C ∈ {0.1, 1, 10}) "
             "in the 100 outer folds (5 folds × 20 repetitions) of each analysis."]
    write("TableS5", "TableS5", "Hyperparameters selected by the inner loop.", df, notes, colspec="lrrr")


if __name__ == "__main__":
    table1(); table2(); table3(); table4(); tableS2(); tableS3(); tableS4(); tableS5()

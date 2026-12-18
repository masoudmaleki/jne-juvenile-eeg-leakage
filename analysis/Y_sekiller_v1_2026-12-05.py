"""Figures (v1, 2026-12-05). Tanım: CLAUDE.md "Y ŞEKİL VE TABLO TANIMLARI" (commit b960ab0). Yeni model yok.
Bütün değerler kayıtlı CSV'lerden ya da checkpoint'lerden okunur; Fig1 yalnız şemadır (sayılar Y1_sonuc / Y3_sonuc / Y_hiperparametre'den).

Okur:  analysis/Y1_sonuc, Y2_sonuc, Y3_sonuc, Y4_sonuc, Y6_sonuc, Y8_sonuc (v1_2026-12-04), Y5b_altkume, Y3_katlar, Y3_kat_ozet,
       Y10_seviye_v1_2026-12-05_{reps.csv,perm_ckpt.jsonl}, Y1a_perm_ckpt_v1_2026-12-04.jsonl, Y7_topografi_v1_2026-12-04_{hedges_g,kumeler}.csv,
       Y5_grup_ici_v1_2026-12-04_{skorlar,sonuc}.csv, v1.0.0/sub-1005sg preprocessed .set (yalnız kanal konumları; yalnız okuma)
İçe aktarır: 07_amplitude_decomp_v1_2026-10-02 (BANDS; değiştirmez)
Yazar: outputs/figures/{Fig1_ctv, Fig2_main, Fig3_ctv_results, Fig4_topo, FigS1_drift, FigS2_resolution}_v1_2026-12-05.{pdf,png}
"""
from pathlib import Path
import importlib, json, sys, textwrap, warnings
import numpy as np, pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import matplotlib.dates as mdates

warnings.filterwarnings("ignore")
A = Path(__file__).resolve().parent; ROOT = A.parent; DS = ROOT / "v1.0.0"
OUTD = ROOT / "outputs" / "figures"; OUTD.mkdir(parents=True, exist_ok=True)
sys.path.insert(0, str(A)); sys.dont_write_bytecode = True
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
M7 = importlib.import_module("07_amplitude_decomp_v1_2026-10-02")
V = "v1_2026-12-05"; MM = 1 / 25.4
C_SG, C_SG2, C_CG, C_GREY = "#D55E00", "#0072B2", "#009E73", "#7F7F7F"
C_SVM, C_LR = "#000000", "#CC79A7"
FONT = "Arial" if any("arial" in f.lower() for f in font_manager.findSystemFonts()) else "DejaVu Sans"
plt.rcParams.update({"font.family": FONT, "font.size": 7, "axes.labelsize": 7.5, "axes.titlesize": 8, "xtick.labelsize": 7,
                     "ytick.labelsize": 7, "legend.fontsize": 7, "axes.linewidth": 0.6, "xtick.major.width": 0.6, "ytick.major.width": 0.6,
                     "pdf.fonttype": 42, "ps.fonttype": 42, "axes.spines.top": False, "axes.spines.right": False, "mathtext.fontset": "custom",
                     "mathtext.rm": FONT, "mathtext.it": f"{FONT}:italic", "mathtext.bf": f"{FONT}:bold"})
LOG = []


def rd(n):
    return pd.read_csv(A / n)


def jl(n):
    return pd.DataFrame([json.loads(l) for l in (A / n).read_text(encoding="utf-8").splitlines() if l.strip()])


def save(fig, name):
    w, h = fig.get_size_inches() / MM
    assert h <= 230.01, (name, h)
    for ext, kw in [("pdf", {}), ("png", {"dpi": 600})]:
        fig.savefig(OUTD / f"{name}_{V}.{ext}", **kw)
    plt.close(fig); LOG.append(f"{name}: {w:.0f} × {h:.0f} mm"); print(LOG[-1])


def letter(ax, s, x=-0.02, y=1.02):
    ax.text(x, y, s, transform=ax.transAxes, fontsize=8, fontweight="bold", va="bottom", ha="right")


def chance(ax, axis="x"):
    (ax.axvline if axis == "x" else ax.axhline)(0.5, color=C_GREY, lw=0.5, ls="--", zorder=0)


# ---------------------------------------------------------------- Fig 1
def fig1():
    y1 = rd("Y1_sonuc_v1_2026-12-04.csv").set_index("analysis").loc["Y1a"]
    n_sg, n_cg = int(y1.n_pos), int(y1.n_neg)
    k3 = rd(f"Y3_katlar_{V}.csv"); n_folds = len(k3); n_rep = k3.rep.nunique(); n_outer = k3.fold.nunique()
    n_sg2 = int((rd("Y5_grup_ici_v1_2026-12-04_skorlar.csv").group == "sg2").sum())     # sg2 sayısı Y5 skor dosyasından
    H = 80
    fig = plt.figure(figsize=(190 * MM, H * MM)); ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 190); ax.set_ylim(0, H); ax.axis("off")

    def box(x, y, w, h, txt, cols, fs=7):
        for k, c in enumerate(cols):
            ax.add_patch(FancyBboxPatch((x + 0.9 * k, y + 0.9 * k), w - 1.8 * k, h - 1.8 * k, boxstyle="round,pad=0,rounding_size=1.5",
                                        fc="white" if k == 0 else "none", ec=c, lw=1.0))
        ax.text(x + w / 2, y + h / 2, txt, ha="center", va="center", fontsize=fs, linespacing=1.35)

    def arrow(p, q):
        ax.add_patch(FancyArrowPatch(p, q, arrowstyle="-|>", mutation_scale=8, lw=0.8, color="#333333", shrinkA=0, shrinkB=0))
    W = lambda s, n: "\n".join(textwrap.wrap(s, n))
    yb, hb = 34, 30
    box(3, yb, 36, hb, "Source cohort:\noffenders sg (n = %d)\nand controls cg (n = %d)" % (n_sg, n_cg), [C_SG, C_CG])
    box(47, yb, 42, hb, W(f"Subject-wise nested cross-validation: {n_outer} outer folds × {n_rep} repetitions; inner 5-fold loop selects k and C", 28), [C_GREY])
    box(97, yb, 34, hb, W("Model of fold k (trained on the training sg and cg participants)", 20), [C_GREY])
    box(141, 55, 46, 21, "Held-out sg and held-out cg\n→ source AUC $S_k$", [C_SG, C_CG])
    box(141, 28, 46, 24, W(f"All sg2 participants (n = {n_sg2}, never used in training) and the same held-out cg", 30) + "\n→ transfer AUC $T_k$",
        [C_SG2, C_CG])
    arrow((39, yb + hb / 2), (47, yb + hb / 2)); arrow((89, yb + hb / 2), (97, yb + hb / 2))
    arrow((131, yb + hb / 2 + 5), (141, 65.5)); arrow((131, yb + hb / 2 - 5), (141, 40))
    txt6 = (f"Over the {n_folds} folds: mean source AUC $\\bar{{S}}$, mean transfer AUC $\\bar{{T}}$, transfer gap $\\Delta = \\bar{{S}} - \\bar{{T}}$, "
            "retention ratio $\\mathrm{TRR} = (\\bar{T} - 0.5)/(\\bar{S} - 0.5)$;\njoint participant bootstrap with shared weights for cg, sg and sg2; "
            "drift check within each cohort.")
    box(3, 3, 184, 16, txt6, [C_GREY], fs=7.5)
    arrow((164, 28), (164, 19))
    ax.add_patch(FancyArrowPatch((187, 65.5), (187, 19), connectionstyle="bar,fraction=-0.04", arrowstyle="-|>", mutation_scale=8,
                                 lw=0.8, color="#333333"))
    save(fig, "Fig1_ctv")


# ---------------------------------------------------------------- Fig 2
SPEC2 = [("Primary", [("Y1a", "Long eyes-closed block, relative power")]),
         ("Sensitivity", [("Y1b", "Eyes-closed epochs"), ("Y1c", "Eyes-open epochs"), ("Y1d", "All four epochs"), ("Y1e", "Absolute power"),
                          ("Y2", "sg + sg2 vs cg")]),
         ("Nuisance variables", [("Y4a", "Age, clock time and muscle index only"), ("Y4b", "EEG + age, clock time and muscle index"),
                                 ("Y4c", "EEG with age, clock time and muscle index removed")]),
         ("Subsets (no retraining)", [("Y5b_a", "Offenders without cocaine or cannabis use"), ("Y5b_b", "Offenders with cocaine or cannabis use"),
                                      ("Y5b_c", "Ages 15–18 in both groups")]),
         ("Spatial", [("Y8a", "Without the C block"), ("Y8b", "A block only")])]


def fig2():
    s = pd.concat([rd("Y1_sonuc_v1_2026-12-04.csv"), rd("Y2_sonuc_v1_2026-12-04.csv"), rd("Y4_sonuc_v1_2026-12-04.csv"),
                   rd("Y8_sonuc_v1_2026-12-04.csv")], ignore_index=True).set_index("analysis")
    b = rd(f"Y5b_altkume_{V}.csv")
    rows, gpos, y = [], [], 0
    for g, items in SPEC2:
        y0 = y
        for k, nm in items:
            if k.startswith("Y5b"):
                r = b[b.subset.str.startswith(k[-1] + ":")].iloc[0]; rows.append((y, nm, r.auc, r.ci_low, r.ci_high, np.nan))
            else:
                r = s.loc[k]; rows.append((y, nm, r.auc, r.ci_low, r.ci_high, r.get("null_p95", np.nan)))
            y += 1
        gpos.append((g, y0, y - 1)); y += 0.6
    fig = plt.figure(figsize=(140 * MM, 105 * MM)); ax = fig.add_axes([0.47, 0.17, 0.50, 0.81])
    for yy, nm, a, lo, hi, p95 in rows:
        ax.plot([lo, hi], [yy, yy], color="black", lw=0.9, solid_capstyle="butt")
        ax.plot(a, yy, "o", color="black", ms=3.6, zorder=3)
        if not np.isnan(p95): ax.plot([p95, p95], [yy - 0.28, yy + 0.28], color=C_GREY, lw=1.1, zorder=2)
    ax.set_yticks([r[0] for r in rows]); ax.set_yticklabels([r[1] for r in rows]); ax.invert_yaxis()
    ax.set_xlim(0.40, 1.00); ax.set_xticks(np.arange(0.4, 1.01, 0.1)); ax.set_xlabel("Subject-level AUC (95% CI)")
    ax.set_ylim(y - 0.6 + 0.2, -0.8); chance(ax)
    ax.tick_params(axis="y", length=0)
    for i, (g, a0, a1) in enumerate(gpos):
        if i: ax.axhline(a0 - 0.8, color=C_GREY, lw=0.4, xmin=-0.9, clip_on=False)
        fig.text(0.01, ax.transData.transform((0, (a0 + a1) / 2))[1] / fig.bbox.height, "\n".join(textwrap.wrap(g, 13)),
                 fontweight="bold", va="center", ha="left", fontsize=7)
    ax.plot([], [], "o-", color="black", ms=3.6, lw=0.9, label="AUC (95% CI)")
    ax.plot([], [], "|", color=C_GREY, ms=6, mew=1.1, label="95th percentile of permutation null")
    h, l = ax.get_legend_handles_labels()
    fig.legend(h, l, loc="lower center", bbox_to_anchor=(0.72, 0.0), ncol=2, frameon=False, handlelength=1.6, columnspacing=1.2)
    save(fig, "Fig2_main")


# ---------------------------------------------------------------- Fig 3
def fig3():
    k = rd(f"Y3_katlar_{V}.csv"); oz = rd(f"Y3_kat_ozet_{V}.csv").set_index("analysis").loc["Y3"]
    y3 = rd("Y3_sonuc_v1_2026-12-04.csv").set_index("analysis").loc["Y3"]; y1 = rd("Y1_sonuc_v1_2026-12-04.csv").set_index("analysis").loc["Y1a"]
    r10 = rd(f"Y10_seviye_{V}_reps.csv"); p10 = jl(f"Y10_seviye_{V}_perm_ckpt.jsonl"); p1 = jl("Y1a_perm_ckpt_v1_2026-12-04.jsonl")
    assert len(k) == 100 and len(r10) == 20 and len(p10) == 200 and len(p1) == 1000
    fig = plt.figure(figsize=(190 * MM, 74 * MM))
    axs = [fig.add_axes([0.06 + 0.33 * i, 0.30, 0.25, 0.64]) for i in range(3)]
    a = axs[0]
    a.plot([0.2, 1.0], [0.2, 1.0], ls="--", color=C_GREY, lw=0.6)
    a.scatter(k.S_k, k.T_k, s=9, color=C_SG2, alpha=0.45, lw=0)
    a.set_xlim(0.2, 1.0); a.set_ylim(0.2, 1.0); a.set_aspect("equal")
    a.set_xlabel("Source AUC $S_k$ (held-out sg vs cg)"); a.set_ylabel("Transfer AUC $T_k$ (sg2 vs held-out cg)")
    a.text(0.97, 0.04, f"$T_k < S_k$ in {int(oz.n_T_lt_S)} of {int(oz.n_folds)} folds", transform=a.transAxes, ha="right", va="bottom")
    b = axs[1]; d = k.S_k - k.T_k
    edges = np.arange(np.floor(d.min() / 0.05) * 0.05, np.ceil(d.max() / 0.05) * 0.05 + 1e-9, 0.05)
    b.axvspan(y3.D_lo, y3.D_hi, color=C_SG2, alpha=0.15, lw=0, label="Δ, 95% CI")
    b.hist(d, bins=edges, color=C_GREY, ec="white", lw=0.5)
    b.axvline(0, color=C_GREY, ls="--", lw=0.6); b.axvline(y3.Delta, color=C_SG2, lw=1.0, label=f"Δ = {y3.Delta:.3f}")
    b.set_xlabel("$S_k - T_k$"); b.set_ylabel("Folds"); b.legend(frameon=False, loc="upper left")
    b.yaxis.set_major_locator(matplotlib.ticker.MaxNLocator(integer=True))
    c = axs[2]; xs = np.arange(3)
    obs = [(r10.subj_auc.mean(), np.nan, np.nan), (y1.auc, y1.ci_low, y1.ci_high), (y3.T_bar, y3.T_lo, y3.T_hi)]
    sh = [p10.subj_auc.values, p1.auc.values, p1["T"].values]
    for i, ((m, lo, hi), v) in enumerate(zip(obs, sh)):
        q = np.percentile(v, [2.5, 97.5])
        c.errorbar(i + 0.12, v.mean(), yerr=[[v.mean() - q[0]], [q[1] - v.mean()]], fmt="D", color=C_GREY, ms=3.5, lw=0.9, capsize=0,
                   label="Shuffled labels (mean, 2.5–97.5th percentile)" if i == 0 else None)
        c.errorbar(i - 0.12, m, yerr=None if np.isnan(lo) else [[m - lo], [hi - m]], fmt="o", color="black", ms=3.8, lw=0.9, capsize=0,
                   label="Observed (95% CI)" if i == 0 else None)
    c.set_xticks(xs); c.set_xticklabels(["Segment-level", "Subject-level", "Cohort-level"]); c.set_xlim(-0.5, 2.5)
    c.set_ylim(0.40, 1.05); c.set_ylabel("AUC"); chance(c, "y")
    h, l = c.get_legend_handles_labels()
    c.legend(h[::-1], l[::-1], frameon=False, loc="upper center", bbox_to_anchor=(0.5, -0.16), fontsize=7)
    for ax_, s_ in zip(axs, "abc"): letter(ax_, s_, x=-0.2)
    save(fig, "Fig3_ctv_results")


# ---------------------------------------------------------------- Fig 4
def fig4():
    import mne
    raw = mne.io.read_raw_eeglab(DS / "sub-1005sg" / "eeg" / "sub-1005sg_task-restingstate_desc-preprocessed_eeg.set", preload=False, verbose="error")
    info = raw.info; ch = raw.ch_names
    g = rd("Y7_topografi_v1_2026-12-04_hedges_g.csv"); cl = rd("Y7_topografi_v1_2026-12-04_kumeler.csv")
    bands = list(M7.BANDS)
    fig = plt.figure(figsize=(190 * MM, 100 * MM))
    vmax = 0.8
    rows = [("Y7", "sg vs cg"), ("Y7c", "sg2 vs cg")]
    for i, (t, lab) in enumerate(rows):
        for j, b in enumerate(bands):
            ax = fig.add_axes([0.07 + 0.20 * j, 0.53 - 0.45 * i, 0.185, 0.38])
            d = g[(g.test == t) & (g.band == b)].set_index("channel").hedges_g.reindex(ch)
            assert d.notna().all()
            sig = cl[(cl.test == t) & (cl.band == b) & (cl.cluster_p < 0.05)]
            mch = set(c for s in sig.channels for c in s.split(";"))
            mask = np.array([c in mch for c in ch])
            im, _ = mne.viz.plot_topomap(d.values, info, axes=ax, cmap="RdBu_r", vlim=(-vmax, vmax), show=False, contours=0, sensors=False,
                                         mask=mask, mask_params=dict(marker="o", markerfacecolor="k", markeredgecolor="k", markersize=1.6, linewidth=0),
                                         outlines="head")
            if i == 0:
                lo, hi = M7.BANDS[b]; ax.set_title(f"{b.capitalize()} ({lo}–{hi} Hz)", fontsize=8, pad=3)
            if j == 0:
                ax.text(-0.12, 0.5, lab, transform=ax.transAxes, rotation=90, va="center", ha="center", fontsize=8)
                ax.text(-0.18, 1.02, "ab"[i], transform=ax.transAxes, fontsize=8, fontweight="bold", va="bottom", ha="left")
    cax = fig.add_axes([0.875, 0.2, 0.012, 0.6])
    cb = fig.colorbar(im, cax=cax); cb.set_label("Hedges' g (offenders − controls)"); cb.outline.set_linewidth(0.5)
    cb.set_ticks(np.linspace(-vmax, vmax, 5))
    save(fig, "Fig4_topo")


# ---------------------------------------------------------------- Fig S1
def figS1():
    sc = rd("Y5_grup_ici_v1_2026-12-04_skorlar.csv"); so = rd("Y5_grup_ici_v1_2026-12-04_sonuc.csv")
    so = so[so.test.str.contains("kayıt tarihi")].set_index("group")
    fig = plt.figure(figsize=(190 * MM, 72 * MM))
    t0 = pd.Timestamp("2021-01-01")
    mn = lambda v: f"{v:.2f}".replace("-", "−")
    for i, (gname, col) in enumerate([("cg", C_CG), ("sg", C_SG), ("sg2", C_SG2)]):
        ax = fig.add_axes([0.07 + 0.32 * i, 0.25, 0.26, 0.68])
        d = sc[sc.group == gname]; x = t0 + pd.to_timedelta(d.date_days, unit="D")
        ax.scatter(x, d.score, s=10, color=col, alpha=0.7, lw=0)
        ax.axhline(0, color=C_GREY, lw=0.5, ls="--")
        lo, hi = d.score.min(), d.score.max(); ax.set_ylim(lo - 0.05 * (hi - lo), hi + 0.35 * (hi - lo))   # metin için üst boşluk
        r = so.loc[gname]
        ax.text(0.03, 0.97, f"{gname} (n = {len(d)})\nρ = {mn(r.estimate)} (95% CI {mn(r.ci_low)}–{mn(r.ci_high)})", transform=ax.transAxes,
                va="top", ha="left")
        span = (x.max() - x.min()).days
        ax.xaxis.set_major_locator(mdates.MonthLocator(interval=1 if span < 150 else 2)); ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y-%m"))
        plt.setp(ax.get_xticklabels(), rotation=30, ha="right")
        ax.set_xlabel("Recording date")
        if i == 0: ax.set_ylabel("Model score (decision value)")
        letter(ax, "abc"[i], x=-0.12)
    save(fig, "FigS1_drift")


# ---------------------------------------------------------------- Fig S2
def figS2():
    s = rd("Y6_sonuc_v1_2026-12-04.csv").set_index("analysis")
    fig = plt.figure(figsize=(90 * MM, 70 * MM)); ax = fig.add_axes([0.16, 0.15, 0.80, 0.80])
    res = [("kanal", "Channel"), ("bolge", "Region"), ("global", "Global")]
    for off, clf, col, lab in [(-0.1, "svc", C_SVM, "SVM"), (0.1, "lr", C_LR, "LR")]:
        r = [s.loc[f"Y6_{k}_{clf}_yok"] for k, _ in res]
        ax.errorbar(np.arange(3) + off, [x.auc for x in r], yerr=[[x.auc - x.ci_low for x in r], [x.ci_high - x.auc for x in r]], fmt="o-",
                    color=col, ms=3.5, lw=0.9, capsize=0, label=lab)
    ref = s.loc["Y6_ref_roi14_lr"]
    ax.axhline(ref.auc, color=C_LR, ls=(0, (4, 2)), lw=0.8, label=f"Reference: 14 ROI features, LR ({ref.auc:.2f})")
    chance(ax, "y")
    ax.set_xticks(range(3)); ax.set_xticklabels([n for _, n in res]); ax.set_xlim(-0.5, 2.5)
    ax.set_ylim(0.3, 0.9); ax.set_ylabel("Subject-level AUC (95% CI)"); ax.set_xlabel("Spatial resolution (no channel exclusion)")
    ax.legend(frameon=False, loc="upper right")
    save(fig, "FigS2_resolution")


if __name__ == "__main__":
    print("yazı tipi:", FONT)
    fig1(); fig2(); fig3(); fig4(); figS1(); figS2()

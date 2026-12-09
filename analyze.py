"""Merge all result CSVs and write results/summary.md (means, bootstrap CIs, paired Wilcoxon tests)."""
import glob, sys
import numpy as np, pandas as pd
from scipy.stats import wilcoxon

rng = np.random.default_rng(0)
src = sys.argv[1] if len(sys.argv) > 1 else "results"
cl = pd.concat([pd.read_csv(f) for f in glob.glob(f"{src}/classic_*.csv")], ignore_index=True)
cn = pd.concat([pd.read_csv(f) for f in glob.glob(f"{src}/cnn_*.csv") if not f.endswith("_cm.csv")], ignore_index=True)
cn = cn.rename(columns={"mode": "scenario"}); cn["model"] = "CNN"; cn["thr"] = 0.0
df = pd.concat([cl, cn], ignore_index=True)
df.to_csv(f"{src}/all_long.csv", index=False)


def ci(v):
    b = [rng.choice(v, len(v)).mean() for _ in range(10000)]
    return np.percentile(b, [2.5, 97.5])


def per_subject(scn, model, thr=0.0, col="acc"):
    x = df[(df.scenario == scn) & (df.model == model) & (df.thr == thr)]
    return x.groupby("subject")[col].mean()          # mean over seeds, per subject


out = ["# Results summary", ""]
out += ["## Main table (threshold-free ZC/SSC)", "",
        "| Scenario | Model | n seeds | Accuracy (mean +- sd over subjects) | 95% CI (bootstrap over subjects) | Macro-F1 |", "|---|---|---|---|---|---|"]
for scn in ["loso", "within"]:
    for m in ["SVM", "kNN", "RF", "LDA", "CNN"]:
        x = df[(df.scenario == scn) & (df.model == m) & (df.thr == 0.0)]
        if x.empty: continue
        a = per_subject(scn, m).values; f = per_subject(scn, m, col="macro_f1").values; lo, hi = ci(a)
        out.append(f"| {scn} | {m} | {x.seed.nunique()} | {a.mean():.3f} +- {a.std(ddof=1):.3f} | [{lo:.3f}, {hi:.3f}] | {f.mean():.3f} |")

out += ["", "## Seed variability (mean accuracy over subjects, per seed)", "", "| Scenario | Model | per-seed means | mean +- sd over seeds |", "|---|---|---|---|"]
for scn in ["loso", "within"]:
    for m in ["RF", "CNN"]:
        x = df[(df.scenario == scn) & (df.model == m) & (df.thr == 0.0)]
        if x.empty: continue
        s = x.groupby("seed").acc.mean()
        out.append(f"| {scn} | {m} | {', '.join(f'{v:.3f}' for v in s)} | {s.mean():.3f} +- {s.std(ddof=1) if len(s)>1 else float('nan'):.3f} |")


def wil(a, b):
    d = a - b
    return d.mean(), wilcoxon(a, b).pvalue


out += ["", "## Paired Wilcoxon tests (36 subjects; seed-averaged per subject)", "", "| Comparison | mean diff | p |", "|---|---|---|"]
for scn in ["loso", "within"]:
    for m in ["RF", "SVM", "kNN", "LDA"]:
        if ((df.scenario == scn) & (df.model == m)).any() and ((df.scenario == scn) & (df.model == "CNN")).any():
            md, p = wil(per_subject(scn, "CNN"), per_subject(scn, m))
            out.append(f"| {scn}: CNN - {m} | {md:+.3f} | {p:.2g} |")
for m in ["CNN", "RF", "SVM", "kNN", "LDA"]:
    if ((df.scenario == "loso") & (df.model == m)).any() and ((df.scenario == "within") & (df.model == m)).any():
        md, p = wil(per_subject("within", m), per_subject("loso", m))
        out.append(f"| within - loso: {m} | {md:+.3f} | {p:.2g} |")

out += ["", "## ZC/SSC dead-zone ablation (thr in units of global signal std; 0 = paper setting)", "", "| Scenario | Model | thr | Accuracy (mean) | Macro-F1 |", "|---|---|---|---|---|"]
for scn in ["loso", "within"]:
    for m in ["SVM", "RF", "LDA"]:
        for t in sorted(df[(df.scenario == scn) & (df.model == m)].thr.unique()):
            a = df[(df.scenario == scn) & (df.model == m) & (df.thr == t) & (df.seed == 0)]
            if len(a) == 36: out.append(f"| {scn} | {m} | {t} | {a.acc.mean():.3f} | {a.macro_f1.mean():.3f} |")
open(f"{src}/summary.md", "w").write("\n".join(out) + "\n")
print("\n".join(out))

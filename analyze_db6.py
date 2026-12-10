"""Aggregate DB6 per-subject JSON files into results/db6/summary.md and CSVs."""
import glob, json, sys
import numpy as np, pandas as pd
from scipy.stats import wilcoxon
src = sys.argv[1]; out = sys.argv[2]
rows, tim = [], []
for f in sorted(glob.glob(f"{src}/**/subject_*.json", recursive=True)):
    d = json.load(open(f)); rows += d["rows"]
    tim.append(dict(subject=d["rows"][0]["subject"], **d["timing_ms"], cpus=d["cpus"]))
df = pd.DataFrame(rows); tm = pd.DataFrame(tim)
df.to_csv(f"{out}/db6_long.csv", index=False); tm.to_csv(f"{out}/db6_timing.csv", index=False)
n = df.subject.nunique()
L = [f"# NinaPro DB6 results ({n} subjects, subject-specific, 8 classes: rest + 7 grasps)\n",
     "Training M1 = day 1 session 1; M2 = day 1 sessions 1+2. Windows 400 ms, step 200 ms. Descriptive; with this few subjects, p-values are exploratory.\n"]
d4 = df[df.L == 400].copy()
d4["cond"] = np.where(d4.test == "D1_T2", "same day (D1 T2)", "later day (D2-D5 mean)")
g = d4[d4.train == "M1"].groupby(["model", "cond", "subject"])[["acc", "f1"]].mean().reset_index()
t = g.groupby(["model", "cond"])[["acc", "f1"]].agg(["mean", "std"]).round(3)
L += ["## M1: same day vs later days (accuracy, macro-F1; mean/sd over subjects)\n", t.to_markdown(), "\n"]
pv = d4[(d4.train == "M1")].pivot_table(index=["model", "test"], columns="subject", values="acc")
m = d4[(d4.train == "M1")].groupby(["model", "test"]).acc.agg(["mean", "std"]).round(3)
L += ["## M1 accuracy by test day\n", m.to_markdown(), "\n"]
m2 = d4[(d4.train == "M2")].groupby(["model", "test"]).acc.agg(["mean", "std"]).round(3)
L += ["## M2 (day 1, both sessions) accuracy by test day\n", m2.to_markdown(), "\n"]
s0 = d4[d4.train == "S0"].groupby("model")[["acc", "f1"]].agg(["mean", "std"]).round(3)
L += ["## Within-session control (D1 T1: first half train, second half test)\n", s0.to_markdown(), "\n"]
w = []
piv = g.pivot_table(index="subject", columns=["model", "cond"], values="acc")
for mo in piv.columns.levels[0]:
    a, b = piv[(mo, "same day (D1 T2)")], piv[(mo, "later day (D2-D5 mean)")]
    try: p = wilcoxon(a, b).pvalue
    except Exception: p = float("nan")
    w.append(f"- {mo}: same day minus later days = {(a-b).mean():+.3f}, Wilcoxon p = {p:.4f}")
L += ["## Drop from same day to later days (paired over subjects)\n"] + w + [""]
later = d4[(d4.train == "M1") & (d4.test != "D1_T2")].groupby(["model", "subject"]).acc.mean().unstack(0)
w = []
for mo in [c for c in later.columns if c != "CNN"]:
    diff = later["CNN"] - later[mo]
    try: p = wilcoxon(later["CNN"], later[mo]).pvalue
    except Exception: p = float("nan")
    w.append(f"- CNN minus {mo} (later days, M1): {diff.mean():+.3f}, Wilcoxon p = {p:.4f}")
L += ["## CNN vs classical on later days\n"] + w + [""]
sw = df[(df.train == "M1") & (df.model != "CNN")].copy()
sw["cond"] = np.where(sw.test == "D1_T2", "same day", "later days")
s = sw.groupby(["model", "cond", "L"]).acc.mean().unstack("L").round(3)
L += ["## Window length sweep (classical, M1; accuracy by window length in ms)\n", s.to_markdown(), "\n"]
tt = tm.drop(columns=["subject"]).agg(["median", "max"]).round(2)
L += ["## Per-window compute time (feature extraction/spectrogram + prediction, single window, CPU, ms)\n",
      tt.to_markdown(), "\nOffline estimate on a CI runner, batch size 1; not evidence of real-time performance on an embedded device.\n"]
open(f"{out}/summary.md", "w").write("\n".join(L)); print("\n".join(L))

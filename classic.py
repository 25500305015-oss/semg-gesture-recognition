"""Classical classifiers (SVM, kNN, RF, LDA): subject-independent (LOSO) or subject-specific.

Writes a long-format CSV: scenario, thr, model, seed, subject, acc, macro_f1.
--thr is the ZC/SSC dead-zone in units of the global signal std (0 = threshold-free).
"""
import argparse
import numpy as np, pandas as pd
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC
from sklearn.neighbors import KNeighborsClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis
from sklearn.metrics import f1_score
from feats import features

ap = argparse.ArgumentParser()
ap.add_argument("--scenario", choices=["loso", "within"], required=True)
ap.add_argument("--thr", type=float, default=0.0)
ap.add_argument("--models", default="SVM,kNN,RF,LDA")
ap.add_argument("--rf-seeds", default="0")
ap.add_argument("--out", required=True)
ap.add_argument("--max-subjects", type=int, default=0)
a = ap.parse_args()

d = np.load("windows.npz")
X, y, g, rec = d["X"], d["y"], d["g"], d["rec"]
F = features(X, thr=a.thr * X.std())


def make(name, seed):
    if name == "SVM": return make_pipeline(StandardScaler(), SVC())
    if name == "kNN": return make_pipeline(StandardScaler(), KNeighborsClassifier(5))
    if name == "LDA": return make_pipeline(StandardScaler(), LinearDiscriminantAnalysis())
    if name == "RF": return make_pipeline(StandardScaler(), RandomForestClassifier(200, random_state=seed, n_jobs=-1))


rows = []
subs = np.unique(g)
if a.max_subjects: subs = subs[:a.max_subjects]
for si, s in enumerate(subs):
    if a.scenario == "loso":
        tr, te = g != s, g == s
    else:
        tr, te = (g == s) & (rec == 1), (g == s) & (rec == 2)
    for name in a.models.split(","):
        seeds = [int(v) for v in a.rf_seeds.split(",")] if name == "RF" else [0]
        for sd in seeds:
            m = make(name, sd).fit(F[tr], y[tr])
            p = m.predict(F[te])
            rows.append(dict(scenario=a.scenario, thr=a.thr, model=name, seed=sd, subject=si,
                             acc=float((p == y[te]).mean()),
                             macro_f1=float(f1_score(y[te], p, average="macro", labels=[1, 2, 3, 4, 5, 6]))))
    print(a.scenario, a.thr, si + 1, "/", len(subs), flush=True)
pd.DataFrame(rows).to_csv(a.out, index=False)

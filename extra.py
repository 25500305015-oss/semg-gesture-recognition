"""Extra experiments addressing reviewer concerns.

datasize : LOSO with the training set subsampled to N windows (default 160, as in the subject-specific setting)
bandlimit: CNN with spectrogram bins above 50 Hz removed (LOSO or subject-specific)
tune     : classical classifiers with grid search on training data only (nested; inner CV grouped by subject)
Long-format CSV output: experiment, scenario, model, seed, subject, acc, macro_f1
"""
import argparse
import numpy as np, pandas as pd, torch
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC
from sklearn.neighbors import KNeighborsClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis
from sklearn.model_selection import GridSearchCV, GroupKFold, StratifiedKFold
from sklearn.metrics import f1_score
from feats import features
import cnn_loso as C

ap = argparse.ArgumentParser()
ap.add_argument("exp", choices=["datasize", "bandlimit", "tune"])
ap.add_argument("--scenario", choices=["loso", "within"], default="loso")
ap.add_argument("--models", default="SVM,RF,LDA,CNN")
ap.add_argument("--seeds", default="0")
ap.add_argument("--n", type=int, default=160)
ap.add_argument("--out", required=True)
ap.add_argument("--max-subjects", type=int, default=0)
a = ap.parse_args()
torch.set_num_threads(2)

d = np.load("windows.npz")
X, y, g, rec = d["X"], d["y"].astype(int), d["g"], d["rec"]
F = features(X)
S = C.spec(X)
subs = np.unique(g)
if a.max_subjects: subs = subs[:a.max_subjects]


def score(yt, p):
    return float((yt == p).mean()), float(f1_score(yt, p, average="macro", labels=[1, 2, 3, 4, 5, 6]))


def base(name, seed):
    return {"SVM": lambda: SVC(), "kNN": lambda: KNeighborsClassifier(5), "LDA": lambda: LinearDiscriminantAnalysis(),
            "RF": lambda: RandomForestClassifier(200, random_state=seed, n_jobs=-1)}[name]()


GRIDS = {"SVM": {"svc__C": [1, 10, 100], "svc__gamma": [0.005, 0.025, 0.1]},
         "kNN": {"kneighborsclassifier__n_neighbors": [3, 5, 9, 15, 25]},
         "RF": {"randomforestclassifier__max_depth": [None, 20], "randomforestclassifier__min_samples_leaf": [1, 3],
                "randomforestclassifier__max_features": ["sqrt", 0.5]},
         "LDA": {"lineardiscriminantanalysis__solver": ["lsqr"], "lineardiscriminantanalysis__shrinkage": [None, "auto", 0.2]}}

rows = []
for seed in [int(v) for v in a.seeds.split(",")]:
    for si, s in enumerate(subs):
        if a.scenario == "loso":
            tr, te = np.where(g != s)[0], np.where(g == s)[0]
        else:
            tr, te = np.where((g == s) & (rec == 1))[0], np.where((g == s) & (rec == 2))[0]
        rng = np.random.default_rng(seed * 1000 + si)
        if a.exp == "datasize" and len(tr) > a.n:
            tr = rng.choice(tr, a.n, replace=False)
        for name in a.models.split(","):
            if name == "CNN":
                if a.exp == "tune": continue
                Sx = S[:, :, :5, :] if a.exp == "bandlimit" else S          # bins 0..50 Hz
                ep, bs = (20, 128) if (a.scenario == "loso" and a.exp == "bandlimit") else (30, 32)
                torch.manual_seed(seed); np.random.seed(seed)
                p = C.fit_predict(Sx[tr], y[tr] - 1, Sx[te], epochs=ep, batch=bs) + 1
            else:
                if a.exp == "bandlimit": continue
                pipe = make_pipeline(StandardScaler(), base(name, seed))
                if a.exp == "tune":
                    cv = GroupKFold(3) if a.scenario == "loso" else StratifiedKFold(3, shuffle=True, random_state=0)
                    gs = GridSearchCV(pipe, GRIDS[name], cv=cv, n_jobs=1 if name == "RF" else -1)
                    gs.fit(F[tr], y[tr], **({"groups": g[tr]} if a.scenario == "loso" else {}))
                    p = gs.predict(F[te])
                else:
                    p = pipe.fit(F[tr], y[tr]).predict(F[te])
            acc, f1 = score(y[te], p)
            rows.append(dict(experiment=a.exp, scenario=a.scenario, model=name, seed=seed, subject=si, acc=acc, macro_f1=f1))
        print(a.exp, a.scenario, "seed", seed, si + 1, "/", len(subs), flush=True)
pd.DataFrame(rows).to_csv(a.out, index=False)

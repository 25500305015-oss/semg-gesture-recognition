"""Spectrogram CNN: subject-independent (LOSO) or subject-specific, several seeds.

Writes <out>.csv (mode, seed, subject, acc, macro_f1) and <out>_cm.csv (pooled confusion matrix).
LOSO: 20 epochs, batch 128. Subject-specific (train recording 1, test recording 2): 30 epochs, batch 32.
"""
import argparse
import numpy as np, pandas as pd, torch, torch.nn as nn
from scipy.signal import spectrogram
from sklearn.metrics import f1_score, confusion_matrix

EPS = 1e-10
dev = "cuda" if torch.cuda.is_available() else "cpu"


def spec(X):
    _, _, S = spectrogram(X, fs=200, nperseg=16, noverlap=12, axis=-1)
    return 10 * np.log10(S + EPS)  # (N, 8, 9, 17)


class CNN(nn.Module):
    def __init__(self):
        super().__init__()
        self.f = nn.Sequential(
            nn.Conv2d(8, 32, 3, padding=1), nn.BatchNorm2d(32), nn.ReLU(),
            nn.Conv2d(32, 64, 3, padding=1), nn.BatchNorm2d(64), nn.ReLU(),
            nn.AdaptiveAvgPool2d(1), nn.Flatten(), nn.Dropout(0.3), nn.Linear(64, 6))

    def forward(self, x):
        return self.f(x)


def fit_predict(Xtr, ytr, Xte, epochs=20, batch=128):
    mu = Xtr.mean((0, 2, 3), keepdims=True)
    sd = Xtr.std((0, 2, 3), keepdims=True) + 1e-8
    Xtr = torch.tensor((Xtr - mu) / sd, dtype=torch.float32)
    Xte = torch.tensor((Xte - mu) / sd, dtype=torch.float32).to(dev)
    ytr = torch.tensor(ytr, dtype=torch.long)
    m = CNN().to(dev)
    opt = torch.optim.Adam(m.parameters(), 1e-3)
    lossf = nn.CrossEntropyLoss()
    for _ in range(epochs):
        m.train()
        perm = torch.randperm(len(Xtr))
        for i in range(0, len(Xtr), batch):
            idx = perm[i:i + batch]
            opt.zero_grad()
            lossf(m(Xtr[idx].to(dev)), ytr[idx].to(dev)).backward()
            opt.step()
    m.eval()
    with torch.no_grad():
        return m(Xte).argmax(1).cpu().numpy()


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", choices=["loso", "within"], required=True)
    ap.add_argument("--seeds", default="0")
    ap.add_argument("--out", required=True)
    ap.add_argument("--max-subjects", type=int, default=0)
    a = ap.parse_args()
    torch.set_num_threads(2)
    d = np.load("windows.npz")
    S, y0, g, rec = spec(d["X"]), d["y"].astype(int) - 1, d["g"], d["rec"]
    subs = np.unique(g)
    if a.max_subjects: subs = subs[:a.max_subjects]
    ep, bs = (20, 128) if a.mode == "loso" else (30, 32)
    rows, cms = [], {}
    for seed in [int(v) for v in a.seeds.split(",")]:
        cm = np.zeros((6, 6), int)
        for k, s in enumerate(subs):
            if a.mode == "loso":
                tr, te = g != s, g == s
            else:
                tr, te = (g == s) & (rec == 1), (g == s) & (rec == 2)
            torch.manual_seed(seed); np.random.seed(seed)
            p = fit_predict(S[tr], y0[tr], S[te], epochs=ep, batch=bs)
            cm += confusion_matrix(y0[te], p, labels=range(6))
            rows.append(dict(mode=a.mode, seed=seed, subject=k, acc=float((p == y0[te]).mean()),
                             macro_f1=float(f1_score(y0[te], p, average="macro", labels=range(6)))))
            print(a.mode, "seed", seed, k + 1, "/", len(subs), round(rows[-1]["acc"], 3), flush=True)
        cms[seed] = cm
    pd.DataFrame(rows).to_csv(a.out + ".csv", index=False)
    pd.concat({s: pd.DataFrame(c) for s, c in cms.items()}).to_csv(a.out + "_cm.csv")

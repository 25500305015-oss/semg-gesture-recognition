"""NinaPro DB6 repeatability experiment: train on day 1, test later days (subject-specific).

Per subject: classes = rest + 7 grasps (restimulus). 14 Delsys channels, 2 kHz -> band-pass 20-450 Hz,
50 Hz notch, decimated to 1 kHz. Windows 400 ms, step 200 ms (windows with a single label only).
Models: SVM, kNN, RF, LDA (MAV, RMS, WL, ZC, SSC) and a spectrogram CNN.
Training sets: M1 = day 1 session 1; M2 = day 1 sessions 1+2.
Tests: M1 -> D1_T2 (same day, other session), D2..D5; M2 -> D2..D5.
Also: window-length sweep (200/300/400 ms, classical, M1) and per-window inference time (CPU, offline).
"""
import argparse, glob, json, os, re, shutil, subprocess, sys, time
import numpy as np
import scipy.io as sio
from scipy.signal import butter, iirnotch, sosfiltfilt, filtfilt, spectrogram
from numpy.lib.stride_tricks import sliding_window_view
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC
from sklearn.neighbors import KNeighborsClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis
from sklearn.metrics import f1_score
from feats import features

FS = 1000
NCH = 14
STEP = 200  # samples at 1 kHz = 200 ms
LENS = {200: 200, 300: 300, 400: 400}
BASE = "https://ninapro.hevs.ch/files/DB6_Preproc/DB6_s{s}_{p}.zip"
EPS = 1e-10


def load_file(path):
    m = sio.loadmat(path)
    emg = m["emg"][:, :NCH].astype(np.float64)
    rs = m["restimulus"].ravel().astype(np.int16)
    sos = butter(4, [20, 450], btype="band", fs=2000, output="sos")
    emg = sosfiltfilt(sos, emg, axis=0)
    b, a = iirnotch(50, 30, fs=2000)
    emg = filtfilt(b, a, emg, axis=0)
    return emg[::2].astype(np.float32), rs[::2]


def windows(emg, rs, L):
    W = sliding_window_view(emg, L, axis=0)[::STEP]          # (n, C, L)
    R = sliding_window_view(rs, L)[::STEP]
    ok = R.min(1) == R.max(1)
    return np.ascontiguousarray(W[ok]), R[ok, 0].astype(np.int64)


def spec(X):
    _, _, S = spectrogram(X, fs=FS, nperseg=64, noverlap=48, axis=-1)
    return (10 * np.log10(S + EPS)).astype(np.float32)        # (N, 14, 33, 22)


def make(name):
    if name == "SVM": return make_pipeline(StandardScaler(), SVC())
    if name == "kNN": return make_pipeline(StandardScaler(), KNeighborsClassifier(5))
    if name == "LDA": return make_pipeline(StandardScaler(), LinearDiscriminantAnalysis())
    if name == "RF": return make_pipeline(StandardScaler(), RandomForestClassifier(200, random_state=0, n_jobs=-1))


def cnn_fit(Xtr, ytr, epochs, batch=64, seed=0, ncls=8):
    import torch, torch.nn as nn
    torch.manual_seed(seed); np.random.seed(seed)
    mu = Xtr.mean((0, 2, 3), keepdims=True); sd = Xtr.std((0, 2, 3), keepdims=True) + 1e-8
    Xt = torch.tensor((Xtr - mu) / sd); yt = torch.tensor(ytr)
    m = nn.Sequential(nn.Conv2d(NCH, 32, 3, padding=1), nn.BatchNorm2d(32), nn.ReLU(),
                      nn.Conv2d(32, 64, 3, padding=1), nn.BatchNorm2d(64), nn.ReLU(),
                      nn.AdaptiveAvgPool2d(1), nn.Flatten(), nn.Dropout(0.3), nn.Linear(64, ncls))
    opt = torch.optim.Adam(m.parameters(), 1e-3); lf = nn.CrossEntropyLoss()
    for _ in range(epochs):
        m.train(); perm = torch.randperm(len(Xt))
        for i in range(0, len(Xt), batch):
            ix = perm[i:i + batch]; opt.zero_grad(); lf(m(Xt[ix]), yt[ix]).backward(); opt.step()
    m.eval()

    def pred(X):
        with torch.no_grad():
            Z = torch.tensor((X - mu) / sd)
            return np.concatenate([m(Z[i:i + 512]).argmax(1).numpy() for i in range(0, len(Z), 512)])
    return pred


def score(y, p):
    return float((y == p).mean()), float(f1_score(y, p, average="macro"))


def run_subject(s, files, epochs, cnn=True):
    import torch
    torch.set_num_threads(os.cpu_count())
    D = {}
    for f in files:
        d, t = map(int, re.search(r"_D(\d+)_T(\d+)", f).groups())
        emg, rs = load_file(f)
        D[(d, t)] = {L: windows(emg, rs, L) for L in LENS.values()}
        print("loaded", f, {L: len(D[(d, t)][L][1]) for L in LENS.values()}, flush=True)
    allr = np.concatenate([D[k][400][1] for k in D]); cls = np.unique(allr)
    print('labels', {int(c): int((allr == c).sum()) for c in cls}, flush=True)
    lut = np.zeros(int(cls.max()) + 1, dtype=np.int64); lut[cls] = np.arange(len(cls))
    for k in D:
        for L in D[k]: D[k][L] = (D[k][L][0], lut[D[k][L][1]])
    res = []
    tests = {"M1": [(1, 2), (2, None), (3, None), (4, None), (5, None)], "M2": [(2, None), (3, None), (4, None), (5, None)]}
    def get(day, t, L):
        keys = [(day, t)] if t else [k for k in D if k[0] == day]
        X = np.concatenate([D[k][L][0] for k in keys]); y = np.concatenate([D[k][L][1] for k in keys]); return X, y
    def train_set(name, L):
        keys = [(1, 1)] if name == "M1" else [(1, 1), (1, 2)]
        return np.concatenate([D[k][L][0] for k in keys]), np.concatenate([D[k][L][1] for k in keys])
    timing = {}
    for name in ["M1", "M2"]:
        Xtr, ytr = train_set(name, 400)
        Ftr = features(Xtr)
        for mn in ["SVM", "kNN", "RF", "LDA"]:
            mod = make(mn).fit(Ftr, ytr)
            for (d, t) in tests[name]:
                Xte, yte = get(d, t, 400); p = mod.predict(features(Xte)); a, f = score(yte, p)
                res.append(dict(subject=s, train=name, model=mn, test=f"D{d}" + (f"_T{t}" if t else ""), L=400, acc=a, f1=f))
            if name == "M1":
                if mn == "SVM":
                    pass
                # window-length sweep on M1
                for L in (200, 300):
                    Xl, yl = train_set("M1", L); ml = make(mn).fit(features(Xl), yl)
                    for (d, t) in tests["M1"]:
                        Xte, yte = get(d, t, L); p = ml.predict(features(Xte)); a, f = score(yte, p)
                        res.append(dict(subject=s, train=name, model=mn, test=f"D{d}" + (f"_T{t}" if t else ""), L=L, acc=a, f1=f))
                # per-window latency (feature extraction + predict, batch of 1)
                Xte, _ = get(2, None, 400); idx = np.random.RandomState(0).choice(len(Xte), 100, replace=False)
                if mn == "RF": mod[-1].n_jobs = 1
                t0 = time.perf_counter()
                for i in idx: mod.predict(features(Xte[i:i + 1]))
                timing[mn] = (time.perf_counter() - t0) / 100 * 1000
        if cnn:
            Str = spec(Xtr)
            pred = cnn_fit(Str, ytr, epochs, ncls=len(cls))
            for (d, t) in tests[name]:
                Xte, yte = get(d, t, 400); p = pred(spec(Xte)); a, f = score(yte, p)
                res.append(dict(subject=s, train=name, model="CNN", test=f"D{d}" + (f"_T{t}" if t else ""), L=400, acc=a, f1=f))
            if name == "M1":
                Xte, _ = get(2, None, 400); idx = np.random.RandomState(0).choice(len(Xte), 100, replace=False)
                t0 = time.perf_counter()
                for i in idx: pred(spec(Xte[i:i + 1]))
                timing["CNN"] = (time.perf_counter() - t0) / 100 * 1000
        print("done", name, flush=True)
    # within-session control: alternate trials (each grasp segment plus the rest that follows it) of D1_T1 -> even trials train, odd trials test
    X1, y1 = D[(1, 1)][400]; start = np.concatenate([[y1[0] != lut[0]], (y1[1:] != y1[:-1]) & (y1[1:] != lut[0])]); tr = np.cumsum(start)
    Xa, ya, Xb, yb = X1[tr % 2 == 0], y1[tr % 2 == 0], X1[tr % 2 == 1], y1[tr % 2 == 1]
    Fa, Fb = features(Xa), features(Xb)
    for mn in ["SVM", "kNN", "RF", "LDA"]:
        a_, f_ = score(yb, make(mn).fit(Fa, ya).predict(Fb))
        res.append(dict(subject=s, train="S0", model=mn, test="D1_T1_odd_trials", L=400, acc=a_, f1=f_))
    if cnn:
        pred = cnn_fit(spec(Xa), ya, epochs, ncls=len(cls)); a_, f_ = score(yb, pred(spec(Xb)))
        res.append(dict(subject=s, train="S0", model="CNN", test="D1_T1_odd_trials", L=400, acc=a_, f1=f_))
    return res, timing


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--subject", type=int, required=True)
    ap.add_argument("--epochs", type=int, default=12)
    ap.add_argument("--local-dir", default="")
    ap.add_argument("--no-cnn", action="store_true")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    work = "db6_work"; os.makedirs(work, exist_ok=True)
    if a.local_dir:
        files = sorted(glob.glob(os.path.join(a.local_dir, "*.mat")))
    else:
        for p in ("a", "b"):
            z = f"{work}/s{a.subject}{p}.zip"
            subprocess.run(["curl", "-sfL", "--retry", "5", "--retry-delay", "20", "-m", "3000", "-o", z, BASE.format(s=a.subject, p=p)], check=True)
            subprocess.run(["unzip", "-q", "-o", z, "-d", work, "-x", "__MACOSX/*"], check=True); os.remove(z)
        files = sorted(glob.glob(f"{work}/**/S{a.subject}_D*_T*.mat", recursive=True))
    print(files, flush=True)
    res, timing = run_subject(a.subject, files, a.epochs, cnn=not a.no_cnn)
    json.dump(dict(rows=res, timing_ms=timing, cpus=os.cpu_count()), open(a.out, "w"))
    shutil.rmtree(work, ignore_errors=True)

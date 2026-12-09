"""Download the UCI EMG Data for Gestures dataset, preprocess it and save windows.

Output: windows.npz with X (N,8,80), y (1-6), g (subject id), rec (recording 1/2).
Expected: X.shape == (11591, 8, 80), class counts [1940 1857 1926 1949 1953 1966].
Rows that cannot be parsed (one malformed row in subject 34, recording 1) are skipped.
"""
import glob, os
import numpy as np, pandas as pd
from scipy.signal import butter, sosfiltfilt, iirnotch, filtfilt

URL = "https://archive.ics.uci.edu/static/public/481/emg+data+for+gestures.zip"
FS, WIN, STEP, OFFSET = 200, 80, 20, 0

if not glob.glob("**/*_raw_data_*.txt", recursive=True):
    os.system(f"wget -q -O emg.zip '{URL}' && unzip -oq emg.zip")
files = sorted(glob.glob("**/*_raw_data_*.txt", recursive=True))
print(len(files), "files")

sos = butter(4, [20, 95], btype="bandpass", fs=FS, output="sos")
bn, an = iirnotch(50, 30, fs=FS)

X, y, g, rec = [], [], [], []
for f in files:
    df = pd.read_csv(f, sep="\t", on_bad_lines="skip").apply(pd.to_numeric, errors="coerce").dropna()
    a = df.values[OFFSET::5]                       # every 5th row -> 200 Hz grid
    sig = filtfilt(bn, an, sosfiltfilt(sos, a[:, 1:9], axis=0), axis=0)
    lab = a[:, 9].astype(int)
    subj = int(os.path.basename(os.path.dirname(f)))
    rec_id = int(os.path.basename(f).split("_")[0])
    for s in range(0, len(sig) - WIN + 1, STEP):
        l = lab[s:s + WIN]
        if (l == l[0]).all() and 1 <= l[0] <= 6:
            X.append(sig[s:s + WIN].T)
            y.append(l[0]); g.append(subj); rec.append(rec_id)

X, y, g, rec = map(np.array, (X, y, g, rec))
print(X.shape, np.bincount(y)[1:])
assert X.shape == (11591, 8, 80), "window count differs from the paper"
np.savez_compressed("windows.npz", X=X, y=y, g=g, rec=rec)

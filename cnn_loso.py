"""Leave-one-subject-out evaluation of the spectrogram CNN."""
import numpy as np, pandas as pd, torch, torch.nn as nn
from scipy.signal import spectrogram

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
    d = np.load("windows.npz")
    S, y0, g = spec(d["X"]), d["y"].astype(int) - 1, d["g"]
    rows = []
    for k, s in enumerate(np.unique(g)):
        te = g == s
        torch.manual_seed(0)
        pred = fit_predict(S[~te], y0[~te], S[te])
        rows.append({"subject": s, "acc": float((pred == y0[te]).mean())})
        print(k + 1, s, rows[-1]["acc"])
    df = pd.DataFrame(rows)
    df.to_csv("loso_cnn.csv", index=False)
    print(df.acc.mean(), df.acc.std())

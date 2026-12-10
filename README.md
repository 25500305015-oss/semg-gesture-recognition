# sEMG gesture recognition

Subject-specific and subject-independent (leave-one-subject-out) sEMG gesture recognition on the UCI "EMG Data for Gestures" dataset (36 subjects, 8 channels, 6 classes): classical classifiers (SVM, k-NN, random forest, LDA) versus a spectrogram CNN.

Code accompanying the paper "Kisiye Ozel ve Kisiden Bagimsiz sEMG Hareket Tanima: Klasik Siniflandiricilar ile Spektrogram-CNN Karsilastirmasi".

## Usage

1. `python prepare_data.py` downloads the dataset, downsamples to 200 Hz, filters (4th-order zero-phase Butterworth 20-95 Hz, 50 Hz notch), cuts 400 ms windows with 100 ms step and writes `windows.npz`.
   Expected output: shape `(11591, 8, 80)` and class counts `[1940 1857 1926 1949 1953 1966]`.
2. `classic.py`, `cnn_loso.py`, `extra.py` and `analyze.py` run the classical classifiers, the spectrogram CNN, the additional analyses and the aggregation. All take command-line arguments (`--help`); the exact commands used for the paper are in `.github/workflows/experiments.yml` and `.github/workflows/extra.yml`.

Experiments were run through the GitHub Actions workflows in `.github/workflows/`. Raw per-subject outputs and summary tables are in `results/` (`results/summary.md`, `results/extra_summary.md`).

### NinaPro DB6 (cross-day analysis)

`db6.py` runs the subject-specific cross-session evaluation on NinaPro DB6 (10 subjects, 14 channels, 8 classes: rest + 7 grasps) for one subject (`--help` for arguments); `analyze_db6.py` aggregates the per-subject outputs. The workflow `.github/workflows/db6.yml` runs subjects 1-10. Per-subject outputs and tables are in `results/db6/` (`summary.md`, `db6_long.csv`, `db6_timing.csv`).

Requirements: numpy, scipy, pandas, scikit-learn, torch.

## Data

The datasets are not redistributed here. The UCI dataset is downloaded from the UCI Machine Learning Repository (doi: 10.24432/C5ZP5C); NinaPro DB6 is downloaded from https://ninapro.hevs.ch/instructions/DB6.html (Palermo et al., ICORR 2017, doi: 10.1109/ICORR.2017.8009405).

## License

MIT, see `LICENSE`.

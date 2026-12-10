# sEMG gesture recognition

Subject-specific and subject-independent (leave-one-subject-out) sEMG gesture recognition on the UCI "EMG Data for Gestures" dataset (36 subjects, 8 channels, 6 classes): classical classifiers (SVM, k-NN, random forest, LDA) versus a spectrogram CNN.

Code accompanying the paper "Kisiye Ozel ve Kisiden Bagimsiz sEMG Hareket Tanima: Klasik Siniflandiricilar ile Spektrogram-CNN Karsilastirmasi".

## Usage

1. `python prepare_data.py` downloads the dataset, downsamples to 200 Hz, filters (4th-order zero-phase Butterworth 20-95 Hz, 50 Hz notch), cuts 400 ms windows with 100 ms step and writes `windows.npz`.
   Expected output: shape `(11591, 8, 80)` and class counts `[1940 1857 1926 1949 1953 1966]`.
2. `python classic.py` runs the classical classifiers (leave-one-subject-out and subject-specific scenarios).
3. `python cnn_loso.py` runs the spectrogram CNN.
4. `python extra.py` runs the additional analyses (training-size control, band-limited CNN, nested tuning).
5. `python analyze.py` aggregates results (accuracy, macro-F1, bootstrap CIs, Wilcoxon tests).

Experiments were run through the GitHub Actions workflows in `.github/workflows/`. Raw per-subject outputs and summary tables are in `results/` (`results/summary.md`, `results/extra_summary.md`).

Requirements: numpy, scipy, pandas, scikit-learn, torch.

## Data

The dataset is not redistributed here. It is downloaded from the UCI Machine Learning Repository (doi: 10.24432/C5ZP5C).

## License

MIT, see `LICENSE`.

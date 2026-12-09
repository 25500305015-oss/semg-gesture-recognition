# sEMG gesture recognition

Subject-specific and subject-independent sEMG gesture recognition on the UCI "EMG Data for Gestures" dataset: classical classifiers (SVM, k-NN, random forest) versus a spectrogram CNN.

## Usage

1. `python prepare_data.py` downloads the dataset, downsamples to 200 Hz, filters (4th-order zero-phase Butterworth 20-95 Hz, 50 Hz notch), cuts 400 ms windows with 100 ms step and writes `windows.npz`.
   Expected output: shape `(11591, 8, 80)` and class counts `[1940 1857 1926 1949 1953 1966]`.
2. `python cnn_loso.py` runs leave-one-subject-out evaluation of the CNN and writes `loso_cnn.csv`.

Requirements: numpy, scipy, pandas, torch.

## Status

Work in progress. The scripts are being added as the experiments are completed.

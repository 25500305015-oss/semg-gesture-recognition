# Extra experiments (36 subjects, seed-averaged per subject)

| Experiment | Scenario | Model | n seeds | Accuracy | Macro-F1 | Baseline acc (same model) | Diff | Wilcoxon p |
|---|---|---|---|---|---|---|---|---|
| bandlimit | loso | CNN | 1 | 0.831 | 0.818 | 0.834 | -0.003 | 0.072 |
| bandlimit | within | CNN | 3 | 0.943 | 0.939 | 0.945 | -0.002 | 0.45 |
| datasize | loso | CNN | 3 | 0.785 | 0.766 | 0.834 | -0.048 | 4e-05 |
| datasize | loso | LDA | 3 | 0.629 | 0.608 | 0.734 | -0.104 | 1.5e-10 |
| datasize | loso | RF | 3 | 0.778 | 0.758 | 0.831 | -0.053 | 0.00016 |
| datasize | loso | SVM | 3 | 0.723 | 0.700 | 0.822 | -0.099 | 3.1e-08 |
| tune | loso | LDA | 1 | 0.733 | 0.710 | 0.734 | -0.001 | 0.64 |
| tune | loso | RF | 1 | 0.832 | 0.822 | 0.831 | +0.001 | 0.32 |
| tune | loso | SVM | 1 | 0.822 | 0.807 | 0.822 | -0.000 | 0.68 |
| tune | loso | kNN | 1 | 0.763 | 0.744 | 0.732 | +0.031 | 2.6e-05 |
| tune | within | LDA | 1 | 0.894 | 0.890 | 0.882 | +0.012 | 0.0019 |
| tune | within | RF | 1 | 0.911 | 0.904 | 0.911 | -0.001 | 0.93 |
| tune | within | SVM | 1 | 0.890 | 0.884 | 0.901 | -0.011 | 0.063 |
| tune | within | kNN | 1 | 0.864 | 0.860 | 0.865 | -0.001 | 0.75 |

Data-size control (LOSO, training set subsampled to 160 windows): CNN vs other models

| Comparison | diff | p |
|---|---|---|
| CNN - SVM | +0.062 | 3.4e-05 |
| CNN - RF | +0.007 | 0.17 |
| CNN - LDA | +0.156 | 2.9e-11 |

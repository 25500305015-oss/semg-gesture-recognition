# Results summary

## Main table (threshold-free ZC/SSC)

| Scenario | Model | n seeds | Accuracy (mean +- sd over subjects) | 95% CI (bootstrap over subjects) | Macro-F1 |
|---|---|---|---|---|---|
| loso | SVM | 1 | 0.822 +- 0.141 | [0.774, 0.865] | 0.807 |
| loso | kNN | 1 | 0.732 +- 0.136 | [0.687, 0.773] | 0.716 |
| loso | RF | 5 | 0.831 +- 0.137 | [0.784, 0.871] | 0.820 |
| loso | LDA | 1 | 0.734 +- 0.178 | [0.674, 0.790] | 0.710 |
| loso | CNN | 5 | 0.834 +- 0.135 | [0.788, 0.875] | 0.821 |
| within | SVM | 1 | 0.901 +- 0.088 | [0.871, 0.928] | 0.896 |
| within | kNN | 1 | 0.865 +- 0.105 | [0.830, 0.897] | 0.860 |
| within | RF | 5 | 0.911 +- 0.086 | [0.882, 0.937] | 0.905 |
| within | LDA | 1 | 0.882 +- 0.082 | [0.855, 0.907] | 0.877 |
| within | CNN | 5 | 0.945 +- 0.060 | [0.924, 0.963] | 0.941 |

## Seed variability (mean accuracy over subjects, per seed)

| Scenario | Model | per-seed means | mean +- sd over seeds |
|---|---|---|---|
| loso | RF | 0.832, 0.829, 0.830, 0.831, 0.831 | 0.831 +- 0.001 |
| loso | CNN | 0.837, 0.834, 0.836, 0.827, 0.833 | 0.834 +- 0.004 |
| within | RF | 0.912, 0.910, 0.912, 0.911, 0.912 | 0.911 +- 0.001 |
| within | CNN | 0.944, 0.946, 0.943, 0.945, 0.946 | 0.945 +- 0.002 |

## Paired Wilcoxon tests (36 subjects; seed-averaged per subject)

| Comparison | mean diff | p |
|---|---|---|
| loso: CNN - RF | +0.003 | 0.66 |
| loso: CNN - SVM | +0.011 | 0.057 |
| loso: CNN - kNN | +0.102 | 1.6e-09 |
| loso: CNN - LDA | +0.100 | 2.3e-06 |
| within: CNN - RF | +0.033 | 0.0031 |
| within: CNN - SVM | +0.044 | 6.1e-05 |
| within: CNN - kNN | +0.080 | 8.2e-07 |
| within: CNN - LDA | +0.063 | 1e-06 |
| within - loso: CNN | +0.111 | 4.3e-08 |
| within - loso: RF | +0.081 | 0.00071 |
| within - loso: SVM | +0.078 | 0.00044 |
| within - loso: kNN | +0.133 | 1.5e-06 |
| within - loso: LDA | +0.148 | 4.9e-09 |

## ZC/SSC dead-zone ablation (thr in units of global signal std; 0 = paper setting)

| Scenario | Model | thr | Accuracy (mean) | Macro-F1 |
|---|---|---|---|---|
| loso | SVM | 0.0 | 0.822 | 0.807 |
| loso | SVM | 0.05 | 0.823 | 0.809 |
| loso | SVM | 0.1 | 0.823 | 0.810 |
| loso | SVM | 0.2 | 0.832 | 0.818 |
| loso | RF | 0.0 | 0.832 | 0.821 |
| loso | RF | 0.05 | 0.831 | 0.820 |
| loso | RF | 0.1 | 0.833 | 0.822 |
| loso | RF | 0.2 | 0.832 | 0.821 |
| loso | LDA | 0.0 | 0.734 | 0.710 |
| loso | LDA | 0.05 | 0.786 | 0.770 |
| loso | LDA | 0.1 | 0.798 | 0.785 |
| loso | LDA | 0.2 | 0.806 | 0.793 |
| within | SVM | 0.0 | 0.901 | 0.896 |
| within | SVM | 0.05 | 0.920 | 0.917 |
| within | SVM | 0.1 | 0.929 | 0.925 |
| within | SVM | 0.2 | 0.931 | 0.926 |
| within | RF | 0.0 | 0.912 | 0.905 |
| within | RF | 0.05 | 0.911 | 0.904 |
| within | RF | 0.1 | 0.911 | 0.904 |
| within | RF | 0.2 | 0.914 | 0.907 |
| within | LDA | 0.0 | 0.882 | 0.877 |
| within | LDA | 0.05 | 0.902 | 0.899 |
| within | LDA | 0.1 | 0.909 | 0.906 |
| within | LDA | 0.2 | 0.919 | 0.917 |

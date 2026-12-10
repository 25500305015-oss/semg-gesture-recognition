# NinaPro DB6 results (9 subjects, subject-specific, 8 classes: rest + 7 grasps)

Training M1 = day 1 session 1; M2 = day 1 sessions 1+2. Windows 400 ms, step 200 ms. Descriptive; with this few subjects, p-values are exploratory.

## M1: same day vs later days (accuracy, macro-F1; mean/sd over subjects)

|                                   |   ('acc', 'mean') |   ('acc', 'std') |   ('f1', 'mean') |   ('f1', 'std') |
|:----------------------------------|------------------:|-----------------:|-----------------:|----------------:|
| ('CNN', 'later day (D2-D5 mean)') |             0.341 |            0.117 |            0.238 |           0.106 |
| ('CNN', 'same day (D1 T2)')       |             0.328 |            0.143 |            0.215 |           0.117 |
| ('LDA', 'later day (D2-D5 mean)') |             0.393 |            0.101 |            0.305 |           0.106 |
| ('LDA', 'same day (D1 T2)')       |             0.35  |            0.139 |            0.265 |           0.137 |
| ('RF', 'later day (D2-D5 mean)')  |             0.435 |            0.093 |            0.332 |           0.113 |
| ('RF', 'same day (D1 T2)')        |             0.477 |            0.083 |            0.373 |           0.077 |
| ('SVM', 'later day (D2-D5 mean)') |             0.426 |            0.101 |            0.304 |           0.144 |
| ('SVM', 'same day (D1 T2)')       |             0.423 |            0.115 |            0.293 |           0.138 |
| ('kNN', 'later day (D2-D5 mean)') |             0.427 |            0.097 |            0.347 |           0.105 |
| ('kNN', 'same day (D1 T2)')       |             0.426 |            0.1   |            0.352 |           0.099 |


## M1 accuracy by test day

|                  |   mean |   std |
|:-----------------|-------:|------:|
| ('CNN', 'D1_T2') |  0.328 | 0.143 |
| ('CNN', 'D2')    |  0.345 | 0.124 |
| ('CNN', 'D3')    |  0.35  | 0.09  |
| ('CNN', 'D4')    |  0.333 | 0.133 |
| ('CNN', 'D5')    |  0.336 | 0.134 |
| ('LDA', 'D1_T2') |  0.35  | 0.139 |
| ('LDA', 'D2')    |  0.395 | 0.103 |
| ('LDA', 'D3')    |  0.417 | 0.081 |
| ('LDA', 'D4')    |  0.401 | 0.121 |
| ('LDA', 'D5')    |  0.357 | 0.141 |
| ('RF', 'D1_T2')  |  0.477 | 0.083 |
| ('RF', 'D2')     |  0.44  | 0.121 |
| ('RF', 'D3')     |  0.458 | 0.061 |
| ('RF', 'D4')     |  0.45  | 0.095 |
| ('RF', 'D5')     |  0.391 | 0.13  |
| ('SVM', 'D1_T2') |  0.423 | 0.115 |
| ('SVM', 'D2')    |  0.423 | 0.119 |
| ('SVM', 'D3')    |  0.433 | 0.084 |
| ('SVM', 'D4')    |  0.437 | 0.11  |
| ('SVM', 'D5')    |  0.411 | 0.113 |
| ('kNN', 'D1_T2') |  0.426 | 0.1   |
| ('kNN', 'D2')    |  0.43  | 0.103 |
| ('kNN', 'D3')    |  0.449 | 0.065 |
| ('kNN', 'D4')    |  0.441 | 0.112 |
| ('kNN', 'D5')    |  0.39  | 0.149 |


## M2 (day 1, both sessions) accuracy by test day

|               |   mean |   std |
|:--------------|-------:|------:|
| ('CNN', 'D2') |  0.437 | 0.107 |
| ('CNN', 'D3') |  0.41  | 0.081 |
| ('CNN', 'D4') |  0.417 | 0.096 |
| ('CNN', 'D5') |  0.383 | 0.094 |
| ('LDA', 'D2') |  0.467 | 0.085 |
| ('LDA', 'D3') |  0.479 | 0.093 |
| ('LDA', 'D4') |  0.48  | 0.131 |
| ('LDA', 'D5') |  0.412 | 0.135 |
| ('RF', 'D2')  |  0.495 | 0.101 |
| ('RF', 'D3')  |  0.512 | 0.068 |
| ('RF', 'D4')  |  0.519 | 0.1   |
| ('RF', 'D5')  |  0.457 | 0.118 |
| ('SVM', 'D2') |  0.49  | 0.095 |
| ('SVM', 'D3') |  0.503 | 0.101 |
| ('SVM', 'D4') |  0.513 | 0.121 |
| ('SVM', 'D5') |  0.454 | 0.108 |
| ('kNN', 'D2') |  0.471 | 0.091 |
| ('kNN', 'D3') |  0.485 | 0.087 |
| ('kNN', 'D4') |  0.488 | 0.124 |
| ('kNN', 'D5') |  0.427 | 0.134 |


## Within-session control (D1 T1: even trials train, odd trials test)

| model   |   ('acc', 'mean') |   ('acc', 'std') |   ('f1', 'mean') |   ('f1', 'std') |
|:--------|------------------:|-----------------:|-----------------:|----------------:|
| CNN     |             0.56  |            0.054 |            0.497 |           0.067 |
| LDA     |             0.657 |            0.078 |            0.612 |           0.094 |
| RF      |             0.638 |            0.07  |            0.579 |           0.087 |
| SVM     |             0.64  |            0.071 |            0.584 |           0.084 |
| kNN     |             0.603 |            0.051 |            0.539 |           0.061 |


## Drop from same day to later days (paired over subjects)

- CNN: same day minus later days = -0.013, Wilcoxon p = 0.8203
- LDA: same day minus later days = -0.043, Wilcoxon p = 0.3594
- RF: same day minus later days = +0.042, Wilcoxon p = 0.1641
- SVM: same day minus later days = -0.003, Wilcoxon p = 0.9102
- kNN: same day minus later days = -0.002, Wilcoxon p = 0.8203

## CNN vs classical on later days

- CNN minus LDA (later days, M1): -0.051, Wilcoxon p = 0.3594
- CNN minus RF (later days, M1): -0.094, Wilcoxon p = 0.0117
- CNN minus SVM (later days, M1): -0.085, Wilcoxon p = 0.0547
- CNN minus kNN (later days, M1): -0.086, Wilcoxon p = 0.0547

## Window length sweep (classical, M1; accuracy by window length in ms)

|                       |   200 |   300 |   400 |
|:----------------------|------:|------:|------:|
| ('LDA', 'later days') | 0.396 | 0.395 | 0.393 |
| ('LDA', 'same day')   | 0.353 | 0.351 | 0.35  |
| ('RF', 'later days')  | 0.437 | 0.435 | 0.435 |
| ('RF', 'same day')    | 0.474 | 0.472 | 0.477 |
| ('SVM', 'later days') | 0.426 | 0.426 | 0.426 |
| ('SVM', 'same day')   | 0.43  | 0.424 | 0.423 |
| ('kNN', 'later days') | 0.42  | 0.425 | 0.427 |
| ('kNN', 'same day')   | 0.422 | 0.423 | 0.426 |


## Per-window compute time (feature extraction/spectrogram + prediction, single window, CPU, ms)

|        |   SVM |   kNN |    RF |   LDA |   CNN |   cpus |
|:-------|------:|------:|------:|------:|------:|-------:|
| median |  0.58 |  0.8  | 13.67 |  0.64 |  1.12 |      4 |
| max    |  0.66 |  0.83 | 13.92 |  0.67 |  2.71 |      4 |

Offline estimate on a CI runner, batch size 1; not evidence of real-time performance on an embedded device.

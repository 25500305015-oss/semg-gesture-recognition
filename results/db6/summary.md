# NinaPro DB6 results (10 subjects, subject-specific, 8 classes: rest + 7 grasps)

Training M1 = day 1 session 1; M2 = day 1 sessions 1+2. Windows 400 ms, step 200 ms. Descriptive; with this few subjects, p-values are exploratory.

## M1: same day vs later days (accuracy, macro-F1; mean/sd over subjects)

|                                   |   ('acc', 'mean') |   ('acc', 'std') |   ('f1', 'mean') |   ('f1', 'std') |
|:----------------------------------|------------------:|-----------------:|-----------------:|----------------:|
| ('CNN', 'later day (D2-D5 mean)') |             0.352 |            0.116 |            0.242 |           0.101 |
| ('CNN', 'same day (D1 T2)')       |             0.347 |            0.148 |            0.23  |           0.12  |
| ('LDA', 'later day (D2-D5 mean)') |             0.394 |            0.095 |            0.301 |           0.101 |
| ('LDA', 'same day (D1 T2)')       |             0.358 |            0.133 |            0.271 |           0.131 |
| ('RF', 'later day (D2-D5 mean)')  |             0.437 |            0.088 |            0.326 |           0.108 |
| ('RF', 'same day (D1 T2)')        |             0.486 |            0.084 |            0.375 |           0.073 |
| ('SVM', 'later day (D2-D5 mean)') |             0.424 |            0.095 |            0.298 |           0.137 |
| ('SVM', 'same day (D1 T2)')       |             0.43  |            0.111 |            0.303 |           0.134 |
| ('kNN', 'later day (D2-D5 mean)') |             0.428 |            0.092 |            0.339 |           0.102 |
| ('kNN', 'same day (D1 T2)')       |             0.435 |            0.099 |            0.353 |           0.093 |


## M1 accuracy by test day

|                  |   mean |   std |
|:-----------------|-------:|------:|
| ('CNN', 'D1_T2') |  0.347 | 0.148 |
| ('CNN', 'D2')    |  0.355 | 0.122 |
| ('CNN', 'D3')    |  0.357 | 0.088 |
| ('CNN', 'D4')    |  0.34  | 0.128 |
| ('CNN', 'D5')    |  0.355 | 0.14  |
| ('LDA', 'D1_T2') |  0.358 | 0.133 |
| ('LDA', 'D2')    |  0.392 | 0.097 |
| ('LDA', 'D3')    |  0.413 | 0.077 |
| ('LDA', 'D4')    |  0.401 | 0.114 |
| ('LDA', 'D5')    |  0.371 | 0.14  |
| ('RF', 'D1_T2')  |  0.486 | 0.084 |
| ('RF', 'D2')     |  0.442 | 0.115 |
| ('RF', 'D3')     |  0.456 | 0.058 |
| ('RF', 'D4')     |  0.447 | 0.09  |
| ('RF', 'D5')     |  0.403 | 0.129 |
| ('SVM', 'D1_T2') |  0.43  | 0.111 |
| ('SVM', 'D2')    |  0.422 | 0.112 |
| ('SVM', 'D3')    |  0.43  | 0.079 |
| ('SVM', 'D4')    |  0.431 | 0.105 |
| ('SVM', 'D5')    |  0.413 | 0.107 |
| ('kNN', 'D1_T2') |  0.435 | 0.099 |
| ('kNN', 'D2')    |  0.429 | 0.097 |
| ('kNN', 'D3')    |  0.444 | 0.063 |
| ('kNN', 'D4')    |  0.439 | 0.106 |
| ('kNN', 'D5')    |  0.399 | 0.144 |


## M2 (day 1, both sessions) accuracy by test day

|               |   mean |   std |
|:--------------|-------:|------:|
| ('CNN', 'D2') |  0.44  | 0.101 |
| ('CNN', 'D3') |  0.414 | 0.077 |
| ('CNN', 'D4') |  0.425 | 0.094 |
| ('CNN', 'D5') |  0.412 | 0.128 |
| ('LDA', 'D2') |  0.463 | 0.081 |
| ('LDA', 'D3') |  0.476 | 0.088 |
| ('LDA', 'D4') |  0.488 | 0.127 |
| ('LDA', 'D5') |  0.436 | 0.149 |
| ('RF', 'D2')  |  0.493 | 0.096 |
| ('RF', 'D3')  |  0.503 | 0.07  |
| ('RF', 'D4')  |  0.518 | 0.094 |
| ('RF', 'D5')  |  0.476 | 0.126 |
| ('SVM', 'D2') |  0.487 | 0.09  |
| ('SVM', 'D3') |  0.495 | 0.099 |
| ('SVM', 'D4') |  0.508 | 0.115 |
| ('SVM', 'D5') |  0.467 | 0.11  |
| ('kNN', 'D2') |  0.475 | 0.087 |
| ('kNN', 'D3') |  0.481 | 0.083 |
| ('kNN', 'D4') |  0.484 | 0.117 |
| ('kNN', 'D5') |  0.447 | 0.141 |


## Within-session control (D1 T1: even trials train, odd trials test)

| model   |   ('acc', 'mean') |   ('acc', 'std') |   ('f1', 'mean') |   ('f1', 'std') |
|:--------|------------------:|-----------------:|-----------------:|----------------:|
| CNN     |             0.589 |            0.104 |            0.527 |           0.115 |
| LDA     |             0.675 |            0.094 |            0.63  |           0.106 |
| RF      |             0.656 |            0.086 |            0.596 |           0.097 |
| SVM     |             0.663 |            0.098 |            0.608 |           0.109 |
| kNN     |             0.627 |            0.089 |            0.565 |           0.099 |


## Drop from same day to later days (paired over subjects)

- CNN: same day minus later days = -0.005, Wilcoxon p = 0.9219
- LDA: same day minus later days = -0.036, Wilcoxon p = 0.3750
- RF: same day minus later days = +0.049, Wilcoxon p = 0.1055
- SVM: same day minus later days = +0.006, Wilcoxon p = 0.9219
- kNN: same day minus later days = +0.008, Wilcoxon p = 1.0000

## CNN vs classical on later days

- CNN minus LDA (later days, M1): -0.042, Wilcoxon p = 0.4922
- CNN minus RF (later days, M1): -0.085, Wilcoxon p = 0.0059
- CNN minus SVM (later days, M1): -0.072, Wilcoxon p = 0.1309
- CNN minus kNN (later days, M1): -0.076, Wilcoxon p = 0.0645

## Window length sweep (classical, M1; accuracy by window length in ms)

|                       |   200 |   300 |   400 |
|:----------------------|------:|------:|------:|
| ('LDA', 'later days') | 0.398 | 0.397 | 0.394 |
| ('LDA', 'same day')   | 0.362 | 0.361 | 0.358 |
| ('RF', 'later days')  | 0.439 | 0.438 | 0.437 |
| ('RF', 'same day')    | 0.482 | 0.48  | 0.486 |
| ('SVM', 'later days') | 0.426 | 0.425 | 0.424 |
| ('SVM', 'same day')   | 0.438 | 0.43  | 0.43  |
| ('kNN', 'later days') | 0.421 | 0.426 | 0.428 |
| ('kNN', 'same day')   | 0.433 | 0.433 | 0.435 |


## Per-window compute time (feature extraction/spectrogram + prediction, single window, CPU, ms)

|        |   SVM |   kNN |    RF |   LDA |   CNN |   cpus |
|:-------|------:|------:|------:|------:|------:|-------:|
| median |  0.58 |  0.8  | 13.75 |  0.64 |  1.14 |      4 |
| max    |  0.66 |  0.83 | 14.24 |  0.67 |  2.71 |      4 |

Offline estimate on a CI runner, batch size 1; not evidence of real-time performance on an embedded device.

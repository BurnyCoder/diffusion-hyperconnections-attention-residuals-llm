# Frozen validation interventions

All comparisons use [prespecified inputs](preregistration.md#reasoning-and-efficiency) and [the same checkpoint](../src/residual_lab/diagnose.py) on both sides. A positive change means the intervention raised loss. The 95% intervals resample paired documents and condition on the trained weights. A large effect can reflect an unfamiliar input distribution after an intervention. The separate training runs answer what happens after retraining.

## Continuation prediction

Loss is in nats per token of a hidden continuation. Accuracy is teacher-forced top-one accuracy after the change. Disabled reads include the terminal read. Uniform depth attention, identity stream transport, raw view copies and equal fusion each change just one operation.

| Run | Change | Intact | Changed | Difference | 95% interval | Accuracy | Stories |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [T01](../results/T01/diagnostics.json) | Remove stream read | 2.00299 | 7.15700 | +5.15401 | +5.04229 to +5.26859 | 5.3% | 256 |
| [T01](../results/T01/diagnostics.json) | Remove depth read | 2.00299 | 3.33246 | +1.32947 | +1.28740 to +1.37307 | 32.9% | 256 |
| [T01](../results/T01/diagnostics.json) | Uniform depth weights | 2.00299 | 4.42910 | +2.42611 | +2.35948 to +2.49447 | 20.9% | 256 |
| [T01](../results/T01/diagnostics.json) | Identity transport | 2.00299 | 2.06605 | +0.06306 | +0.05329 to +0.07307 | 51.4% | 256 |
| [T37](../results/T37/diagnostics.json) | Uniform depth weights | 1.99263 | 6.25136 | +4.25873 | +4.15397 to +4.36267 | 6.6% | 256 |
| [T37](../results/T37/diagnostics.json) | Copy the raw view | 1.99263 | 7.02390 | +5.03127 | +4.94091 to +5.12163 | 4.4% | 256 |
| [T37](../results/T37/diagnostics.json) | Average the views | 1.99263 | 5.72609 | +3.73347 | +3.62908 to +3.83977 | 11.5% | 256 |
| [T05](../results/T05/diagnostics.json) | Uniform depth weights | 2.01795 | 6.12108 | +4.10314 | +4.01260 to +4.19204 | 10.2% | 256 |
| [T07](../results/T07/diagnostics.json) | Identity transport | 2.00439 | 3.56907 | +1.56468 | +1.52238 to +1.60681 | 29.5% | 256 |
| [T09](../results/T09/diagnostics.json) | Remove stream read | 1.79030 | 5.22069 | +3.43039 | +3.35518 to +3.50797 | 12.5% | 256 |
| [T09](../results/T09/diagnostics.json) | Remove depth read | 1.79030 | 2.92230 | +1.13200 | +1.08559 to +1.18125 | 39.1% | 256 |
| [T09](../results/T09/diagnostics.json) | Uniform depth weights | 1.79030 | 3.79271 | +2.00241 | +1.94290 to +2.06319 | 27.1% | 256 |
| [T09](../results/T09/diagnostics.json) | Identity transport | 1.79030 | 1.82394 | +0.03364 | +0.02714 to +0.04032 | 55.9% | 256 |
| [T43](../results/T43/diagnostics.json) | Uniform depth weights | 1.80970 | 5.06029 | +3.25060 | +3.16742 to +3.33400 | 13.8% | 256 |
| [T43](../results/T43/diagnostics.json) | Copy the raw view | 1.80970 | 6.46490 | +4.65520 | +4.56889 to +4.74174 | 11.5% | 256 |
| [T43](../results/T43/diagnostics.json) | Average the views | 1.80970 | 4.99561 | +3.18591 | +3.10991 to +3.26454 | 15.6% | 256 |
| [T11](../results/T11/diagnostics.json) | Uniform depth weights | 1.80517 | 6.56941 | +4.76424 | +4.65684 to +4.86898 | 10.3% | 256 |
| [T12](../results/T12/diagnostics.json) | Identity transport | 1.79345 | 3.12499 | +1.33153 | +1.28669 to +1.37743 | 34.8% | 256 |
| [T08](../results/T08/diagnostics.json) | Remove stream read | 1.39433 | 4.54020 | +3.14588 | +3.07395 to +3.21955 | 21.5% | 256 |
| [T08](../results/T08/diagnostics.json) | Remove depth read | 1.39433 | 1.92773 | +0.53341 | +0.50367 to +0.56394 | 53.5% | 256 |
| [T08](../results/T08/diagnostics.json) | Uniform depth weights | 1.39433 | 2.50044 | +1.10611 | +1.05525 to +1.15759 | 44.6% | 256 |
| [T08](../results/T08/diagnostics.json) | Identity transport | 1.39433 | 1.43077 | +0.03644 | +0.03049 to +0.04246 | 62.8% | 256 |
| [T38](../results/T38/diagnostics.json) | Uniform depth weights | 1.38830 | 4.76465 | +3.37635 | +3.30255 to +3.45446 | 18.7% | 256 |
| [T38](../results/T38/diagnostics.json) | Copy the raw view | 1.38830 | 5.87374 | +4.48544 | +4.40747 to +4.56578 | 9.7% | 256 |
| [T38](../results/T38/diagnostics.json) | Average the views | 1.38830 | 3.16968 | +1.78138 | +1.72803 to +1.83885 | 34.9% | 256 |
| [T04](../results/T04/diagnostics.json) | Uniform depth weights | 1.41362 | 5.81886 | +4.40523 | +4.31326 to +4.50001 | 12.7% | 256 |
| [T06](../results/T06/diagnostics.json) | Identity transport | 1.39802 | 1.66584 | +0.26782 | +0.24567 to +0.29129 | 58.1% | 256 |
| [T13](../results/T13/diagnostics.json) | Remove stream read | 2.00614 | 8.38769 | +6.38156 | +6.23516 to +6.52771 | 7.4% | 256 |
| [T13](../results/T13/diagnostics.json) | Remove depth read | 2.00614 | 3.66746 | +1.66133 | +1.61669 to +1.70778 | 27.6% | 256 |
| [T13](../results/T13/diagnostics.json) | Uniform depth weights | 2.00614 | 4.25868 | +2.25254 | +2.19926 to +2.30627 | 20.5% | 256 |
| [T13](../results/T13/diagnostics.json) | Identity transport | 2.00614 | 2.05879 | +0.05266 | +0.04449 to +0.06101 | 51.4% | 256 |
| [T39](../results/T39/diagnostics.json) | Uniform depth weights | 2.04016 | 5.29081 | +3.25065 | +3.19020 to +3.31206 | 10.6% | 256 |
| [T39](../results/T39/diagnostics.json) | Copy the raw view | 2.04016 | 6.80698 | +4.76682 | +4.69307 to +4.84290 | 2.6% | 256 |
| [T39](../results/T39/diagnostics.json) | Average the views | 2.04016 | 5.72727 | +3.68711 | +3.61469 to +3.75977 | 13.5% | 256 |
| [T17](../results/T17/diagnostics.json) | Uniform depth weights | 2.02212 | 6.52423 | +4.50211 | +4.40809 to +4.59475 | 7.7% | 256 |
| [T19](../results/T19/diagnostics.json) | Identity transport | 2.00800 | 3.07256 | +1.06456 | +1.01922 to +1.11135 | 35.8% | 256 |
| [T21](../results/T21/diagnostics.json) | Remove stream read | 1.81678 | 5.50899 | +3.69222 | +3.59904 to +3.78692 | 12.7% | 256 |
| [T21](../results/T21/diagnostics.json) | Remove depth read | 1.81678 | 3.33165 | +1.51487 | +1.47006 to +1.55971 | 33.7% | 256 |
| [T21](../results/T21/diagnostics.json) | Uniform depth weights | 1.81678 | 4.45158 | +2.63480 | +2.56622 to +2.70542 | 16.9% | 256 |
| [T21](../results/T21/diagnostics.json) | Identity transport | 1.81678 | 1.87360 | +0.05682 | +0.04811 to +0.06584 | 54.6% | 256 |
| [T44](../results/T44/diagnostics.json) | Uniform depth weights | 1.81613 | 5.53443 | +3.71830 | +3.63737 to +3.79863 | 12.2% | 256 |
| [T44](../results/T44/diagnostics.json) | Copy the raw view | 1.81613 | 6.44863 | +4.63250 | +4.54651 to +4.71790 | 10.1% | 256 |
| [T44](../results/T44/diagnostics.json) | Average the views | 1.81613 | 5.76752 | +3.95139 | +3.87741 to +4.02846 | 13.0% | 256 |
| [T23](../results/T23/diagnostics.json) | Uniform depth weights | 1.82421 | 7.30518 | +5.48097 | +5.39107 to +5.57092 | 4.2% | 256 |
| [T24](../results/T24/diagnostics.json) | Identity transport | 1.80014 | 2.69895 | +0.89881 | +0.85317 to +0.94501 | 40.7% | 256 |
| [T20](../results/T20/diagnostics.json) | Remove stream read | 1.39418 | 4.59262 | +3.19845 | +3.12630 to +3.27106 | 20.7% | 256 |
| [T20](../results/T20/diagnostics.json) | Remove depth read | 1.39418 | 1.97644 | +0.58226 | +0.55389 to +0.61188 | 52.2% | 256 |
| [T20](../results/T20/diagnostics.json) | Uniform depth weights | 1.39418 | 2.75540 | +1.36122 | +1.31047 to +1.41446 | 40.4% | 256 |
| [T20](../results/T20/diagnostics.json) | Identity transport | 1.39418 | 1.45249 | +0.05831 | +0.04923 to +0.06736 | 62.1% | 256 |
| [T40](../results/T40/diagnostics.json) | Uniform depth weights | 1.39488 | 5.02476 | +3.62987 | +3.55061 to +3.70788 | 16.6% | 256 |
| [T40](../results/T40/diagnostics.json) | Copy the raw view | 1.39488 | 5.99187 | +4.59699 | +4.51728 to +4.67596 | 11.8% | 256 |
| [T40](../results/T40/diagnostics.json) | Average the views | 1.39488 | 3.42092 | +2.02604 | +1.97514 to +2.07664 | 30.3% | 256 |
| [T16](../results/T16/diagnostics.json) | Uniform depth weights | 1.40689 | 5.29632 | +3.88943 | +3.80827 to +3.97110 | 13.3% | 256 |
| [T18](../results/T18/diagnostics.json) | Identity transport | 1.38678 | 1.68038 | +0.29360 | +0.27367 to +0.31454 | 57.8% | 256 |
| [T25](../results/T25/diagnostics.json) | Remove stream read | 2.02161 | 5.77479 | +3.75318 | +3.66491 to +3.84144 | 12.2% | 256 |
| [T25](../results/T25/diagnostics.json) | Remove depth read | 2.02161 | 3.48952 | +1.46790 | +1.42257 to +1.51450 | 33.2% | 256 |
| [T25](../results/T25/diagnostics.json) | Uniform depth weights | 2.02161 | 4.24851 | +2.22690 | +2.17366 to +2.28102 | 22.9% | 256 |
| [T25](../results/T25/diagnostics.json) | Identity transport | 2.02161 | 2.14317 | +0.12156 | +0.10817 to +0.13544 | 49.8% | 256 |
| [T41](../results/T41/diagnostics.json) | Uniform depth weights | 2.01446 | 6.24299 | +4.22853 | +4.15005 to +4.30674 | 8.4% | 256 |
| [T41](../results/T41/diagnostics.json) | Copy the raw view | 2.01446 | 6.67259 | +4.65813 | +4.57968 to +4.73815 | 4.6% | 256 |
| [T41](../results/T41/diagnostics.json) | Average the views | 2.01446 | 5.36301 | +3.34855 | +3.28209 to +3.41638 | 13.2% | 256 |
| [T29](../results/T29/diagnostics.json) | Uniform depth weights | 2.03358 | 5.73044 | +3.69687 | +3.60311 to +3.79337 | 13.5% | 256 |
| [T31](../results/T31/diagnostics.json) | Identity transport | 2.00322 | 2.64872 | +0.64550 | +0.61710 to +0.67445 | 40.7% | 256 |
| [T33](../results/T33/diagnostics.json) | Remove stream read | 1.80608 | 4.60892 | +2.80284 | +2.72466 to +2.88282 | 20.0% | 256 |
| [T33](../results/T33/diagnostics.json) | Remove depth read | 1.80608 | 2.84531 | +1.03923 | +1.00067 to +1.07988 | 40.2% | 256 |
| [T33](../results/T33/diagnostics.json) | Uniform depth weights | 1.80608 | 3.71273 | +1.90665 | +1.85060 to +1.96398 | 27.7% | 256 |
| [T33](../results/T33/diagnostics.json) | Identity transport | 1.80608 | 1.87252 | +0.06644 | +0.05834 to +0.07466 | 54.5% | 256 |
| [T45](../results/T45/diagnostics.json) | Uniform depth weights | 1.83330 | 5.84433 | +4.01103 | +3.91741 to +4.10461 | 10.2% | 256 |
| [T45](../results/T45/diagnostics.json) | Copy the raw view | 1.83330 | 6.62556 | +4.79226 | +4.70640 to +4.87512 | 7.0% | 256 |
| [T45](../results/T45/diagnostics.json) | Average the views | 1.83330 | 5.43630 | +3.60300 | +3.53363 to +3.67419 | 13.3% | 256 |
| [T35](../results/T35/diagnostics.json) | Uniform depth weights | 1.81435 | 7.19979 | +5.38543 | +5.28521 to +5.48527 | 6.1% | 256 |
| [T36](../results/T36/diagnostics.json) | Identity transport | 1.80123 | 2.96400 | +1.16277 | +1.12348 to +1.20303 | 36.6% | 256 |
| [T32](../results/T32/diagnostics.json) | Remove stream read | 1.38306 | 4.93218 | +3.54912 | +3.45544 to +3.64365 | 19.9% | 256 |
| [T32](../results/T32/diagnostics.json) | Remove depth read | 1.38306 | 2.18979 | +0.80674 | +0.76994 to +0.84470 | 49.7% | 256 |
| [T32](../results/T32/diagnostics.json) | Uniform depth weights | 1.38306 | 2.88611 | +1.50305 | +1.45091 to +1.55640 | 38.8% | 256 |
| [T32](../results/T32/diagnostics.json) | Identity transport | 1.38306 | 1.42465 | +0.04159 | +0.03415 to +0.04950 | 62.4% | 256 |
| [T42](../results/T42/diagnostics.json) | Uniform depth weights | 1.39697 | 5.27680 | +3.87983 | +3.80208 to +3.95657 | 14.3% | 256 |
| [T42](../results/T42/diagnostics.json) | Copy the raw view | 1.39697 | 6.13553 | +4.73856 | +4.66554 to +4.81031 | 9.8% | 256 |
| [T42](../results/T42/diagnostics.json) | Average the views | 1.39697 | 3.49532 | +2.09836 | +2.04218 to +2.15667 | 30.9% | 256 |
| [T28](../results/T28/diagnostics.json) | Uniform depth weights | 1.41666 | 5.88078 | +4.46412 | +4.38055 to +4.54844 | 12.6% | 256 |
| [T30](../results/T30/diagnostics.json) | Identity transport | 1.39396 | 1.65131 | +0.25735 | +0.23716 to +0.27783 | 58.2% | 256 |

## Visible and masked read gates

This different task measures reconstruction in nats per masked token. Read gates use the average over the calibration sample, the matching role average or the swapped role average. The swap versus match row tests role assignment directly. A nonpositive change misses the prediction. This is separate from changing stream transport.

| Run | Reference | Changed | Reference loss | Changed loss | Difference | 95% interval | Stories |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [T01](../results/T01/diagnostics.json) | intact | global | 1.62243 | 1.74090 | +0.11846 | +0.10294 to +0.13431 | 128 |
| [T01](../results/T01/diagnostics.json) | intact | match | 1.62243 | 1.65312 | +0.03068 | +0.02402 to +0.03768 | 128 |
| [T01](../results/T01/diagnostics.json) | intact | swap | 1.62243 | 1.82941 | +0.20697 | +0.18383 to +0.23005 | 128 |
| [T01](../results/T01/diagnostics.json) | match | swap | 1.65312 | 1.82941 | +0.17629 | +0.15631 to +0.19655 | 128 |
| [T07](../results/T07/diagnostics.json) | intact | global | 1.63889 | 2.87291 | +1.23402 | +1.15160 to +1.31643 | 128 |
| [T07](../results/T07/diagnostics.json) | intact | match | 1.63889 | 1.69301 | +0.05412 | +0.04323 to +0.06594 | 128 |
| [T07](../results/T07/diagnostics.json) | intact | swap | 1.63889 | 3.20155 | +1.56266 | +1.47317 to +1.65248 | 128 |
| [T07](../results/T07/diagnostics.json) | match | swap | 1.69301 | 3.20155 | +1.50854 | +1.42005 to +1.59692 | 128 |
| [T13](../results/T13/diagnostics.json) | intact | global | 1.63014 | 1.71846 | +0.08832 | +0.07576 to +0.10087 | 128 |
| [T13](../results/T13/diagnostics.json) | intact | match | 1.63014 | 1.65541 | +0.02527 | +0.01903 to +0.03157 | 128 |
| [T13](../results/T13/diagnostics.json) | intact | swap | 1.63014 | 1.78585 | +0.15571 | +0.13788 to +0.17321 | 128 |
| [T13](../results/T13/diagnostics.json) | match | swap | 1.65541 | 1.78585 | +0.13044 | +0.11526 to +0.14547 | 128 |
| [T19](../results/T19/diagnostics.json) | intact | global | 1.62896 | 2.72073 | +1.09177 | +1.02099 to +1.16363 | 128 |
| [T19](../results/T19/diagnostics.json) | intact | match | 1.62896 | 1.69383 | +0.06487 | +0.05292 to +0.07675 | 128 |
| [T19](../results/T19/diagnostics.json) | intact | swap | 1.62896 | 3.28662 | +1.65765 | +1.58906 to +1.72578 | 128 |
| [T19](../results/T19/diagnostics.json) | match | swap | 1.69383 | 3.28662 | +1.59278 | +1.52833 to +1.65737 | 128 |
| [T25](../results/T25/diagnostics.json) | intact | global | 1.62925 | 1.85903 | +0.22978 | +0.20531 to +0.25436 | 128 |
| [T25](../results/T25/diagnostics.json) | intact | match | 1.62925 | 1.69099 | +0.06174 | +0.05176 to +0.07196 | 128 |
| [T25](../results/T25/diagnostics.json) | intact | swap | 1.62925 | 1.98872 | +0.35947 | +0.32595 to +0.39210 | 128 |
| [T25](../results/T25/diagnostics.json) | match | swap | 1.69099 | 1.98872 | +0.29773 | +0.27112 to +0.32412 | 128 |
| [T31](../results/T31/diagnostics.json) | intact | global | 1.61924 | 2.76331 | +1.14407 | +1.06757 to +1.22082 | 128 |
| [T31](../results/T31/diagnostics.json) | intact | match | 1.61924 | 1.64861 | +0.02937 | +0.02218 to +0.03633 | 128 |
| [T31](../results/T31/diagnostics.json) | intact | swap | 1.61924 | 3.29186 | +1.67261 | +1.59312 to +1.75136 | 128 |
| [T31](../results/T31/diagnostics.json) | match | swap | 1.64861 | 3.29186 | +1.64324 | +1.56643 to +1.72092 | 128 |

## Finite normalization in mHC

An [exploratory numerical audit](amendments.md) followed the first recorded column deviation. It uses the same fixed instrumented batch. For each token and sublayer, take the largest absolute deviation of any column sum from one. The counts use the indicated strict thresholds. The kernel gap is the largest entrywise difference from an independent 20-cycle FP64 calculation. FP64 columns show the maximum column error after the indicated number of cycles at fixed input scores. The last column reports the worst column error of the original stream transport matrices multiplied in model order for each token, with multiplication in FP64. This product leaves out learned writes and other paths. It cannot establish full-network stability. [Related analysis](https://arxiv.org/html/2601.05732v1#S4.SS3) · [Code](../src/residual_lab/balance.py)

| Run | Matrices | Median | 95th pct | Max | Count > 0.01 | Count > 0.1 | Kernel gap | FP64 20 | FP64 100 | FP64 400 | Product max |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [T01](../results/T01/balance.json) | 49,152 | 0.0108 | 0.0625 | 0.155 | 25,248 | 310 | 2.31e-07 | 0.155 | 0.0163 | 0.00377 | 0.00233 |
| [T07](../results/T07/balance.json) | 49,152 | 0.00292 | 0.0428 | 0.391 | 15,976 | 340 | 2.14e-07 | 0.391 | 0.0163 | 0.00353 | 0.00382 |
| [T09](../results/T09/balance.json) | 98,304 | 0.00153 | 0.036 | 0.0918 | 29,760 | 0 | 1.99e-07 | 0.0918 | 0.0133 | 0.00266 | 0.0012 |
| [T12](../results/T12/balance.json) | 98,304 | 0.00796 | 0.175 | 0.502 | 46,611 | 8,505 | 3.85e-07 | 0.502 | 0.0181 | 0.00385 | 0.0119 |
| [T08](../results/T08/balance.json) | 49,152 | 0.0025 | 0.0268 | 0.145 | 13,878 | 33 | 2.1e-07 | 0.145 | 0.0147 | 0.00335 | 0.000771 |
| [T06](../results/T06/balance.json) | 49,152 | 0.00469 | 0.0437 | 0.5 | 19,328 | 557 | 2.83e-07 | 0.5 | 0.017 | 0.00373 | 0.00508 |
| [T13](../results/T13/balance.json) | 49,152 | 0.00531 | 0.0441 | 0.0809 | 20,910 | 0 | 2.04e-07 | 0.0809 | 0.0131 | 0.00286 | 0.00209 |
| [T19](../results/T19/balance.json) | 49,152 | 0.00964 | 0.0596 | 0.184 | 24,301 | 503 | 2.02e-07 | 0.184 | 0.015 | 0.00295 | 0.00444 |
| [T21](../results/T21/balance.json) | 98,304 | 0.00218 | 0.0644 | 0.402 | 33,674 | 1,625 | 3.03e-07 | 0.402 | 0.0166 | 0.0038 | 0.000578 |
| [T24](../results/T24/balance.json) | 98,304 | 0.013 | 0.217 | 1 | 52,946 | 7,123 | 4.07e-07 | 1 | 0.0191 | 0.00388 | 0.0221 |
| [T20](../results/T20/balance.json) | 49,152 | 0.00177 | 0.035 | 0.488 | 14,335 | 146 | 3.57e-07 | 0.488 | 0.0153 | 0.00352 | 0.00253 |
| [T18](../results/T18/balance.json) | 49,152 | 0.00412 | 0.0364 | 0.5 | 17,586 | 328 | 2.96e-07 | 0.5 | 0.016 | 0.00337 | 0.0021 |
| [T25](../results/T25/balance.json) | 49,152 | 0.00921 | 0.0467 | 0.107 | 23,794 | 3 | 2.06e-07 | 0.107 | 0.015 | 0.00343 | 0.00239 |
| [T31](../results/T31/balance.json) | 49,152 | 0.00165 | 0.0826 | 0.979 | 17,515 | 2,007 | 3.37e-07 | 0.979 | 0.018 | 0.00348 | 0.0107 |
| [T33](../results/T33/balance.json) | 98,304 | 0.00395 | 0.047 | 0.13 | 36,972 | 94 | 2.36e-07 | 0.13 | 0.0155 | 0.00352 | 0.000281 |
| [T36](../results/T36/balance.json) | 98,304 | 0.00839 | 0.231 | 0.994 | 47,811 | 12,682 | 4.37e-07 | 0.994 | 0.0196 | 0.00391 | 0.021 |
| [T32](../results/T32/balance.json) | 49,152 | 0.000434 | 0.025 | 0.0631 | 10,383 | 0 | 2.13e-07 | 0.0631 | 0.0109 | 0.00268 | 0.000375 |
| [T30](../results/T30/balance.json) | 49,152 | 0.0028 | 0.0328 | 0.105 | 15,116 | 3 | 1.95e-07 | 0.105 | 0.0145 | 0.00294 | 0.00159 |

## Residual routing by sublayer

The first fixed instrumented batch supplies the largest row and column deviations from unit sums, root mean square deviation from the stream mean, mean norms of the two reads and their average cosine similarity. Odd sublayers use attention and even sublayers use a feed-forward network. Head is the final read. A dash indicates a quantity with no corresponding operation.

| Run | Sublayer | Row error | Column error | Stream spread | Stream norm | Depth norm | Cosine |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [T01](../results/T01/diagnostics.json) | 1 | 1.19e-07 | 1.19e-07 | 0.00000 | 0.8251 | 0.9874 | 1.0000 |
| [T01](../results/T01/diagnostics.json) | 2 | 1.19e-07 | 3.24e-02 | 0.04102 | 2.2731 | 1.1312 | 0.7459 |
| [T01](../results/T01/diagnostics.json) | 3 | 1.19e-07 | 5.29e-02 | 0.04843 | 0.7376 | 0.9963 | 0.6884 |
| [T01](../results/T01/diagnostics.json) | 4 | 1.19e-07 | 2.22e-02 | 0.08293 | 1.2107 | 2.5747 | 0.7121 |
| [T01](../results/T01/diagnostics.json) | 5 | 1.19e-07 | 2.65e-02 | 0.07887 | 0.9704 | 1.0253 | 0.6429 |
| [T01](../results/T01/diagnostics.json) | 6 | 1.79e-07 | 4.80e-02 | 0.07994 | 4.5256 | 2.4638 | 0.7191 |
| [T01](../results/T01/diagnostics.json) | 7 | 1.79e-07 | 1.16e-01 | 0.08237 | 1.5022 | 1.7734 | 0.7412 |
| [T01](../results/T01/diagnostics.json) | 8 | 1.79e-07 | 6.61e-02 | 0.09188 | 4.6177 | 2.7992 | 0.7543 |
| [T01](../results/T01/diagnostics.json) | 9 | 1.79e-07 | 3.49e-02 | 0.10223 | 4.2260 | 2.8687 | 0.8919 |
| [T01](../results/T01/diagnostics.json) | 10 | 1.19e-07 | 3.03e-02 | 0.08086 | 6.3639 | 2.7555 | 0.5981 |
| [T01](../results/T01/diagnostics.json) | 11 | 1.19e-07 | 3.88e-02 | 0.09782 | 5.3050 | 4.0630 | 0.7525 |
| [T01](../results/T01/diagnostics.json) | 12 | 1.19e-07 | 4.57e-02 | 0.09508 | 7.4009 | 5.1945 | 0.5849 |
| [T01](../results/T01/diagnostics.json) | 13 | 1.19e-07 | 9.00e-02 | 0.10489 | 6.8937 | 5.3695 | 0.7733 |
| [T01](../results/T01/diagnostics.json) | 14 | 1.19e-07 | 7.30e-03 | 0.10031 | 4.9223 | 2.8141 | 0.6258 |
| [T01](../results/T01/diagnostics.json) | 15 | 1.19e-07 | 3.94e-02 | 0.12863 | 6.7203 | 3.5964 | 0.8779 |
| [T01](../results/T01/diagnostics.json) | 16 | 1.79e-07 | 5.81e-02 | 0.11683 | 9.7490 | 4.7806 | 0.6773 |
| [T01](../results/T01/diagnostics.json) | 17 | 1.19e-07 | 1.55e-01 | 0.15668 | 8.8325 | 4.4267 | 0.8837 |
| [T01](../results/T01/diagnostics.json) | 18 | 1.19e-07 | 7.83e-02 | 0.14928 | 8.6517 | 3.0976 | 0.7620 |
| [T01](../results/T01/diagnostics.json) | 19 | 1.19e-07 | 1.32e-02 | 0.16289 | 9.4659 | 3.5045 | 0.8987 |
| [T01](../results/T01/diagnostics.json) | 20 | 1.19e-07 | 1.52e-01 | 0.13537 | 14.6562 | 4.1224 | 0.8788 |
| [T01](../results/T01/diagnostics.json) | 21 | 1.19e-07 | 7.50e-02 | 0.15375 | 12.8483 | 5.2338 | 0.6906 |
| [T01](../results/T01/diagnostics.json) | 22 | 1.19e-07 | 6.64e-02 | 0.13520 | 17.9886 | 5.3727 | 0.7120 |
| [T01](../results/T01/diagnostics.json) | 23 | 1.19e-07 | 2.97e-02 | 0.11961 | 14.1227 | 6.1793 | 0.5268 |
| [T01](../results/T01/diagnostics.json) | 24 | 1.19e-07 | 1.19e-07 | 0.15271 | 13.2251 | 5.6541 | 0.6136 |
| [T01](../results/T01/diagnostics.json) | Head | — | — | — | 12.4140 | 5.5371 | 0.5939 |
| [T07](../results/T07/diagnostics.json) | 1 | 1.19e-07 | 1.19e-07 | 0.00000 | — | — | — |
| [T07](../results/T07/diagnostics.json) | 2 | 1.79e-07 | 6.06e-02 | 0.06708 | — | — | — |
| [T07](../results/T07/diagnostics.json) | 3 | 1.79e-07 | 3.78e-02 | 0.15038 | — | — | — |
| [T07](../results/T07/diagnostics.json) | 4 | 1.19e-07 | 1.88e-02 | 0.15804 | — | — | — |
| [T07](../results/T07/diagnostics.json) | 5 | 1.79e-07 | 1.34e-01 | 0.11135 | — | — | — |
| [T07](../results/T07/diagnostics.json) | 6 | 1.19e-07 | 3.78e-02 | 0.13440 | — | — | — |
| [T07](../results/T07/diagnostics.json) | 7 | 1.79e-07 | 3.91e-01 | 0.12770 | — | — | — |
| [T07](../results/T07/diagnostics.json) | 8 | 1.79e-07 | 1.85e-02 | 0.12810 | — | — | — |
| [T07](../results/T07/diagnostics.json) | 9 | 1.19e-07 | 6.10e-02 | 0.08670 | — | — | — |
| [T07](../results/T07/diagnostics.json) | 10 | 1.19e-07 | 5.06e-02 | 0.08136 | — | — | — |
| [T07](../results/T07/diagnostics.json) | 11 | 1.79e-07 | 5.36e-02 | 0.09472 | — | — | — |
| [T07](../results/T07/diagnostics.json) | 12 | 1.79e-07 | 2.33e-02 | 0.09882 | — | — | — |
| [T07](../results/T07/diagnostics.json) | 13 | 1.19e-07 | 3.82e-02 | 0.10411 | — | — | — |
| [T07](../results/T07/diagnostics.json) | 14 | 1.19e-07 | 3.01e-02 | 0.09981 | — | — | — |
| [T07](../results/T07/diagnostics.json) | 15 | 1.19e-07 | 3.30e-02 | 0.11979 | — | — | — |
| [T07](../results/T07/diagnostics.json) | 16 | 1.79e-07 | 2.58e-02 | 0.11093 | — | — | — |
| [T07](../results/T07/diagnostics.json) | 17 | 1.19e-07 | 3.22e-02 | 0.12193 | — | — | — |
| [T07](../results/T07/diagnostics.json) | 18 | 2.38e-07 | 2.62e-02 | 0.11223 | — | — | — |
| [T07](../results/T07/diagnostics.json) | 19 | 1.19e-07 | 1.09e-02 | 0.12635 | — | — | — |
| [T07](../results/T07/diagnostics.json) | 20 | 1.19e-07 | 7.74e-03 | 0.10244 | — | — | — |
| [T07](../results/T07/diagnostics.json) | 21 | 1.79e-07 | 3.66e-03 | 0.12662 | — | — | — |
| [T07](../results/T07/diagnostics.json) | 22 | 1.19e-07 | 2.47e-02 | 0.12142 | — | — | — |
| [T07](../results/T07/diagnostics.json) | 23 | 1.19e-07 | 4.39e-04 | 0.10740 | — | — | — |
| [T07](../results/T07/diagnostics.json) | 24 | 1.19e-07 | 1.19e-07 | 0.07785 | — | — | — |
| [T09](../results/T09/diagnostics.json) | 1 | 1.19e-07 | 1.19e-07 | 0.00000 | 0.9620 | 0.9323 | 1.0000 |
| [T09](../results/T09/diagnostics.json) | 2 | 1.79e-07 | 2.69e-02 | 0.02107 | 1.5181 | 0.9952 | 0.5734 |
| [T09](../results/T09/diagnostics.json) | 3 | 1.19e-07 | 2.32e-02 | 0.03974 | 0.8154 | 0.9367 | 0.6921 |
| [T09](../results/T09/diagnostics.json) | 4 | 1.19e-07 | 3.55e-02 | 0.05193 | 1.1158 | 0.9849 | 0.7342 |
| [T09](../results/T09/diagnostics.json) | 5 | 1.79e-07 | 9.18e-02 | 0.03901 | 1.1146 | 1.0656 | 0.6771 |
| [T09](../results/T09/diagnostics.json) | 6 | 1.19e-07 | 8.68e-03 | 0.05020 | 2.8370 | 1.8770 | 0.6765 |
| [T09](../results/T09/diagnostics.json) | 7 | 1.19e-07 | 5.86e-02 | 0.06748 | 1.7914 | 1.2800 | 0.7047 |
| [T09](../results/T09/diagnostics.json) | 8 | 1.19e-07 | 2.45e-02 | 0.07045 | 2.1357 | 2.5099 | 0.7486 |
| [T09](../results/T09/diagnostics.json) | 9 | 1.19e-07 | 4.09e-02 | 0.06084 | 2.5547 | 1.2525 | 0.7016 |
| [T09](../results/T09/diagnostics.json) | 10 | 1.19e-07 | 1.55e-02 | 0.05559 | 3.3880 | 2.3491 | 0.7652 |
| [T09](../results/T09/diagnostics.json) | 11 | 1.19e-07 | 3.54e-02 | 0.07709 | 2.8235 | 1.5432 | 0.7754 |
| [T09](../results/T09/diagnostics.json) | 12 | 1.19e-07 | 1.40e-02 | 0.06570 | 6.0523 | 3.6027 | 0.7039 |
| [T09](../results/T09/diagnostics.json) | 13 | 1.19e-07 | 6.38e-02 | 0.09121 | 5.6387 | 2.4787 | 0.8378 |
| [T09](../results/T09/diagnostics.json) | 14 | 1.19e-07 | 8.30e-02 | 0.08261 | 7.0423 | 2.7523 | 0.7875 |
| [T09](../results/T09/diagnostics.json) | 15 | 1.19e-07 | 1.06e-02 | 0.10971 | 6.8920 | 2.7955 | 0.8414 |
| [T09](../results/T09/diagnostics.json) | 16 | 1.79e-07 | 6.33e-02 | 0.08655 | 10.9805 | 3.4789 | 0.7965 |
| [T09](../results/T09/diagnostics.json) | 17 | 1.79e-07 | 1.87e-02 | 0.12314 | 10.0865 | 3.2567 | 0.8394 |
| [T09](../results/T09/diagnostics.json) | 18 | 1.19e-07 | 4.73e-02 | 0.10207 | 11.3965 | 2.6920 | 0.7804 |
| [T09](../results/T09/diagnostics.json) | 19 | 1.19e-07 | 3.47e-02 | 0.11927 | 11.6912 | 3.5134 | 0.7093 |
| [T09](../results/T09/diagnostics.json) | 20 | 1.79e-07 | 7.09e-02 | 0.11603 | 12.9454 | 3.8450 | 0.8379 |
| [T09](../results/T09/diagnostics.json) | 21 | 1.79e-07 | 6.44e-02 | 0.11401 | 14.5635 | 6.7914 | 0.4952 |
| [T09](../results/T09/diagnostics.json) | 22 | 1.79e-07 | 6.18e-02 | 0.10705 | 11.7771 | 3.4255 | 0.7801 |
| [T09](../results/T09/diagnostics.json) | 23 | 1.19e-07 | 3.00e-02 | 0.08828 | 17.6023 | 7.9002 | 0.3974 |
| [T09](../results/T09/diagnostics.json) | 24 | 1.19e-07 | 1.19e-07 | 0.09328 | 14.7206 | 4.8507 | 0.6551 |
| [T09](../results/T09/diagnostics.json) | Head | — | — | — | 11.2082 | 4.7265 | 0.6828 |
| [T12](../results/T12/diagnostics.json) | 1 | 1.19e-07 | 1.19e-07 | 0.00000 | — | — | — |
| [T12](../results/T12/diagnostics.json) | 2 | 1.79e-07 | 4.99e-01 | 0.05359 | — | — | — |
| [T12](../results/T12/diagnostics.json) | 3 | 1.19e-07 | 1.04e-01 | 0.09580 | — | — | — |
| [T12](../results/T12/diagnostics.json) | 4 | 1.79e-07 | 3.74e-02 | 0.09420 | — | — | — |
| [T12](../results/T12/diagnostics.json) | 5 | 1.79e-07 | 5.00e-01 | 0.09402 | — | — | — |
| [T12](../results/T12/diagnostics.json) | 6 | 1.79e-07 | 1.01e-01 | 0.08966 | — | — | — |
| [T12](../results/T12/diagnostics.json) | 7 | 1.79e-07 | 5.02e-01 | 0.08020 | — | — | — |
| [T12](../results/T12/diagnostics.json) | 8 | 1.19e-07 | 2.39e-02 | 0.07024 | — | — | — |
| [T12](../results/T12/diagnostics.json) | 9 | 1.79e-07 | 6.70e-02 | 0.06279 | — | — | — |
| [T12](../results/T12/diagnostics.json) | 10 | 1.19e-07 | 3.57e-02 | 0.06295 | — | — | — |
| [T12](../results/T12/diagnostics.json) | 11 | 1.19e-07 | 3.85e-02 | 0.06699 | — | — | — |
| [T12](../results/T12/diagnostics.json) | 12 | 1.19e-07 | 7.90e-05 | 0.06855 | — | — | — |
| [T12](../results/T12/diagnostics.json) | 13 | 1.19e-07 | 4.76e-02 | 0.07237 | — | — | — |
| [T12](../results/T12/diagnostics.json) | 14 | 1.19e-07 | 2.07e-02 | 0.07263 | — | — | — |
| [T12](../results/T12/diagnostics.json) | 15 | 1.19e-07 | 3.50e-02 | 0.09678 | — | — | — |
| [T12](../results/T12/diagnostics.json) | 16 | 1.79e-07 | 5.30e-02 | 0.09353 | — | — | — |
| [T12](../results/T12/diagnostics.json) | 17 | 1.79e-07 | 1.64e-02 | 0.10964 | — | — | — |
| [T12](../results/T12/diagnostics.json) | 18 | 1.19e-07 | 5.68e-03 | 0.09354 | — | — | — |
| [T12](../results/T12/diagnostics.json) | 19 | 1.19e-07 | 4.40e-02 | 0.13909 | — | — | — |
| [T12](../results/T12/diagnostics.json) | 20 | 1.79e-07 | 5.97e-02 | 0.13642 | — | — | — |
| [T12](../results/T12/diagnostics.json) | 21 | 1.19e-07 | 4.52e-02 | 0.14798 | — | — | — |
| [T12](../results/T12/diagnostics.json) | 22 | 1.79e-07 | 3.12e-02 | 0.15824 | — | — | — |
| [T12](../results/T12/diagnostics.json) | 23 | 1.19e-07 | 7.15e-07 | 0.12332 | — | — | — |
| [T12](../results/T12/diagnostics.json) | 24 | 1.19e-07 | 1.19e-07 | 0.06148 | — | — | — |
| [T08](../results/T08/diagnostics.json) | 1 | 1.19e-07 | 1.19e-07 | 0.00000 | 3.5181 | 0.9963 | 1.0000 |
| [T08](../results/T08/diagnostics.json) | 2 | 1.19e-07 | 3.08e-02 | 0.00996 | 2.7415 | 1.3897 | 0.3806 |
| [T08](../results/T08/diagnostics.json) | 3 | 1.79e-07 | 2.44e-02 | 0.01809 | 2.2591 | 1.0887 | 0.8304 |
| [T08](../results/T08/diagnostics.json) | 4 | 1.19e-07 | 5.71e-02 | 0.02832 | 2.4176 | 1.6700 | 0.7506 |
| [T08](../results/T08/diagnostics.json) | 5 | 1.19e-07 | 3.64e-02 | 0.05539 | 3.4647 | 1.1546 | 0.8464 |
| [T08](../results/T08/diagnostics.json) | 6 | 1.19e-07 | 2.76e-02 | 0.04965 | 2.8690 | 1.0022 | 0.7746 |
| [T08](../results/T08/diagnostics.json) | 7 | 1.19e-07 | 5.37e-02 | 0.05294 | 2.8236 | 1.1210 | 0.7744 |
| [T08](../results/T08/diagnostics.json) | 8 | 1.79e-07 | 6.60e-02 | 0.07818 | 4.3297 | 1.6134 | 0.7737 |
| [T08](../results/T08/diagnostics.json) | 9 | 1.79e-07 | 4.88e-02 | 0.08237 | 4.5661 | 1.1210 | 0.6767 |
| [T08](../results/T08/diagnostics.json) | 10 | 1.19e-07 | 3.53e-02 | 0.07777 | 3.7242 | 1.3065 | 0.7260 |
| [T08](../results/T08/diagnostics.json) | 11 | 1.19e-07 | 3.40e-02 | 0.07555 | 5.2927 | 1.4030 | 0.6929 |
| [T08](../results/T08/diagnostics.json) | 12 | 1.79e-07 | 5.07e-02 | 0.08729 | 4.5219 | 1.3199 | 0.7262 |
| [T08](../results/T08/diagnostics.json) | 13 | 1.19e-07 | 4.74e-02 | 0.07602 | 6.3288 | 1.6429 | 0.6142 |
| [T08](../results/T08/diagnostics.json) | 14 | 1.19e-07 | 4.61e-02 | 0.09439 | 6.1976 | 1.5473 | 0.6222 |
| [T08](../results/T08/diagnostics.json) | 15 | 1.19e-07 | 4.93e-02 | 0.08641 | 9.0570 | 1.6190 | 0.6449 |
| [T08](../results/T08/diagnostics.json) | 16 | 1.79e-07 | 4.77e-02 | 0.09775 | 5.4565 | 2.2968 | 0.7607 |
| [T08](../results/T08/diagnostics.json) | 17 | 1.19e-07 | 3.65e-02 | 0.08445 | 10.4546 | 2.2320 | 0.7806 |
| [T08](../results/T08/diagnostics.json) | 18 | 1.79e-07 | 4.65e-02 | 0.09284 | 7.3785 | 2.1999 | 0.8079 |
| [T08](../results/T08/diagnostics.json) | 19 | 1.19e-07 | 6.80e-02 | 0.08028 | 12.9042 | 2.7832 | 0.8057 |
| [T08](../results/T08/diagnostics.json) | 20 | 1.79e-07 | 1.45e-01 | 0.11821 | 9.8976 | 2.7485 | 0.8112 |
| [T08](../results/T08/diagnostics.json) | 21 | 1.19e-07 | 4.14e-02 | 0.11525 | 12.0044 | 3.0033 | 0.7375 |
| [T08](../results/T08/diagnostics.json) | 22 | 1.79e-07 | 1.29e-01 | 0.13608 | 15.5696 | 2.6445 | 0.7395 |
| [T08](../results/T08/diagnostics.json) | 23 | 1.19e-07 | 3.74e-02 | 0.13216 | 13.9096 | 3.3844 | 0.6020 |
| [T08](../results/T08/diagnostics.json) | 24 | 1.19e-07 | 1.19e-07 | 0.10817 | 18.1739 | 3.6765 | 0.7177 |
| [T08](../results/T08/diagnostics.json) | Head | — | — | — | 15.4616 | 3.7441 | 0.7597 |
| [T06](../results/T06/diagnostics.json) | 1 | 1.19e-07 | 1.19e-07 | 0.00000 | — | — | — |
| [T06](../results/T06/diagnostics.json) | 2 | 1.79e-07 | 5.45e-02 | 0.03308 | — | — | — |
| [T06](../results/T06/diagnostics.json) | 3 | 1.19e-07 | 4.50e-01 | 0.05982 | — | — | — |
| [T06](../results/T06/diagnostics.json) | 4 | 1.19e-07 | 5.49e-02 | 0.05381 | — | — | — |
| [T06](../results/T06/diagnostics.json) | 5 | 1.79e-07 | 6.43e-02 | 0.07425 | — | — | — |
| [T06](../results/T06/diagnostics.json) | 6 | 1.19e-07 | 2.29e-02 | 0.06835 | — | — | — |
| [T06](../results/T06/diagnostics.json) | 7 | 1.19e-07 | 1.22e-02 | 0.05987 | — | — | — |
| [T06](../results/T06/diagnostics.json) | 8 | 1.19e-07 | 8.04e-02 | 0.08553 | — | — | — |
| [T06](../results/T06/diagnostics.json) | 9 | 1.19e-07 | 5.52e-02 | 0.08470 | — | — | — |
| [T06](../results/T06/diagnostics.json) | 10 | 1.79e-07 | 4.64e-02 | 0.08681 | — | — | — |
| [T06](../results/T06/diagnostics.json) | 11 | 1.19e-07 | 6.71e-02 | 0.08539 | — | — | — |
| [T06](../results/T06/diagnostics.json) | 12 | 1.79e-07 | 4.96e-02 | 0.09349 | — | — | — |
| [T06](../results/T06/diagnostics.json) | 13 | 1.19e-07 | 4.70e-01 | 0.08924 | — | — | — |
| [T06](../results/T06/diagnostics.json) | 14 | 1.19e-07 | 7.82e-02 | 0.10520 | — | — | — |
| [T06](../results/T06/diagnostics.json) | 15 | 1.19e-07 | 5.29e-02 | 0.10770 | — | — | — |
| [T06](../results/T06/diagnostics.json) | 16 | 1.19e-07 | 7.02e-02 | 0.12376 | — | — | — |
| [T06](../results/T06/diagnostics.json) | 17 | 1.79e-07 | 5.08e-02 | 0.11484 | — | — | — |
| [T06](../results/T06/diagnostics.json) | 18 | 1.19e-07 | 5.62e-02 | 0.12954 | — | — | — |
| [T06](../results/T06/diagnostics.json) | 19 | 1.79e-07 | 6.20e-02 | 0.12096 | — | — | — |
| [T06](../results/T06/diagnostics.json) | 20 | 1.79e-07 | 5.00e-01 | 0.13961 | — | — | — |
| [T06](../results/T06/diagnostics.json) | 21 | 1.19e-07 | 9.93e-02 | 0.14395 | — | — | — |
| [T06](../results/T06/diagnostics.json) | 22 | 1.19e-07 | 7.72e-02 | 0.15395 | — | — | — |
| [T06](../results/T06/diagnostics.json) | 23 | 1.19e-07 | 2.35e-03 | 0.17692 | — | — | — |
| [T06](../results/T06/diagnostics.json) | 24 | 1.19e-07 | 1.19e-07 | 0.11705 | — | — | — |
| [T13](../results/T13/diagnostics.json) | 1 | 1.19e-07 | 1.19e-07 | 0.00000 | 0.9594 | 0.9678 | 1.0000 |
| [T13](../results/T13/diagnostics.json) | 2 | 1.19e-07 | 5.58e-02 | 0.04148 | 1.7255 | 1.1849 | 0.6900 |
| [T13](../results/T13/diagnostics.json) | 3 | 1.19e-07 | 2.43e-02 | 0.06012 | 0.4757 | 0.9678 | 0.5617 |
| [T13](../results/T13/diagnostics.json) | 4 | 1.19e-07 | 2.00e-02 | 0.09113 | 1.0903 | 3.0451 | 0.6194 |
| [T13](../results/T13/diagnostics.json) | 5 | 1.79e-07 | 8.09e-02 | 0.11584 | 1.1694 | 1.0886 | 0.5102 |
| [T13](../results/T13/diagnostics.json) | 6 | 1.19e-07 | 7.83e-02 | 0.13111 | 5.0868 | 2.3771 | 0.7378 |
| [T13](../results/T13/diagnostics.json) | 7 | 1.19e-07 | 7.24e-03 | 0.13150 | 1.5228 | 1.8297 | 0.7351 |
| [T13](../results/T13/diagnostics.json) | 8 | 1.19e-07 | 1.81e-02 | 0.07960 | 2.9986 | 4.4958 | 0.7062 |
| [T13](../results/T13/diagnostics.json) | 9 | 1.79e-07 | 5.04e-02 | 0.10658 | 2.7063 | 4.2730 | 0.8540 |
| [T13](../results/T13/diagnostics.json) | 10 | 1.79e-07 | 6.20e-02 | 0.11347 | 4.3141 | 3.3584 | 0.7549 |
| [T13](../results/T13/diagnostics.json) | 11 | 1.79e-07 | 7.06e-02 | 0.16400 | 3.5883 | 1.5359 | 0.7272 |
| [T13](../results/T13/diagnostics.json) | 12 | 1.19e-07 | 2.54e-02 | 0.16242 | 7.5748 | 5.2376 | 0.5599 |
| [T13](../results/T13/diagnostics.json) | 13 | 1.19e-07 | 6.12e-02 | 0.15569 | 6.7437 | 4.7141 | 0.8428 |
| [T13](../results/T13/diagnostics.json) | 14 | 1.79e-07 | 2.50e-02 | 0.14104 | 4.4943 | 2.9660 | 0.6868 |
| [T13](../results/T13/diagnostics.json) | 15 | 1.79e-07 | 5.47e-02 | 0.12268 | 4.6158 | 3.6467 | 0.6701 |
| [T13](../results/T13/diagnostics.json) | 16 | 1.19e-07 | 2.03e-02 | 0.11565 | 8.2021 | 4.0996 | 0.5799 |
| [T13](../results/T13/diagnostics.json) | 17 | 1.79e-07 | 6.63e-02 | 0.14512 | 7.1943 | 4.2708 | 0.8412 |
| [T13](../results/T13/diagnostics.json) | 18 | 1.19e-07 | 6.55e-02 | 0.13498 | 7.8681 | 3.0120 | 0.6960 |
| [T13](../results/T13/diagnostics.json) | 19 | 1.19e-07 | 3.77e-02 | 0.15289 | 7.4945 | 3.4578 | 0.8540 |
| [T13](../results/T13/diagnostics.json) | 20 | 1.19e-07 | 3.59e-02 | 0.13481 | 10.7344 | 4.3367 | 0.7526 |
| [T13](../results/T13/diagnostics.json) | 21 | 1.19e-07 | 3.54e-02 | 0.13236 | 10.0510 | 3.8854 | 0.9067 |
| [T13](../results/T13/diagnostics.json) | 22 | 1.19e-07 | 5.98e-02 | 0.10113 | 17.0999 | 3.5535 | 0.8559 |
| [T13](../results/T13/diagnostics.json) | 23 | 1.19e-07 | 1.33e-02 | 0.09106 | 14.3174 | 5.3123 | 0.7121 |
| [T13](../results/T13/diagnostics.json) | 24 | 1.19e-07 | 1.19e-07 | 0.13484 | 16.2747 | 5.8797 | 0.6289 |
| [T13](../results/T13/diagnostics.json) | Head | — | — | — | 11.9922 | 4.9961 | 0.6104 |
| [T19](../results/T19/diagnostics.json) | 1 | 1.19e-07 | 1.19e-07 | 0.00000 | — | — | — |
| [T19](../results/T19/diagnostics.json) | 2 | 1.79e-07 | 3.81e-02 | 0.06469 | — | — | — |
| [T19](../results/T19/diagnostics.json) | 3 | 1.19e-07 | 1.83e-02 | 0.15693 | — | — | — |
| [T19](../results/T19/diagnostics.json) | 4 | 1.19e-07 | 1.84e-01 | 0.14112 | — | — | — |
| [T19](../results/T19/diagnostics.json) | 5 | 1.19e-07 | 4.25e-02 | 0.12893 | — | — | — |
| [T19](../results/T19/diagnostics.json) | 6 | 1.19e-07 | 6.70e-02 | 0.13019 | — | — | — |
| [T19](../results/T19/diagnostics.json) | 7 | 1.19e-07 | 8.06e-02 | 0.12318 | — | — | — |
| [T19](../results/T19/diagnostics.json) | 8 | 1.19e-07 | 3.56e-02 | 0.11719 | — | — | — |
| [T19](../results/T19/diagnostics.json) | 9 | 1.79e-07 | 5.97e-02 | 0.10341 | — | — | — |
| [T19](../results/T19/diagnostics.json) | 10 | 1.79e-07 | 4.83e-02 | 0.10776 | — | — | — |
| [T19](../results/T19/diagnostics.json) | 11 | 1.19e-07 | 7.16e-02 | 0.12355 | — | — | — |
| [T19](../results/T19/diagnostics.json) | 12 | 1.19e-07 | 2.17e-02 | 0.15160 | — | — | — |
| [T19](../results/T19/diagnostics.json) | 13 | 1.19e-07 | 1.85e-02 | 0.12406 | — | — | — |
| [T19](../results/T19/diagnostics.json) | 14 | 1.79e-07 | 2.72e-02 | 0.10794 | — | — | — |
| [T19](../results/T19/diagnostics.json) | 15 | 1.79e-07 | 7.43e-02 | 0.12462 | — | — | — |
| [T19](../results/T19/diagnostics.json) | 16 | 1.19e-07 | 1.13e-01 | 0.12926 | — | — | — |
| [T19](../results/T19/diagnostics.json) | 17 | 1.19e-07 | 1.84e-02 | 0.16569 | — | — | — |
| [T19](../results/T19/diagnostics.json) | 18 | 1.19e-07 | 3.22e-02 | 0.14670 | — | — | — |
| [T19](../results/T19/diagnostics.json) | 19 | 2.38e-07 | 5.20e-02 | 0.16181 | — | — | — |
| [T19](../results/T19/diagnostics.json) | 20 | 1.19e-07 | 2.13e-02 | 0.16863 | — | — | — |
| [T19](../results/T19/diagnostics.json) | 21 | 1.19e-07 | 6.04e-02 | 0.17308 | — | — | — |
| [T19](../results/T19/diagnostics.json) | 22 | 1.19e-07 | 4.15e-02 | 0.17876 | — | — | — |
| [T19](../results/T19/diagnostics.json) | 23 | 1.19e-07 | 1.19e-07 | 0.13131 | — | — | — |
| [T19](../results/T19/diagnostics.json) | 24 | 1.19e-07 | 1.19e-07 | 0.09995 | — | — | — |
| [T21](../results/T21/diagnostics.json) | 1 | 1.19e-07 | 1.19e-07 | 0.00000 | 0.9299 | 0.9252 | 1.0000 |
| [T21](../results/T21/diagnostics.json) | 2 | 1.19e-07 | 6.02e-02 | 0.02171 | 1.6275 | 1.1472 | 0.5731 |
| [T21](../results/T21/diagnostics.json) | 3 | 1.19e-07 | 5.07e-06 | 0.03674 | 0.8028 | 0.9208 | 0.6962 |
| [T21](../results/T21/diagnostics.json) | 4 | 1.19e-07 | 2.08e-02 | 0.05383 | 1.2335 | 1.9356 | 0.7082 |
| [T21](../results/T21/diagnostics.json) | 5 | 1.19e-07 | 2.62e-02 | 0.05352 | 1.1534 | 0.9725 | 0.5858 |
| [T21](../results/T21/diagnostics.json) | 6 | 1.19e-07 | 2.04e-02 | 0.04113 | 1.7917 | 1.3322 | 0.4428 |
| [T21](../results/T21/diagnostics.json) | 7 | 1.19e-07 | 2.91e-02 | 0.04063 | 1.3300 | 0.9236 | 0.5260 |
| [T21](../results/T21/diagnostics.json) | 8 | 1.79e-07 | 6.81e-02 | 0.04554 | 1.8110 | 2.0482 | 0.5268 |
| [T21](../results/T21/diagnostics.json) | 9 | 1.79e-07 | 8.01e-02 | 0.04277 | 1.4604 | 0.9302 | 0.5152 |
| [T21](../results/T21/diagnostics.json) | 10 | 1.19e-07 | 2.41e-02 | 0.05008 | 2.8589 | 1.9898 | 0.6669 |
| [T21](../results/T21/diagnostics.json) | 11 | 1.79e-07 | 2.69e-01 | 0.08885 | 1.9462 | 0.9897 | 0.5025 |
| [T21](../results/T21/diagnostics.json) | 12 | 1.79e-07 | 7.32e-03 | 0.10463 | 3.0698 | 2.4752 | 0.8045 |
| [T21](../results/T21/diagnostics.json) | 13 | 1.79e-07 | 3.81e-02 | 0.11518 | 3.9548 | 1.4621 | 0.7065 |
| [T21](../results/T21/diagnostics.json) | 14 | 1.19e-07 | 3.49e-02 | 0.09634 | 6.3633 | 2.4976 | 0.5277 |
| [T21](../results/T21/diagnostics.json) | 15 | 1.79e-07 | 4.88e-02 | 0.14531 | 5.7742 | 2.1555 | 0.8158 |
| [T21](../results/T21/diagnostics.json) | 16 | 1.79e-07 | 3.25e-02 | 0.12546 | 8.6827 | 4.4627 | 0.6776 |
| [T21](../results/T21/diagnostics.json) | 17 | 1.19e-07 | 2.60e-02 | 0.15349 | 6.5426 | 3.0197 | 0.8336 |
| [T21](../results/T21/diagnostics.json) | 18 | 1.19e-07 | 4.16e-02 | 0.13438 | 10.0845 | 2.6234 | 0.5973 |
| [T21](../results/T21/diagnostics.json) | 19 | 1.79e-07 | 4.02e-01 | 0.15333 | 6.8794 | 2.3942 | 0.5381 |
| [T21](../results/T21/diagnostics.json) | 20 | 1.19e-07 | 7.19e-02 | 0.20923 | 11.5139 | 3.6386 | 0.8633 |
| [T21](../results/T21/diagnostics.json) | 21 | 1.79e-07 | 7.09e-02 | 0.20230 | 7.1536 | 2.6493 | 0.6104 |
| [T21](../results/T21/diagnostics.json) | 22 | 1.79e-07 | 8.19e-02 | 0.19434 | 9.3195 | 2.9100 | 0.7763 |
| [T21](../results/T21/diagnostics.json) | 23 | 1.79e-07 | 2.02e-02 | 0.17722 | 12.4985 | 4.1542 | 0.5671 |
| [T21](../results/T21/diagnostics.json) | 24 | 1.19e-07 | 1.19e-07 | 0.14536 | 10.5823 | 3.6408 | 0.8200 |
| [T21](../results/T21/diagnostics.json) | Head | — | — | — | 10.9924 | 3.6302 | 0.7754 |
| [T24](../results/T24/diagnostics.json) | 1 | 1.19e-07 | 1.19e-07 | 0.00000 | — | — | — |
| [T24](../results/T24/diagnostics.json) | 2 | 2.38e-07 | 1.00e+00 | 0.05429 | — | — | — |
| [T24](../results/T24/diagnostics.json) | 3 | 1.19e-07 | 5.02e-01 | 0.04421 | — | — | — |
| [T24](../results/T24/diagnostics.json) | 4 | 1.79e-07 | 2.83e-02 | 0.06213 | — | — | — |
| [T24](../results/T24/diagnostics.json) | 5 | 1.19e-07 | 7.78e-02 | 0.05365 | — | — | — |
| [T24](../results/T24/diagnostics.json) | 6 | 1.19e-07 | 5.72e-02 | 0.05386 | — | — | — |
| [T24](../results/T24/diagnostics.json) | 7 | 1.19e-07 | 7.53e-02 | 0.04559 | — | — | — |
| [T24](../results/T24/diagnostics.json) | 8 | 1.79e-07 | 5.95e-02 | 0.06071 | — | — | — |
| [T24](../results/T24/diagnostics.json) | 9 | 1.79e-07 | 8.53e-02 | 0.05801 | — | — | — |
| [T24](../results/T24/diagnostics.json) | 10 | 1.19e-07 | 7.57e-02 | 0.06983 | — | — | — |
| [T24](../results/T24/diagnostics.json) | 11 | 1.19e-07 | 1.18e-01 | 0.07187 | — | — | — |
| [T24](../results/T24/diagnostics.json) | 12 | 1.19e-07 | 2.42e-02 | 0.08480 | — | — | — |
| [T24](../results/T24/diagnostics.json) | 13 | 1.19e-07 | 3.19e-02 | 0.08349 | — | — | — |
| [T24](../results/T24/diagnostics.json) | 14 | 1.19e-07 | 1.77e-02 | 0.07791 | — | — | — |
| [T24](../results/T24/diagnostics.json) | 15 | 1.19e-07 | 1.47e-02 | 0.10134 | — | — | — |
| [T24](../results/T24/diagnostics.json) | 16 | 1.79e-07 | 5.40e-02 | 0.08170 | — | — | — |
| [T24](../results/T24/diagnostics.json) | 17 | 1.19e-07 | 2.21e-02 | 0.11960 | — | — | — |
| [T24](../results/T24/diagnostics.json) | 18 | 1.79e-07 | 4.88e-02 | 0.10847 | — | — | — |
| [T24](../results/T24/diagnostics.json) | 19 | 1.19e-07 | 5.08e-02 | 0.11511 | — | — | — |
| [T24](../results/T24/diagnostics.json) | 20 | 1.79e-07 | 1.59e-01 | 0.15683 | — | — | — |
| [T24](../results/T24/diagnostics.json) | 21 | 1.19e-07 | 2.71e-02 | 0.16160 | — | — | — |
| [T24](../results/T24/diagnostics.json) | 22 | 1.79e-07 | 6.41e-02 | 0.12165 | — | — | — |
| [T24](../results/T24/diagnostics.json) | 23 | 1.19e-07 | 1.79e-07 | 0.11452 | — | — | — |
| [T24](../results/T24/diagnostics.json) | 24 | 1.19e-07 | 1.19e-07 | 0.05280 | — | — | — |
| [T20](../results/T20/diagnostics.json) | 1 | 1.19e-07 | 1.19e-07 | 0.00000 | 3.3060 | 0.9855 | 1.0000 |
| [T20](../results/T20/diagnostics.json) | 2 | 1.79e-07 | 3.46e-02 | 0.01345 | 2.8795 | 1.2045 | 0.4563 |
| [T20](../results/T20/diagnostics.json) | 3 | 1.19e-07 | 4.71e-02 | 0.01796 | 2.5612 | 1.0965 | 0.8610 |
| [T20](../results/T20/diagnostics.json) | 4 | 1.19e-07 | 2.20e-02 | 0.04189 | 2.5356 | 1.5191 | 0.8226 |
| [T20](../results/T20/diagnostics.json) | 5 | 1.79e-07 | 2.90e-02 | 0.05943 | 2.8231 | 1.1264 | 0.8468 |
| [T20](../results/T20/diagnostics.json) | 6 | 1.19e-07 | 3.66e-02 | 0.04647 | 3.1661 | 1.1701 | 0.8207 |
| [T20](../results/T20/diagnostics.json) | 7 | 1.19e-07 | 2.72e-02 | 0.05355 | 2.4961 | 1.1952 | 0.7361 |
| [T20](../results/T20/diagnostics.json) | 8 | 1.19e-07 | 4.88e-01 | 0.07069 | 3.5192 | 1.3652 | 0.7613 |
| [T20](../results/T20/diagnostics.json) | 9 | 1.19e-07 | 5.42e-02 | 0.07125 | 4.3713 | 1.0641 | 0.6442 |
| [T20](../results/T20/diagnostics.json) | 10 | 1.19e-07 | 1.68e-01 | 0.07286 | 3.3496 | 1.1835 | 0.6586 |
| [T20](../results/T20/diagnostics.json) | 11 | 1.79e-07 | 9.32e-02 | 0.07623 | 4.8919 | 1.1485 | 0.5821 |
| [T20](../results/T20/diagnostics.json) | 12 | 1.19e-07 | 9.23e-02 | 0.08501 | 3.1146 | 1.5392 | 0.7405 |
| [T20](../results/T20/diagnostics.json) | 13 | 1.19e-07 | 4.21e-02 | 0.07774 | 5.8130 | 1.3390 | 0.6222 |
| [T20](../results/T20/diagnostics.json) | 14 | 1.19e-07 | 3.70e-02 | 0.10163 | 5.5901 | 1.6660 | 0.7341 |
| [T20](../results/T20/diagnostics.json) | 15 | 1.19e-07 | 7.31e-02 | 0.09586 | 8.3375 | 1.5647 | 0.6876 |
| [T20](../results/T20/diagnostics.json) | 16 | 1.19e-07 | 4.49e-02 | 0.12118 | 7.0100 | 2.4157 | 0.7963 |
| [T20](../results/T20/diagnostics.json) | 17 | 1.19e-07 | 9.42e-02 | 0.10224 | 9.0424 | 2.2386 | 0.7080 |
| [T20](../results/T20/diagnostics.json) | 18 | 1.79e-07 | 6.19e-02 | 0.12657 | 7.4884 | 2.5204 | 0.8158 |
| [T20](../results/T20/diagnostics.json) | 19 | 1.79e-07 | 6.40e-02 | 0.11700 | 14.0927 | 2.7059 | 0.7994 |
| [T20](../results/T20/diagnostics.json) | 20 | 1.79e-07 | 8.24e-02 | 0.11398 | 11.0083 | 2.7180 | 0.8051 |
| [T20](../results/T20/diagnostics.json) | 21 | 1.19e-07 | 1.14e-01 | 0.11113 | 10.7462 | 2.8057 | 0.7010 |
| [T20](../results/T20/diagnostics.json) | 22 | 1.19e-07 | 5.28e-02 | 0.13010 | 14.1670 | 2.7308 | 0.7737 |
| [T20](../results/T20/diagnostics.json) | 23 | 1.19e-07 | 2.20e-02 | 0.11181 | 18.7669 | 3.4275 | 0.5814 |
| [T20](../results/T20/diagnostics.json) | 24 | 1.19e-07 | 1.19e-07 | 0.09290 | 18.5408 | 3.6717 | 0.6996 |
| [T20](../results/T20/diagnostics.json) | Head | — | — | — | 15.0316 | 3.6547 | 0.6951 |
| [T18](../results/T18/diagnostics.json) | 1 | 1.19e-07 | 1.19e-07 | 0.00000 | — | — | — |
| [T18](../results/T18/diagnostics.json) | 2 | 1.19e-07 | 4.86e-02 | 0.02118 | — | — | — |
| [T18](../results/T18/diagnostics.json) | 3 | 1.19e-07 | 1.90e-01 | 0.07416 | — | — | — |
| [T18](../results/T18/diagnostics.json) | 4 | 1.19e-07 | 2.94e-02 | 0.06959 | — | — | — |
| [T18](../results/T18/diagnostics.json) | 5 | 1.19e-07 | 6.79e-02 | 0.05933 | — | — | — |
| [T18](../results/T18/diagnostics.json) | 6 | 1.19e-07 | 2.70e-02 | 0.05367 | — | — | — |
| [T18](../results/T18/diagnostics.json) | 7 | 1.19e-07 | 3.58e-03 | 0.05191 | — | — | — |
| [T18](../results/T18/diagnostics.json) | 8 | 1.79e-07 | 5.27e-02 | 0.07638 | — | — | — |
| [T18](../results/T18/diagnostics.json) | 9 | 1.19e-07 | 4.81e-02 | 0.07642 | — | — | — |
| [T18](../results/T18/diagnostics.json) | 10 | 1.19e-07 | 6.95e-02 | 0.08101 | — | — | — |
| [T18](../results/T18/diagnostics.json) | 11 | 1.79e-07 | 7.30e-02 | 0.08399 | — | — | — |
| [T18](../results/T18/diagnostics.json) | 12 | 1.19e-07 | 5.07e-02 | 0.09553 | — | — | — |
| [T18](../results/T18/diagnostics.json) | 13 | 1.79e-07 | 4.59e-02 | 0.09682 | — | — | — |
| [T18](../results/T18/diagnostics.json) | 14 | 1.19e-07 | 7.09e-02 | 0.12164 | — | — | — |
| [T18](../results/T18/diagnostics.json) | 15 | 1.19e-07 | 4.29e-02 | 0.12340 | — | — | — |
| [T18](../results/T18/diagnostics.json) | 16 | 1.19e-07 | 6.72e-02 | 0.14485 | — | — | — |
| [T18](../results/T18/diagnostics.json) | 17 | 1.19e-07 | 4.33e-02 | 0.14769 | — | — | — |
| [T18](../results/T18/diagnostics.json) | 18 | 1.19e-07 | 5.29e-02 | 0.14902 | — | — | — |
| [T18](../results/T18/diagnostics.json) | 19 | 1.19e-07 | 4.90e-01 | 0.13011 | — | — | — |
| [T18](../results/T18/diagnostics.json) | 20 | 1.19e-07 | 5.00e-01 | 0.13306 | — | — | — |
| [T18](../results/T18/diagnostics.json) | 21 | 1.19e-07 | 1.89e-02 | 0.12771 | — | — | — |
| [T18](../results/T18/diagnostics.json) | 22 | 1.19e-07 | 4.67e-02 | 0.12072 | — | — | — |
| [T18](../results/T18/diagnostics.json) | 23 | 1.19e-07 | 3.95e-03 | 0.10306 | — | — | — |
| [T18](../results/T18/diagnostics.json) | 24 | 1.19e-07 | 1.19e-07 | 0.08005 | — | — | — |
| [T25](../results/T25/diagnostics.json) | 1 | 1.19e-07 | 1.19e-07 | 0.00000 | 1.7133 | 0.9356 | 1.0000 |
| [T25](../results/T25/diagnostics.json) | 2 | 1.19e-07 | 4.55e-02 | 0.05160 | 2.4491 | 1.0430 | 0.8946 |
| [T25](../results/T25/diagnostics.json) | 3 | 1.19e-07 | 2.49e-02 | 0.04629 | 0.9228 | 0.9360 | 0.6144 |
| [T25](../results/T25/diagnostics.json) | 4 | 1.19e-07 | 3.49e-02 | 0.06526 | 1.2309 | 2.6194 | 0.6808 |
| [T25](../results/T25/diagnostics.json) | 5 | 1.19e-07 | 5.25e-02 | 0.07579 | 1.1761 | 1.3007 | 0.6146 |
| [T25](../results/T25/diagnostics.json) | 6 | 1.19e-07 | 2.43e-02 | 0.07761 | 2.8033 | 1.6315 | 0.5573 |
| [T25](../results/T25/diagnostics.json) | 7 | 1.19e-07 | 1.07e-01 | 0.07076 | 1.2615 | 1.0596 | 0.5974 |
| [T25](../results/T25/diagnostics.json) | 8 | 1.79e-07 | 5.17e-02 | 0.09324 | 2.9072 | 2.5074 | 0.6391 |
| [T25](../results/T25/diagnostics.json) | 9 | 1.79e-07 | 5.86e-02 | 0.11079 | 2.1315 | 2.1024 | 0.7517 |
| [T25](../results/T25/diagnostics.json) | 10 | 1.19e-07 | 7.40e-02 | 0.09351 | 6.4569 | 2.7760 | 0.4696 |
| [T25](../results/T25/diagnostics.json) | 11 | 1.19e-07 | 4.97e-02 | 0.10442 | 4.0389 | 3.2810 | 0.7060 |
| [T25](../results/T25/diagnostics.json) | 12 | 1.19e-07 | 4.32e-02 | 0.09077 | 6.8985 | 5.5429 | 0.4706 |
| [T25](../results/T25/diagnostics.json) | 13 | 1.19e-07 | 3.67e-02 | 0.10281 | 6.7573 | 5.7721 | 0.6417 |
| [T25](../results/T25/diagnostics.json) | 14 | 1.79e-07 | 3.06e-02 | 0.09790 | 5.5682 | 3.3612 | 0.6737 |
| [T25](../results/T25/diagnostics.json) | 15 | 1.79e-07 | 6.51e-02 | 0.13347 | 7.2025 | 3.5664 | 0.7798 |
| [T25](../results/T25/diagnostics.json) | 16 | 1.19e-07 | 2.85e-02 | 0.12764 | 9.2835 | 4.2718 | 0.7680 |
| [T25](../results/T25/diagnostics.json) | 17 | 1.19e-07 | 4.37e-02 | 0.17454 | 10.4811 | 3.7340 | 0.8582 |
| [T25](../results/T25/diagnostics.json) | 18 | 1.19e-07 | 7.26e-02 | 0.16630 | 8.3434 | 3.1419 | 0.6999 |
| [T25](../results/T25/diagnostics.json) | 19 | 1.19e-07 | 4.13e-02 | 0.24858 | 9.5366 | 3.1562 | 0.8760 |
| [T25](../results/T25/diagnostics.json) | 20 | 1.79e-07 | 1.05e-01 | 0.24760 | 14.6326 | 4.8288 | 0.7982 |
| [T25](../results/T25/diagnostics.json) | 21 | 1.19e-07 | 4.19e-02 | 0.25372 | 11.3681 | 3.8893 | 0.8129 |
| [T25](../results/T25/diagnostics.json) | 22 | 1.19e-07 | 5.87e-02 | 0.23376 | 12.9513 | 3.4230 | 0.7979 |
| [T25](../results/T25/diagnostics.json) | 23 | 1.19e-07 | 9.40e-03 | 0.21827 | 18.2893 | 6.5741 | 0.6669 |
| [T25](../results/T25/diagnostics.json) | 24 | 1.19e-07 | 1.19e-07 | 0.21707 | 16.7947 | 4.8197 | 0.7608 |
| [T25](../results/T25/diagnostics.json) | Head | — | — | — | 12.7765 | 4.9440 | 0.6250 |
| [T31](../results/T31/diagnostics.json) | 1 | 1.19e-07 | 1.19e-07 | 0.00000 | — | — | — |
| [T31](../results/T31/diagnostics.json) | 2 | 1.19e-07 | 9.55e-02 | 0.04001 | — | — | — |
| [T31](../results/T31/diagnostics.json) | 3 | 1.19e-07 | 1.62e-01 | 0.12565 | — | — | — |
| [T31](../results/T31/diagnostics.json) | 4 | 1.19e-07 | 2.44e-02 | 0.12306 | — | — | — |
| [T31](../results/T31/diagnostics.json) | 5 | 1.19e-07 | 9.79e-01 | 0.11758 | — | — | — |
| [T31](../results/T31/diagnostics.json) | 6 | 1.79e-07 | 5.58e-02 | 0.11807 | — | — | — |
| [T31](../results/T31/diagnostics.json) | 7 | 1.79e-07 | 5.70e-01 | 0.11534 | — | — | — |
| [T31](../results/T31/diagnostics.json) | 8 | 1.19e-07 | 6.41e-02 | 0.11845 | — | — | — |
| [T31](../results/T31/diagnostics.json) | 9 | 1.19e-07 | 7.57e-02 | 0.08364 | — | — | — |
| [T31](../results/T31/diagnostics.json) | 10 | 1.19e-07 | 8.06e-03 | 0.09017 | — | — | — |
| [T31](../results/T31/diagnostics.json) | 11 | 1.19e-07 | 4.69e-02 | 0.08855 | — | — | — |
| [T31](../results/T31/diagnostics.json) | 12 | 1.79e-07 | 1.98e-02 | 0.08097 | — | — | — |
| [T31](../results/T31/diagnostics.json) | 13 | 1.19e-07 | 7.35e-02 | 0.08162 | — | — | — |
| [T31](../results/T31/diagnostics.json) | 14 | 1.19e-07 | 1.22e-02 | 0.08364 | — | — | — |
| [T31](../results/T31/diagnostics.json) | 15 | 1.19e-07 | 1.54e-02 | 0.10358 | — | — | — |
| [T31](../results/T31/diagnostics.json) | 16 | 1.19e-07 | 2.33e-02 | 0.09160 | — | — | — |
| [T31](../results/T31/diagnostics.json) | 17 | 1.19e-07 | 2.83e-02 | 0.13414 | — | — | — |
| [T31](../results/T31/diagnostics.json) | 18 | 1.19e-07 | 1.89e-02 | 0.13780 | — | — | — |
| [T31](../results/T31/diagnostics.json) | 19 | 1.19e-07 | 2.04e-02 | 0.15175 | — | — | — |
| [T31](../results/T31/diagnostics.json) | 20 | 1.19e-07 | 8.17e-02 | 0.12428 | — | — | — |
| [T31](../results/T31/diagnostics.json) | 21 | 1.19e-07 | 2.22e-02 | 0.13019 | — | — | — |
| [T31](../results/T31/diagnostics.json) | 22 | 1.19e-07 | 2.29e-02 | 0.14010 | — | — | — |
| [T31](../results/T31/diagnostics.json) | 23 | 1.19e-07 | 4.98e-03 | 0.11107 | — | — | — |
| [T31](../results/T31/diagnostics.json) | 24 | 1.19e-07 | 1.19e-07 | 0.06893 | — | — | — |
| [T33](../results/T33/diagnostics.json) | 1 | 1.19e-07 | 1.19e-07 | 0.00000 | 0.9469 | 0.9196 | 1.0000 |
| [T33](../results/T33/diagnostics.json) | 2 | 1.19e-07 | 2.84e-02 | 0.00934 | 2.0599 | 1.3058 | 0.5854 |
| [T33](../results/T33/diagnostics.json) | 3 | 1.19e-07 | 1.19e-07 | 0.03014 | 1.1859 | 0.9631 | 0.7564 |
| [T33](../results/T33/diagnostics.json) | 4 | 1.19e-07 | 1.67e-02 | 0.04815 | 1.6528 | 2.1691 | 0.7648 |
| [T33](../results/T33/diagnostics.json) | 5 | 1.19e-07 | 4.91e-02 | 0.04687 | 1.2793 | 1.0644 | 0.6723 |
| [T33](../results/T33/diagnostics.json) | 6 | 1.19e-07 | 2.92e-02 | 0.04538 | 1.6505 | 1.3681 | 0.6160 |
| [T33](../results/T33/diagnostics.json) | 7 | 1.79e-07 | 7.17e-02 | 0.04978 | 1.4562 | 1.0636 | 0.6576 |
| [T33](../results/T33/diagnostics.json) | 8 | 1.79e-07 | 7.40e-02 | 0.05760 | 2.0559 | 2.0705 | 0.6466 |
| [T33](../results/T33/diagnostics.json) | 9 | 1.19e-07 | 5.47e-02 | 0.06665 | 1.6846 | 1.0179 | 0.6444 |
| [T33](../results/T33/diagnostics.json) | 10 | 1.79e-07 | 6.86e-02 | 0.06690 | 3.3211 | 2.0428 | 0.7308 |
| [T33](../results/T33/diagnostics.json) | 11 | 1.19e-07 | 5.36e-02 | 0.08791 | 2.6355 | 1.6174 | 0.7990 |
| [T33](../results/T33/diagnostics.json) | 12 | 1.19e-07 | 1.95e-02 | 0.08108 | 3.4087 | 2.8602 | 0.7312 |
| [T33](../results/T33/diagnostics.json) | 13 | 1.19e-07 | 4.39e-02 | 0.09542 | 3.6020 | 2.2923 | 0.8476 |
| [T33](../results/T33/diagnostics.json) | 14 | 1.19e-07 | 5.11e-02 | 0.08106 | 4.6343 | 2.4350 | 0.7673 |
| [T33](../results/T33/diagnostics.json) | 15 | 2.38e-07 | 7.44e-02 | 0.08545 | 2.4593 | 0.9885 | 0.5119 |
| [T33](../results/T33/diagnostics.json) | 16 | 1.19e-07 | 2.73e-02 | 0.08452 | 8.3956 | 3.3533 | 0.8376 |
| [T33](../results/T33/diagnostics.json) | 17 | 1.19e-07 | 1.30e-01 | 0.15644 | 5.7696 | 1.8392 | 0.7962 |
| [T33](../results/T33/diagnostics.json) | 18 | 1.79e-07 | 7.88e-02 | 0.15293 | 7.8407 | 2.5670 | 0.7454 |
| [T33](../results/T33/diagnostics.json) | 19 | 1.19e-07 | 3.41e-02 | 0.21245 | 6.5993 | 1.7028 | 0.6185 |
| [T33](../results/T33/diagnostics.json) | 20 | 1.19e-07 | 2.61e-02 | 0.18894 | 10.3023 | 4.1249 | 0.8379 |
| [T33](../results/T33/diagnostics.json) | 21 | 1.19e-07 | 5.15e-02 | 0.16940 | 5.8378 | 3.4009 | 0.4937 |
| [T33](../results/T33/diagnostics.json) | 22 | 1.79e-07 | 3.98e-02 | 0.15850 | 13.5564 | 3.2337 | 0.7555 |
| [T33](../results/T33/diagnostics.json) | 23 | 1.19e-07 | 3.42e-02 | 0.13366 | 15.9747 | 5.2552 | 0.4931 |
| [T33](../results/T33/diagnostics.json) | 24 | 1.19e-07 | 1.19e-07 | 0.12218 | 12.7736 | 3.6340 | 0.8321 |
| [T33](../results/T33/diagnostics.json) | Head | — | — | — | 10.4943 | 3.7740 | 0.7476 |
| [T36](../results/T36/diagnostics.json) | 1 | 1.19e-07 | 1.19e-07 | 0.00000 | — | — | — |
| [T36](../results/T36/diagnostics.json) | 2 | 1.19e-07 | 6.90e-01 | 0.06769 | — | — | — |
| [T36](../results/T36/diagnostics.json) | 3 | 1.19e-07 | 9.94e-01 | 0.07393 | — | — | — |
| [T36](../results/T36/diagnostics.json) | 4 | 1.19e-07 | 3.70e-02 | 0.06609 | — | — | — |
| [T36](../results/T36/diagnostics.json) | 5 | 1.79e-07 | 2.73e-01 | 0.06178 | — | — | — |
| [T36](../results/T36/diagnostics.json) | 6 | 1.79e-07 | 3.59e-01 | 0.06495 | — | — | — |
| [T36](../results/T36/diagnostics.json) | 7 | 1.19e-07 | 4.02e-02 | 0.05526 | — | — | — |
| [T36](../results/T36/diagnostics.json) | 8 | 1.19e-07 | 5.24e-01 | 0.05960 | — | — | — |
| [T36](../results/T36/diagnostics.json) | 9 | 1.19e-07 | 5.63e-02 | 0.05702 | — | — | — |
| [T36](../results/T36/diagnostics.json) | 10 | 1.79e-07 | 8.79e-02 | 0.07338 | — | — | — |
| [T36](../results/T36/diagnostics.json) | 11 | 1.19e-07 | 3.65e-03 | 0.07865 | — | — | — |
| [T36](../results/T36/diagnostics.json) | 12 | 1.19e-07 | 2.84e-02 | 0.06178 | — | — | — |
| [T36](../results/T36/diagnostics.json) | 13 | 1.19e-07 | 3.61e-02 | 0.07460 | — | — | — |
| [T36](../results/T36/diagnostics.json) | 14 | 1.19e-07 | 7.31e-04 | 0.07757 | — | — | — |
| [T36](../results/T36/diagnostics.json) | 15 | 1.79e-07 | 4.29e-02 | 0.07360 | — | — | — |
| [T36](../results/T36/diagnostics.json) | 16 | 1.19e-07 | 2.35e-02 | 0.07387 | — | — | — |
| [T36](../results/T36/diagnostics.json) | 17 | 1.19e-07 | 2.90e-02 | 0.11639 | — | — | — |
| [T36](../results/T36/diagnostics.json) | 18 | 1.19e-07 | 7.49e-02 | 0.10521 | — | — | — |
| [T36](../results/T36/diagnostics.json) | 19 | 1.19e-07 | 7.14e-02 | 0.16590 | — | — | — |
| [T36](../results/T36/diagnostics.json) | 20 | 1.19e-07 | 2.24e-02 | 0.17429 | — | — | — |
| [T36](../results/T36/diagnostics.json) | 21 | 1.19e-07 | 6.98e-02 | 0.14851 | — | — | — |
| [T36](../results/T36/diagnostics.json) | 22 | 1.19e-07 | 2.64e-02 | 0.16011 | — | — | — |
| [T36](../results/T36/diagnostics.json) | 23 | 1.19e-07 | 1.46e-03 | 0.12310 | — | — | — |
| [T36](../results/T36/diagnostics.json) | 24 | 1.19e-07 | 1.19e-07 | 0.07185 | — | — | — |
| [T32](../results/T32/diagnostics.json) | 1 | 1.19e-07 | 1.19e-07 | 0.00000 | 3.4074 | 0.9913 | 1.0000 |
| [T32](../results/T32/diagnostics.json) | 2 | 1.19e-07 | 1.96e-02 | 0.01496 | 2.6622 | 1.2872 | 0.4669 |
| [T32](../results/T32/diagnostics.json) | 3 | 1.19e-07 | 5.60e-02 | 0.02334 | 2.4916 | 1.0368 | 0.8714 |
| [T32](../results/T32/diagnostics.json) | 4 | 1.19e-07 | 2.79e-02 | 0.04708 | 2.4932 | 1.2500 | 0.8088 |
| [T32](../results/T32/diagnostics.json) | 5 | 1.79e-07 | 6.21e-02 | 0.04549 | 1.8305 | 1.0940 | 0.6835 |
| [T32](../results/T32/diagnostics.json) | 6 | 1.19e-07 | 2.85e-02 | 0.04242 | 2.8218 | 1.4977 | 0.5485 |
| [T32](../results/T32/diagnostics.json) | 7 | 1.19e-07 | 3.01e-02 | 0.04790 | 3.5697 | 1.1207 | 0.6548 |
| [T32](../results/T32/diagnostics.json) | 8 | 1.19e-07 | 4.16e-02 | 0.04205 | 2.4227 | 1.2004 | 0.6884 |
| [T32](../results/T32/diagnostics.json) | 9 | 1.19e-07 | 4.23e-02 | 0.04984 | 3.5152 | 1.0653 | 0.6278 |
| [T32](../results/T32/diagnostics.json) | 10 | 1.19e-07 | 3.90e-02 | 0.05558 | 2.4584 | 1.1612 | 0.6391 |
| [T32](../results/T32/diagnostics.json) | 11 | 1.19e-07 | 4.35e-02 | 0.06964 | 3.8078 | 1.2986 | 0.6212 |
| [T32](../results/T32/diagnostics.json) | 12 | 1.79e-07 | 4.98e-02 | 0.09070 | 2.9478 | 2.0183 | 0.7048 |
| [T32](../results/T32/diagnostics.json) | 13 | 1.19e-07 | 4.31e-02 | 0.09509 | 7.5639 | 1.8913 | 0.6980 |
| [T32](../results/T32/diagnostics.json) | 14 | 1.19e-07 | 2.70e-02 | 0.10250 | 5.2311 | 1.9065 | 0.7729 |
| [T32](../results/T32/diagnostics.json) | 15 | 1.79e-07 | 3.94e-02 | 0.07663 | 10.4820 | 2.2700 | 0.7390 |
| [T32](../results/T32/diagnostics.json) | 16 | 1.19e-07 | 4.55e-02 | 0.10259 | 7.1839 | 2.4965 | 0.8072 |
| [T32](../results/T32/diagnostics.json) | 17 | 1.79e-07 | 4.32e-02 | 0.08809 | 11.5961 | 2.7101 | 0.7307 |
| [T32](../results/T32/diagnostics.json) | 18 | 1.19e-07 | 5.93e-02 | 0.09524 | 9.6587 | 2.4175 | 0.8192 |
| [T32](../results/T32/diagnostics.json) | 19 | 1.19e-07 | 4.95e-02 | 0.08552 | 16.7536 | 2.9957 | 0.6966 |
| [T32](../results/T32/diagnostics.json) | 20 | 1.19e-07 | 6.31e-02 | 0.11176 | 12.3610 | 2.7467 | 0.8182 |
| [T32](../results/T32/diagnostics.json) | 21 | 1.19e-07 | 6.13e-02 | 0.10033 | 19.9322 | 3.1381 | 0.6748 |
| [T32](../results/T32/diagnostics.json) | 22 | 1.19e-07 | 5.13e-02 | 0.10242 | 13.4129 | 2.7176 | 0.7088 |
| [T32](../results/T32/diagnostics.json) | 23 | 1.19e-07 | 3.21e-02 | 0.08187 | 10.9769 | 4.3411 | 0.4414 |
| [T32](../results/T32/diagnostics.json) | 24 | 1.19e-07 | 1.19e-07 | 0.12540 | 18.0544 | 3.6645 | 0.6937 |
| [T32](../results/T32/diagnostics.json) | Head | — | — | — | 16.0999 | 3.6757 | 0.7453 |
| [T30](../results/T30/diagnostics.json) | 1 | 1.19e-07 | 1.19e-07 | 0.00000 | — | — | — |
| [T30](../results/T30/diagnostics.json) | 2 | 1.19e-07 | 8.18e-02 | 0.02249 | — | — | — |
| [T30](../results/T30/diagnostics.json) | 3 | 1.79e-07 | 7.04e-02 | 0.08401 | — | — | — |
| [T30](../results/T30/diagnostics.json) | 4 | 1.19e-07 | 3.30e-02 | 0.06981 | — | — | — |
| [T30](../results/T30/diagnostics.json) | 5 | 1.19e-07 | 3.86e-02 | 0.06358 | — | — | — |
| [T30](../results/T30/diagnostics.json) | 6 | 1.79e-07 | 7.32e-02 | 0.07636 | — | — | — |
| [T30](../results/T30/diagnostics.json) | 7 | 1.19e-07 | 8.22e-02 | 0.07269 | — | — | — |
| [T30](../results/T30/diagnostics.json) | 8 | 1.79e-07 | 6.15e-02 | 0.07853 | — | — | — |
| [T30](../results/T30/diagnostics.json) | 9 | 1.19e-07 | 6.78e-02 | 0.08033 | — | — | — |
| [T30](../results/T30/diagnostics.json) | 10 | 1.79e-07 | 6.39e-02 | 0.08557 | — | — | — |
| [T30](../results/T30/diagnostics.json) | 11 | 1.79e-07 | 3.84e-02 | 0.08509 | — | — | — |
| [T30](../results/T30/diagnostics.json) | 12 | 1.79e-07 | 4.54e-02 | 0.10819 | — | — | — |
| [T30](../results/T30/diagnostics.json) | 13 | 1.19e-07 | 3.49e-02 | 0.10939 | — | — | — |
| [T30](../results/T30/diagnostics.json) | 14 | 1.19e-07 | 4.49e-02 | 0.11616 | — | — | — |
| [T30](../results/T30/diagnostics.json) | 15 | 1.19e-07 | 4.90e-02 | 0.11249 | — | — | — |
| [T30](../results/T30/diagnostics.json) | 16 | 1.19e-07 | 4.18e-02 | 0.13030 | — | — | — |
| [T30](../results/T30/diagnostics.json) | 17 | 1.79e-07 | 6.00e-02 | 0.12719 | — | — | — |
| [T30](../results/T30/diagnostics.json) | 18 | 1.19e-07 | 5.81e-02 | 0.13325 | — | — | — |
| [T30](../results/T30/diagnostics.json) | 19 | 1.19e-07 | 4.34e-02 | 0.13828 | — | — | — |
| [T30](../results/T30/diagnostics.json) | 20 | 1.19e-07 | 6.27e-02 | 0.16229 | — | — | — |
| [T30](../results/T30/diagnostics.json) | 21 | 1.79e-07 | 1.00e-01 | 0.17534 | — | — | — |
| [T30](../results/T30/diagnostics.json) | 22 | 1.19e-07 | 1.05e-01 | 0.18837 | — | — | — |
| [T30](../results/T30/diagnostics.json) | 23 | 1.19e-07 | 7.40e-04 | 0.21096 | — | — | — |
| [T30](../results/T30/diagnostics.json) | 24 | 1.19e-07 | 1.19e-07 | 0.11480 | — | — | — |

[All validation examples](validation.md) · [Results and controls by model](experiments/experiments.md)

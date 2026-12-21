# Held-out language modeling, reasoning and generation

The [first freeze](../results/frozen-checkpoints.json) covers the ordered set through T24. The [remaining runs](amendments.md#completing-the-registered-matrix-after-seeing-test-scores) reuse the same panels after the first results became known. Only matched seeds enter each contrast. The [registered continuation metric](preregistration.md#primary-endpoint) averages the negative natural log probability of each reference token. Lower loss and perplexity are better. Higher accuracy and generated tokens per second are better. All 95% intervals condition on the trained checkpoints. Whole documents or complete question pairs are the resampling units.

## Language modeling

Each document supplies one continuation. Accuracy uses the most probable token at each teacher-forced step. The ASCII sensitivity analysis reports only losses, intervals and perplexity. It is a subset of the web panel.

| Run | Panel | Documents | Loss | 95% interval | Perplexity | Accuracy |
| --- | --- | --- | --- | --- | --- | --- |
| [T01](../results/T01/evaluation.json) | TinyStories | 2048 | 2.03590 | 2.010 to 2.061 | 7.659 | 51.6% |
| [T01](../results/T01/evaluation.json) | FineWeb-Edu | 1024 | 6.27314 | 6.219 to 6.327 | 530.140 | 11.4% |
| [T01](../results/T01/evaluation.json) | FineWeb-Edu · ASCII | 289 | 6.10892 | 6.017 to 6.203 | 449.855 | — |
| [T37](../results/T37/evaluation.json) | TinyStories | 2048 | 2.02860 | 2.002 to 2.055 | 7.603 | 51.9% |
| [T37](../results/T37/evaluation.json) | FineWeb-Edu | 1024 | 6.38629 | 6.326 to 6.447 | 593.648 | 10.8% |
| [T37](../results/T37/evaluation.json) | FineWeb-Edu · ASCII | 289 | 6.17780 | 6.086 to 6.271 | 481.929 | — |
| [T03](../results/T03/evaluation.json) | TinyStories | 2048 | 2.08660 | 2.060 to 2.113 | 8.057 | 50.9% |
| [T03](../results/T03/evaluation.json) | FineWeb-Edu | 1024 | 6.48015 | 6.419 to 6.541 | 652.068 | 10.7% |
| [T03](../results/T03/evaluation.json) | FineWeb-Edu · ASCII | 289 | 6.25892 | 6.162 to 6.355 | 522.654 | — |
| [T05](../results/T05/evaluation.json) | TinyStories | 2048 | 2.05507 | 2.028 to 2.081 | 7.807 | 51.3% |
| [T05](../results/T05/evaluation.json) | FineWeb-Edu | 1024 | 6.35663 | 6.297 to 6.417 | 576.303 | 11.0% |
| [T05](../results/T05/evaluation.json) | FineWeb-Edu · ASCII | 289 | 6.13959 | 6.049 to 6.231 | 463.864 | — |
| [T07](../results/T07/evaluation.json) | TinyStories | 2048 | 2.04413 | 2.018 to 2.070 | 7.722 | 51.4% |
| [T07](../results/T07/evaluation.json) | FineWeb-Edu | 1024 | 6.34051 | 6.283 to 6.397 | 567.084 | 11.1% |
| [T07](../results/T07/evaluation.json) | FineWeb-Edu · ASCII | 289 | 6.14389 | 6.048 to 6.240 | 465.864 | — |
| [T09](../results/T09/evaluation.json) | TinyStories | 2048 | 1.82291 | 1.796 to 1.848 | 6.190 | 55.5% |
| [T09](../results/T09/evaluation.json) | FineWeb-Edu | 1024 | 6.15036 | 6.094 to 6.206 | 468.886 | 12.0% |
| [T09](../results/T09/evaluation.json) | FineWeb-Edu · ASCII | 289 | 5.97512 | 5.881 to 6.068 | 393.515 | — |
| [T43](../results/T43/evaluation.json) | TinyStories | 2048 | 1.84010 | 1.814 to 1.866 | 6.297 | 55.1% |
| [T43](../results/T43/evaluation.json) | FineWeb-Edu | 1024 | 6.16675 | 6.108 to 6.225 | 476.635 | 12.0% |
| [T43](../results/T43/evaluation.json) | FineWeb-Edu · ASCII | 289 | 5.96670 | 5.874 to 6.061 | 390.217 | — |
| [T10](../results/T10/evaluation.json) | TinyStories | 2048 | 1.87074 | 1.844 to 1.897 | 6.493 | 54.7% |
| [T10](../results/T10/evaluation.json) | FineWeb-Edu | 1024 | 6.16243 | 6.107 to 6.218 | 474.580 | 11.6% |
| [T10](../results/T10/evaluation.json) | FineWeb-Edu · ASCII | 289 | 5.96946 | 5.882 to 6.059 | 391.296 | — |
| [T11](../results/T11/evaluation.json) | TinyStories | 2048 | 1.85006 | 1.823 to 1.876 | 6.360 | 55.0% |
| [T11](../results/T11/evaluation.json) | FineWeb-Edu | 1024 | 6.17300 | 6.117 to 6.229 | 479.623 | 11.9% |
| [T11](../results/T11/evaluation.json) | FineWeb-Edu · ASCII | 289 | 5.98891 | 5.900 to 6.079 | 398.980 | — |
| [T12](../results/T12/evaluation.json) | TinyStories | 2048 | 1.83031 | 1.804 to 1.856 | 6.236 | 55.4% |
| [T12](../results/T12/evaluation.json) | FineWeb-Edu | 1024 | 6.10650 | 6.050 to 6.162 | 448.767 | 12.2% |
| [T12](../results/T12/evaluation.json) | FineWeb-Edu · ASCII | 289 | 5.92049 | 5.828 to 6.013 | 372.593 | — |
| [T08](../results/T08/evaluation.json) | TinyStories | 2048 | 1.43482 | 1.412 to 1.458 | 4.199 | 62.4% |
| [T08](../results/T08/evaluation.json) | FineWeb-Edu | 1024 | 5.77663 | 5.716 to 5.837 | 322.669 | 17.5% |
| [T08](../results/T08/evaluation.json) | FineWeb-Edu · ASCII | 289 | 5.64954 | 5.540 to 5.759 | 284.162 | — |
| [T38](../results/T38/evaluation.json) | TinyStories | 2048 | 1.42667 | 1.403 to 1.450 | 4.165 | 62.4% |
| [T38](../results/T38/evaluation.json) | FineWeb-Edu | 1024 | 5.69667 | 5.637 to 5.755 | 297.875 | 18.1% |
| [T38](../results/T38/evaluation.json) | FineWeb-Edu · ASCII | 289 | 5.54205 | 5.440 to 5.645 | 255.200 | — |
| [T02](../results/T02/evaluation.json) | TinyStories | 2048 | 1.45703 | 1.433 to 1.480 | 4.293 | 61.9% |
| [T02](../results/T02/evaluation.json) | FineWeb-Edu | 1024 | 5.84157 | 5.784 to 5.899 | 344.319 | 16.1% |
| [T02](../results/T02/evaluation.json) | FineWeb-Edu · ASCII | 289 | 5.75326 | 5.647 to 5.859 | 315.216 | — |
| [T04](../results/T04/evaluation.json) | TinyStories | 2048 | 1.44591 | 1.422 to 1.469 | 4.246 | 62.1% |
| [T04](../results/T04/evaluation.json) | FineWeb-Edu | 1024 | 5.81110 | 5.752 to 5.871 | 333.987 | 16.9% |
| [T04](../results/T04/evaluation.json) | FineWeb-Edu · ASCII | 289 | 5.66752 | 5.562 to 5.773 | 289.315 | — |
| [T06](../results/T06/evaluation.json) | TinyStories | 2048 | 1.44093 | 1.417 to 1.464 | 4.225 | 62.1% |
| [T06](../results/T06/evaluation.json) | FineWeb-Edu | 1024 | 5.76587 | 5.708 to 5.824 | 319.216 | 17.1% |
| [T06](../results/T06/evaluation.json) | FineWeb-Edu · ASCII | 289 | 5.62399 | 5.521 to 5.729 | 276.993 | — |
| [T13](../results/T13/evaluation.json) | TinyStories | 2048 | 2.04674 | 2.020 to 2.072 | 7.743 | 51.3% |
| [T13](../results/T13/evaluation.json) | FineWeb-Edu | 1024 | 6.24155 | 6.186 to 6.297 | 513.654 | 10.9% |
| [T13](../results/T13/evaluation.json) | FineWeb-Edu · ASCII | 289 | 6.06905 | 5.981 to 6.157 | 432.270 | — |
| [T39](../results/T39/evaluation.json) | TinyStories | 2048 | 2.07553 | 2.049 to 2.101 | 7.969 | 50.9% |
| [T39](../results/T39/evaluation.json) | FineWeb-Edu | 1024 | 6.30898 | 6.253 to 6.366 | 549.485 | 11.6% |
| [T39](../results/T39/evaluation.json) | FineWeb-Edu · ASCII | 289 | 6.12521 | 6.032 to 6.218 | 457.240 | — |
| [T15](../results/T15/evaluation.json) | TinyStories | 2048 | 2.07806 | 2.051 to 2.104 | 7.989 | 51.0% |
| [T15](../results/T15/evaluation.json) | FineWeb-Edu | 1024 | 6.39514 | 6.336 to 6.455 | 598.928 | 10.2% |
| [T15](../results/T15/evaluation.json) | FineWeb-Edu · ASCII | 289 | 6.19090 | 6.102 to 6.279 | 488.287 | — |
| [T17](../results/T17/evaluation.json) | TinyStories | 2048 | 2.05546 | 2.029 to 2.081 | 7.810 | 51.4% |
| [T17](../results/T17/evaluation.json) | FineWeb-Edu | 1024 | 6.28169 | 6.227 to 6.336 | 534.694 | 10.9% |
| [T17](../results/T17/evaluation.json) | FineWeb-Edu · ASCII | 289 | 6.11171 | 6.026 to 6.198 | 451.110 | — |
| [T19](../results/T19/evaluation.json) | TinyStories | 2048 | 2.03770 | 2.011 to 2.064 | 7.673 | 51.5% |
| [T19](../results/T19/evaluation.json) | FineWeb-Edu | 1024 | 6.21907 | 6.166 to 6.272 | 502.237 | 10.7% |
| [T19](../results/T19/evaluation.json) | FineWeb-Edu · ASCII | 289 | 6.04421 | 5.957 to 6.131 | 421.663 | — |
| [T21](../results/T21/evaluation.json) | TinyStories | 2048 | 1.83451 | 1.808 to 1.860 | 6.262 | 55.1% |
| [T21](../results/T21/evaluation.json) | FineWeb-Edu | 1024 | 6.11550 | 6.062 to 6.169 | 452.823 | 12.3% |
| [T21](../results/T21/evaluation.json) | FineWeb-Edu · ASCII | 289 | 5.96774 | 5.878 to 6.058 | 390.622 | — |
| [T44](../results/T44/evaluation.json) | TinyStories | 2048 | 1.84537 | 1.819 to 1.871 | 6.330 | 54.9% |
| [T44](../results/T44/evaluation.json) | FineWeb-Edu | 1024 | 6.20640 | 6.148 to 6.264 | 495.911 | 11.9% |
| [T44](../results/T44/evaluation.json) | FineWeb-Edu · ASCII | 289 | 6.00537 | 5.914 to 6.096 | 405.601 | — |
| [T22](../results/T22/evaluation.json) | TinyStories | 2048 | 1.87079 | 1.844 to 1.897 | 6.493 | 54.6% |
| [T22](../results/T22/evaluation.json) | FineWeb-Edu | 1024 | 6.12030 | 6.067 to 6.173 | 454.999 | 11.8% |
| [T22](../results/T22/evaluation.json) | FineWeb-Edu · ASCII | 289 | 5.93276 | 5.847 to 6.019 | 377.192 | — |
| [T23](../results/T23/evaluation.json) | TinyStories | 2048 | 1.85263 | 1.826 to 1.878 | 6.377 | 54.7% |
| [T23](../results/T23/evaluation.json) | FineWeb-Edu | 1024 | 6.07130 | 6.015 to 6.127 | 433.243 | 13.0% |
| [T23](../results/T23/evaluation.json) | FineWeb-Edu · ASCII | 289 | 5.90233 | 5.811 to 5.993 | 365.889 | — |
| [T24](../results/T24/evaluation.json) | TinyStories | 2048 | 1.83712 | 1.811 to 1.863 | 6.278 | 54.9% |
| [T24](../results/T24/evaluation.json) | FineWeb-Edu | 1024 | 6.10231 | 6.047 to 6.159 | 446.887 | 12.1% |
| [T24](../results/T24/evaluation.json) | FineWeb-Edu · ASCII | 289 | 5.90062 | 5.811 to 5.989 | 365.266 | — |
| [T20](../results/T20/evaluation.json) | TinyStories | 2048 | 1.42797 | 1.405 to 1.451 | 4.170 | 62.4% |
| [T20](../results/T20/evaluation.json) | FineWeb-Edu | 1024 | 5.76795 | 5.707 to 5.829 | 319.882 | 17.6% |
| [T20](../results/T20/evaluation.json) | FineWeb-Edu · ASCII | 289 | 5.63072 | 5.521 to 5.739 | 278.864 | — |
| [T40](../results/T40/evaluation.json) | TinyStories | 2048 | 1.42835 | 1.405 to 1.451 | 4.172 | 62.4% |
| [T40](../results/T40/evaluation.json) | FineWeb-Edu | 1024 | 5.70616 | 5.646 to 5.766 | 300.713 | 18.2% |
| [T40](../results/T40/evaluation.json) | FineWeb-Edu · ASCII | 289 | 5.56171 | 5.453 to 5.672 | 260.267 | — |
| [T14](../results/T14/evaluation.json) | TinyStories | 2048 | 1.45354 | 1.430 to 1.477 | 4.278 | 61.9% |
| [T14](../results/T14/evaluation.json) | FineWeb-Edu | 1024 | 5.96124 | 5.899 to 6.023 | 388.091 | 15.9% |
| [T14](../results/T14/evaluation.json) | FineWeb-Edu · ASCII | 289 | 5.78473 | 5.677 to 5.892 | 325.293 | — |
| [T16](../results/T16/evaluation.json) | TinyStories | 2048 | 1.44105 | 1.418 to 1.464 | 4.225 | 62.1% |
| [T16](../results/T16/evaluation.json) | FineWeb-Edu | 1024 | 5.85912 | 5.796 to 5.922 | 350.417 | 17.1% |
| [T16](../results/T16/evaluation.json) | FineWeb-Edu · ASCII | 289 | 5.66375 | 5.555 to 5.773 | 288.229 | — |
| [T18](../results/T18/evaluation.json) | TinyStories | 2048 | 1.43314 | 1.410 to 1.456 | 4.192 | 62.3% |
| [T18](../results/T18/evaluation.json) | FineWeb-Edu | 1024 | 5.72655 | 5.669 to 5.785 | 306.910 | 17.4% |
| [T18](../results/T18/evaluation.json) | FineWeb-Edu · ASCII | 289 | 5.59956 | 5.495 to 5.704 | 270.306 | — |
| [T25](../results/T25/evaluation.json) | TinyStories | 2048 | 2.05217 | 2.026 to 2.078 | 7.785 | 51.2% |
| [T25](../results/T25/evaluation.json) | FineWeb-Edu | 1024 | 6.32453 | 6.266 to 6.382 | 558.093 | 11.0% |
| [T25](../results/T25/evaluation.json) | FineWeb-Edu · ASCII | 289 | 6.12566 | 6.033 to 6.218 | 457.445 | — |
| [T41](../results/T41/evaluation.json) | TinyStories | 2048 | 2.04881 | 2.022 to 2.074 | 7.759 | 51.4% |
| [T41](../results/T41/evaluation.json) | FineWeb-Edu | 1024 | 6.29161 | 6.235 to 6.348 | 540.024 | 11.1% |
| [T41](../results/T41/evaluation.json) | FineWeb-Edu · ASCII | 289 | 6.11052 | 6.022 to 6.200 | 450.572 | — |
| [T27](../results/T27/evaluation.json) | TinyStories | 2048 | 2.08026 | 2.053 to 2.107 | 8.007 | 51.0% |
| [T27](../results/T27/evaluation.json) | FineWeb-Edu | 1024 | 6.44981 | 6.390 to 6.509 | 632.580 | 10.0% |
| [T27](../results/T27/evaluation.json) | FineWeb-Edu · ASCII | 289 | 6.24747 | 6.156 to 6.342 | 516.705 | — |
| [T29](../results/T29/evaluation.json) | TinyStories | 2048 | 2.05692 | 2.030 to 2.083 | 7.822 | 51.2% |
| [T29](../results/T29/evaluation.json) | FineWeb-Edu | 1024 | 6.46101 | 6.397 to 6.526 | 639.709 | 10.9% |
| [T29](../results/T29/evaluation.json) | FineWeb-Edu · ASCII | 289 | 6.23873 | 6.138 to 6.338 | 512.206 | — |
| [T31](../results/T31/evaluation.json) | TinyStories | 2048 | 2.04118 | 2.014 to 2.067 | 7.700 | 51.2% |
| [T31](../results/T31/evaluation.json) | FineWeb-Edu | 1024 | 6.37943 | 6.321 to 6.439 | 589.593 | 10.0% |
| [T31](../results/T31/evaluation.json) | FineWeb-Edu · ASCII | 289 | 6.16093 | 6.070 to 6.252 | 473.867 | — |
| [T33](../results/T33/evaluation.json) | TinyStories | 2048 | 1.83959 | 1.813 to 1.865 | 6.294 | 55.1% |
| [T33](../results/T33/evaluation.json) | FineWeb-Edu | 1024 | 6.14096 | 6.084 to 6.198 | 464.498 | 12.4% |
| [T33](../results/T33/evaluation.json) | FineWeb-Edu · ASCII | 289 | 5.94535 | 5.851 to 6.038 | 381.974 | — |
| [T45](../results/T45/evaluation.json) | TinyStories | 2048 | 1.85965 | 1.833 to 1.886 | 6.421 | 54.9% |
| [T45](../results/T45/evaluation.json) | FineWeb-Edu | 1024 | 6.25900 | 6.198 to 6.321 | 522.697 | 11.6% |
| [T45](../results/T45/evaluation.json) | FineWeb-Edu · ASCII | 289 | 6.05382 | 5.958 to 6.151 | 425.736 | — |
| [T34](../results/T34/evaluation.json) | TinyStories | 2048 | 1.87184 | 1.845 to 1.898 | 6.500 | 54.8% |
| [T34](../results/T34/evaluation.json) | FineWeb-Edu | 1024 | 6.26378 | 6.203 to 6.325 | 525.201 | 11.5% |
| [T34](../results/T34/evaluation.json) | FineWeb-Edu · ASCII | 289 | 6.03944 | 5.948 to 6.132 | 419.657 | — |
| [T35](../results/T35/evaluation.json) | TinyStories | 2048 | 1.85960 | 1.833 to 1.885 | 6.421 | 54.6% |
| [T35](../results/T35/evaluation.json) | FineWeb-Edu | 1024 | 6.19868 | 6.138 to 6.260 | 492.097 | 12.3% |
| [T35](../results/T35/evaluation.json) | FineWeb-Edu · ASCII | 289 | 5.96163 | 5.871 to 6.052 | 388.244 | — |
| [T36](../results/T36/evaluation.json) | TinyStories | 2048 | 1.82928 | 1.803 to 1.855 | 6.229 | 55.2% |
| [T36](../results/T36/evaluation.json) | FineWeb-Edu | 1024 | 6.19225 | 6.135 to 6.251 | 488.943 | 11.8% |
| [T36](../results/T36/evaluation.json) | FineWeb-Edu · ASCII | 289 | 5.99191 | 5.896 to 6.086 | 400.179 | — |
| [T32](../results/T32/evaluation.json) | TinyStories | 2048 | 1.43071 | 1.407 to 1.454 | 4.182 | 62.3% |
| [T32](../results/T32/evaluation.json) | FineWeb-Edu | 1024 | 5.80179 | 5.742 to 5.862 | 330.892 | 17.3% |
| [T32](../results/T32/evaluation.json) | FineWeb-Edu · ASCII | 289 | 5.65009 | 5.543 to 5.757 | 284.317 | — |
| [T42](../results/T42/evaluation.json) | TinyStories | 2048 | 1.43146 | 1.408 to 1.455 | 4.185 | 62.3% |
| [T42](../results/T42/evaluation.json) | FineWeb-Edu | 1024 | 5.65365 | 5.593 to 5.713 | 285.332 | 18.3% |
| [T42](../results/T42/evaluation.json) | FineWeb-Edu · ASCII | 289 | 5.51664 | 5.412 to 5.623 | 248.797 | — |
| [T26](../results/T26/evaluation.json) | TinyStories | 2048 | 1.45861 | 1.435 to 1.482 | 4.300 | 61.9% |
| [T26](../results/T26/evaluation.json) | FineWeb-Edu | 1024 | 5.91226 | 5.851 to 5.973 | 369.539 | 16.3% |
| [T26](../results/T26/evaluation.json) | FineWeb-Edu · ASCII | 289 | 5.77983 | 5.671 to 5.887 | 323.704 | — |
| [T28](../results/T28/evaluation.json) | TinyStories | 2048 | 1.44927 | 1.426 to 1.472 | 4.260 | 62.1% |
| [T28](../results/T28/evaluation.json) | FineWeb-Edu | 1024 | 5.87020 | 5.807 to 5.932 | 354.321 | 16.7% |
| [T28](../results/T28/evaluation.json) | FineWeb-Edu · ASCII | 289 | 5.71641 | 5.608 to 5.823 | 303.813 | — |
| [T30](../results/T30/evaluation.json) | TinyStories | 2048 | 1.43494 | 1.412 to 1.458 | 4.199 | 62.4% |
| [T30](../results/T30/evaluation.json) | FineWeb-Edu | 1024 | 5.86083 | 5.799 to 5.923 | 351.017 | 16.7% |
| [T30](../results/T30/evaluation.json) | FineWeb-Edu · ASCII | 289 | 5.66197 | 5.556 to 5.769 | 287.715 | — |

## Paired effects

Use standard B, mHC M, AttnRes A and hybrid J. G = B − J. S = M + A − B − J measures gain above addition. D subtracts AR gain from masked gain. The three-way contrast subtracts AR S from masked S. J−MSAR and A−MSAR favor MSAR when positive. The MSAR difference compares J−MSAR in masked and AR models. The block prefix substitutes block diffusion for masked diffusion. Missing seeds are never imputed. The primary decision applies to TinyStories D alone. Secondary comparisons are descriptive.

For each contrast average matching document differences across available seeds, then resample the documents. The sample standard deviation and range instead describe variation across observed training seeds. [Contrast definitions](../src/residual_lab/analysis.py) · [Estimates](../results/analysis.json)

### TinyStories

| Effect | Documents | 17 | 29 | 43 | Mean | SD | Seed range | 95% interval |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| masked.G | 2048 | 0.05070 | 0.03132 | 0.02809 | 0.03670 | 0.01223 | 0.02809 to 0.05070 | 0.03306 to 0.04041 |
| masked.M-J | 2048 | 0.00823 | -0.00904 | -0.01099 | -0.00393 | 0.01058 | -0.01099 to 0.00823 | -0.00708 to -0.00071 |
| masked.A-J | 2048 | 0.01917 | 0.00872 | 0.00475 | 0.01088 | 0.00745 | 0.00475 to 0.01917 | 0.00761 to 0.01415 |
| masked.S | 2048 | -0.02330 | -0.03164 | -0.03433 | -0.02976 | 0.00575 | -0.03433 to -0.02330 | -0.03437 to -0.02535 |
| masked.J-MSAR | 2048 | 0.00730 | -0.02879 | 0.00336 | -0.00604 | 0.01980 | -0.02879 to 0.00730 | -0.00987 to -0.00226 |
| masked.A-MSAR | 2048 | 0.02647 | -0.02008 | 0.00811 | 0.00484 | 0.02345 | -0.02008 to 0.02647 | 0.00117 to 0.00847 |
| ar.G | 2048 | 0.02221 | 0.02557 | 0.02790 | 0.02523 | 0.00286 | 0.02221 to 0.02790 | 0.02214 to 0.02844 |
| ar.M-J | 2048 | 0.00611 | 0.00517 | 0.00423 | 0.00517 | 0.00094 | 0.00423 to 0.00611 | 0.00230 to 0.00796 |
| ar.A-J | 2048 | 0.01109 | 0.01308 | 0.01856 | 0.01424 | 0.00387 | 0.01109 to 0.01856 | 0.01115 to 0.01735 |
| ar.S | 2048 | -0.00500 | -0.00733 | -0.00511 | -0.00581 | 0.00131 | -0.00733 to -0.00500 | -0.01005 to -0.00165 |
| ar.J-MSAR | 2048 | 0.00815 | -0.00037 | -0.00075 | 0.00234 | 0.00503 | -0.00075 to 0.00815 | -0.00095 to 0.00571 |
| ar.A-MSAR | 2048 | 0.01924 | 0.01270 | 0.01781 | 0.01658 | 0.00344 | 0.01270 to 0.01924 | 0.01320 to 0.01995 |
| block.G | 2048 | 0.04783 | 0.03628 | 0.03225 | 0.03878 | 0.00809 | 0.03225 to 0.04783 | 0.03557 to 0.04206 |
| block.M-J | 2048 | 0.00740 | 0.00261 | -0.01031 | -0.00010 | 0.00916 | -0.01031 to 0.00740 | -0.00291 to 0.00283 |
| block.A-J | 2048 | 0.02715 | 0.01812 | 0.02001 | 0.02176 | 0.00476 | 0.01812 to 0.02715 | 0.01836 to 0.02514 |
| block.S | 2048 | -0.01328 | -0.01555 | -0.02254 | -0.01712 | 0.00483 | -0.02254 to -0.01328 | -0.02158 to -0.01261 |
| block.J-MSAR | 2048 | -0.01719 | -0.01086 | -0.02006 | -0.01604 | 0.00470 | -0.02006 to -0.01086 | -0.01950 to -0.01257 |
| block.A-MSAR | 2048 | 0.00996 | 0.00726 | -0.00004 | 0.00573 | 0.00517 | -0.00004 to 0.00996 | 0.00204 to 0.00934 |
| D | 2048 | 0.02849 | 0.00575 | 0.00019 | 0.01148 | 0.01500 | 0.00019 to 0.02849 | 0.00700 to 0.01609 |
| three_way | 2048 | -0.01829 | -0.02431 | -0.02922 | -0.02394 | 0.00547 | -0.02922 to -0.01829 | -0.03037 to -0.01769 |
| msar_difference | 2048 | -0.00085 | -0.02842 | 0.00411 | -0.00839 | 0.01752 | -0.02842 to 0.00411 | -0.01339 to -0.00344 |
| block_D | 2048 | 0.02562 | 0.01071 | 0.00435 | 0.01356 | 0.01092 | 0.00435 to 0.02562 | 0.00911 to 0.01796 |
| block_three_way | 2048 | -0.00827 | -0.00822 | -0.01744 | -0.01131 | 0.00531 | -0.01744 to -0.00822 | -0.01734 to -0.00520 |
| block_msar_difference | 2048 | -0.02534 | -0.01049 | -0.01931 | -0.01838 | 0.00747 | -0.02534 to -0.01049 | -0.02319 to -0.01369 |

### FineWeb-Edu

| Effect | Documents | 17 | 29 | 43 | Mean | SD | Seed range | 95% interval |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| masked.G | 1024 | 0.20701 | 0.15359 | 0.12528 | 0.16196 | 0.04150 | 0.12528 to 0.20701 | 0.15012 to 0.17401 |
| masked.M-J | 1024 | 0.06737 | -0.02248 | 0.05491 | 0.03327 | 0.04867 | -0.02248 to 0.06737 | 0.02445 to 0.04206 |
| masked.A-J | 1024 | 0.08349 | 0.04014 | 0.13649 | 0.08671 | 0.04825 | 0.04014 to 0.13649 | 0.07611 to 0.09729 |
| masked.S | 1024 | -0.05615 | -0.13592 | 0.06611 | -0.04199 | 0.10176 | -0.13592 to 0.06611 | -0.05459 to -0.02935 |
| masked.J-MSAR | 1024 | -0.11315 | -0.06743 | 0.03291 | -0.04922 | 0.07471 | -0.11315 to 0.03291 | -0.06005 to -0.03852 |
| masked.A-MSAR | 1024 | -0.02965 | -0.02729 | 0.16940 | 0.03749 | 0.11425 | -0.02965 to 0.16940 | 0.02742 to 0.04741 |
| ar.G | 1024 | 0.06494 | 0.19329 | 0.11046 | 0.12290 | 0.06507 | 0.06494 to 0.19329 | 0.10923 to 0.13651 |
| ar.M-J | 1024 | -0.01076 | -0.04140 | 0.05904 | 0.00229 | 0.05148 | -0.04140 to 0.05904 | -0.00929 to 0.01366 |
| ar.A-J | 1024 | 0.03447 | 0.09117 | 0.06841 | 0.06469 | 0.02853 | 0.03447 to 0.09117 | 0.05186 to 0.07754 |
| ar.S | 1024 | -0.04123 | -0.14352 | 0.01699 | -0.05592 | 0.08125 | -0.14352 to 0.01699 | -0.07254 to -0.03910 |
| ar.J-MSAR | 1024 | 0.07995 | 0.06179 | 0.14814 | 0.09663 | 0.04553 | 0.06179 to 0.14814 | 0.08265 to 0.11064 |
| ar.A-MSAR | 1024 | 0.11443 | 0.15297 | 0.21655 | 0.16131 | 0.05157 | 0.11443 to 0.21655 | 0.14569 to 0.17686 |
| block.G | 1024 | 0.01207 | 0.00479 | 0.12282 | 0.04656 | 0.06614 | 0.00479 to 0.12282 | 0.03605 to 0.05711 |
| block.M-J | 1024 | -0.04386 | -0.01320 | 0.05129 | -0.00192 | 0.04856 | -0.04386 to 0.05129 | -0.01119 to 0.00704 |
| block.A-J | 1024 | 0.02264 | -0.04420 | 0.05772 | 0.01205 | 0.05178 | -0.04420 to 0.05772 | 0.00123 to 0.02302 |
| block.S | 1024 | -0.03329 | -0.06219 | -0.01381 | -0.03643 | 0.02434 | -0.06219 to -0.01381 | -0.05074 to -0.02239 |
| block.J-MSAR | 1024 | -0.01639 | -0.09090 | -0.11804 | -0.07511 | 0.05263 | -0.11804 to -0.01639 | -0.08745 to -0.06301 |
| block.A-MSAR | 1024 | 0.00625 | -0.13510 | -0.06032 | -0.06306 | 0.07071 | -0.13510 to 0.00625 | -0.07419 to -0.05203 |
| D | 1024 | 0.14207 | -0.03970 | 0.01482 | 0.03906 | 0.09328 | -0.03970 to 0.14207 | 0.02124 to 0.05744 |
| three_way | 1024 | -0.01492 | 0.00759 | 0.04912 | 0.01393 | 0.03249 | -0.01492 to 0.04912 | -0.00651 to 0.03430 |
| msar_difference | 1024 | -0.19310 | -0.12923 | -0.11523 | -0.14585 | 0.04151 | -0.19310 to -0.11523 | -0.16277 to -0.12856 |
| block_D | 1024 | -0.05287 | -0.18850 | 0.01236 | -0.07634 | 0.10246 | -0.18850 to 0.01236 | -0.09306 to -0.05911 |
| block_three_way | 1024 | 0.00794 | 0.08132 | -0.03080 | 0.01949 | 0.05695 | -0.03080 to 0.08132 | -0.00315 to 0.04148 |
| block_msar_difference | 1024 | -0.09634 | -0.15269 | -0.26619 | -0.17174 | 0.08651 | -0.26619 to -0.09634 | -0.19067 to -0.15287 |

### FineWeb-Edu · ASCII

| Effect | Documents | 17 | 29 | 43 | Mean | SD | Seed range | 95% interval |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| masked.G | 289 | 0.14999 | 0.12185 | 0.12181 | 0.13122 | 0.01626 | 0.12181 to 0.14999 | 0.11239 to 0.15024 |
| masked.M-J | 289 | 0.03497 | -0.02484 | 0.03527 | 0.01513 | 0.03462 | -0.02484 to 0.03527 | -0.00041 to 0.03074 |
| masked.A-J | 289 | 0.03067 | 0.04266 | 0.11307 | 0.06213 | 0.04452 | 0.03067 to 0.11307 | 0.04479 to 0.07940 |
| masked.S | 289 | -0.08436 | -0.10403 | 0.02653 | -0.05396 | 0.07039 | -0.10403 to 0.02653 | -0.07774 to -0.03035 |
| masked.J-MSAR | 289 | -0.06887 | -0.05616 | 0.01514 | -0.03663 | 0.04528 | -0.06887 to 0.01514 | -0.05561 to -0.01742 |
| masked.A-MSAR | 289 | -0.03820 | -0.01350 | 0.12821 | 0.02550 | 0.08980 | -0.03820 to 0.12821 | 0.00674 to 0.04361 |
| ar.G | 289 | 0.10371 | 0.15400 | 0.12974 | 0.12915 | 0.02515 | 0.10371 to 0.15400 | 0.10394 to 0.15446 |
| ar.M-J | 289 | -0.02555 | -0.03117 | 0.01188 | -0.01495 | 0.02340 | -0.03117 to 0.01188 | -0.03462 to 0.00481 |
| ar.A-J | 289 | 0.01797 | 0.03303 | 0.06632 | 0.03911 | 0.02474 | 0.01797 to 0.06632 | 0.01716 to 0.06173 |
| ar.S | 289 | -0.11129 | -0.15214 | -0.05154 | -0.10499 | 0.05060 | -0.15214 to -0.05154 | -0.13557 to -0.07409 |
| ar.J-MSAR | 289 | 0.10750 | 0.06902 | 0.13345 | 0.10332 | 0.03242 | 0.06902 to 0.13345 | 0.07761 to 0.12939 |
| ar.A-MSAR | 289 | 0.12547 | 0.10205 | 0.19978 | 0.14243 | 0.05103 | 0.10205 to 0.19978 | 0.11588 to 0.16889 |
| block.G | 289 | -0.00566 | -0.03499 | 0.09409 | 0.01781 | 0.06766 | -0.03499 to 0.09409 | -0.00124 to 0.03594 |
| block.M-J | 289 | -0.05463 | -0.06712 | 0.04656 | -0.02506 | 0.06234 | -0.06712 to 0.04656 | -0.04027 to -0.01011 |
| block.A-J | 289 | 0.01379 | -0.06541 | 0.01628 | -0.01178 | 0.04646 | -0.06541 to 0.01628 | -0.03071 to 0.00655 |
| block.S | 289 | -0.03519 | -0.09754 | -0.03125 | -0.05466 | 0.03719 | -0.09754 to -0.03125 | -0.08085 to -0.02883 |
| block.J-MSAR | 289 | 0.00842 | -0.03763 | -0.10847 | -0.04589 | 0.05888 | -0.10847 to 0.00842 | -0.06451 to -0.02703 |
| block.A-MSAR | 289 | 0.02221 | -0.10304 | -0.09219 | -0.05767 | 0.06939 | -0.10304 to 0.02221 | -0.07705 to -0.03829 |
| D | 289 | 0.04628 | -0.03215 | -0.00793 | 0.00207 | 0.04016 | -0.03215 to 0.04628 | -0.02873 to 0.03267 |
| three_way | 289 | 0.02694 | 0.04811 | 0.07806 | 0.05104 | 0.02569 | 0.02694 to 0.07806 | 0.01165 to 0.09014 |
| msar_difference | 289 | -0.17637 | -0.12518 | -0.11831 | -0.13995 | 0.03172 | -0.17637 to -0.11831 | -0.17011 to -0.10924 |
| block_D | 289 | -0.10937 | -0.18899 | -0.03566 | -0.11134 | 0.07668 | -0.18899 to -0.03566 | -0.14272 to -0.07998 |
| block_three_way | 289 | 0.07611 | 0.05460 | 0.02029 | 0.05033 | 0.02815 | 0.02029 to 0.07611 | 0.00862 to 0.09212 |
| block_msar_difference | 289 | -0.09908 | -0.10665 | -0.24192 | -0.14922 | 0.08038 | -0.24192 to -0.09908 | -0.18131 to -0.11759 |

## Reasoning controls

Recall asks for one stated fact. Deduction asks about two linked facts. The combined deduction score remains the registered measure. The additional deduction_location and deduction_container subsets separate prompts mentioning only the correct candidate from prompts mentioning both. See the [shortcut analysis](reviews/06-reasoning-cues.md). Individual accuracy counts correct prompts. Pair accuracy requires strict wins on both versions. Removed uses identical context for opposite labels. The independent fair coin has expected individual accuracy of one half and expected pair accuracy of one quarter. The coin rows show realized draws shared across checkpoints. The synthetic templates limit generalization.

| Run | Task | Condition | Pairs | Individual | 95% interval | Both | 95% interval |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [T01](../results/T01/evaluation.json) | recall | intact | 256 | 77.3% | 74.2% to 80.5% | 54.7% | 48.4% to 60.9% |
| [T01](../results/T01/evaluation.json) | recall | removed | 256 | 50.0% | 50.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T01](../results/T01/evaluation.json) | recall | coin | 256 | 50.6% | 46.1% to 55.1% | 26.6% | 21.1% to 32.0% |
| [T01](../results/T01/evaluation.json) | deduction | intact | 256 | 66.4% | 63.1% to 69.7% | 36.7% | 30.9% to 42.6% |
| [T01](../results/T01/evaluation.json) | deduction_location | intact | 128 | 85.2% | 81.2% to 89.1% | 70.3% | 62.5% to 78.1% |
| [T01](../results/T01/evaluation.json) | deduction_container | intact | 128 | 47.7% | 44.9% to 50.4% | 3.1% | 0.8% to 6.2% |
| [T01](../results/T01/evaluation.json) | deduction | removed | 256 | 49.8% | 49.4% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T01](../results/T01/evaluation.json) | deduction_location | removed | 128 | 50.0% | 50.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T01](../results/T01/evaluation.json) | deduction_container | removed | 128 | 49.6% | 48.8% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T01](../results/T01/evaluation.json) | deduction | coin | 256 | 49.0% | 44.9% to 53.1% | 21.1% | 16.4% to 26.2% |
| [T01](../results/T01/evaluation.json) | deduction_location | coin | 128 | 48.0% | 42.6% to 53.5% | 18.8% | 12.5% to 25.8% |
| [T01](../results/T01/evaluation.json) | deduction_container | coin | 128 | 50.0% | 44.1% to 55.9% | 23.4% | 16.4% to 31.2% |
| [T37](../results/T37/evaluation.json) | recall | intact | 256 | 85.5% | 82.8% to 88.3% | 71.1% | 65.6% to 76.6% |
| [T37](../results/T37/evaluation.json) | recall | removed | 256 | 50.0% | 50.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T37](../results/T37/evaluation.json) | recall | coin | 256 | 50.6% | 46.1% to 55.1% | 26.6% | 21.1% to 32.0% |
| [T37](../results/T37/evaluation.json) | deduction | intact | 256 | 70.9% | 67.8% to 74.0% | 43.4% | 37.5% to 49.6% |
| [T37](../results/T37/evaluation.json) | deduction_location | intact | 128 | 91.8% | 88.7% to 94.9% | 83.6% | 77.3% to 89.8% |
| [T37](../results/T37/evaluation.json) | deduction_container | intact | 128 | 50.0% | 47.7% to 52.0% | 3.1% | 0.8% to 6.2% |
| [T37](../results/T37/evaluation.json) | deduction | removed | 256 | 49.4% | 48.6% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T37](../results/T37/evaluation.json) | deduction_location | removed | 128 | 49.2% | 48.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T37](../results/T37/evaluation.json) | deduction_container | removed | 128 | 49.6% | 48.8% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T37](../results/T37/evaluation.json) | deduction | coin | 256 | 49.0% | 44.9% to 53.1% | 21.1% | 16.4% to 26.2% |
| [T37](../results/T37/evaluation.json) | deduction_location | coin | 128 | 48.0% | 42.6% to 53.5% | 18.8% | 12.5% to 25.8% |
| [T37](../results/T37/evaluation.json) | deduction_container | coin | 128 | 50.0% | 44.1% to 55.9% | 23.4% | 16.4% to 31.2% |
| [T03](../results/T03/evaluation.json) | recall | intact | 256 | 78.7% | 75.8% to 81.6% | 57.4% | 51.6% to 63.3% |
| [T03](../results/T03/evaluation.json) | recall | removed | 256 | 49.8% | 49.4% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T03](../results/T03/evaluation.json) | recall | coin | 256 | 50.6% | 46.1% to 55.1% | 26.6% | 21.1% to 32.0% |
| [T03](../results/T03/evaluation.json) | deduction | intact | 256 | 67.0% | 64.1% to 69.9% | 34.4% | 28.5% to 40.2% |
| [T03](../results/T03/evaluation.json) | deduction_location | intact | 128 | 83.6% | 79.7% to 87.5% | 67.2% | 59.4% to 75.0% |
| [T03](../results/T03/evaluation.json) | deduction_container | intact | 128 | 50.4% | 49.2% to 52.0% | 1.6% | 0.0% to 3.9% |
| [T03](../results/T03/evaluation.json) | deduction | removed | 256 | 49.8% | 49.4% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T03](../results/T03/evaluation.json) | deduction_location | removed | 128 | 50.0% | 50.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T03](../results/T03/evaluation.json) | deduction_container | removed | 128 | 49.6% | 48.8% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T03](../results/T03/evaluation.json) | deduction | coin | 256 | 49.0% | 44.9% to 53.1% | 21.1% | 16.4% to 26.2% |
| [T03](../results/T03/evaluation.json) | deduction_location | coin | 128 | 48.0% | 42.6% to 53.5% | 18.8% | 12.5% to 25.8% |
| [T03](../results/T03/evaluation.json) | deduction_container | coin | 128 | 50.0% | 44.1% to 55.9% | 23.4% | 16.4% to 31.2% |
| [T05](../results/T05/evaluation.json) | recall | intact | 256 | 77.7% | 74.6% to 80.9% | 55.5% | 49.2% to 61.7% |
| [T05](../results/T05/evaluation.json) | recall | removed | 256 | 49.8% | 49.4% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T05](../results/T05/evaluation.json) | recall | coin | 256 | 50.6% | 46.1% to 55.1% | 26.6% | 21.1% to 32.0% |
| [T05](../results/T05/evaluation.json) | deduction | intact | 256 | 66.2% | 63.3% to 69.1% | 33.6% | 27.7% to 39.5% |
| [T05](../results/T05/evaluation.json) | deduction_location | intact | 128 | 82.4% | 78.1% to 86.3% | 64.8% | 56.2% to 72.7% |
| [T05](../results/T05/evaluation.json) | deduction_container | intact | 128 | 50.0% | 48.0% to 52.0% | 2.3% | 0.0% to 5.5% |
| [T05](../results/T05/evaluation.json) | deduction | removed | 256 | 50.0% | 50.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T05](../results/T05/evaluation.json) | deduction_location | removed | 128 | 50.0% | 50.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T05](../results/T05/evaluation.json) | deduction_container | removed | 128 | 50.0% | 50.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T05](../results/T05/evaluation.json) | deduction | coin | 256 | 49.0% | 44.9% to 53.1% | 21.1% | 16.4% to 26.2% |
| [T05](../results/T05/evaluation.json) | deduction_location | coin | 128 | 48.0% | 42.6% to 53.5% | 18.8% | 12.5% to 25.8% |
| [T05](../results/T05/evaluation.json) | deduction_container | coin | 128 | 50.0% | 44.1% to 55.9% | 23.4% | 16.4% to 31.2% |
| [T07](../results/T07/evaluation.json) | recall | intact | 256 | 79.9% | 76.8% to 82.8% | 59.8% | 53.5% to 65.6% |
| [T07](../results/T07/evaluation.json) | recall | removed | 256 | 50.0% | 50.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T07](../results/T07/evaluation.json) | recall | coin | 256 | 50.6% | 46.1% to 55.1% | 26.6% | 21.1% to 32.0% |
| [T07](../results/T07/evaluation.json) | deduction | intact | 256 | 69.3% | 66.4% to 72.5% | 39.1% | 33.2% to 44.9% |
| [T07](../results/T07/evaluation.json) | deduction_location | intact | 128 | 87.9% | 84.0% to 91.4% | 75.8% | 68.0% to 82.8% |
| [T07](../results/T07/evaluation.json) | deduction_container | intact | 128 | 50.8% | 49.2% to 52.3% | 2.3% | 0.0% to 5.5% |
| [T07](../results/T07/evaluation.json) | deduction | removed | 256 | 49.8% | 49.4% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T07](../results/T07/evaluation.json) | deduction_location | removed | 128 | 50.0% | 50.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T07](../results/T07/evaluation.json) | deduction_container | removed | 128 | 49.6% | 48.8% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T07](../results/T07/evaluation.json) | deduction | coin | 256 | 49.0% | 44.9% to 53.1% | 21.1% | 16.4% to 26.2% |
| [T07](../results/T07/evaluation.json) | deduction_location | coin | 128 | 48.0% | 42.6% to 53.5% | 18.8% | 12.5% to 25.8% |
| [T07](../results/T07/evaluation.json) | deduction_container | coin | 128 | 50.0% | 44.1% to 55.9% | 23.4% | 16.4% to 31.2% |
| [T09](../results/T09/evaluation.json) | recall | intact | 256 | 78.7% | 75.6% to 81.6% | 57.4% | 51.2% to 63.3% |
| [T09](../results/T09/evaluation.json) | recall | removed | 256 | 49.8% | 49.4% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T09](../results/T09/evaluation.json) | recall | coin | 256 | 50.6% | 46.1% to 55.1% | 26.6% | 21.1% to 32.0% |
| [T09](../results/T09/evaluation.json) | deduction | intact | 256 | 69.9% | 66.8% to 73.0% | 41.0% | 35.2% to 47.3% |
| [T09](../results/T09/evaluation.json) | deduction_location | intact | 128 | 89.1% | 85.2% to 92.6% | 78.1% | 70.3% to 85.2% |
| [T09](../results/T09/evaluation.json) | deduction_container | intact | 128 | 50.8% | 48.8% to 53.1% | 3.9% | 0.8% to 7.8% |
| [T09](../results/T09/evaluation.json) | deduction | removed | 256 | 50.0% | 50.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T09](../results/T09/evaluation.json) | deduction_location | removed | 128 | 50.0% | 50.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T09](../results/T09/evaluation.json) | deduction_container | removed | 128 | 50.0% | 50.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T09](../results/T09/evaluation.json) | deduction | coin | 256 | 49.0% | 44.9% to 53.1% | 21.1% | 16.4% to 26.2% |
| [T09](../results/T09/evaluation.json) | deduction_location | coin | 128 | 48.0% | 42.6% to 53.5% | 18.8% | 12.5% to 25.8% |
| [T09](../results/T09/evaluation.json) | deduction_container | coin | 128 | 50.0% | 44.1% to 55.9% | 23.4% | 16.4% to 31.2% |
| [T43](../results/T43/evaluation.json) | recall | intact | 256 | 84.2% | 81.2% to 86.9% | 68.4% | 62.5% to 73.8% |
| [T43](../results/T43/evaluation.json) | recall | removed | 256 | 49.4% | 48.6% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T43](../results/T43/evaluation.json) | recall | coin | 256 | 50.6% | 46.1% to 55.1% | 26.6% | 21.1% to 32.0% |
| [T43](../results/T43/evaluation.json) | deduction | intact | 256 | 66.2% | 62.9% to 69.5% | 36.3% | 30.5% to 42.2% |
| [T43](../results/T43/evaluation.json) | deduction_location | intact | 128 | 84.0% | 79.7% to 87.9% | 68.0% | 59.4% to 75.8% |
| [T43](../results/T43/evaluation.json) | deduction_container | intact | 128 | 48.4% | 45.3% to 51.6% | 4.7% | 1.6% to 8.6% |
| [T43](../results/T43/evaluation.json) | deduction | removed | 256 | 50.0% | 50.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T43](../results/T43/evaluation.json) | deduction_location | removed | 128 | 50.0% | 50.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T43](../results/T43/evaluation.json) | deduction_container | removed | 128 | 50.0% | 50.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T43](../results/T43/evaluation.json) | deduction | coin | 256 | 49.0% | 44.9% to 53.1% | 21.1% | 16.4% to 26.2% |
| [T43](../results/T43/evaluation.json) | deduction_location | coin | 128 | 48.0% | 42.6% to 53.5% | 18.8% | 12.5% to 25.8% |
| [T43](../results/T43/evaluation.json) | deduction_container | coin | 128 | 50.0% | 44.1% to 55.9% | 23.4% | 16.4% to 31.2% |
| [T10](../results/T10/evaluation.json) | recall | intact | 256 | 77.5% | 74.4% to 80.5% | 55.1% | 48.8% to 60.9% |
| [T10](../results/T10/evaluation.json) | recall | removed | 256 | 49.8% | 49.4% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T10](../results/T10/evaluation.json) | recall | coin | 256 | 50.6% | 46.1% to 55.1% | 26.6% | 21.1% to 32.0% |
| [T10](../results/T10/evaluation.json) | deduction | intact | 256 | 63.7% | 60.5% to 66.8% | 30.1% | 24.6% to 35.9% |
| [T10](../results/T10/evaluation.json) | deduction_location | intact | 128 | 78.9% | 74.6% to 83.2% | 57.8% | 49.2% to 66.4% |
| [T10](../results/T10/evaluation.json) | deduction_container | intact | 128 | 48.4% | 46.1% to 50.8% | 2.3% | 0.0% to 5.5% |
| [T10](../results/T10/evaluation.json) | deduction | removed | 256 | 50.0% | 50.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T10](../results/T10/evaluation.json) | deduction_location | removed | 128 | 50.0% | 50.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T10](../results/T10/evaluation.json) | deduction_container | removed | 128 | 50.0% | 50.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T10](../results/T10/evaluation.json) | deduction | coin | 256 | 49.0% | 44.9% to 53.1% | 21.1% | 16.4% to 26.2% |
| [T10](../results/T10/evaluation.json) | deduction_location | coin | 128 | 48.0% | 42.6% to 53.5% | 18.8% | 12.5% to 25.8% |
| [T10](../results/T10/evaluation.json) | deduction_container | coin | 128 | 50.0% | 44.1% to 55.9% | 23.4% | 16.4% to 31.2% |
| [T11](../results/T11/evaluation.json) | recall | intact | 256 | 77.1% | 74.0% to 80.3% | 54.3% | 48.0% to 60.5% |
| [T11](../results/T11/evaluation.json) | recall | removed | 256 | 50.0% | 50.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T11](../results/T11/evaluation.json) | recall | coin | 256 | 50.6% | 46.1% to 55.1% | 26.6% | 21.1% to 32.0% |
| [T11](../results/T11/evaluation.json) | deduction | intact | 256 | 67.2% | 64.3% to 70.3% | 35.5% | 29.7% to 41.4% |
| [T11](../results/T11/evaluation.json) | deduction_location | intact | 128 | 84.4% | 80.1% to 88.3% | 68.8% | 60.2% to 76.6% |
| [T11](../results/T11/evaluation.json) | deduction_container | intact | 128 | 50.0% | 48.0% to 52.0% | 2.3% | 0.0% to 5.5% |
| [T11](../results/T11/evaluation.json) | deduction | removed | 256 | 50.0% | 50.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T11](../results/T11/evaluation.json) | deduction_location | removed | 128 | 50.0% | 50.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T11](../results/T11/evaluation.json) | deduction_container | removed | 128 | 50.0% | 50.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T11](../results/T11/evaluation.json) | deduction | coin | 256 | 49.0% | 44.9% to 53.1% | 21.1% | 16.4% to 26.2% |
| [T11](../results/T11/evaluation.json) | deduction_location | coin | 128 | 48.0% | 42.6% to 53.5% | 18.8% | 12.5% to 25.8% |
| [T11](../results/T11/evaluation.json) | deduction_container | coin | 128 | 50.0% | 44.1% to 55.9% | 23.4% | 16.4% to 31.2% |
| [T12](../results/T12/evaluation.json) | recall | intact | 256 | 86.3% | 83.6% to 89.1% | 72.7% | 67.2% to 78.1% |
| [T12](../results/T12/evaluation.json) | recall | removed | 256 | 49.8% | 49.4% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T12](../results/T12/evaluation.json) | recall | coin | 256 | 50.6% | 46.1% to 55.1% | 26.6% | 21.1% to 32.0% |
| [T12](../results/T12/evaluation.json) | deduction | intact | 256 | 67.6% | 64.5% to 70.7% | 37.1% | 31.2% to 43.0% |
| [T12](../results/T12/evaluation.json) | deduction_location | intact | 128 | 84.8% | 80.9% to 88.7% | 69.5% | 61.7% to 77.3% |
| [T12](../results/T12/evaluation.json) | deduction_container | intact | 128 | 50.4% | 48.0% to 53.1% | 4.7% | 1.6% to 8.6% |
| [T12](../results/T12/evaluation.json) | deduction | removed | 256 | 49.8% | 49.4% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T12](../results/T12/evaluation.json) | deduction_location | removed | 128 | 50.0% | 50.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T12](../results/T12/evaluation.json) | deduction_container | removed | 128 | 49.6% | 48.8% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T12](../results/T12/evaluation.json) | deduction | coin | 256 | 49.0% | 44.9% to 53.1% | 21.1% | 16.4% to 26.2% |
| [T12](../results/T12/evaluation.json) | deduction_location | coin | 128 | 48.0% | 42.6% to 53.5% | 18.8% | 12.5% to 25.8% |
| [T12](../results/T12/evaluation.json) | deduction_container | coin | 128 | 50.0% | 44.1% to 55.9% | 23.4% | 16.4% to 31.2% |
| [T08](../results/T08/evaluation.json) | recall | intact | 256 | 80.3% | 77.3% to 83.2% | 60.5% | 54.7% to 66.4% |
| [T08](../results/T08/evaluation.json) | recall | removed | 256 | 49.8% | 49.4% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T08](../results/T08/evaluation.json) | recall | coin | 256 | 50.6% | 46.1% to 55.1% | 26.6% | 21.1% to 32.0% |
| [T08](../results/T08/evaluation.json) | deduction | intact | 256 | 69.1% | 65.8% to 72.5% | 41.4% | 35.5% to 47.7% |
| [T08](../results/T08/evaluation.json) | deduction_location | intact | 128 | 89.1% | 85.5% to 92.6% | 78.1% | 71.1% to 85.2% |
| [T08](../results/T08/evaluation.json) | deduction_container | intact | 128 | 49.2% | 46.5% to 52.0% | 4.7% | 1.6% to 8.6% |
| [T08](../results/T08/evaluation.json) | deduction | removed | 256 | 50.0% | 50.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T08](../results/T08/evaluation.json) | deduction_location | removed | 128 | 50.0% | 50.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T08](../results/T08/evaluation.json) | deduction_container | removed | 128 | 50.0% | 50.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T08](../results/T08/evaluation.json) | deduction | coin | 256 | 49.0% | 44.9% to 53.1% | 21.1% | 16.4% to 26.2% |
| [T08](../results/T08/evaluation.json) | deduction_location | coin | 128 | 48.0% | 42.6% to 53.5% | 18.8% | 12.5% to 25.8% |
| [T08](../results/T08/evaluation.json) | deduction_container | coin | 128 | 50.0% | 44.1% to 55.9% | 23.4% | 16.4% to 31.2% |
| [T38](../results/T38/evaluation.json) | recall | intact | 256 | 86.1% | 83.4% to 88.9% | 72.3% | 66.8% to 77.7% |
| [T38](../results/T38/evaluation.json) | recall | removed | 256 | 50.0% | 50.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T38](../results/T38/evaluation.json) | recall | coin | 256 | 50.6% | 46.1% to 55.1% | 26.6% | 21.1% to 32.0% |
| [T38](../results/T38/evaluation.json) | deduction | intact | 256 | 65.6% | 62.3% to 68.9% | 34.8% | 28.9% to 40.6% |
| [T38](../results/T38/evaluation.json) | deduction_location | intact | 128 | 83.2% | 79.3% to 87.1% | 66.4% | 58.6% to 74.2% |
| [T38](../results/T38/evaluation.json) | deduction_container | intact | 128 | 48.0% | 45.3% to 50.8% | 3.1% | 0.8% to 6.2% |
| [T38](../results/T38/evaluation.json) | deduction | removed | 256 | 49.8% | 49.4% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T38](../results/T38/evaluation.json) | deduction_location | removed | 128 | 50.0% | 50.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T38](../results/T38/evaluation.json) | deduction_container | removed | 128 | 49.6% | 48.8% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T38](../results/T38/evaluation.json) | deduction | coin | 256 | 49.0% | 44.9% to 53.1% | 21.1% | 16.4% to 26.2% |
| [T38](../results/T38/evaluation.json) | deduction_location | coin | 128 | 48.0% | 42.6% to 53.5% | 18.8% | 12.5% to 25.8% |
| [T38](../results/T38/evaluation.json) | deduction_container | coin | 128 | 50.0% | 44.1% to 55.9% | 23.4% | 16.4% to 31.2% |
| [T02](../results/T02/evaluation.json) | recall | intact | 256 | 86.1% | 83.4% to 88.7% | 72.3% | 66.8% to 77.3% |
| [T02](../results/T02/evaluation.json) | recall | removed | 256 | 50.0% | 50.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T02](../results/T02/evaluation.json) | recall | coin | 256 | 50.6% | 46.1% to 55.1% | 26.6% | 21.1% to 32.0% |
| [T02](../results/T02/evaluation.json) | deduction | intact | 256 | 69.7% | 66.2% to 73.2% | 43.0% | 37.1% to 49.2% |
| [T02](../results/T02/evaluation.json) | deduction_location | intact | 128 | 91.4% | 88.3% to 94.5% | 82.8% | 76.6% to 89.1% |
| [T02](../results/T02/evaluation.json) | deduction_container | intact | 128 | 48.0% | 45.3% to 50.8% | 3.1% | 0.8% to 6.2% |
| [T02](../results/T02/evaluation.json) | deduction | removed | 256 | 49.6% | 49.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T02](../results/T02/evaluation.json) | deduction_location | removed | 128 | 49.6% | 48.8% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T02](../results/T02/evaluation.json) | deduction_container | removed | 128 | 49.6% | 48.8% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T02](../results/T02/evaluation.json) | deduction | coin | 256 | 49.0% | 44.9% to 53.1% | 21.1% | 16.4% to 26.2% |
| [T02](../results/T02/evaluation.json) | deduction_location | coin | 128 | 48.0% | 42.6% to 53.5% | 18.8% | 12.5% to 25.8% |
| [T02](../results/T02/evaluation.json) | deduction_container | coin | 128 | 50.0% | 44.1% to 55.9% | 23.4% | 16.4% to 31.2% |
| [T04](../results/T04/evaluation.json) | recall | intact | 256 | 83.4% | 80.5% to 86.3% | 66.8% | 60.9% to 72.7% |
| [T04](../results/T04/evaluation.json) | recall | removed | 256 | 49.6% | 49.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T04](../results/T04/evaluation.json) | recall | coin | 256 | 50.6% | 46.1% to 55.1% | 26.6% | 21.1% to 32.0% |
| [T04](../results/T04/evaluation.json) | deduction | intact | 256 | 68.0% | 64.6% to 71.3% | 39.1% | 33.2% to 44.9% |
| [T04](../results/T04/evaluation.json) | deduction_location | intact | 128 | 86.3% | 82.4% to 90.2% | 72.7% | 64.8% to 80.5% |
| [T04](../results/T04/evaluation.json) | deduction_container | intact | 128 | 49.6% | 46.9% to 52.7% | 5.5% | 1.6% to 9.4% |
| [T04](../results/T04/evaluation.json) | deduction | removed | 256 | 49.6% | 49.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T04](../results/T04/evaluation.json) | deduction_location | removed | 128 | 50.0% | 50.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T04](../results/T04/evaluation.json) | deduction_container | removed | 128 | 49.2% | 48.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T04](../results/T04/evaluation.json) | deduction | coin | 256 | 49.0% | 44.9% to 53.1% | 21.1% | 16.4% to 26.2% |
| [T04](../results/T04/evaluation.json) | deduction_location | coin | 128 | 48.0% | 42.6% to 53.5% | 18.8% | 12.5% to 25.8% |
| [T04](../results/T04/evaluation.json) | deduction_container | coin | 128 | 50.0% | 44.1% to 55.9% | 23.4% | 16.4% to 31.2% |
| [T06](../results/T06/evaluation.json) | recall | intact | 256 | 87.7% | 85.0% to 90.2% | 75.4% | 69.9% to 80.5% |
| [T06](../results/T06/evaluation.json) | recall | removed | 256 | 50.0% | 50.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T06](../results/T06/evaluation.json) | recall | coin | 256 | 50.6% | 46.1% to 55.1% | 26.6% | 21.1% to 32.0% |
| [T06](../results/T06/evaluation.json) | deduction | intact | 256 | 71.1% | 67.8% to 74.4% | 44.1% | 38.3% to 50.4% |
| [T06](../results/T06/evaluation.json) | deduction_location | intact | 128 | 92.2% | 89.1% to 94.9% | 84.4% | 78.1% to 89.8% |
| [T06](../results/T06/evaluation.json) | deduction_container | intact | 128 | 50.0% | 47.7% to 52.3% | 3.9% | 0.8% to 7.8% |
| [T06](../results/T06/evaluation.json) | deduction | removed | 256 | 50.0% | 50.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T06](../results/T06/evaluation.json) | deduction_location | removed | 128 | 50.0% | 50.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T06](../results/T06/evaluation.json) | deduction_container | removed | 128 | 50.0% | 50.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T06](../results/T06/evaluation.json) | deduction | coin | 256 | 49.0% | 44.9% to 53.1% | 21.1% | 16.4% to 26.2% |
| [T06](../results/T06/evaluation.json) | deduction_location | coin | 128 | 48.0% | 42.6% to 53.5% | 18.8% | 12.5% to 25.8% |
| [T06](../results/T06/evaluation.json) | deduction_container | coin | 128 | 50.0% | 44.1% to 55.9% | 23.4% | 16.4% to 31.2% |
| [T13](../results/T13/evaluation.json) | recall | intact | 256 | 86.1% | 83.4% to 88.9% | 72.3% | 66.8% to 77.7% |
| [T13](../results/T13/evaluation.json) | recall | removed | 256 | 50.0% | 50.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T13](../results/T13/evaluation.json) | recall | coin | 256 | 50.6% | 46.1% to 55.1% | 26.6% | 21.1% to 32.0% |
| [T13](../results/T13/evaluation.json) | deduction | intact | 256 | 70.1% | 66.6% to 73.6% | 44.1% | 38.3% to 50.4% |
| [T13](../results/T13/evaluation.json) | deduction_location | intact | 128 | 90.2% | 86.7% to 93.8% | 80.5% | 73.4% to 87.5% |
| [T13](../results/T13/evaluation.json) | deduction_container | intact | 128 | 50.0% | 46.5% to 53.5% | 7.8% | 3.9% to 12.5% |
| [T13](../results/T13/evaluation.json) | deduction | removed | 256 | 49.6% | 49.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T13](../results/T13/evaluation.json) | deduction_location | removed | 128 | 49.6% | 48.8% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T13](../results/T13/evaluation.json) | deduction_container | removed | 128 | 49.6% | 48.8% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T13](../results/T13/evaluation.json) | deduction | coin | 256 | 49.0% | 44.9% to 53.1% | 21.1% | 16.4% to 26.2% |
| [T13](../results/T13/evaluation.json) | deduction_location | coin | 128 | 48.0% | 42.6% to 53.5% | 18.8% | 12.5% to 25.8% |
| [T13](../results/T13/evaluation.json) | deduction_container | coin | 128 | 50.0% | 44.1% to 55.9% | 23.4% | 16.4% to 31.2% |
| [T39](../results/T39/evaluation.json) | recall | intact | 256 | 85.5% | 82.8% to 88.3% | 71.1% | 65.6% to 76.6% |
| [T39](../results/T39/evaluation.json) | recall | removed | 256 | 50.0% | 50.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T39](../results/T39/evaluation.json) | recall | coin | 256 | 50.6% | 46.1% to 55.1% | 26.6% | 21.1% to 32.0% |
| [T39](../results/T39/evaluation.json) | deduction | intact | 256 | 68.0% | 64.6% to 71.3% | 39.1% | 33.2% to 45.3% |
| [T39](../results/T39/evaluation.json) | deduction_location | intact | 128 | 87.5% | 83.6% to 91.0% | 75.0% | 67.2% to 82.0% |
| [T39](../results/T39/evaluation.json) | deduction_container | intact | 128 | 48.4% | 45.7% to 51.2% | 3.1% | 0.8% to 6.2% |
| [T39](../results/T39/evaluation.json) | deduction | removed | 256 | 49.8% | 49.4% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T39](../results/T39/evaluation.json) | deduction_location | removed | 128 | 49.6% | 48.8% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T39](../results/T39/evaluation.json) | deduction_container | removed | 128 | 50.0% | 50.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T39](../results/T39/evaluation.json) | deduction | coin | 256 | 49.0% | 44.9% to 53.1% | 21.1% | 16.4% to 26.2% |
| [T39](../results/T39/evaluation.json) | deduction_location | coin | 128 | 48.0% | 42.6% to 53.5% | 18.8% | 12.5% to 25.8% |
| [T39](../results/T39/evaluation.json) | deduction_container | coin | 128 | 50.0% | 44.1% to 55.9% | 23.4% | 16.4% to 31.2% |
| [T15](../results/T15/evaluation.json) | recall | intact | 256 | 86.7% | 84.0% to 89.5% | 73.4% | 68.0% to 78.9% |
| [T15](../results/T15/evaluation.json) | recall | removed | 256 | 49.8% | 49.4% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T15](../results/T15/evaluation.json) | recall | coin | 256 | 50.6% | 46.1% to 55.1% | 26.6% | 21.1% to 32.0% |
| [T15](../results/T15/evaluation.json) | deduction | intact | 256 | 66.2% | 62.9% to 69.5% | 36.3% | 30.5% to 42.2% |
| [T15](../results/T15/evaluation.json) | deduction_location | intact | 128 | 82.8% | 78.5% to 86.7% | 65.6% | 57.0% to 73.4% |
| [T15](../results/T15/evaluation.json) | deduction_container | intact | 128 | 49.6% | 46.5% to 52.7% | 7.0% | 3.1% to 11.7% |
| [T15](../results/T15/evaluation.json) | deduction | removed | 256 | 49.8% | 49.4% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T15](../results/T15/evaluation.json) | deduction_location | removed | 128 | 50.0% | 50.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T15](../results/T15/evaluation.json) | deduction_container | removed | 128 | 49.6% | 48.8% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T15](../results/T15/evaluation.json) | deduction | coin | 256 | 49.0% | 44.9% to 53.1% | 21.1% | 16.4% to 26.2% |
| [T15](../results/T15/evaluation.json) | deduction_location | coin | 128 | 48.0% | 42.6% to 53.5% | 18.8% | 12.5% to 25.8% |
| [T15](../results/T15/evaluation.json) | deduction_container | coin | 128 | 50.0% | 44.1% to 55.9% | 23.4% | 16.4% to 31.2% |
| [T17](../results/T17/evaluation.json) | recall | intact | 256 | 74.2% | 71.1% to 77.3% | 48.4% | 42.2% to 54.7% |
| [T17](../results/T17/evaluation.json) | recall | removed | 256 | 50.0% | 50.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T17](../results/T17/evaluation.json) | recall | coin | 256 | 50.6% | 46.1% to 55.1% | 26.6% | 21.1% to 32.0% |
| [T17](../results/T17/evaluation.json) | deduction | intact | 256 | 64.1% | 61.1% to 67.2% | 30.1% | 24.6% to 35.9% |
| [T17](../results/T17/evaluation.json) | deduction_location | intact | 128 | 78.9% | 74.6% to 83.2% | 57.8% | 49.2% to 66.4% |
| [T17](../results/T17/evaluation.json) | deduction_container | intact | 128 | 49.2% | 46.9% to 51.2% | 2.3% | 0.0% to 5.5% |
| [T17](../results/T17/evaluation.json) | deduction | removed | 256 | 49.6% | 49.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T17](../results/T17/evaluation.json) | deduction_location | removed | 128 | 49.6% | 48.8% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T17](../results/T17/evaluation.json) | deduction_container | removed | 128 | 49.6% | 48.8% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T17](../results/T17/evaluation.json) | deduction | coin | 256 | 49.0% | 44.9% to 53.1% | 21.1% | 16.4% to 26.2% |
| [T17](../results/T17/evaluation.json) | deduction_location | coin | 128 | 48.0% | 42.6% to 53.5% | 18.8% | 12.5% to 25.8% |
| [T17](../results/T17/evaluation.json) | deduction_container | coin | 128 | 50.0% | 44.1% to 55.9% | 23.4% | 16.4% to 31.2% |
| [T19](../results/T19/evaluation.json) | recall | intact | 256 | 88.3% | 85.5% to 90.8% | 76.6% | 71.1% to 81.6% |
| [T19](../results/T19/evaluation.json) | recall | removed | 256 | 50.0% | 50.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T19](../results/T19/evaluation.json) | recall | coin | 256 | 50.6% | 46.1% to 55.1% | 26.6% | 21.1% to 32.0% |
| [T19](../results/T19/evaluation.json) | deduction | intact | 256 | 69.9% | 66.6% to 73.4% | 43.4% | 37.5% to 49.6% |
| [T19](../results/T19/evaluation.json) | deduction_location | intact | 128 | 92.2% | 89.1% to 95.3% | 84.4% | 78.1% to 90.6% |
| [T19](../results/T19/evaluation.json) | deduction_container | intact | 128 | 47.7% | 44.9% to 50.4% | 2.3% | 0.0% to 5.5% |
| [T19](../results/T19/evaluation.json) | deduction | removed | 256 | 50.0% | 50.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T19](../results/T19/evaluation.json) | deduction_location | removed | 128 | 50.0% | 50.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T19](../results/T19/evaluation.json) | deduction_container | removed | 128 | 50.0% | 50.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T19](../results/T19/evaluation.json) | deduction | coin | 256 | 49.0% | 44.9% to 53.1% | 21.1% | 16.4% to 26.2% |
| [T19](../results/T19/evaluation.json) | deduction_location | coin | 128 | 48.0% | 42.6% to 53.5% | 18.8% | 12.5% to 25.8% |
| [T19](../results/T19/evaluation.json) | deduction_container | coin | 128 | 50.0% | 44.1% to 55.9% | 23.4% | 16.4% to 31.2% |
| [T21](../results/T21/evaluation.json) | recall | intact | 256 | 84.2% | 81.2% to 86.9% | 68.4% | 62.5% to 73.8% |
| [T21](../results/T21/evaluation.json) | recall | removed | 256 | 49.8% | 49.4% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T21](../results/T21/evaluation.json) | recall | coin | 256 | 50.6% | 46.1% to 55.1% | 26.6% | 21.1% to 32.0% |
| [T21](../results/T21/evaluation.json) | deduction | intact | 256 | 69.9% | 66.8% to 73.0% | 41.0% | 35.2% to 47.3% |
| [T21](../results/T21/evaluation.json) | deduction_location | intact | 128 | 90.6% | 87.1% to 93.8% | 81.2% | 74.2% to 87.5% |
| [T21](../results/T21/evaluation.json) | deduction_container | intact | 128 | 49.2% | 47.7% to 50.8% | 0.8% | 0.0% to 2.3% |
| [T21](../results/T21/evaluation.json) | deduction | removed | 256 | 49.6% | 49.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T21](../results/T21/evaluation.json) | deduction_location | removed | 128 | 50.0% | 50.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T21](../results/T21/evaluation.json) | deduction_container | removed | 128 | 49.2% | 48.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T21](../results/T21/evaluation.json) | deduction | coin | 256 | 49.0% | 44.9% to 53.1% | 21.1% | 16.4% to 26.2% |
| [T21](../results/T21/evaluation.json) | deduction_location | coin | 128 | 48.0% | 42.6% to 53.5% | 18.8% | 12.5% to 25.8% |
| [T21](../results/T21/evaluation.json) | deduction_container | coin | 128 | 50.0% | 44.1% to 55.9% | 23.4% | 16.4% to 31.2% |
| [T44](../results/T44/evaluation.json) | recall | intact | 256 | 85.9% | 83.2% to 88.7% | 71.9% | 66.4% to 77.3% |
| [T44](../results/T44/evaluation.json) | recall | removed | 256 | 50.0% | 50.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T44](../results/T44/evaluation.json) | recall | coin | 256 | 50.6% | 46.1% to 55.1% | 26.6% | 21.1% to 32.0% |
| [T44](../results/T44/evaluation.json) | deduction | intact | 256 | 67.8% | 64.6% to 70.9% | 37.5% | 31.6% to 43.8% |
| [T44](../results/T44/evaluation.json) | deduction_location | intact | 128 | 85.9% | 82.0% to 89.8% | 71.9% | 64.1% to 79.7% |
| [T44](../results/T44/evaluation.json) | deduction_container | intact | 128 | 49.6% | 47.3% to 52.0% | 3.1% | 0.8% to 6.2% |
| [T44](../results/T44/evaluation.json) | deduction | removed | 256 | 49.6% | 49.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T44](../results/T44/evaluation.json) | deduction_location | removed | 128 | 49.6% | 48.8% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T44](../results/T44/evaluation.json) | deduction_container | removed | 128 | 49.6% | 48.8% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T44](../results/T44/evaluation.json) | deduction | coin | 256 | 49.0% | 44.9% to 53.1% | 21.1% | 16.4% to 26.2% |
| [T44](../results/T44/evaluation.json) | deduction_location | coin | 128 | 48.0% | 42.6% to 53.5% | 18.8% | 12.5% to 25.8% |
| [T44](../results/T44/evaluation.json) | deduction_container | coin | 128 | 50.0% | 44.1% to 55.9% | 23.4% | 16.4% to 31.2% |
| [T22](../results/T22/evaluation.json) | recall | intact | 256 | 85.4% | 82.6% to 88.1% | 70.7% | 65.2% to 76.2% |
| [T22](../results/T22/evaluation.json) | recall | removed | 256 | 49.8% | 49.4% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T22](../results/T22/evaluation.json) | recall | coin | 256 | 50.6% | 46.1% to 55.1% | 26.6% | 21.1% to 32.0% |
| [T22](../results/T22/evaluation.json) | deduction | intact | 256 | 66.2% | 63.3% to 69.3% | 33.6% | 27.7% to 39.5% |
| [T22](../results/T22/evaluation.json) | deduction_location | intact | 128 | 82.0% | 77.7% to 86.3% | 64.1% | 55.5% to 72.7% |
| [T22](../results/T22/evaluation.json) | deduction_container | intact | 128 | 50.4% | 48.4% to 52.3% | 3.1% | 0.8% to 6.2% |
| [T22](../results/T22/evaluation.json) | deduction | removed | 256 | 50.0% | 50.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T22](../results/T22/evaluation.json) | deduction_location | removed | 128 | 50.0% | 50.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T22](../results/T22/evaluation.json) | deduction_container | removed | 128 | 50.0% | 50.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T22](../results/T22/evaluation.json) | deduction | coin | 256 | 49.0% | 44.9% to 53.1% | 21.1% | 16.4% to 26.2% |
| [T22](../results/T22/evaluation.json) | deduction_location | coin | 128 | 48.0% | 42.6% to 53.5% | 18.8% | 12.5% to 25.8% |
| [T22](../results/T22/evaluation.json) | deduction_container | coin | 128 | 50.0% | 44.1% to 55.9% | 23.4% | 16.4% to 31.2% |
| [T23](../results/T23/evaluation.json) | recall | intact | 256 | 89.3% | 86.7% to 91.6% | 78.5% | 73.4% to 83.2% |
| [T23](../results/T23/evaluation.json) | recall | removed | 256 | 49.8% | 49.4% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T23](../results/T23/evaluation.json) | recall | coin | 256 | 50.6% | 46.1% to 55.1% | 26.6% | 21.1% to 32.0% |
| [T23](../results/T23/evaluation.json) | deduction | intact | 256 | 69.3% | 66.2% to 72.5% | 40.6% | 34.8% to 46.5% |
| [T23](../results/T23/evaluation.json) | deduction_location | intact | 128 | 90.2% | 86.7% to 93.4% | 80.5% | 73.4% to 86.7% |
| [T23](../results/T23/evaluation.json) | deduction_container | intact | 128 | 48.4% | 46.5% to 50.0% | 0.8% | 0.0% to 2.3% |
| [T23](../results/T23/evaluation.json) | deduction | removed | 256 | 50.0% | 50.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T23](../results/T23/evaluation.json) | deduction_location | removed | 128 | 50.0% | 50.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T23](../results/T23/evaluation.json) | deduction_container | removed | 128 | 50.0% | 50.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T23](../results/T23/evaluation.json) | deduction | coin | 256 | 49.0% | 44.9% to 53.1% | 21.1% | 16.4% to 26.2% |
| [T23](../results/T23/evaluation.json) | deduction_location | coin | 128 | 48.0% | 42.6% to 53.5% | 18.8% | 12.5% to 25.8% |
| [T23](../results/T23/evaluation.json) | deduction_container | coin | 128 | 50.0% | 44.1% to 55.9% | 23.4% | 16.4% to 31.2% |
| [T24](../results/T24/evaluation.json) | recall | intact | 256 | 89.3% | 86.7% to 91.6% | 78.5% | 73.4% to 83.2% |
| [T24](../results/T24/evaluation.json) | recall | removed | 256 | 50.0% | 50.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T24](../results/T24/evaluation.json) | recall | coin | 256 | 50.6% | 46.1% to 55.1% | 26.6% | 21.1% to 32.0% |
| [T24](../results/T24/evaluation.json) | deduction | intact | 256 | 67.2% | 64.1% to 70.3% | 35.9% | 30.1% to 41.8% |
| [T24](../results/T24/evaluation.json) | deduction_location | intact | 128 | 85.2% | 81.2% to 89.1% | 70.3% | 62.5% to 78.1% |
| [T24](../results/T24/evaluation.json) | deduction_container | intact | 128 | 49.2% | 47.3% to 51.2% | 1.6% | 0.0% to 3.9% |
| [T24](../results/T24/evaluation.json) | deduction | removed | 256 | 49.8% | 49.4% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T24](../results/T24/evaluation.json) | deduction_location | removed | 128 | 50.0% | 50.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T24](../results/T24/evaluation.json) | deduction_container | removed | 128 | 49.6% | 48.8% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T24](../results/T24/evaluation.json) | deduction | coin | 256 | 49.0% | 44.9% to 53.1% | 21.1% | 16.4% to 26.2% |
| [T24](../results/T24/evaluation.json) | deduction_location | coin | 128 | 48.0% | 42.6% to 53.5% | 18.8% | 12.5% to 25.8% |
| [T24](../results/T24/evaluation.json) | deduction_container | coin | 128 | 50.0% | 44.1% to 55.9% | 23.4% | 16.4% to 31.2% |
| [T20](../results/T20/evaluation.json) | recall | intact | 256 | 88.3% | 85.5% to 90.8% | 76.6% | 71.1% to 81.6% |
| [T20](../results/T20/evaluation.json) | recall | removed | 256 | 50.0% | 50.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T20](../results/T20/evaluation.json) | recall | coin | 256 | 50.6% | 46.1% to 55.1% | 26.6% | 21.1% to 32.0% |
| [T20](../results/T20/evaluation.json) | deduction | intact | 256 | 71.7% | 68.2% to 75.2% | 47.3% | 41.0% to 53.5% |
| [T20](../results/T20/evaluation.json) | deduction_location | intact | 128 | 95.7% | 93.0% to 98.0% | 91.4% | 85.9% to 96.1% |
| [T20](../results/T20/evaluation.json) | deduction_container | intact | 128 | 47.7% | 44.9% to 50.4% | 3.1% | 0.8% to 6.2% |
| [T20](../results/T20/evaluation.json) | deduction | removed | 256 | 49.8% | 49.4% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T20](../results/T20/evaluation.json) | deduction_location | removed | 128 | 50.0% | 50.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T20](../results/T20/evaluation.json) | deduction_container | removed | 128 | 49.6% | 48.8% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T20](../results/T20/evaluation.json) | deduction | coin | 256 | 49.0% | 44.9% to 53.1% | 21.1% | 16.4% to 26.2% |
| [T20](../results/T20/evaluation.json) | deduction_location | coin | 128 | 48.0% | 42.6% to 53.5% | 18.8% | 12.5% to 25.8% |
| [T20](../results/T20/evaluation.json) | deduction_container | coin | 128 | 50.0% | 44.1% to 55.9% | 23.4% | 16.4% to 31.2% |
| [T40](../results/T40/evaluation.json) | recall | intact | 256 | 90.8% | 88.5% to 93.2% | 81.6% | 77.0% to 86.3% |
| [T40](../results/T40/evaluation.json) | recall | removed | 256 | 49.8% | 49.4% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T40](../results/T40/evaluation.json) | recall | coin | 256 | 50.6% | 46.1% to 55.1% | 26.6% | 21.1% to 32.0% |
| [T40](../results/T40/evaluation.json) | deduction | intact | 256 | 68.9% | 65.6% to 72.3% | 40.6% | 34.4% to 46.5% |
| [T40](../results/T40/evaluation.json) | deduction_location | intact | 128 | 87.5% | 83.6% to 91.0% | 75.0% | 67.2% to 82.0% |
| [T40](../results/T40/evaluation.json) | deduction_container | intact | 128 | 50.4% | 47.3% to 53.5% | 6.2% | 2.3% to 10.9% |
| [T40](../results/T40/evaluation.json) | deduction | removed | 256 | 49.8% | 49.4% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T40](../results/T40/evaluation.json) | deduction_location | removed | 128 | 50.0% | 50.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T40](../results/T40/evaluation.json) | deduction_container | removed | 128 | 49.6% | 48.8% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T40](../results/T40/evaluation.json) | deduction | coin | 256 | 49.0% | 44.9% to 53.1% | 21.1% | 16.4% to 26.2% |
| [T40](../results/T40/evaluation.json) | deduction_location | coin | 128 | 48.0% | 42.6% to 53.5% | 18.8% | 12.5% to 25.8% |
| [T40](../results/T40/evaluation.json) | deduction_container | coin | 128 | 50.0% | 44.1% to 55.9% | 23.4% | 16.4% to 31.2% |
| [T14](../results/T14/evaluation.json) | recall | intact | 256 | 86.7% | 84.0% to 89.5% | 73.4% | 68.0% to 78.9% |
| [T14](../results/T14/evaluation.json) | recall | removed | 256 | 50.0% | 50.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T14](../results/T14/evaluation.json) | recall | coin | 256 | 50.6% | 46.1% to 55.1% | 26.6% | 21.1% to 32.0% |
| [T14](../results/T14/evaluation.json) | deduction | intact | 256 | 71.5% | 68.0% to 75.0% | 46.5% | 40.2% to 52.7% |
| [T14](../results/T14/evaluation.json) | deduction_location | intact | 128 | 94.1% | 91.4% to 96.9% | 88.3% | 82.8% to 93.8% |
| [T14](../results/T14/evaluation.json) | deduction_container | intact | 128 | 48.8% | 45.7% to 51.6% | 4.7% | 1.6% to 8.6% |
| [T14](../results/T14/evaluation.json) | deduction | removed | 256 | 49.8% | 49.4% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T14](../results/T14/evaluation.json) | deduction_location | removed | 128 | 50.0% | 50.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T14](../results/T14/evaluation.json) | deduction_container | removed | 128 | 49.6% | 48.8% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T14](../results/T14/evaluation.json) | deduction | coin | 256 | 49.0% | 44.9% to 53.1% | 21.1% | 16.4% to 26.2% |
| [T14](../results/T14/evaluation.json) | deduction_location | coin | 128 | 48.0% | 42.6% to 53.5% | 18.8% | 12.5% to 25.8% |
| [T14](../results/T14/evaluation.json) | deduction_container | coin | 128 | 50.0% | 44.1% to 55.9% | 23.4% | 16.4% to 31.2% |
| [T16](../results/T16/evaluation.json) | recall | intact | 256 | 85.9% | 83.2% to 88.7% | 71.9% | 66.4% to 77.3% |
| [T16](../results/T16/evaluation.json) | recall | removed | 256 | 50.0% | 50.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T16](../results/T16/evaluation.json) | recall | coin | 256 | 50.6% | 46.1% to 55.1% | 26.6% | 21.1% to 32.0% |
| [T16](../results/T16/evaluation.json) | deduction | intact | 256 | 69.9% | 66.4% to 73.2% | 43.8% | 37.5% to 49.6% |
| [T16](../results/T16/evaluation.json) | deduction_location | intact | 128 | 91.4% | 87.9% to 94.5% | 82.8% | 75.8% to 89.1% |
| [T16](../results/T16/evaluation.json) | deduction_container | intact | 128 | 48.4% | 45.3% to 51.6% | 4.7% | 1.6% to 8.6% |
| [T16](../results/T16/evaluation.json) | deduction | removed | 256 | 50.0% | 50.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T16](../results/T16/evaluation.json) | deduction_location | removed | 128 | 50.0% | 50.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T16](../results/T16/evaluation.json) | deduction_container | removed | 128 | 50.0% | 50.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T16](../results/T16/evaluation.json) | deduction | coin | 256 | 49.0% | 44.9% to 53.1% | 21.1% | 16.4% to 26.2% |
| [T16](../results/T16/evaluation.json) | deduction_location | coin | 128 | 48.0% | 42.6% to 53.5% | 18.8% | 12.5% to 25.8% |
| [T16](../results/T16/evaluation.json) | deduction_container | coin | 128 | 50.0% | 44.1% to 55.9% | 23.4% | 16.4% to 31.2% |
| [T18](../results/T18/evaluation.json) | recall | intact | 256 | 84.2% | 81.2% to 86.9% | 68.4% | 62.5% to 73.8% |
| [T18](../results/T18/evaluation.json) | recall | removed | 256 | 50.0% | 50.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T18](../results/T18/evaluation.json) | recall | coin | 256 | 50.6% | 46.1% to 55.1% | 26.6% | 21.1% to 32.0% |
| [T18](../results/T18/evaluation.json) | deduction | intact | 256 | 71.1% | 67.6% to 74.4% | 45.3% | 39.1% to 51.6% |
| [T18](../results/T18/evaluation.json) | deduction_location | intact | 128 | 94.5% | 91.8% to 97.3% | 89.1% | 83.6% to 94.5% |
| [T18](../results/T18/evaluation.json) | deduction_container | intact | 128 | 47.7% | 45.3% to 50.0% | 1.6% | 0.0% to 3.9% |
| [T18](../results/T18/evaluation.json) | deduction | removed | 256 | 49.8% | 49.4% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T18](../results/T18/evaluation.json) | deduction_location | removed | 128 | 50.0% | 50.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T18](../results/T18/evaluation.json) | deduction_container | removed | 128 | 49.6% | 48.8% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T18](../results/T18/evaluation.json) | deduction | coin | 256 | 49.0% | 44.9% to 53.1% | 21.1% | 16.4% to 26.2% |
| [T18](../results/T18/evaluation.json) | deduction_location | coin | 128 | 48.0% | 42.6% to 53.5% | 18.8% | 12.5% to 25.8% |
| [T18](../results/T18/evaluation.json) | deduction_container | coin | 128 | 50.0% | 44.1% to 55.9% | 23.4% | 16.4% to 31.2% |
| [T25](../results/T25/evaluation.json) | recall | intact | 256 | 89.8% | 87.3% to 92.2% | 79.7% | 74.6% to 84.4% |
| [T25](../results/T25/evaluation.json) | recall | removed | 256 | 49.8% | 49.4% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T25](../results/T25/evaluation.json) | recall | coin | 256 | 50.6% | 46.1% to 55.1% | 26.6% | 21.1% to 32.0% |
| [T25](../results/T25/evaluation.json) | deduction | intact | 256 | 70.5% | 67.2% to 73.8% | 43.8% | 37.9% to 50.0% |
| [T25](../results/T25/evaluation.json) | deduction_location | intact | 128 | 93.0% | 89.8% to 95.7% | 85.9% | 79.7% to 91.4% |
| [T25](../results/T25/evaluation.json) | deduction_container | intact | 128 | 48.0% | 45.7% to 50.4% | 1.6% | 0.0% to 3.9% |
| [T25](../results/T25/evaluation.json) | deduction | removed | 256 | 49.6% | 49.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T25](../results/T25/evaluation.json) | deduction_location | removed | 128 | 49.6% | 48.8% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T25](../results/T25/evaluation.json) | deduction_container | removed | 128 | 49.6% | 48.8% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T25](../results/T25/evaluation.json) | deduction | coin | 256 | 49.0% | 44.9% to 53.1% | 21.1% | 16.4% to 26.2% |
| [T25](../results/T25/evaluation.json) | deduction_location | coin | 128 | 48.0% | 42.6% to 53.5% | 18.8% | 12.5% to 25.8% |
| [T25](../results/T25/evaluation.json) | deduction_container | coin | 128 | 50.0% | 44.1% to 55.9% | 23.4% | 16.4% to 31.2% |
| [T41](../results/T41/evaluation.json) | recall | intact | 256 | 83.0% | 80.1% to 85.9% | 66.0% | 60.2% to 71.9% |
| [T41](../results/T41/evaluation.json) | recall | removed | 256 | 50.0% | 50.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T41](../results/T41/evaluation.json) | recall | coin | 256 | 50.6% | 46.1% to 55.1% | 26.6% | 21.1% to 32.0% |
| [T41](../results/T41/evaluation.json) | deduction | intact | 256 | 66.4% | 63.1% to 69.7% | 35.5% | 29.7% to 41.4% |
| [T41](../results/T41/evaluation.json) | deduction_location | intact | 128 | 84.8% | 80.9% to 88.7% | 69.5% | 61.7% to 77.3% |
| [T41](../results/T41/evaluation.json) | deduction_container | intact | 128 | 48.0% | 45.7% to 50.0% | 1.6% | 0.0% to 3.9% |
| [T41](../results/T41/evaluation.json) | deduction | removed | 256 | 49.8% | 49.4% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T41](../results/T41/evaluation.json) | deduction_location | removed | 128 | 50.0% | 50.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T41](../results/T41/evaluation.json) | deduction_container | removed | 128 | 49.6% | 48.8% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T41](../results/T41/evaluation.json) | deduction | coin | 256 | 49.0% | 44.9% to 53.1% | 21.1% | 16.4% to 26.2% |
| [T41](../results/T41/evaluation.json) | deduction_location | coin | 128 | 48.0% | 42.6% to 53.5% | 18.8% | 12.5% to 25.8% |
| [T41](../results/T41/evaluation.json) | deduction_container | coin | 128 | 50.0% | 44.1% to 55.9% | 23.4% | 16.4% to 31.2% |
| [T27](../results/T27/evaluation.json) | recall | intact | 256 | 89.5% | 86.9% to 91.8% | 78.9% | 73.8% to 83.6% |
| [T27](../results/T27/evaluation.json) | recall | removed | 256 | 50.0% | 50.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T27](../results/T27/evaluation.json) | recall | coin | 256 | 50.6% | 46.1% to 55.1% | 26.6% | 21.1% to 32.0% |
| [T27](../results/T27/evaluation.json) | deduction | intact | 256 | 71.1% | 67.8% to 74.4% | 44.1% | 38.3% to 50.4% |
| [T27](../results/T27/evaluation.json) | deduction_location | intact | 128 | 93.4% | 90.2% to 96.1% | 86.7% | 80.5% to 92.2% |
| [T27](../results/T27/evaluation.json) | deduction_container | intact | 128 | 48.8% | 46.9% to 50.8% | 1.6% | 0.0% to 3.9% |
| [T27](../results/T27/evaluation.json) | deduction | removed | 256 | 49.8% | 49.4% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T27](../results/T27/evaluation.json) | deduction_location | removed | 128 | 50.0% | 50.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T27](../results/T27/evaluation.json) | deduction_container | removed | 128 | 49.6% | 48.8% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T27](../results/T27/evaluation.json) | deduction | coin | 256 | 49.0% | 44.9% to 53.1% | 21.1% | 16.4% to 26.2% |
| [T27](../results/T27/evaluation.json) | deduction_location | coin | 128 | 48.0% | 42.6% to 53.5% | 18.8% | 12.5% to 25.8% |
| [T27](../results/T27/evaluation.json) | deduction_container | coin | 128 | 50.0% | 44.1% to 55.9% | 23.4% | 16.4% to 31.2% |
| [T29](../results/T29/evaluation.json) | recall | intact | 256 | 81.8% | 78.7% to 84.8% | 63.7% | 57.4% to 69.5% |
| [T29](../results/T29/evaluation.json) | recall | removed | 256 | 50.0% | 50.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T29](../results/T29/evaluation.json) | recall | coin | 256 | 50.6% | 46.1% to 55.1% | 26.6% | 21.1% to 32.0% |
| [T29](../results/T29/evaluation.json) | deduction | intact | 256 | 66.4% | 62.9% to 69.9% | 37.9% | 32.0% to 43.8% |
| [T29](../results/T29/evaluation.json) | deduction_location | intact | 128 | 86.7% | 82.8% to 90.6% | 73.4% | 65.6% to 81.2% |
| [T29](../results/T29/evaluation.json) | deduction_container | intact | 128 | 46.1% | 43.0% to 48.8% | 2.3% | 0.0% to 5.5% |
| [T29](../results/T29/evaluation.json) | deduction | removed | 256 | 49.8% | 49.4% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T29](../results/T29/evaluation.json) | deduction_location | removed | 128 | 49.6% | 48.8% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T29](../results/T29/evaluation.json) | deduction_container | removed | 128 | 50.0% | 50.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T29](../results/T29/evaluation.json) | deduction | coin | 256 | 49.0% | 44.9% to 53.1% | 21.1% | 16.4% to 26.2% |
| [T29](../results/T29/evaluation.json) | deduction_location | coin | 128 | 48.0% | 42.6% to 53.5% | 18.8% | 12.5% to 25.8% |
| [T29](../results/T29/evaluation.json) | deduction_container | coin | 128 | 50.0% | 44.1% to 55.9% | 23.4% | 16.4% to 31.2% |
| [T31](../results/T31/evaluation.json) | recall | intact | 256 | 86.3% | 83.6% to 89.1% | 72.7% | 67.2% to 78.1% |
| [T31](../results/T31/evaluation.json) | recall | removed | 256 | 49.6% | 49.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T31](../results/T31/evaluation.json) | recall | coin | 256 | 50.6% | 46.1% to 55.1% | 26.6% | 21.1% to 32.0% |
| [T31](../results/T31/evaluation.json) | deduction | intact | 256 | 70.1% | 66.8% to 73.4% | 42.6% | 36.7% to 48.8% |
| [T31](../results/T31/evaluation.json) | deduction_location | intact | 128 | 91.8% | 88.7% to 94.9% | 83.6% | 77.3% to 89.8% |
| [T31](../results/T31/evaluation.json) | deduction_container | intact | 128 | 48.4% | 46.1% to 50.4% | 1.6% | 0.0% to 3.9% |
| [T31](../results/T31/evaluation.json) | deduction | removed | 256 | 49.6% | 49.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T31](../results/T31/evaluation.json) | deduction_location | removed | 128 | 50.0% | 50.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T31](../results/T31/evaluation.json) | deduction_container | removed | 128 | 49.2% | 48.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T31](../results/T31/evaluation.json) | deduction | coin | 256 | 49.0% | 44.9% to 53.1% | 21.1% | 16.4% to 26.2% |
| [T31](../results/T31/evaluation.json) | deduction_location | coin | 128 | 48.0% | 42.6% to 53.5% | 18.8% | 12.5% to 25.8% |
| [T31](../results/T31/evaluation.json) | deduction_container | coin | 128 | 50.0% | 44.1% to 55.9% | 23.4% | 16.4% to 31.2% |
| [T33](../results/T33/evaluation.json) | recall | intact | 256 | 91.4% | 88.9% to 93.6% | 82.8% | 77.7% to 87.1% |
| [T33](../results/T33/evaluation.json) | recall | removed | 256 | 49.8% | 49.4% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T33](../results/T33/evaluation.json) | recall | coin | 256 | 50.6% | 46.1% to 55.1% | 26.6% | 21.1% to 32.0% |
| [T33](../results/T33/evaluation.json) | deduction | intact | 256 | 70.5% | 67.4% to 73.6% | 41.4% | 35.5% to 47.3% |
| [T33](../results/T33/evaluation.json) | deduction_location | intact | 128 | 90.6% | 87.1% to 93.8% | 81.2% | 74.2% to 87.5% |
| [T33](../results/T33/evaluation.json) | deduction_container | intact | 128 | 50.4% | 49.2% to 52.0% | 1.6% | 0.0% to 3.9% |
| [T33](../results/T33/evaluation.json) | deduction | removed | 256 | 49.8% | 49.4% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T33](../results/T33/evaluation.json) | deduction_location | removed | 128 | 50.0% | 50.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T33](../results/T33/evaluation.json) | deduction_container | removed | 128 | 49.6% | 48.8% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T33](../results/T33/evaluation.json) | deduction | coin | 256 | 49.0% | 44.9% to 53.1% | 21.1% | 16.4% to 26.2% |
| [T33](../results/T33/evaluation.json) | deduction_location | coin | 128 | 48.0% | 42.6% to 53.5% | 18.8% | 12.5% to 25.8% |
| [T33](../results/T33/evaluation.json) | deduction_container | coin | 128 | 50.0% | 44.1% to 55.9% | 23.4% | 16.4% to 31.2% |
| [T45](../results/T45/evaluation.json) | recall | intact | 256 | 82.8% | 79.9% to 85.7% | 65.6% | 59.8% to 71.5% |
| [T45](../results/T45/evaluation.json) | recall | removed | 256 | 49.6% | 49.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T45](../results/T45/evaluation.json) | recall | coin | 256 | 50.6% | 46.1% to 55.1% | 26.6% | 21.1% to 32.0% |
| [T45](../results/T45/evaluation.json) | deduction | intact | 256 | 66.2% | 63.1% to 69.3% | 34.8% | 28.9% to 40.6% |
| [T45](../results/T45/evaluation.json) | deduction_location | intact | 128 | 83.2% | 78.9% to 87.1% | 66.4% | 57.8% to 74.2% |
| [T45](../results/T45/evaluation.json) | deduction_container | intact | 128 | 49.2% | 46.9% to 51.6% | 3.1% | 0.8% to 6.2% |
| [T45](../results/T45/evaluation.json) | deduction | removed | 256 | 49.2% | 48.4% to 49.8% | 0.0% | 0.0% to 0.0% |
| [T45](../results/T45/evaluation.json) | deduction_location | removed | 128 | 50.0% | 50.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T45](../results/T45/evaluation.json) | deduction_container | removed | 128 | 48.4% | 46.9% to 49.6% | 0.0% | 0.0% to 0.0% |
| [T45](../results/T45/evaluation.json) | deduction | coin | 256 | 49.0% | 44.9% to 53.1% | 21.1% | 16.4% to 26.2% |
| [T45](../results/T45/evaluation.json) | deduction_location | coin | 128 | 48.0% | 42.6% to 53.5% | 18.8% | 12.5% to 25.8% |
| [T45](../results/T45/evaluation.json) | deduction_container | coin | 128 | 50.0% | 44.1% to 55.9% | 23.4% | 16.4% to 31.2% |
| [T34](../results/T34/evaluation.json) | recall | intact | 256 | 83.8% | 80.9% to 86.7% | 67.6% | 61.7% to 73.4% |
| [T34](../results/T34/evaluation.json) | recall | removed | 256 | 50.0% | 50.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T34](../results/T34/evaluation.json) | recall | coin | 256 | 50.6% | 46.1% to 55.1% | 26.6% | 21.1% to 32.0% |
| [T34](../results/T34/evaluation.json) | deduction | intact | 256 | 66.8% | 63.9% to 69.7% | 34.4% | 28.5% to 40.2% |
| [T34](../results/T34/evaluation.json) | deduction_location | intact | 128 | 82.0% | 77.7% to 86.3% | 64.1% | 55.5% to 72.7% |
| [T34](../results/T34/evaluation.json) | deduction_container | intact | 128 | 51.6% | 49.6% to 53.9% | 4.7% | 1.6% to 8.6% |
| [T34](../results/T34/evaluation.json) | deduction | removed | 256 | 49.8% | 49.4% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T34](../results/T34/evaluation.json) | deduction_location | removed | 128 | 49.6% | 48.8% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T34](../results/T34/evaluation.json) | deduction_container | removed | 128 | 50.0% | 50.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T34](../results/T34/evaluation.json) | deduction | coin | 256 | 49.0% | 44.9% to 53.1% | 21.1% | 16.4% to 26.2% |
| [T34](../results/T34/evaluation.json) | deduction_location | coin | 128 | 48.0% | 42.6% to 53.5% | 18.8% | 12.5% to 25.8% |
| [T34](../results/T34/evaluation.json) | deduction_container | coin | 128 | 50.0% | 44.1% to 55.9% | 23.4% | 16.4% to 31.2% |
| [T35](../results/T35/evaluation.json) | recall | intact | 256 | 86.1% | 83.2% to 88.9% | 72.3% | 66.4% to 77.7% |
| [T35](../results/T35/evaluation.json) | recall | removed | 256 | 50.0% | 50.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T35](../results/T35/evaluation.json) | recall | coin | 256 | 50.6% | 46.1% to 55.1% | 26.6% | 21.1% to 32.0% |
| [T35](../results/T35/evaluation.json) | deduction | intact | 256 | 67.6% | 64.5% to 70.7% | 36.7% | 30.9% to 42.6% |
| [T35](../results/T35/evaluation.json) | deduction_location | intact | 128 | 84.8% | 80.5% to 88.7% | 69.5% | 60.9% to 77.3% |
| [T35](../results/T35/evaluation.json) | deduction_container | intact | 128 | 50.4% | 48.0% to 52.7% | 3.9% | 0.8% to 7.8% |
| [T35](../results/T35/evaluation.json) | deduction | removed | 256 | 50.0% | 50.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T35](../results/T35/evaluation.json) | deduction_location | removed | 128 | 50.0% | 50.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T35](../results/T35/evaluation.json) | deduction_container | removed | 128 | 50.0% | 50.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T35](../results/T35/evaluation.json) | deduction | coin | 256 | 49.0% | 44.9% to 53.1% | 21.1% | 16.4% to 26.2% |
| [T35](../results/T35/evaluation.json) | deduction_location | coin | 128 | 48.0% | 42.6% to 53.5% | 18.8% | 12.5% to 25.8% |
| [T35](../results/T35/evaluation.json) | deduction_container | coin | 128 | 50.0% | 44.1% to 55.9% | 23.4% | 16.4% to 31.2% |
| [T36](../results/T36/evaluation.json) | recall | intact | 256 | 83.0% | 80.1% to 85.9% | 66.0% | 60.2% to 71.9% |
| [T36](../results/T36/evaluation.json) | recall | removed | 256 | 50.0% | 50.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T36](../results/T36/evaluation.json) | recall | coin | 256 | 50.6% | 46.1% to 55.1% | 26.6% | 21.1% to 32.0% |
| [T36](../results/T36/evaluation.json) | deduction | intact | 256 | 65.8% | 62.7% to 68.8% | 33.2% | 27.7% to 39.1% |
| [T36](../results/T36/evaluation.json) | deduction_location | intact | 128 | 82.4% | 78.1% to 86.7% | 64.8% | 56.2% to 73.4% |
| [T36](../results/T36/evaluation.json) | deduction_container | intact | 128 | 49.2% | 47.3% to 51.2% | 1.6% | 0.0% to 3.9% |
| [T36](../results/T36/evaluation.json) | deduction | removed | 256 | 49.8% | 49.4% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T36](../results/T36/evaluation.json) | deduction_location | removed | 128 | 50.0% | 50.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T36](../results/T36/evaluation.json) | deduction_container | removed | 128 | 49.6% | 48.8% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T36](../results/T36/evaluation.json) | deduction | coin | 256 | 49.0% | 44.9% to 53.1% | 21.1% | 16.4% to 26.2% |
| [T36](../results/T36/evaluation.json) | deduction_location | coin | 128 | 48.0% | 42.6% to 53.5% | 18.8% | 12.5% to 25.8% |
| [T36](../results/T36/evaluation.json) | deduction_container | coin | 128 | 50.0% | 44.1% to 55.9% | 23.4% | 16.4% to 31.2% |
| [T32](../results/T32/evaluation.json) | recall | intact | 256 | 80.3% | 77.3% to 83.2% | 60.5% | 54.7% to 66.4% |
| [T32](../results/T32/evaluation.json) | recall | removed | 256 | 49.8% | 49.4% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T32](../results/T32/evaluation.json) | recall | coin | 256 | 50.6% | 46.1% to 55.1% | 26.6% | 21.1% to 32.0% |
| [T32](../results/T32/evaluation.json) | deduction | intact | 256 | 66.8% | 63.7% to 69.9% | 35.9% | 30.1% to 41.8% |
| [T32](../results/T32/evaluation.json) | deduction_location | intact | 128 | 85.2% | 81.2% to 89.1% | 70.3% | 62.5% to 78.1% |
| [T32](../results/T32/evaluation.json) | deduction_container | intact | 128 | 48.4% | 46.1% to 50.4% | 1.6% | 0.0% to 3.9% |
| [T32](../results/T32/evaluation.json) | deduction | removed | 256 | 49.6% | 49.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T32](../results/T32/evaluation.json) | deduction_location | removed | 128 | 49.6% | 48.8% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T32](../results/T32/evaluation.json) | deduction_container | removed | 128 | 49.6% | 48.8% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T32](../results/T32/evaluation.json) | deduction | coin | 256 | 49.0% | 44.9% to 53.1% | 21.1% | 16.4% to 26.2% |
| [T32](../results/T32/evaluation.json) | deduction_location | coin | 128 | 48.0% | 42.6% to 53.5% | 18.8% | 12.5% to 25.8% |
| [T32](../results/T32/evaluation.json) | deduction_container | coin | 128 | 50.0% | 44.1% to 55.9% | 23.4% | 16.4% to 31.2% |
| [T42](../results/T42/evaluation.json) | recall | intact | 256 | 86.1% | 83.4% to 88.9% | 72.3% | 66.8% to 77.7% |
| [T42](../results/T42/evaluation.json) | recall | removed | 256 | 49.8% | 49.4% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T42](../results/T42/evaluation.json) | recall | coin | 256 | 50.6% | 46.1% to 55.1% | 26.6% | 21.1% to 32.0% |
| [T42](../results/T42/evaluation.json) | deduction | intact | 256 | 68.9% | 65.8% to 72.3% | 39.8% | 34.0% to 46.1% |
| [T42](../results/T42/evaluation.json) | deduction_location | intact | 128 | 88.3% | 84.8% to 91.8% | 76.6% | 69.5% to 83.6% |
| [T42](../results/T42/evaluation.json) | deduction_container | intact | 128 | 49.6% | 47.3% to 52.0% | 3.1% | 0.8% to 6.2% |
| [T42](../results/T42/evaluation.json) | deduction | removed | 256 | 50.0% | 50.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T42](../results/T42/evaluation.json) | deduction_location | removed | 128 | 50.0% | 50.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T42](../results/T42/evaluation.json) | deduction_container | removed | 128 | 50.0% | 50.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T42](../results/T42/evaluation.json) | deduction | coin | 256 | 49.0% | 44.9% to 53.1% | 21.1% | 16.4% to 26.2% |
| [T42](../results/T42/evaluation.json) | deduction_location | coin | 128 | 48.0% | 42.6% to 53.5% | 18.8% | 12.5% to 25.8% |
| [T42](../results/T42/evaluation.json) | deduction_container | coin | 128 | 50.0% | 44.1% to 55.9% | 23.4% | 16.4% to 31.2% |
| [T26](../results/T26/evaluation.json) | recall | intact | 256 | 79.1% | 76.2% to 82.0% | 58.2% | 52.3% to 64.1% |
| [T26](../results/T26/evaluation.json) | recall | removed | 256 | 50.0% | 50.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T26](../results/T26/evaluation.json) | recall | coin | 256 | 50.6% | 46.1% to 55.1% | 26.6% | 21.1% to 32.0% |
| [T26](../results/T26/evaluation.json) | deduction | intact | 256 | 68.6% | 65.2% to 71.9% | 40.6% | 34.8% to 46.5% |
| [T26](../results/T26/evaluation.json) | deduction_location | intact | 128 | 87.9% | 84.0% to 91.4% | 75.8% | 68.0% to 82.8% |
| [T26](../results/T26/evaluation.json) | deduction_container | intact | 128 | 49.2% | 46.1% to 52.3% | 5.5% | 2.3% to 9.4% |
| [T26](../results/T26/evaluation.json) | deduction | removed | 256 | 49.8% | 49.4% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T26](../results/T26/evaluation.json) | deduction_location | removed | 128 | 50.0% | 50.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T26](../results/T26/evaluation.json) | deduction_container | removed | 128 | 49.6% | 48.8% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T26](../results/T26/evaluation.json) | deduction | coin | 256 | 49.0% | 44.9% to 53.1% | 21.1% | 16.4% to 26.2% |
| [T26](../results/T26/evaluation.json) | deduction_location | coin | 128 | 48.0% | 42.6% to 53.5% | 18.8% | 12.5% to 25.8% |
| [T26](../results/T26/evaluation.json) | deduction_container | coin | 128 | 50.0% | 44.1% to 55.9% | 23.4% | 16.4% to 31.2% |
| [T28](../results/T28/evaluation.json) | recall | intact | 256 | 84.8% | 82.0% to 87.5% | 69.5% | 64.1% to 75.0% |
| [T28](../results/T28/evaluation.json) | recall | removed | 256 | 49.8% | 49.4% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T28](../results/T28/evaluation.json) | recall | coin | 256 | 50.6% | 46.1% to 55.1% | 26.6% | 21.1% to 32.0% |
| [T28](../results/T28/evaluation.json) | deduction | intact | 256 | 68.2% | 64.6% to 71.7% | 40.6% | 34.8% to 46.5% |
| [T28](../results/T28/evaluation.json) | deduction_location | intact | 128 | 87.5% | 83.6% to 91.4% | 75.0% | 67.2% to 82.8% |
| [T28](../results/T28/evaluation.json) | deduction_container | intact | 128 | 48.8% | 45.3% to 52.0% | 6.2% | 2.3% to 10.9% |
| [T28](../results/T28/evaluation.json) | deduction | removed | 256 | 49.8% | 49.4% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T28](../results/T28/evaluation.json) | deduction_location | removed | 128 | 50.0% | 50.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T28](../results/T28/evaluation.json) | deduction_container | removed | 128 | 49.6% | 48.8% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T28](../results/T28/evaluation.json) | deduction | coin | 256 | 49.0% | 44.9% to 53.1% | 21.1% | 16.4% to 26.2% |
| [T28](../results/T28/evaluation.json) | deduction_location | coin | 128 | 48.0% | 42.6% to 53.5% | 18.8% | 12.5% to 25.8% |
| [T28](../results/T28/evaluation.json) | deduction_container | coin | 128 | 50.0% | 44.1% to 55.9% | 23.4% | 16.4% to 31.2% |
| [T30](../results/T30/evaluation.json) | recall | intact | 256 | 83.8% | 80.9% to 86.7% | 67.6% | 61.7% to 73.4% |
| [T30](../results/T30/evaluation.json) | recall | removed | 256 | 49.8% | 49.4% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T30](../results/T30/evaluation.json) | recall | coin | 256 | 50.6% | 46.1% to 55.1% | 26.6% | 21.1% to 32.0% |
| [T30](../results/T30/evaluation.json) | deduction | intact | 256 | 68.4% | 65.2% to 71.5% | 37.9% | 32.0% to 43.8% |
| [T30](../results/T30/evaluation.json) | deduction_location | intact | 128 | 86.7% | 82.8% to 90.6% | 73.4% | 65.6% to 81.2% |
| [T30](../results/T30/evaluation.json) | deduction_container | intact | 128 | 50.0% | 48.0% to 52.0% | 2.3% | 0.0% to 5.5% |
| [T30](../results/T30/evaluation.json) | deduction | removed | 256 | 50.0% | 50.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T30](../results/T30/evaluation.json) | deduction_location | removed | 128 | 50.0% | 50.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T30](../results/T30/evaluation.json) | deduction_container | removed | 128 | 50.0% | 50.0% to 50.0% | 0.0% | 0.0% to 0.0% |
| [T30](../results/T30/evaluation.json) | deduction | coin | 256 | 49.0% | 44.9% to 53.1% | 21.1% | 16.4% to 26.2% |
| [T30](../results/T30/evaluation.json) | deduction_location | coin | 128 | 48.0% | 42.6% to 53.5% | 18.8% | 12.5% to 25.8% |
| [T30](../results/T30/evaluation.json) | deduction_container | coin | 128 | 50.0% | 44.1% to 55.9% | 23.4% | 16.4% to 31.2% |

## Generation and reveal policies

Reference loss uses the same fixed subset for all policies. Samples come from untruncated categorical draws. Confidence chooses positions by highest model probability in groups of one or four. Batch latency covers the whole continuation, including prefix computation. Throughput uses the sum of synchronized durations across three full repeats, excluding warmup and logging. Repetition measures the share of four-token spans already seen in the same continuation. Memory includes live model weights.

| Run | Rule | Batch | Prefixes | Loss | 95% interval | Samples | p50 ms | p90 ms | Tokens/s | Repeat | Allocated GiB | Reserved GiB |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [T01](../results/T01/evaluation.json) | Left to right | 1 | 128 | 1.99076 | 1.885 to 2.092 | 384 | 61.9 | 62.8 | 516.5 | 0.2% | 0.028 | 0.113 |
| [T01](../results/T01/evaluation.json) | Left to right | 8 | 128 | 1.99076 | 1.885 to 2.092 | 384 | 169.2 | 187.6 | 1471.9 | 0.2% | 0.033 | 0.111 |
| [T01](../results/T01/evaluation.json) | Confidence × 1 | 1 | 128 | 2.02627 | 1.919 to 2.132 | 384 | 74.5 | 77.6 | 428.9 | 0.2% | 0.029 | 0.113 |
| [T01](../results/T01/evaluation.json) | Confidence × 1 | 8 | 128 | 2.02627 | 1.919 to 2.132 | 384 | 180.2 | 198.7 | 1394.2 | 0.2% | 0.036 | 0.111 |
| [T01](../results/T01/evaluation.json) | Confidence × 4 | 1 | 128 | 2.88944 | 2.780 to 3.002 | 384 | 19.0 | 20.9 | 1667.6 | 0.0% | 0.029 | 0.113 |
| [T01](../results/T01/evaluation.json) | Confidence × 4 | 8 | 128 | 2.88944 | 2.780 to 3.002 | 384 | 46.1 | 49.7 | 5518.1 | 0.0% | 0.036 | 0.113 |
| [T37](../results/T37/evaluation.json) | Left to right | 1 | 128 | 1.99077 | 1.885 to 2.093 | 384 | 44.5 | 45.8 | 716.8 | 0.1% | 0.027 | 0.113 |
| [T37](../results/T37/evaluation.json) | Left to right | 8 | 128 | 1.99077 | 1.885 to 2.093 | 384 | 111.4 | 123.7 | 2246.2 | 0.1% | 0.031 | 0.133 |
| [T37](../results/T37/evaluation.json) | Confidence × 1 | 1 | 128 | 2.03439 | 1.927 to 2.139 | 384 | 56.1 | 59.4 | 567.4 | 0.2% | 0.028 | 0.113 |
| [T37](../results/T37/evaluation.json) | Confidence × 1 | 8 | 128 | 2.03439 | 1.927 to 2.139 | 384 | 123.9 | 133.0 | 2041.7 | 0.1% | 0.035 | 0.133 |
| [T37](../results/T37/evaluation.json) | Confidence × 4 | 1 | 128 | 2.84607 | 2.735 to 2.957 | 384 | 14.4 | 15.8 | 2215.8 | 0.0% | 0.028 | 0.113 |
| [T37](../results/T37/evaluation.json) | Confidence × 4 | 8 | 128 | 2.84607 | 2.735 to 2.957 | 384 | 32.4 | 34.5 | 7899.0 | 0.0% | 0.035 | 0.137 |
| [T03](../results/T03/evaluation.json) | Left to right | 1 | 128 | 2.02789 | 1.923 to 2.132 | 384 | 25.0 | 26.4 | 1271.4 | 0.2% | 0.026 | 0.107 |
| [T03](../results/T03/evaluation.json) | Left to right | 8 | 128 | 2.02789 | 1.923 to 2.132 | 384 | 53.0 | 56.1 | 4781.4 | 0.1% | 0.031 | 0.102 |
| [T03](../results/T03/evaluation.json) | Confidence × 1 | 1 | 128 | 2.05002 | 1.943 to 2.154 | 384 | 35.7 | 39.2 | 885.0 | 0.1% | 0.027 | 0.109 |
| [T03](../results/T03/evaluation.json) | Confidence × 1 | 8 | 128 | 2.05002 | 1.943 to 2.154 | 384 | 63.9 | 67.2 | 4005.9 | 0.1% | 0.034 | 0.102 |
| [T03](../results/T03/evaluation.json) | Confidence × 4 | 1 | 128 | 2.88163 | 2.765 to 2.993 | 384 | 9.3 | 10.9 | 3384.1 | 0.0% | 0.027 | 0.109 |
| [T03](../results/T03/evaluation.json) | Confidence × 4 | 8 | 128 | 2.88163 | 2.765 to 2.993 | 384 | 16.3 | 17.7 | 15593.6 | 0.0% | 0.034 | 0.104 |
| [T05](../results/T05/evaluation.json) | Left to right | 1 | 128 | 2.00856 | 1.904 to 2.112 | 384 | 34.0 | 35.3 | 933.9 | 0.2% | 0.026 | 0.109 |
| [T05](../results/T05/evaluation.json) | Left to right | 8 | 128 | 2.00856 | 1.904 to 2.112 | 384 | 91.7 | 101.3 | 2738.1 | 0.1% | 0.031 | 0.107 |
| [T05](../results/T05/evaluation.json) | Confidence × 1 | 1 | 128 | 2.04489 | 1.943 to 2.146 | 384 | 44.4 | 47.1 | 720.3 | 0.2% | 0.027 | 0.111 |
| [T05](../results/T05/evaluation.json) | Confidence × 1 | 8 | 128 | 2.04489 | 1.943 to 2.146 | 384 | 100.9 | 108.6 | 2499.0 | 0.1% | 0.034 | 0.107 |
| [T05](../results/T05/evaluation.json) | Confidence × 4 | 1 | 128 | 2.86733 | 2.754 to 2.983 | 384 | 11.7 | 13.8 | 2697.0 | 0.0% | 0.027 | 0.111 |
| [T05](../results/T05/evaluation.json) | Confidence × 4 | 8 | 128 | 2.86733 | 2.754 to 2.983 | 384 | 26.6 | 29.4 | 9526.9 | 0.0% | 0.034 | 0.109 |
| [T07](../results/T07/evaluation.json) | Left to right | 1 | 128 | 1.98977 | 1.887 to 2.091 | 384 | 51.5 | 52.8 | 619.5 | 0.1% | 0.028 | 0.111 |
| [T07](../results/T07/evaluation.json) | Left to right | 8 | 128 | 1.98977 | 1.887 to 2.091 | 384 | 127.8 | 140.3 | 1963.2 | 0.1% | 0.033 | 0.105 |
| [T07](../results/T07/evaluation.json) | Confidence × 1 | 1 | 128 | 2.04163 | 1.937 to 2.144 | 384 | 63.4 | 66.6 | 501.7 | 0.2% | 0.029 | 0.111 |
| [T07](../results/T07/evaluation.json) | Confidence × 1 | 8 | 128 | 2.04163 | 1.937 to 2.144 | 384 | 139.1 | 152.8 | 1802.6 | 0.2% | 0.036 | 0.105 |
| [T07](../results/T07/evaluation.json) | Confidence × 4 | 1 | 128 | 2.85892 | 2.749 to 2.970 | 384 | 16.3 | 18.2 | 1941.5 | 0.0% | 0.029 | 0.111 |
| [T07](../results/T07/evaluation.json) | Confidence × 4 | 8 | 128 | 2.85892 | 2.749 to 2.970 | 384 | 35.6 | 38.7 | 7142.5 | 0.0% | 0.036 | 0.107 |
| [T09](../results/T09/evaluation.json) | Left to right | 1 | 128 | 1.77695 | 1.670 to 1.880 | 384 | 71.6 | 75.5 | 445.5 | 0.1% | 0.029 | 0.178 |
| [T09](../results/T09/evaluation.json) | Left to right | 8 | 128 | 1.77695 | 1.670 to 1.880 | 384 | 86.4 | 93.2 | 2925.3 | 0.2% | 0.040 | 0.232 |
| [T09](../results/T09/evaluation.json) | Confidence × 1 | 1 | 128 | 1.80558 | 1.693 to 1.914 | 384 | 80.5 | 86.3 | 396.6 | 0.3% | 0.029 | 0.178 |
| [T09](../results/T09/evaluation.json) | Confidence × 1 | 8 | 128 | 1.80558 | 1.693 to 1.914 | 384 | 93.4 | 97.7 | 2732.9 | 0.1% | 0.041 | 0.232 |
| [T09](../results/T09/evaluation.json) | Confidence × 4 | 1 | 128 | 2.71547 | 2.594 to 2.836 | 384 | 24.5 | 26.8 | 1295.3 | 0.0% | 0.029 | 0.178 |
| [T09](../results/T09/evaluation.json) | Confidence × 4 | 8 | 128 | 2.71547 | 2.594 to 2.836 | 384 | 30.9 | 31.9 | 8330.0 | 0.0% | 0.042 | 0.234 |
| [T43](../results/T43/evaluation.json) | Left to right | 1 | 128 | 1.80435 | 1.693 to 1.913 | 384 | 61.0 | 65.0 | 526.0 | 0.1% | 0.028 | 0.178 |
| [T43](../results/T43/evaluation.json) | Left to right | 8 | 128 | 1.80435 | 1.693 to 1.913 | 384 | 72.3 | 79.1 | 3494.3 | 0.2% | 0.040 | 0.258 |
| [T43](../results/T43/evaluation.json) | Confidence × 1 | 1 | 128 | 1.85418 | 1.742 to 1.963 | 384 | 70.2 | 76.6 | 453.4 | 0.3% | 0.028 | 0.178 |
| [T43](../results/T43/evaluation.json) | Confidence × 1 | 8 | 128 | 1.85418 | 1.742 to 1.963 | 384 | 79.3 | 84.7 | 3252.9 | 0.1% | 0.042 | 0.258 |
| [T43](../results/T43/evaluation.json) | Confidence × 4 | 1 | 128 | 2.77715 | 2.652 to 2.901 | 384 | 20.6 | 23.3 | 1533.7 | 0.0% | 0.029 | 0.178 |
| [T43](../results/T43/evaluation.json) | Confidence × 4 | 8 | 128 | 2.77715 | 2.652 to 2.901 | 384 | 27.1 | 29.5 | 9387.9 | 0.0% | 0.043 | 0.262 |
| [T10](../results/T10/evaluation.json) | Left to right | 1 | 128 | 1.84379 | 1.732 to 1.952 | 384 | 41.2 | 47.6 | 771.6 | 0.1% | 0.027 | 0.174 |
| [T10](../results/T10/evaluation.json) | Left to right | 8 | 128 | 1.84379 | 1.732 to 1.952 | 384 | 46.6 | 50.4 | 5465.6 | 0.2% | 0.038 | 0.230 |
| [T10](../results/T10/evaluation.json) | Confidence × 1 | 1 | 128 | 1.86291 | 1.754 to 1.969 | 384 | 48.6 | 58.9 | 642.8 | 0.2% | 0.028 | 0.176 |
| [T10](../results/T10/evaluation.json) | Confidence × 1 | 8 | 128 | 1.86291 | 1.754 to 1.969 | 384 | 54.7 | 65.3 | 4565.3 | 0.2% | 0.039 | 0.230 |
| [T10](../results/T10/evaluation.json) | Confidence × 4 | 1 | 128 | 2.78763 | 2.666 to 2.907 | 384 | 14.5 | 17.8 | 2134.5 | 0.0% | 0.028 | 0.176 |
| [T10](../results/T10/evaluation.json) | Confidence × 4 | 8 | 128 | 2.78763 | 2.666 to 2.907 | 384 | 20.0 | 26.2 | 12473.7 | 0.0% | 0.041 | 0.232 |
| [T11](../results/T11/evaluation.json) | Left to right | 1 | 128 | 1.80445 | 1.695 to 1.910 | 384 | 47.3 | 53.0 | 675.6 | 0.1% | 0.027 | 0.176 |
| [T11](../results/T11/evaluation.json) | Left to right | 8 | 128 | 1.80445 | 1.695 to 1.910 | 384 | 54.4 | 64.5 | 4534.0 | 0.2% | 0.038 | 0.238 |
| [T11](../results/T11/evaluation.json) | Confidence × 1 | 1 | 128 | 1.85422 | 1.743 to 1.962 | 384 | 53.5 | 62.1 | 591.3 | 0.1% | 0.028 | 0.178 |
| [T11](../results/T11/evaluation.json) | Confidence × 1 | 8 | 128 | 1.85422 | 1.743 to 1.962 | 384 | 61.9 | 71.5 | 3987.9 | 0.2% | 0.039 | 0.238 |
| [T11](../results/T11/evaluation.json) | Confidence × 4 | 1 | 128 | 2.73813 | 2.615 to 2.857 | 384 | 15.8 | 20.7 | 1916.4 | 0.0% | 0.028 | 0.178 |
| [T11](../results/T11/evaluation.json) | Confidence × 4 | 8 | 128 | 2.73813 | 2.615 to 2.857 | 384 | 22.6 | 25.2 | 11050.9 | 0.0% | 0.041 | 0.240 |
| [T12](../results/T12/evaluation.json) | Left to right | 1 | 128 | 1.78821 | 1.679 to 1.891 | 384 | 60.1 | 65.9 | 525.7 | 0.3% | 0.029 | 0.176 |
| [T12](../results/T12/evaluation.json) | Left to right | 8 | 128 | 1.78821 | 1.679 to 1.891 | 384 | 75.9 | 81.0 | 3371.0 | 0.1% | 0.040 | 0.225 |
| [T12](../results/T12/evaluation.json) | Confidence × 1 | 1 | 128 | 1.82392 | 1.717 to 1.930 | 384 | 68.8 | 76.1 | 460.8 | 0.2% | 0.029 | 0.176 |
| [T12](../results/T12/evaluation.json) | Confidence × 1 | 8 | 128 | 1.82392 | 1.717 to 1.930 | 384 | 80.6 | 86.5 | 3153.0 | 0.1% | 0.041 | 0.225 |
| [T12](../results/T12/evaluation.json) | Confidence × 4 | 1 | 128 | 2.72853 | 2.604 to 2.847 | 384 | 20.8 | 23.5 | 1514.6 | 0.0% | 0.029 | 0.176 |
| [T12](../results/T12/evaluation.json) | Confidence × 4 | 8 | 128 | 2.72853 | 2.604 to 2.847 | 384 | 27.6 | 29.1 | 9274.1 | 0.0% | 0.042 | 0.227 |
| [T08](../results/T08/evaluation.json) | Left to right | 1 | 128 | 1.41477 | 1.311 to 1.517 | 384 | 53.0 | 57.1 | 598.9 | 0.1% | 0.029 | 0.176 |
| [T08](../results/T08/evaluation.json) | Left to right | 8 | 128 | 1.41477 | 1.311 to 1.517 | 384 | 68.2 | 73.6 | 3705.2 | 0.2% | 0.037 | 0.191 |
| [T38](../results/T38/evaluation.json) | Left to right | 1 | 128 | 1.38956 | 1.292 to 1.485 | 384 | 44.0 | 49.4 | 717.0 | 0.1% | 0.028 | 0.176 |
| [T38](../results/T38/evaluation.json) | Left to right | 8 | 128 | 1.38956 | 1.292 to 1.485 | 384 | 65.3 | 69.0 | 3915.5 | 0.2% | 0.038 | 0.217 |
| [T02](../results/T02/evaluation.json) | Left to right | 1 | 128 | 1.43228 | 1.329 to 1.530 | 384 | 32.7 | 38.3 | 972.5 | 0.2% | 0.027 | 0.172 |
| [T02](../results/T02/evaluation.json) | Left to right | 8 | 128 | 1.43228 | 1.329 to 1.530 | 384 | 40.4 | 45.3 | 6300.2 | 0.2% | 0.036 | 0.197 |
| [T04](../results/T04/evaluation.json) | Left to right | 1 | 128 | 1.41634 | 1.314 to 1.516 | 384 | 36.8 | 42.7 | 862.1 | 0.2% | 0.027 | 0.174 |
| [T04](../results/T04/evaluation.json) | Left to right | 8 | 128 | 1.41634 | 1.314 to 1.516 | 384 | 45.7 | 49.5 | 5518.9 | 0.2% | 0.036 | 0.201 |
| [T06](../results/T06/evaluation.json) | Left to right | 1 | 128 | 1.42714 | 1.326 to 1.524 | 384 | 45.3 | 50.7 | 693.6 | 0.2% | 0.029 | 0.174 |
| [T06](../results/T06/evaluation.json) | Left to right | 8 | 128 | 1.42714 | 1.326 to 1.524 | 384 | 60.8 | 69.3 | 4150.6 | 0.0% | 0.037 | 0.188 |
| [T13](../results/T13/evaluation.json) | Left to right | 1 | 128 | 1.99639 | 1.890 to 2.103 | 384 | 61.8 | 63.3 | 516.2 | 0.2% | 0.028 | 0.113 |
| [T13](../results/T13/evaluation.json) | Left to right | 8 | 128 | 1.99639 | 1.890 to 2.103 | 384 | 170.7 | 184.7 | 1476.4 | 0.2% | 0.033 | 0.111 |
| [T13](../results/T13/evaluation.json) | Confidence × 1 | 1 | 128 | 2.01495 | 1.909 to 2.120 | 384 | 73.2 | 76.3 | 435.9 | 0.1% | 0.029 | 0.113 |
| [T13](../results/T13/evaluation.json) | Confidence × 1 | 8 | 128 | 2.01495 | 1.909 to 2.120 | 384 | 180.4 | 193.4 | 1408.4 | 0.1% | 0.036 | 0.111 |
| [T13](../results/T13/evaluation.json) | Confidence × 4 | 1 | 128 | 2.87048 | 2.755 to 2.983 | 384 | 18.3 | 20.7 | 1716.5 | 0.0% | 0.029 | 0.113 |
| [T13](../results/T13/evaluation.json) | Confidence × 4 | 8 | 128 | 2.87048 | 2.755 to 2.983 | 384 | 45.3 | 49.7 | 5563.7 | 0.0% | 0.036 | 0.113 |
| [T39](../results/T39/evaluation.json) | Left to right | 1 | 128 | 2.03720 | 1.929 to 2.143 | 384 | 45.2 | 46.5 | 707.8 | 0.2% | 0.027 | 0.113 |
| [T39](../results/T39/evaluation.json) | Left to right | 8 | 128 | 2.03720 | 1.929 to 2.143 | 384 | 112.6 | 122.3 | 2237.7 | 0.2% | 0.031 | 0.133 |
| [T39](../results/T39/evaluation.json) | Confidence × 1 | 1 | 128 | 2.06690 | 1.960 to 2.171 | 384 | 55.3 | 58.6 | 574.7 | 0.3% | 0.028 | 0.113 |
| [T39](../results/T39/evaluation.json) | Confidence × 1 | 8 | 128 | 2.06690 | 1.960 to 2.171 | 384 | 121.7 | 131.3 | 2073.5 | 0.2% | 0.035 | 0.133 |
| [T39](../results/T39/evaluation.json) | Confidence × 4 | 1 | 128 | 2.85538 | 2.739 to 2.968 | 384 | 13.8 | 15.6 | 2294.3 | 0.0% | 0.028 | 0.113 |
| [T39](../results/T39/evaluation.json) | Confidence × 4 | 8 | 128 | 2.85538 | 2.739 to 2.968 | 384 | 31.7 | 33.5 | 8110.1 | 0.0% | 0.035 | 0.137 |
| [T15](../results/T15/evaluation.json) | Left to right | 1 | 128 | 2.03777 | 1.930 to 2.143 | 384 | 24.7 | 26.0 | 1284.7 | 0.2% | 0.026 | 0.107 |
| [T15](../results/T15/evaluation.json) | Left to right | 8 | 128 | 2.03777 | 1.930 to 2.143 | 384 | 53.4 | 55.7 | 4759.6 | 0.1% | 0.031 | 0.102 |
| [T15](../results/T15/evaluation.json) | Confidence × 1 | 1 | 128 | 2.05584 | 1.950 to 2.163 | 384 | 33.9 | 39.9 | 910.1 | 0.2% | 0.027 | 0.109 |
| [T15](../results/T15/evaluation.json) | Confidence × 1 | 8 | 128 | 2.05584 | 1.950 to 2.163 | 384 | 62.4 | 66.0 | 4088.0 | 0.1% | 0.034 | 0.102 |
| [T15](../results/T15/evaluation.json) | Confidence × 4 | 1 | 128 | 2.92150 | 2.810 to 3.033 | 384 | 8.8 | 10.7 | 3499.2 | 0.0% | 0.027 | 0.109 |
| [T15](../results/T15/evaluation.json) | Confidence × 4 | 8 | 128 | 2.92150 | 2.810 to 3.033 | 384 | 15.6 | 16.8 | 16304.8 | 0.0% | 0.034 | 0.104 |
| [T17](../results/T17/evaluation.json) | Left to right | 1 | 128 | 2.01644 | 1.909 to 2.122 | 384 | 33.6 | 35.0 | 944.1 | 0.3% | 0.026 | 0.109 |
| [T17](../results/T17/evaluation.json) | Left to right | 8 | 128 | 2.01644 | 1.909 to 2.122 | 384 | 91.7 | 102.1 | 2724.7 | 0.2% | 0.031 | 0.107 |
| [T17](../results/T17/evaluation.json) | Confidence × 1 | 1 | 128 | 2.04359 | 1.939 to 2.149 | 384 | 43.2 | 46.8 | 731.9 | 0.3% | 0.027 | 0.111 |
| [T17](../results/T17/evaluation.json) | Confidence × 1 | 8 | 128 | 2.04359 | 1.939 to 2.149 | 384 | 100.8 | 108.6 | 2502.2 | 0.3% | 0.034 | 0.107 |
| [T17](../results/T17/evaluation.json) | Confidence × 4 | 1 | 128 | 2.88240 | 2.766 to 3.000 | 384 | 11.4 | 13.3 | 2768.5 | 0.0% | 0.027 | 0.111 |
| [T17](../results/T17/evaluation.json) | Confidence × 4 | 8 | 128 | 2.88240 | 2.766 to 3.000 | 384 | 27.0 | 28.8 | 9508.6 | 0.0% | 0.034 | 0.109 |
| [T19](../results/T19/evaluation.json) | Left to right | 1 | 128 | 1.99472 | 1.886 to 2.101 | 384 | 50.9 | 52.4 | 625.4 | 0.1% | 0.028 | 0.111 |
| [T19](../results/T19/evaluation.json) | Left to right | 8 | 128 | 1.99472 | 1.886 to 2.101 | 384 | 127.7 | 142.6 | 1962.8 | 0.1% | 0.033 | 0.105 |
| [T19](../results/T19/evaluation.json) | Confidence × 1 | 1 | 128 | 2.03255 | 1.921 to 2.143 | 384 | 61.7 | 66.3 | 513.2 | 0.2% | 0.029 | 0.111 |
| [T19](../results/T19/evaluation.json) | Confidence × 1 | 8 | 128 | 2.03255 | 1.921 to 2.143 | 384 | 138.5 | 153.0 | 1816.6 | 0.2% | 0.036 | 0.105 |
| [T19](../results/T19/evaluation.json) | Confidence × 4 | 1 | 128 | 2.87301 | 2.758 to 2.987 | 384 | 15.9 | 18.1 | 1978.7 | 0.0% | 0.029 | 0.111 |
| [T19](../results/T19/evaluation.json) | Confidence × 4 | 8 | 128 | 2.87301 | 2.758 to 2.987 | 384 | 35.0 | 38.4 | 7171.6 | 0.0% | 0.036 | 0.107 |
| [T21](../results/T21/evaluation.json) | Left to right | 1 | 128 | 1.79810 | 1.693 to 1.901 | 384 | 69.5 | 75.1 | 455.1 | 0.2% | 0.029 | 0.178 |
| [T21](../results/T21/evaluation.json) | Left to right | 8 | 128 | 1.79810 | 1.693 to 1.901 | 384 | 85.2 | 97.7 | 2937.1 | 0.3% | 0.040 | 0.232 |
| [T21](../results/T21/evaluation.json) | Confidence × 1 | 1 | 128 | 1.81987 | 1.711 to 1.925 | 384 | 77.3 | 84.0 | 408.6 | 0.2% | 0.029 | 0.178 |
| [T21](../results/T21/evaluation.json) | Confidence × 1 | 8 | 128 | 1.81987 | 1.711 to 1.925 | 384 | 93.7 | 98.6 | 2715.7 | 0.3% | 0.041 | 0.232 |
| [T21](../results/T21/evaluation.json) | Confidence × 4 | 1 | 128 | 2.73249 | 2.609 to 2.854 | 384 | 23.8 | 26.6 | 1320.2 | 0.0% | 0.029 | 0.178 |
| [T21](../results/T21/evaluation.json) | Confidence × 4 | 8 | 128 | 2.73249 | 2.609 to 2.854 | 384 | 31.0 | 34.7 | 8069.2 | 0.0% | 0.042 | 0.234 |
| [T44](../results/T44/evaluation.json) | Left to right | 1 | 128 | 1.79392 | 1.687 to 1.896 | 384 | 56.5 | 60.9 | 561.2 | 0.2% | 0.028 | 0.178 |
| [T44](../results/T44/evaluation.json) | Left to right | 8 | 128 | 1.79392 | 1.687 to 1.896 | 384 | 69.3 | 76.4 | 3624.1 | 0.1% | 0.040 | 0.258 |
| [T44](../results/T44/evaluation.json) | Confidence × 1 | 1 | 128 | 1.84268 | 1.736 to 1.946 | 384 | 64.7 | 74.6 | 480.5 | 0.2% | 0.028 | 0.178 |
| [T44](../results/T44/evaluation.json) | Confidence × 1 | 8 | 128 | 1.84268 | 1.736 to 1.946 | 384 | 77.7 | 85.5 | 3250.0 | 0.2% | 0.042 | 0.258 |
| [T44](../results/T44/evaluation.json) | Confidence × 4 | 1 | 128 | 2.74604 | 2.619 to 2.869 | 384 | 20.1 | 23.0 | 1561.6 | 0.0% | 0.029 | 0.178 |
| [T44](../results/T44/evaluation.json) | Confidence × 4 | 8 | 128 | 2.74604 | 2.619 to 2.869 | 384 | 27.1 | 28.4 | 9676.1 | 0.0% | 0.043 | 0.262 |
| [T22](../results/T22/evaluation.json) | Left to right | 1 | 128 | 1.83393 | 1.725 to 1.941 | 384 | 38.6 | 46.7 | 804.2 | 0.1% | 0.027 | 0.174 |
| [T22](../results/T22/evaluation.json) | Left to right | 8 | 128 | 1.83393 | 1.725 to 1.941 | 384 | 44.2 | 51.8 | 5643.5 | 0.2% | 0.038 | 0.230 |
| [T22](../results/T22/evaluation.json) | Confidence × 1 | 1 | 128 | 1.88159 | 1.772 to 1.990 | 384 | 45.8 | 55.9 | 682.5 | 0.1% | 0.028 | 0.176 |
| [T22](../results/T22/evaluation.json) | Confidence × 1 | 8 | 128 | 1.88159 | 1.772 to 1.990 | 384 | 51.6 | 57.9 | 4873.0 | 0.1% | 0.039 | 0.230 |
| [T22](../results/T22/evaluation.json) | Confidence × 4 | 1 | 128 | 2.81495 | 2.685 to 2.941 | 384 | 13.9 | 19.0 | 2157.8 | 0.0% | 0.028 | 0.176 |
| [T22](../results/T22/evaluation.json) | Confidence × 4 | 8 | 128 | 2.81495 | 2.685 to 2.941 | 384 | 18.7 | 21.7 | 13646.6 | 0.0% | 0.041 | 0.232 |
| [T23](../results/T23/evaluation.json) | Left to right | 1 | 128 | 1.80615 | 1.701 to 1.909 | 384 | 43.9 | 52.2 | 701.5 | 0.2% | 0.027 | 0.176 |
| [T23](../results/T23/evaluation.json) | Left to right | 8 | 128 | 1.80615 | 1.701 to 1.909 | 384 | 56.7 | 61.8 | 4464.5 | 0.1% | 0.038 | 0.238 |
| [T23](../results/T23/evaluation.json) | Confidence × 1 | 1 | 128 | 1.85094 | 1.744 to 1.954 | 384 | 51.4 | 59.1 | 610.3 | 0.3% | 0.028 | 0.178 |
| [T23](../results/T23/evaluation.json) | Confidence × 1 | 8 | 128 | 1.85094 | 1.744 to 1.954 | 384 | 63.1 | 68.8 | 4045.5 | 0.2% | 0.039 | 0.238 |
| [T23](../results/T23/evaluation.json) | Confidence × 4 | 1 | 128 | 2.73878 | 2.620 to 2.856 | 384 | 16.0 | 20.1 | 1909.6 | 0.0% | 0.028 | 0.178 |
| [T23](../results/T23/evaluation.json) | Confidence × 4 | 8 | 128 | 2.73878 | 2.620 to 2.856 | 384 | 22.1 | 23.9 | 11893.4 | 0.0% | 0.041 | 0.240 |
| [T24](../results/T24/evaluation.json) | Left to right | 1 | 128 | 1.80512 | 1.699 to 1.909 | 384 | 59.6 | 66.2 | 527.8 | 0.3% | 0.029 | 0.176 |
| [T24](../results/T24/evaluation.json) | Left to right | 8 | 128 | 1.80512 | 1.699 to 1.909 | 384 | 72.4 | 79.8 | 3444.0 | 0.1% | 0.040 | 0.225 |
| [T24](../results/T24/evaluation.json) | Confidence × 1 | 1 | 128 | 1.84356 | 1.735 to 1.949 | 384 | 66.6 | 74.7 | 469.6 | 0.1% | 0.029 | 0.176 |
| [T24](../results/T24/evaluation.json) | Confidence × 1 | 8 | 128 | 1.84356 | 1.735 to 1.949 | 384 | 80.6 | 89.3 | 3119.0 | 0.1% | 0.041 | 0.225 |
| [T24](../results/T24/evaluation.json) | Confidence × 4 | 1 | 128 | 2.74315 | 2.618 to 2.866 | 384 | 20.2 | 23.4 | 1528.3 | 0.0% | 0.029 | 0.176 |
| [T24](../results/T24/evaluation.json) | Confidence × 4 | 8 | 128 | 2.74315 | 2.618 to 2.866 | 384 | 25.4 | 27.1 | 10003.4 | 0.0% | 0.042 | 0.227 |
| [T20](../results/T20/evaluation.json) | Left to right | 1 | 128 | 1.39868 | 1.302 to 1.492 | 384 | 53.2 | 56.1 | 596.6 | 0.2% | 0.029 | 0.176 |
| [T20](../results/T20/evaluation.json) | Left to right | 8 | 128 | 1.39868 | 1.302 to 1.492 | 384 | 68.8 | 79.2 | 3631.4 | 0.1% | 0.037 | 0.191 |
| [T40](../results/T40/evaluation.json) | Left to right | 1 | 128 | 1.39269 | 1.294 to 1.486 | 384 | 42.3 | 45.1 | 753.0 | 0.2% | 0.028 | 0.176 |
| [T40](../results/T40/evaluation.json) | Left to right | 8 | 128 | 1.39269 | 1.294 to 1.486 | 384 | 62.7 | 69.6 | 4002.5 | 0.2% | 0.038 | 0.217 |
| [T14](../results/T14/evaluation.json) | Left to right | 1 | 128 | 1.42734 | 1.325 to 1.525 | 384 | 31.2 | 39.4 | 1001.7 | 0.2% | 0.027 | 0.172 |
| [T14](../results/T14/evaluation.json) | Left to right | 8 | 128 | 1.42734 | 1.325 to 1.525 | 384 | 35.6 | 38.6 | 7024.8 | 0.1% | 0.036 | 0.197 |
| [T16](../results/T16/evaluation.json) | Left to right | 1 | 128 | 1.40925 | 1.311 to 1.503 | 384 | 34.1 | 38.7 | 923.6 | 0.2% | 0.027 | 0.174 |
| [T16](../results/T16/evaluation.json) | Left to right | 8 | 128 | 1.40925 | 1.311 to 1.503 | 384 | 44.4 | 46.5 | 5717.4 | 0.1% | 0.036 | 0.201 |
| [T18](../results/T18/evaluation.json) | Left to right | 1 | 128 | 1.41216 | 1.311 to 1.509 | 384 | 45.1 | 49.0 | 703.2 | 0.1% | 0.029 | 0.174 |
| [T18](../results/T18/evaluation.json) | Left to right | 8 | 128 | 1.41216 | 1.311 to 1.509 | 384 | 58.6 | 61.4 | 4327.7 | 0.2% | 0.037 | 0.188 |
| [T25](../results/T25/evaluation.json) | Left to right | 1 | 128 | 2.02873 | 1.924 to 2.131 | 384 | 63.2 | 64.8 | 505.1 | 0.1% | 0.028 | 0.113 |
| [T25](../results/T25/evaluation.json) | Left to right | 8 | 128 | 2.02873 | 1.924 to 2.131 | 384 | 173.3 | 189.0 | 1446.2 | 0.2% | 0.033 | 0.111 |
| [T25](../results/T25/evaluation.json) | Confidence × 1 | 1 | 128 | 2.04327 | 1.938 to 2.146 | 384 | 72.6 | 76.2 | 438.1 | 0.3% | 0.029 | 0.113 |
| [T25](../results/T25/evaluation.json) | Confidence × 1 | 8 | 128 | 2.04327 | 1.938 to 2.146 | 384 | 184.7 | 209.4 | 1351.1 | 0.2% | 0.036 | 0.111 |
| [T25](../results/T25/evaluation.json) | Confidence × 4 | 1 | 128 | 2.87817 | 2.762 to 2.993 | 384 | 18.9 | 20.0 | 1699.9 | 0.0% | 0.029 | 0.113 |
| [T25](../results/T25/evaluation.json) | Confidence × 4 | 8 | 128 | 2.87817 | 2.762 to 2.993 | 384 | 46.0 | 48.9 | 5499.2 | 0.0% | 0.036 | 0.113 |
| [T41](../results/T41/evaluation.json) | Left to right | 1 | 128 | 2.01358 | 1.904 to 2.119 | 384 | 47.4 | 49.2 | 676.3 | 0.3% | 0.027 | 0.113 |
| [T41](../results/T41/evaluation.json) | Left to right | 8 | 128 | 2.01358 | 1.904 to 2.119 | 384 | 118.5 | 128.4 | 2138.3 | 0.2% | 0.031 | 0.133 |
| [T41](../results/T41/evaluation.json) | Confidence × 1 | 1 | 128 | 2.03806 | 1.931 to 2.143 | 384 | 56.2 | 58.8 | 565.2 | 0.2% | 0.028 | 0.113 |
| [T41](../results/T41/evaluation.json) | Confidence × 1 | 8 | 128 | 2.03806 | 1.931 to 2.143 | 384 | 127.8 | 136.2 | 1992.7 | 0.2% | 0.035 | 0.133 |
| [T41](../results/T41/evaluation.json) | Confidence × 4 | 1 | 128 | 2.86493 | 2.750 to 2.980 | 384 | 14.3 | 15.3 | 2246.9 | 0.0% | 0.028 | 0.113 |
| [T41](../results/T41/evaluation.json) | Confidence × 4 | 8 | 128 | 2.86493 | 2.750 to 2.980 | 384 | 30.9 | 32.7 | 8225.2 | 0.0% | 0.035 | 0.137 |
| [T27](../results/T27/evaluation.json) | Left to right | 1 | 128 | 2.05087 | 1.943 to 2.156 | 384 | 25.8 | 27.4 | 1234.3 | 0.2% | 0.026 | 0.107 |
| [T27](../results/T27/evaluation.json) | Left to right | 8 | 128 | 2.05087 | 1.943 to 2.156 | 384 | 56.2 | 58.5 | 4510.9 | 0.3% | 0.031 | 0.102 |
| [T27](../results/T27/evaluation.json) | Confidence × 1 | 1 | 128 | 2.06945 | 1.964 to 2.174 | 384 | 34.6 | 37.2 | 917.7 | 0.2% | 0.027 | 0.109 |
| [T27](../results/T27/evaluation.json) | Confidence × 1 | 8 | 128 | 2.06945 | 1.964 to 2.174 | 384 | 61.6 | 65.0 | 4122.0 | 0.2% | 0.034 | 0.102 |
| [T27](../results/T27/evaluation.json) | Confidence × 4 | 1 | 128 | 2.91876 | 2.800 to 3.037 | 384 | 9.0 | 10.7 | 3470.2 | 0.0% | 0.027 | 0.109 |
| [T27](../results/T27/evaluation.json) | Confidence × 4 | 8 | 128 | 2.91876 | 2.800 to 3.037 | 384 | 16.0 | 17.0 | 16105.7 | 0.0% | 0.034 | 0.104 |
| [T29](../results/T29/evaluation.json) | Left to right | 1 | 128 | 2.03143 | 1.922 to 2.139 | 384 | 37.2 | 39.1 | 855.2 | 0.1% | 0.026 | 0.109 |
| [T29](../results/T29/evaluation.json) | Left to right | 8 | 128 | 2.03143 | 1.922 to 2.139 | 384 | 98.0 | 104.0 | 2578.8 | 0.1% | 0.031 | 0.107 |
| [T29](../results/T29/evaluation.json) | Confidence × 1 | 1 | 128 | 2.04528 | 1.937 to 2.151 | 384 | 45.7 | 48.3 | 696.4 | 0.2% | 0.027 | 0.111 |
| [T29](../results/T29/evaluation.json) | Confidence × 1 | 8 | 128 | 2.04528 | 1.937 to 2.151 | 384 | 105.0 | 114.3 | 2408.5 | 0.2% | 0.034 | 0.107 |
| [T29](../results/T29/evaluation.json) | Confidence × 4 | 1 | 128 | 2.93431 | 2.812 to 3.052 | 384 | 12.1 | 14.1 | 2635.7 | 0.0% | 0.027 | 0.111 |
| [T29](../results/T29/evaluation.json) | Confidence × 4 | 8 | 128 | 2.93431 | 2.812 to 3.052 | 384 | 25.0 | 26.8 | 10142.8 | 0.0% | 0.034 | 0.109 |
| [T31](../results/T31/evaluation.json) | Left to right | 1 | 128 | 2.00303 | 1.896 to 2.109 | 384 | 52.5 | 55.3 | 605.1 | 0.2% | 0.028 | 0.111 |
| [T31](../results/T31/evaluation.json) | Left to right | 8 | 128 | 2.00303 | 1.896 to 2.109 | 384 | 135.2 | 150.7 | 1856.7 | 0.1% | 0.033 | 0.105 |
| [T31](../results/T31/evaluation.json) | Confidence × 1 | 1 | 128 | 2.02220 | 1.916 to 2.128 | 384 | 64.5 | 68.8 | 487.8 | 0.3% | 0.029 | 0.111 |
| [T31](../results/T31/evaluation.json) | Confidence × 1 | 8 | 128 | 2.02220 | 1.916 to 2.128 | 384 | 146.8 | 156.5 | 1729.6 | 0.2% | 0.036 | 0.105 |
| [T31](../results/T31/evaluation.json) | Confidence × 4 | 1 | 128 | 2.84618 | 2.730 to 2.962 | 384 | 16.4 | 18.7 | 1921.0 | 0.0% | 0.029 | 0.111 |
| [T31](../results/T31/evaluation.json) | Confidence × 4 | 8 | 128 | 2.84618 | 2.730 to 2.962 | 384 | 36.0 | 39.1 | 7012.4 | 0.0% | 0.036 | 0.107 |
| [T33](../results/T33/evaluation.json) | Left to right | 1 | 128 | 1.80126 | 1.694 to 1.905 | 384 | 71.4 | 74.9 | 445.1 | 0.2% | 0.029 | 0.178 |
| [T33](../results/T33/evaluation.json) | Left to right | 8 | 128 | 1.80126 | 1.694 to 1.905 | 384 | 84.7 | 90.7 | 2969.9 | 0.2% | 0.040 | 0.232 |
| [T33](../results/T33/evaluation.json) | Confidence × 1 | 1 | 128 | 1.86160 | 1.751 to 1.968 | 384 | 79.3 | 83.0 | 400.8 | 0.2% | 0.029 | 0.178 |
| [T33](../results/T33/evaluation.json) | Confidence × 1 | 8 | 128 | 1.86160 | 1.751 to 1.968 | 384 | 92.4 | 96.8 | 2743.2 | 0.1% | 0.041 | 0.232 |
| [T33](../results/T33/evaluation.json) | Confidence × 4 | 1 | 128 | 2.78586 | 2.657 to 2.911 | 384 | 24.0 | 26.1 | 1318.2 | 0.0% | 0.029 | 0.178 |
| [T33](../results/T33/evaluation.json) | Confidence × 4 | 8 | 128 | 2.78586 | 2.657 to 2.911 | 384 | 30.7 | 34.6 | 8101.3 | 0.0% | 0.042 | 0.234 |
| [T45](../results/T45/evaluation.json) | Left to right | 1 | 128 | 1.81026 | 1.701 to 1.916 | 384 | 60.5 | 64.5 | 524.3 | 0.1% | 0.028 | 0.178 |
| [T45](../results/T45/evaluation.json) | Left to right | 8 | 128 | 1.81026 | 1.701 to 1.916 | 384 | 69.0 | 71.3 | 3688.0 | 0.2% | 0.040 | 0.258 |
| [T45](../results/T45/evaluation.json) | Confidence × 1 | 1 | 128 | 1.84425 | 1.733 to 1.950 | 384 | 64.9 | 69.9 | 487.5 | 0.2% | 0.028 | 0.178 |
| [T45](../results/T45/evaluation.json) | Confidence × 1 | 8 | 128 | 1.84425 | 1.733 to 1.950 | 384 | 75.4 | 81.2 | 3358.2 | 0.2% | 0.042 | 0.258 |
| [T45](../results/T45/evaluation.json) | Confidence × 4 | 1 | 128 | 2.73635 | 2.616 to 2.854 | 384 | 21.0 | 22.8 | 1531.5 | 0.0% | 0.029 | 0.178 |
| [T45](../results/T45/evaluation.json) | Confidence × 4 | 8 | 128 | 2.73635 | 2.616 to 2.854 | 384 | 27.8 | 30.0 | 9382.6 | 0.0% | 0.043 | 0.262 |
| [T34](../results/T34/evaluation.json) | Left to right | 1 | 128 | 1.84207 | 1.728 to 1.953 | 384 | 37.1 | 41.4 | 850.5 | 0.1% | 0.027 | 0.174 |
| [T34](../results/T34/evaluation.json) | Left to right | 8 | 128 | 1.84207 | 1.728 to 1.953 | 384 | 44.2 | 46.6 | 5778.8 | 0.2% | 0.038 | 0.230 |
| [T34](../results/T34/evaluation.json) | Confidence × 1 | 1 | 128 | 1.88965 | 1.777 to 1.999 | 384 | 42.0 | 47.7 | 746.8 | 0.2% | 0.028 | 0.176 |
| [T34](../results/T34/evaluation.json) | Confidence × 1 | 8 | 128 | 1.88965 | 1.777 to 1.999 | 384 | 50.0 | 55.6 | 4998.2 | 0.2% | 0.039 | 0.230 |
| [T34](../results/T34/evaluation.json) | Confidence × 4 | 1 | 128 | 2.78471 | 2.659 to 2.909 | 384 | 12.5 | 15.8 | 2435.3 | 0.0% | 0.028 | 0.176 |
| [T34](../results/T34/evaluation.json) | Confidence × 4 | 8 | 128 | 2.78471 | 2.659 to 2.909 | 384 | 17.3 | 19.2 | 14537.6 | 0.0% | 0.041 | 0.232 |
| [T35](../results/T35/evaluation.json) | Left to right | 1 | 128 | 1.82711 | 1.718 to 1.933 | 384 | 46.3 | 50.1 | 684.5 | 0.1% | 0.027 | 0.176 |
| [T35](../results/T35/evaluation.json) | Left to right | 8 | 128 | 1.82711 | 1.718 to 1.933 | 384 | 57.2 | 59.2 | 4476.0 | 0.1% | 0.038 | 0.238 |
| [T35](../results/T35/evaluation.json) | Confidence × 1 | 1 | 128 | 1.86633 | 1.759 to 1.971 | 384 | 52.0 | 57.0 | 607.2 | 0.2% | 0.028 | 0.178 |
| [T35](../results/T35/evaluation.json) | Confidence × 1 | 8 | 128 | 1.86633 | 1.759 to 1.971 | 384 | 61.7 | 63.6 | 4141.7 | 0.2% | 0.039 | 0.238 |
| [T35](../results/T35/evaluation.json) | Confidence × 4 | 1 | 128 | 2.80612 | 2.686 to 2.926 | 384 | 15.1 | 17.8 | 2035.4 | 0.0% | 0.028 | 0.178 |
| [T35](../results/T35/evaluation.json) | Confidence × 4 | 8 | 128 | 2.80612 | 2.686 to 2.926 | 384 | 21.5 | 23.4 | 12109.5 | 0.0% | 0.041 | 0.240 |
| [T36](../results/T36/evaluation.json) | Left to right | 1 | 128 | 1.79180 | 1.684 to 1.897 | 384 | 63.0 | 66.8 | 505.3 | 0.2% | 0.029 | 0.176 |
| [T36](../results/T36/evaluation.json) | Left to right | 8 | 128 | 1.79180 | 1.684 to 1.897 | 384 | 80.2 | 83.8 | 3184.3 | 0.1% | 0.040 | 0.225 |
| [T36](../results/T36/evaluation.json) | Confidence × 1 | 1 | 128 | 1.83445 | 1.729 to 1.938 | 384 | 73.8 | 80.2 | 434.9 | 0.2% | 0.029 | 0.176 |
| [T36](../results/T36/evaluation.json) | Confidence × 1 | 8 | 128 | 1.83445 | 1.729 to 1.938 | 384 | 81.1 | 85.5 | 3125.3 | 0.1% | 0.041 | 0.225 |
| [T36](../results/T36/evaluation.json) | Confidence × 4 | 1 | 128 | 2.75927 | 2.635 to 2.878 | 384 | 20.6 | 23.1 | 1522.1 | 0.0% | 0.029 | 0.176 |
| [T36](../results/T36/evaluation.json) | Confidence × 4 | 8 | 128 | 2.75927 | 2.635 to 2.878 | 384 | 26.9 | 29.4 | 9503.9 | 0.0% | 0.042 | 0.227 |
| [T32](../results/T32/evaluation.json) | Left to right | 1 | 128 | 1.41142 | 1.311 to 1.508 | 384 | 54.5 | 57.3 | 583.9 | 0.2% | 0.029 | 0.176 |
| [T32](../results/T32/evaluation.json) | Left to right | 8 | 128 | 1.41142 | 1.311 to 1.508 | 384 | 71.1 | 77.1 | 3532.3 | 0.2% | 0.037 | 0.191 |
| [T42](../results/T42/evaluation.json) | Left to right | 1 | 128 | 1.41034 | 1.312 to 1.506 | 384 | 42.9 | 46.3 | 735.2 | 0.1% | 0.028 | 0.176 |
| [T42](../results/T42/evaluation.json) | Left to right | 8 | 128 | 1.41034 | 1.312 to 1.506 | 384 | 61.9 | 66.5 | 4036.9 | 0.2% | 0.038 | 0.217 |
| [T26](../results/T26/evaluation.json) | Left to right | 1 | 128 | 1.43944 | 1.337 to 1.539 | 384 | 30.8 | 36.1 | 1034.8 | 0.2% | 0.027 | 0.172 |
| [T26](../results/T26/evaluation.json) | Left to right | 8 | 128 | 1.43944 | 1.337 to 1.539 | 384 | 38.8 | 44.8 | 6517.8 | 0.3% | 0.036 | 0.197 |
| [T28](../results/T28/evaluation.json) | Left to right | 1 | 128 | 1.43160 | 1.335 to 1.525 | 384 | 34.7 | 38.7 | 908.9 | 0.1% | 0.027 | 0.174 |
| [T28](../results/T28/evaluation.json) | Left to right | 8 | 128 | 1.43160 | 1.335 to 1.525 | 384 | 44.6 | 46.8 | 5714.7 | 0.2% | 0.036 | 0.201 |
| [T30](../results/T30/evaluation.json) | Left to right | 1 | 128 | 1.41460 | 1.316 to 1.509 | 384 | 46.3 | 48.8 | 688.7 | 0.1% | 0.029 | 0.174 |
| [T30](../results/T30/evaluation.json) | Left to right | 8 | 128 | 1.41460 | 1.316 to 1.509 | 384 | 59.9 | 62.4 | 4225.0 | 0.1% | 0.037 | 0.188 |

[Timing protocol](preregistration.md#reasoning-and-efficiency) · [Raw scores and samples](../results/) · [Evaluation code](../src/residual_lab/evaluate.py)

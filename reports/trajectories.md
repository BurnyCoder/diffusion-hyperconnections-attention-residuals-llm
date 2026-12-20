# How did the gains change during training?

This [post hoc comparison](amendments.md) uses the monitored stories. It includes every finished pair with the same training seed, objective and source windows. Other comparisons remain pending. See the [ordered runs](runs.md) and [held-out decision](preregistration.md).

## Time to the standard model’s final loss

Take the standard model’s final validation loss in nats per target token as the reference for that group. For each model, including standard, find the first recorded loss at or below the unrounded reference. Time includes validation on the retained trajectory. The ratio divides active time to this observation by the standard model’s time to its own first match. A ratio above one means slower. A dash means no recorded match. The last column checks whether the endpoint also meets the reference.

A first match can be temporary. These times depend on the spacing of the checks and this GPU. The comparison does not locate the first crossing between checks, change stopping or show a compute saving.

| Objective · seed | Run | Design | Reference | Update | Source tokens | Minutes | Time ratio | At end? |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Masked · 17 | [T03](../results/T03/train.json) | Standard | 2.03888 | 16,384 | 134,217,728 | 13.30 | 1.00× | Yes |
| Masked · 17 | [T07](../results/T07/train.json) | mHC | 2.03888 | 13,927 | 114,089,984 | 27.52 | 2.07× | Yes |
| Masked · 17 | [T05](../results/T05/train.json) | AttnRes | 2.03888 | 15,565 | 127,508,480 | 23.71 | 1.78× | Yes |
| Masked · 17 | [T01](../results/T01/train.json) | Direct hybrid | 2.03888 | 14,746 | 120,799,232 | 42.83 | 3.22× | Yes |
| Masked · 17 | [T37](../results/T37/train.json) | MSAR | 2.03888 | 13,927 | 114,089,984 | 34.07 | 2.56× | Yes |
| Block · 17 | [T10](../results/T10/train.json) | Standard | 1.83447 | 15,565 | 127,508,480 | 21.06 | 1.00× | Yes |
| Block · 17 | [T12](../results/T12/train.json) | mHC | 1.83447 | 13,927 | 114,089,984 | 55.59 | 2.64× | Yes |
| Block · 17 | [T11](../results/T11/train.json) | AttnRes | 1.83447 | 13,927 | 114,089,984 | 40.78 | 1.94× | Yes |
| Block · 17 | [T09](../results/T09/train.json) | Direct hybrid | 1.83447 | 13,108 | 107,380,736 | 76.50 | 3.63× | Yes |
| Block · 17 | [T43](../results/T43/train.json) | MSAR | 1.83447 | 14,746 | 120,799,232 | 70.40 | 3.34× | Yes |
| AR · 17 | [T02](../results/T02/train.json) | Standard | 1.41181 | 16,384 | 134,217,728 | 12.49 | 1.00× | Yes |
| AR · 17 | [T06](../results/T06/train.json) | mHC | 1.41181 | 14,746 | 120,799,232 | 28.10 | 2.25× | Yes |
| AR · 17 | [T04](../results/T04/train.json) | AttnRes | 1.41181 | — | — | — | — | No |
| AR · 17 | [T08](../results/T08/train.json) | Direct hybrid | 1.41181 | 14,746 | 120,799,232 | 42.26 | 3.38× | Yes |
| AR · 17 | [T38](../results/T38/train.json) | MSAR | 1.41181 | 13,927 | 114,089,984 | 31.86 | 2.55× | Yes |

## Validation advantage at equal exposure

Following [Wang, Eq. 4](https://aclanthology.org/2026.babylm-main.68.pdf#page=5), subtract the alternative’s loss from standard loss at the same update. Positive values favor the alternative. The same documents and models recur along each line. These points are dependent. Lines connect scheduled measurements. The points at zero tokens describe initialization.

![Validation advantage over standard at matched updates](../docs/figures/validation-gains.svg)

### Masked · 17

| Update | Tokens | mHC | AttnRes | Direct hybrid | MSAR |
| --- | --- | --- | --- | --- | --- |
| 0 | 0 | -0.00030 | +0.00885 | -0.00026 | +0.01143 |
| 820 | 6,717,440 | +0.02065 | -0.04986 | +0.03240 | -0.12349 |
| 1639 | 13,426,688 | +0.07412 | +0.06111 | +0.08216 | +0.04965 |
| 2458 | 20,135,936 | +0.07490 | +0.07524 | +0.09712 | +0.07792 |
| 3277 | 26,845,184 | +0.06413 | +0.06972 | +0.09580 | +0.10416 |
| 4096 | 33,554,432 | +0.08834 | +0.06297 | +0.10189 | +0.08235 |
| 4916 | 40,271,872 | +0.06723 | +0.05574 | +0.07393 | +0.06975 |
| 5735 | 46,981,120 | +0.06499 | +0.05549 | +0.06396 | +0.09080 |
| 6554 | 53,690,368 | +0.07485 | +0.05888 | +0.07388 | +0.08581 |
| 7373 | 60,399,616 | +0.07921 | +0.05266 | +0.06711 | +0.07792 |
| 8192 | 67,108,864 | +0.05788 | +0.03408 | +0.06107 | +0.07465 |
| 9012 | 73,826,304 | +0.04536 | +0.03589 | +0.05159 | +0.06924 |
| 9831 | 80,535,552 | +0.04724 | +0.02408 | +0.04458 | +0.06328 |
| 10650 | 87,244,800 | +0.05139 | +0.02852 | +0.04714 | +0.06180 |
| 11469 | 93,954,048 | +0.06066 | +0.03242 | +0.05115 | +0.06548 |
| 12288 | 100,663,296 | +0.04833 | +0.03200 | +0.05125 | +0.05757 |
| 13108 | 107,380,736 | +0.04576 | +0.02685 | +0.04071 | +0.05201 |
| 13927 | 114,089,984 | +0.04505 | +0.03117 | +0.04039 | +0.05507 |
| 14746 | 120,799,232 | +0.04274 | +0.02709 | +0.04166 | +0.05956 |
| 15565 | 127,508,480 | +0.04069 | +0.02628 | +0.04125 | +0.05023 |
| 16384 | 134,217,728 | +0.03449 | +0.02093 | +0.03589 | +0.04625 |

### Block · 17

| Update | Tokens | mHC | AttnRes | Direct hybrid | MSAR |
| --- | --- | --- | --- | --- | --- |
| 0 | 0 | -0.00045 | +0.01485 | -0.00047 | +0.02441 |
| 820 | 6,717,440 | +0.01725 | -0.00991 | +0.02559 | -0.10146 |
| 1639 | 13,426,688 | +0.06437 | +0.08516 | +0.07380 | +0.05091 |
| 2458 | 20,135,936 | +0.06878 | +0.06413 | +0.07653 | +0.06486 |
| 3277 | 26,845,184 | +0.07624 | +0.05634 | +0.06244 | +0.07221 |
| 4096 | 33,554,432 | +0.07894 | +0.05658 | +0.07367 | +0.07780 |
| 4916 | 40,271,872 | +0.07718 | +0.03727 | +0.06331 | +0.04889 |
| 5735 | 46,981,120 | +0.05864 | +0.03261 | +0.05388 | +0.04293 |
| 6554 | 53,690,368 | +0.06764 | +0.04204 | +0.06329 | +0.04844 |
| 7373 | 60,399,616 | +0.05549 | +0.05509 | +0.06244 | +0.02861 |
| 8192 | 67,108,864 | +0.06541 | +0.04786 | +0.05939 | +0.04520 |
| 9012 | 73,826,304 | +0.05685 | +0.04418 | +0.06598 | +0.03433 |
| 9831 | 80,535,552 | +0.04879 | +0.04075 | +0.05784 | +0.03900 |
| 10650 | 87,244,800 | +0.05147 | +0.04031 | +0.05109 | +0.03502 |
| 11469 | 93,954,048 | +0.05481 | +0.04275 | +0.05207 | +0.04125 |
| 12288 | 100,663,296 | +0.04627 | +0.04221 | +0.05491 | +0.03057 |
| 13108 | 107,380,736 | +0.04595 | +0.03392 | +0.05597 | +0.03233 |
| 13927 | 114,089,984 | +0.04450 | +0.03559 | +0.04664 | +0.03128 |
| 14746 | 120,799,232 | +0.04378 | +0.03503 | +0.04501 | +0.03376 |
| 15565 | 127,508,480 | +0.03876 | +0.02710 | +0.03683 | +0.02347 |
| 16384 | 134,217,728 | +0.04102 | +0.02930 | +0.04417 | +0.02477 |

### AR · 17

| Update | Tokens | mHC | AttnRes | Direct hybrid | MSAR |
| --- | --- | --- | --- | --- | --- |
| 0 | 0 | -0.00020 | +0.01008 | -0.00023 | +0.02018 |
| 820 | 6,717,440 | +0.02348 | +0.01331 | +0.02826 | +0.02515 |
| 1639 | 13,426,688 | +0.04286 | +0.04819 | +0.04412 | +0.04929 |
| 2458 | 20,135,936 | +0.03823 | +0.04689 | +0.04679 | +0.05208 |
| 3277 | 26,845,184 | +0.03096 | +0.02923 | +0.03201 | +0.05291 |
| 4096 | 33,554,432 | +0.04397 | +0.03606 | +0.04349 | +0.06874 |
| 4916 | 40,271,872 | +0.03279 | +0.02330 | +0.03382 | +0.04778 |
| 5735 | 46,981,120 | +0.03275 | +0.03035 | +0.04056 | +0.05076 |
| 6554 | 53,690,368 | +0.02399 | +0.01763 | +0.02329 | +0.04780 |
| 7373 | 60,399,616 | +0.02686 | +0.01181 | +0.03744 | +0.05029 |
| 8192 | 67,108,864 | +0.01961 | +0.00652 | +0.02376 | +0.03890 |
| 9012 | 73,826,304 | +0.02103 | +0.00485 | +0.03245 | +0.03802 |
| 9831 | 80,535,552 | +0.01775 | +0.00484 | +0.01696 | +0.02657 |
| 10650 | 87,244,800 | +0.01410 | +0.00445 | +0.02222 | +0.03495 |
| 11469 | 93,954,048 | +0.01395 | +0.00191 | +0.01813 | +0.02508 |
| 12288 | 100,663,296 | +0.01770 | +0.00557 | +0.02065 | +0.02538 |
| 13108 | 107,380,736 | +0.01580 | -0.00224 | +0.01995 | +0.02326 |
| 13927 | 114,089,984 | +0.01160 | -0.00102 | +0.01657 | +0.02223 |
| 14746 | 120,799,232 | +0.01550 | +0.00041 | +0.01976 | +0.02689 |
| 15565 | 127,508,480 | +0.01780 | +0.00304 | +0.02254 | +0.02424 |
| 16384 | 134,217,728 | +0.01379 | -0.00181 | +0.01749 | +0.02351 |

[Machine-readable comparison](../results/trajectories.json) · [Code](../src/residual_lab/trajectories.py) · [First masked group review](reviews/14-trajectory.md) · [Final paired intervals](validation-effects.md) · [Loss by active time](../docs/figures/nll-minutes.svg)

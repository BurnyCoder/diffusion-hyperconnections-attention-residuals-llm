# Interpreting the measured learning curves

[Observed gains](../trajectories.md) · [Study change log](../amendments.md) · [Validation comparison](../validation-effects.md) · [Run ledger](../progress.md)

## Did the gains result from selecting a favorable checkpoint?

The experiment uses the [scheduled endpoint](../preregistration.md) regardless of validation performance. On the first masked seed, MSAR and AttnRes alone had higher validation loss than standard residuals at the end of warmup. They had lower loss at the next assessment and remained below standard at the remaining recorded points. The mHC and hybrid models also finished with smaller advantages than they had at some earlier observations. Selecting the largest observed improvement would exaggerate the endpoint benefit. Repeated measurements on the same stories are dependent observations.

## Did fewer tokens save GPU time?

For the [first masked group](../trajectories.md#time-to-the-standard-models-final-loss), each alternative first reached the standard model’s final validation loss before the last scheduled update. Every alternative took longer in active time than the standard model did to reach that reference. Active time includes validation. The [T01 interruption](../amendments.md) further increased wall time. Neither time is a hardware-independent measure of arithmetic work. Different kernels, target counts, input views, initialization and the shared learning-rate schedule may affect these comparisons.

These are descriptions of one training recipe on one device. The reference itself depends on the baseline, the grid is coarse, and an intermediate checkpoint could cross the reference between measurements and recede. Stopping one model earlier would also leave its learning-rate decay unfinished. No model is selected from these curves. Test panels remain sealed at the time of this review.

## How could an error enter?

The [independent reconstruction](../../tests/test_validation_archive.py) groups runs by objective and seed from the run matrix. It computes the means from all archived token log probabilities, subtracts them, and checks the first eligible observation against the original active-time record. [Adversarial fixtures](../../tests/test_trajectories.py) include a transient crossing, a match introduced by rounding, a missing measurement, a wrong step and a decreasing clock. The timing check relies on the recorded clock. It does not validate the clock against an external timer.

[Wang’s autoregressive study](https://aclanthology.org/2026.babylm-main.68.pdf#page=5) compares development loss at equal exposure and separately interpolates behavioral metrics at matched loss. Here the reference comes only from validation likelihood. This analysis cannot establish any improvement in reasoning behavior.

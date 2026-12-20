# Initial execution review

[Implementation at first execution](https://github.com/BurnyCoder/hyperconnections-attention-residuals-diffusion-llm/tree/implementation-v1) · [Initial Hub publication](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm/commit/8a2a7aecb6a8dcffa6e95d4824a88291849145f7)

The [first test pass](../../results/attempts/verification-1797725499497969600.json) stopped at a failed mask-mass check. The fixture used a single-precision sum on the last array axis. [NumPy documents layout-dependent rounding](https://numpy.org/doc/stable/reference/generated/numpy.sum.html#notes). Comparing every FP32 weight against the independently reconstructed indicator divided by its count yields exact equality. The correction tests that equality directly and accumulates the separate mass check in FP64 with a tighter tolerance. The training objective stays unchanged.

The code already tested the Sinkhorn derivative and additive gradient replay, nonzero asymmetric convolution taps, permitted and forbidden receptive fields, exact reference continuation laws and interrupted optimizer restoration. Extend the GPU checks to compare graphed and direct BF16 scoring and sampling on consecutive batches from all three families. This protects against stale caches, an error that a single batch could conceal.

The uncalibrated time projection now uses the original unrounded step times. Summing individually rounded display rows had understated the planning example by less than a minute. This affects no measured time, model update or proposal to select a different setting. No comparative training, held-out scoring or tier selection preceded this change.

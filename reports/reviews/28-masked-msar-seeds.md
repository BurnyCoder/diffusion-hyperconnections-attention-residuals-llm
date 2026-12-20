# Can we count on the masked MSAR gain?

[Matched validation differences](../validation-effects.md) · [Per-run time and memory](../compute.md) · [Original comparison](../preregistration.md) · [MSAR architecture](../architecture.md)

## A reversal on the same stories

The final masked MSAR checkpoint had lower continuation loss than the direct hybrid on [the first seed](../../results/T37/train.json) and higher loss on [the second](../../results/T39/train.json). The paired interval for the mean difference includes zero at this stage. Neither selecting the first checkpoint nor reporting only the pooled direction describes the evidence well. Changing the training seed also changes data order, cropping, initialization and corruption. We have no intervention that isolates one of those sources of variation.

The direct hybrids are [T01](../../results/T01/train.json) and [T13](../../results/T13/train.json). Each comparison holds the seed, training budget, monitored stories and scoring policy fixed. The same stories appear in both comparisons. Resampling paired stories measures uncertainty conditional on the fitted checkpoints. A narrow interval alone could not demonstrate insensitivity to training randomness. See the [uncertainty guidance](https://neurips.cc/public/guides/PaperChecklist).

## Which observations agreed?

On [both frozen MSAR checkpoints](../interventions.md), uniform depth weights, copies of the original source in place of the convolved views and simple averaging of the retrieved views each increased continuation loss when applied separately. I recomputed these differences and percentile limits from the archived log probabilities for [T37](../../results/T37/) and [T39](../../results/T39/). The [T39 replay](../../results/T39/hub-replay.json) also recovered the archived first validation batch. Learned solutions can depend on their internal operations without consistently outperforming a different architecture.

The [second standard checkpoint](../../results/T15/train.json) and its [GPU replay](../../results/T15/hub-replay.json) complete a further paired comparison. Both the direct hybrid and MSAR had lower validation loss than standard residuals on each of the first two seeds. See the [standard-minus-hybrid and standard-minus-MSAR rows](../validation-effects.md). Standard residuals reached their final scores in much less training time. Equal numbers of updates and equal wall time answer different questions.

MSAR took less active time and recorded less peak tensor allocation than the direct hybrid in each matched pair. The [training queue](../../src/residual_lab/cli.py) runs configurations in a fixed order. The [cleanup code](../../src/residual_lab/engine.py) can release unused CUDA memory without starting a fresh Python process. The [process measurements](../../src/residual_lab/state.py) include resident host memory that may persist across runs. See the [psutil memory definitions](https://psutil.io/faq/) and [PyTorch CUDA memory accounting](https://docs.pytorch.org/docs/stable/notes/cuda.html#memory-management). These measurements describe this queue. They do not identify the standalone memory requirement of each architecture.

## Reporting change

After observing the reversal, we added a [descriptive flag](../../src/residual_lab/highlights.py) to the rolling validation summary. It uses each named comparison's available matched seed estimates before rounding. At least one strictly positive and one strictly negative estimate are required. A tie is insufficient. The [tests](../../tests/test_highlights.py) cover a reversal even when the average has a positive document interval. No endpoint, model, statistical test, run order or held-out decision rule changed.

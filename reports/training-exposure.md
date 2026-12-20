# How much training text do the seeds share?

The [locked schedule](../results/schedule.json) assigns **1,048,576 distinct stories per seed** from 2,581,043 eligible stories. Each crop contains 128 tokens. The schedules together cover 2,040,833 distinct stories. These counts describe the fixed inputs, including runs still pending. [Progress](progress.md) records execution separately.

All architectures within a seed read the same ordered [window coordinates](../src/residual_lab/train.py). Different seeds change the selected stories, their order, the starting positions, initialization and diffusion corruption. A seed difference therefore cannot be attributed to initialization alone.

| Seeds | Shared stories | Story share | Same crop | Shared token positions | Token share |
| --- | --- | --- | --- | --- | --- |
| 17 + 29 | 425,898 | 40.62% | 15,453 | 44,233,417 | 32.96% |
| 17 + 43 | 426,006 | 40.63% | 15,135 | 44,237,806 | 32.96% |
| 29 + 43 | 425,813 | 40.61% | 15,014 | 44,244,021 | 32.96% |
| 17 + 29 + 43 | 172,822 | 16.48% | 1,332 | 16,046,666 | 11.96% |

A shared story has the same source row. A matching crop has the same row and start offset. A shared token position also allows partially overlapping crops of the same story. Both shares use the size of one complete seed schedule as denominator. The last row is the intersection of all schedules. These counts say nothing about similar phrases on different rows.

| Schedules containing story | Stories |
| --- | --- |
| 0 | 540,210 |
| 1 | 1,108,760 |
| 2 | 759,251 |
| 3 | 172,822 |

The checks require retained source IDs in the [training split](https://huggingface.co/datasets/karpathy/tinystories-gpt4-clean/blob/0397e27157956705a0260709da3095bb9c43d6a7/README.md), consistent offsets and in-bounds windows without repetition within a seed. They compare [frozen artifact hashes](../results/data/manifest.json) before loading training coordinates. No held-out tokens enter this audit. The [cross-split screening](../src/residual_lab/overlap.py) addresses a different question.

This descriptive audit was added during training. [Bouthillier et al., Appendix C](https://arxiv.org/pdf/2103.03098#page=15) discuss matching sources of variation across methods. Our [document intervals](preregistration.md#main-hypothesis-and-decision) condition on the trained checkpoints. Their width cannot measure uncertainty across retraining or across new corpus splits.

[Raw counts](../results/data/exposure.json) · [Calculation](../src/residual_lab/exposure.py) · [Set-intersection checks](../tests/test_exposure.py)

Run `uv run python -m residual_lab.exposure` after rebuilding the training data. Run `uv run reslab render` to regenerate this table from the published counts.

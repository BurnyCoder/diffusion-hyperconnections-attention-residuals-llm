# How much training text do the seeds share?

The [locked schedule](../results/schedule.json) assigns **1,048,576 distinct stories per seed** from 2,581,043 eligible stories. Each crop contains 128 tokens. The schedules together cover 2,040,833 distinct stories. These counts include every scheduled crop. [Progress](progress.md) records execution separately.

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

The checks require retained source IDs in the [training split](https://huggingface.co/datasets/karpathy/tinystories-gpt4-clean/blob/0397e27157956705a0260709da3095bb9c43d6a7/README.md), consistent offsets and in-bounds windows without repetition within a seed. They compare [frozen artifact hashes](../results/data/manifest.json) before loading training coordinates. The schedule comparison uses only training coordinates. The separate target check below examines held-out endings. The [cross-split screening](../src/residual_lab/overlap.py) compares documents before training.

This descriptive audit was added during training. [Bouthillier et al., Appendix C](https://arxiv.org/pdf/2103.03098#page=15) discuss matching sources of variation across methods. Our [document intervals](preregistration.md#main-hypothesis-and-decision) condition on the trained checkpoints. Their width cannot measure uncertainty across retraining or across new corpus splits.

[Raw counts](../results/data/exposure.json) · [Calculation](../src/residual_lab/exposure.py) · [Set-intersection checks](../tests/test_exposure.py)

Run `uv run python -m residual_lab.exposure` after rebuilding the training data. Run `uv run reslab render` to regenerate this table from the published counts.

## Exact continuation overlap

A post hoc check found 0 exact matches for 3,328 complete 32-token endings from validation, story test and web text across 305,135,616 eligible training positions (seeds 17, 29, 43). Shorter phrases and paraphrases can still overlap.

| Seed | Panel | Documents | Affected | Occurrences | Whole windows |
| --- | --- | --- | --- | --- | --- |
| 17 | Story validation | 256 | 0 | 0 | 0 |
| 17 | TinyStories test | 2048 | 0 | 0 | 0 |
| 17 | FineWeb-Edu | 1024 | 0 | 0 | 0 |
| 29 | Story validation | 256 | 0 | 0 | 0 |
| 29 | TinyStories test | 2048 | 0 | 0 | 0 |
| 29 | FineWeb-Edu | 1024 | 0 | 0 | 0 |
| 43 | Story validation | 256 | 0 | 0 | 0 |
| 43 | TinyStories test | 2048 | 0 | 0 | 0 |
| 43 | FineWeb-Edu | 1024 | 0 | 0 | 0 |

Within a seed, each design is assigned the same crops. We scan them once per seed. Each of the 1,048,576 training crops contributes 97 candidate starts, including the first and last. A key derived from the first and last four tokens filters candidates. We verify every token of each candidate. Affected counts documents whose complete scored ending appeared anywhere inside a training crop. Occurrences counts all such hits. Whole windows counts affected documents with matching prefix and target together. The check covers the scheduled training inputs and excludes unused raw stories and separate tokenizer training. No score was filtered.

[Post hoc plan](amendments.md#exact-target-overlap-after-the-first-held-out-results) · [First two seeds](../results/first-wave/target-overlap.json) · [Exact substring precedent](https://aclanthology.org/2022.acl-long.577/) · [Counts and coordinates](../results/data/target-overlap.json) · [Search](../src/residual_lab/target_overlap.py) · [Brute-force tests](../tests/test_target_overlap.py)

To repeat this check with the prepared data, run `uv run python -m residual_lab.target_overlap` followed by `uv run reslab render`.

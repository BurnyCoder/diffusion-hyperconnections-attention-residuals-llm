# Review before resuming the registered run matrix

20 December 2026 · [Protocol](../amendments.md#completing-the-registered-matrix-after-seeing-test-scores) · [Run order](../../config/runs.csv) · [First analysis](../../results/first-wave/analysis.json)

## Scope and potential selection

I compared the requested continuation with the committed run order and the actual [first checkpoint freeze](../../results/frozen-checkpoints.json). The [fixed suffix](../../config/continuation.json) is exactly the complement in execution order. It retains all residual paths in the missing autoregressive group and the entire final seed. A positive first result could influence a decision to continue. The design disallows selecting which model to add or adjusting the schedule based on scores. The decision to continue itself occurred after disclosure. Interpreting repeated use of these documents as a fresh blind evaluation would overstate the evidence. See [COS](https://www.cos.io/initiatives/prereg) and [Dwork et al.](https://arxiv.org/abs/1506.02629).

## Checks against changes to the experiment

- [Training code identity](../../src/residual_lab/state.py) covers the model, loss, optimizer implementation, scoring code, dependencies, settings and ordered matrix. It matches the [training preflight](../../results/verification.json). The original [schedule](../../results/schedule.json) fixes the horizon. No optimizer, masking, architecture, seed, example filter or scoring policy is tuned in the continuation.
- The [queue](../../src/residual_lab/cli.py) checks historical file digests, skips completed jobs, runs validation controls and requires [a separate freeze](../../src/residual_lab/evaluate.py) before scoring the continuation. [Tests](../../tests/test_continuation.py) check missing rows, altered checkpoints and changes to prior evidence. [Archive verification](../../src/residual_lab/score_audit.py) uses the correct freeze for each model.
- The [overlap audit](../training-exposure.md#exact-continuation-overlap) now scans every seed’s scheduled input crops. Its [first record](../../results/first-wave/target-overlap.json) and [expanded record](../../results/data/target-overlap.json) remain separate. No complete ending matched in any scheduled crop. This does not exclude semantic overlap, tokenizer exposure or shorter shared sequences. No item was removed.
- [Hub replay](../../src/residual_lab/reproduce.py) compares a validation batch. [Browser verification](../../src/residual_lab/browser_verify.py) uses a separate fixed prompt, both short and long inputs and the same published inference graphs. Neither is a scored outcome or a method for selecting which weights to keep.

## Falsification and limitations

Recompute standard minus hybrid within each objective and seed, then subtract the autoregressive gain from the masked gain on the same documents. A missing term means no estimate for that seed. The [registered decision](../preregistration.md) requires sign consistency and an interval excluding zero in that direction. Reversal uses the symmetric rule. Any other complete outcome is mixed or uncertain. The [independent reconstruction](../../tests/test_heldout_reproduction.py) checks per-document scores and pairing from archived token probabilities, including a case where unmatched pooling would reverse the result.

The document interval conditions on weights. It cannot resolve the variability of retraining from a small number of seeds. Absolute loss, incremental gain, the interaction beyond addition, transfer and speed answer different questions. Fixed job order and system activity limit timing comparisons. Synthetic reasoning probes permit shortcuts. [NeurIPS reporting guidance](https://neurips.cc/public/guides/PaperChecklist) motivates retaining negative, incomplete and inconsistent comparisons alongside favorable ones.

## Release check after T20

The [first resumed checkpoint](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm/tree/b065e3a517644e69926db252b7989496071030c3/checkpoints/T20) was uploaded successfully. Its verification download failed because the default nested cache path exceeded the [Windows path limit](https://learn.microsoft.com/en-us/windows/win32/fileio/maximum-file-path-limitation). A repeat download using the [Hub local directory option](https://huggingface.co/docs/huggingface_hub/guides/download) matched the [exported weight digest](../../results/T20/train.json). The [replay code](../../src/residual_lab/reproduce.py) now uses that shorter layout with revision pinning and the same content checks. This affected publication only. The original weights and validation trajectory were retained.

# Pre-execution design review

20 December 2026 • [registered snapshot](https://github.com/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm/tree/bf0b68d84efb5171a6ad8875f1fb3d6271bde65d). This is an adversarial self-review, with the original papers and released source as the reference. No study model, mock accuracy or score was used.

## Could the headline claim be wrong even if the primary estimate is positive?

Yes. The relative contrast D can be positive when both procedures get worse. For example, gains −0.01 and −0.02 give D = 0.01. Always show both gains and require positive masked gain for an absolute benefit claim. A favorable D is also compatible with purely additive component effects. Report the component interaction S separately. The [Qin table](https://arxiv.org/html/2610.13630v1#S4.SS4) gives S = −0.021 from the rounded four cells. This checks the sign convention.

Three training seeds cannot provide strong frequentist evidence across optimizations. One sampled document is the resampling unit for each corpus, using paired predictions. Report individual seeds and conditional document intervals. Paired reasoning trials must be resampled by pair. Several checkpoints for the same seed cannot stand in for independent runs. Missing primary cells prevent the planned decision.

## What shortcuts would threaten validity?

- **Labels in the model input.** In block training, even a correct attention mask can be bypassed by convolutions across the packed views. Perturb both clean targets and preceding noisy values after fixing the legitimately visible inputs. Check nonzero asymmetric taps, logits, gradients and batch boundaries against an explicit construction. See [FLARE](https://arxiv.org/pdf/2606.01774v2#page=34).
- **Sequence length as a label.** Do not expose padding, true endings or EOS locations. AR has one start ID. Test the shift on the 96th context token. Keep diffusion's continuation fully masked before the first score. A different confidence ordering changes the distribution. Check [DUEL](https://arxiv.org/html/2603.01367v3#S3) by exhaustive short examples.
- **Contamination.** Restrict web pages by registrable domain. Keep test and validation higher priority than training and drop conflicting web pages. Verify reference spans after hash lookup. Normalize only for comparison. Screen before fitting the tokenizer. Never choose data or checkpoints after viewing test results.
- **Hidden extra compute.** The 6.55M hybrid has about 7.3% more parameters than the 6.10M standard model. The number of targets per source window differs by objective. Report those counts and clean passes. The matched backbone estimates the effect of replacing the architecture under this recipe. It cannot isolate added capacity.
- **Weak controls.** Do not call a frozen read removal a retraining ablation. Uniform weights, route swaps and removed context answer different questions. Masked role swaps should use a separate calibration panel. With the MSAR zero-convolution initialization, a test checking only initial logits can pass even if context is never used.
- **Selection and feasibility.** Recalculate all 45 rows with the same tier. No adjusted endpoint per family. Runs are ordered, so thermal drift and system load could affect timings. Record them. Fixed-data comparisons must not be interpreted as matched wall time. Hold-out scoring stays locked during restarts.

## Resolution before implementation

Include the failure tests above. Use the fixed [machine matrix](../../config/runs.csv), [design](../architecture.md) and [protocol](../preregistration.md). The order is deliberately masked, block, AR. Reporting the masked-versus-AR analysis first does not prescribe chronological execution. The original matrix-only timing example and the expanded budget should never be combined. Public data cards and licenses should be cited without bundling text corpora.

The TinyStories and FineWeb-Edu downloads match their [published story](https://huggingface.co/api/datasets/karpathy/tinystories-gpt4-clean/tree/0397e27157956705a0260709da3095bb9c43d6a7) and [web](https://huggingface.co/api/datasets/HuggingFaceFW/fineweb-edu/tree/87f09149ef4734204d70ed1d046ddc9ca3f2b8f9/sample/10BT) file digests. Source IDs, split boundaries, digests and complete selection metadata will accompany the data preparation report.

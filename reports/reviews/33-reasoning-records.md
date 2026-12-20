# Review of the first held-out evaluation

[Freeze before scoring](../../results/frozen-checkpoints.json) · [Evaluation](../../results/T01/evaluation.json) · [Endpoint tables](../endpoints.md) · [Protocol disclosure](../amendments.md#preserving-context-removed-prompts-during-evaluation)

## Could the question or its answer have changed?

The independent audit rejected the first archive. The discrepancy was confined to a single field. The [earlier writer](https://github.com/BurnyCoder/hyperconnections-attention-residuals-diffusion-llm/blob/05fdea662285afe6a405696da4757b9344a97ce2/src/residual_lab/evaluate.py) evaluated prompts, recorded the scores, then [assigned a new value to an existing dictionary key](https://docs.python.org/3/library/stdtypes.html#mapping-types-dict). The condition name for a control coincides with the input field that holds its text. Our initial synthetic archive lacked that text field and missed the collision.

The [recovery code](../../src/residual_lab/question_recovery.py) compared each archived record with the frozen corpus, then matched every original prompt, ordered answer pair and score vector with its [contemporaneous log](../../results/attempts/T01-reasoning-log.txt) in length-grouped evaluation order. The [checksum record](../../results/attempts/T01-reasoning.json) binds the original bytes, recovered bytes and unchanged evaluation summary. The [tests](../../tests/test_score_audit.py) now exercise the production summarizer with actual text in the control field and require rejection of altered inputs, altered wins and missing or reordered log entries.

The [separate replay](../../results/T01/score-check.json) verified the log probabilities, predicted IDs against target labels, reveal order constraints, paired decisions, coin draws, intervals, generated output decoding, repetition and timing summaries. This checks arithmetic on the archived outputs. It does not independently derive the logits from the model. To verify after preparing the same corpus, run `uv run python -m residual_lab.question_recovery` and `uv run python -m residual_lab.score_audit T01`. Neither reruns inference.

## What the first test can tell us

There is no matched architecture comparison from the first checkpoint alone. The [reasoning breakdown](../endpoints.md#reasoning-controls) shows a large difference between location and container changes. Only one candidate location occurs in the location-change prompts, while both occur in the container-change prompts. A strong average across the two subsets cannot identify reliable multi-step reasoning. The [shortcut check](06-reasoning-cues.md) and [pre-test disclosure](../amendments.md) anticipate this limitation. The primary outcome remains masked versus autoregressive improvement on held-out stories, with the original seed-coverage requirement.

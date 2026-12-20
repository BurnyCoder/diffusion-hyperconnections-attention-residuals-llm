# Review of reporting before held-out evaluation

The [reporting amendment](../amendments.md#20-december-2026--reporting-partial-held-out-coverage) was added during training of the second seed. No final evaluation had been opened. This review concerns how scores will be presented. It does not supply test evidence.

## Can one completed comparison become a premature verdict?

The [analysis](../../src/residual_lab/analysis.py) requires all registered seeds for a decision. A single completed contrast can be displayed only with its own denominator. Different comparisons within one objective can temporarily cover different seeds. The [summary](../../src/residual_lab/outcomes.py) displays each count and leaves a dash when a contrast is absent. A partially paired difference in gains remains unresolved. The primary panel is TinyStories. The educational web panel and its ASCII subset reuse documents and cannot be treated as independent replications.

The paired interval resamples documents after averaging contrasts across matched seeds. It does not capture uncertainty from retraining. The seed standard deviation is shown separately. No significance adjustment or extra hypothesis test was introduced. See the [original decision rule](../preregistration.md#main-hypothesis-and-decision) and [NeurIPS guidance](https://neurips.cc/public/guides/PaperChecklist).

## Which errors did the checks cover?

The [report tests](../../tests/test_endpoints.py) exercise missing and unequal seed counts, signed effects, a mixed result, explicit zeros, different seed-key types after serialization, and unedited generated text. [Archive checks](../../tests/test_score_audit.py) separately exercise the token order, paired controls, latency records and their association with a frozen checkpoint. The [research log](../experiments/experiments.md) adds a separate held-out section for each evaluated model, preserving the original validation example.

An isolated layout exercise with synthetic rows exposed insufficient space for the longer primary conclusion on the first and results pages and on the social figure. Shorter prose and an adjusted figure height resolved it. The complete simulated layout then passed the same overflow checks as a release. Simulated values are excluded from the repository. This check cannot substitute for validating the real scores and their manifests after the checkpoint set is frozen.

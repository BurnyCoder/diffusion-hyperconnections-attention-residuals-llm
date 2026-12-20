# Protocol amendments

Record date, stage, changed rule, reason, data already accessed and affected jobs. The initial register is [preregistration.md](preregistration.md). No amendments at registration.

## 20 December 2026 · MSAR implementation before the first MSAR run

The [operator measurements](../results/engineering/msar-operators.json) and [derivation](reviews/04-msar-operators.md) support evaluating the low-memory GPU implementation of the same four-view filters and depth read. The decision uses synthetic inputs and timing, with T01 training and validation available. Part of the timing work overlapped that first run on the same laptop. The study has no MSAR training or held-out scores at this decision. The first hybrid used unchanged operations. Retain its [original verification](../results/checks/before-msar.json) and source identity.

Permit the [optimized path](../src/residual_lab/msar_gpu.py) for MSAR only if the [full preflight](../results/verification.json) passes, including forward and backward parity at nonzero filters and queries, cache isolation, generation and training graph replay. Otherwise resolve numerical failures or keep the reference path before MSAR training. Record the added source digest for all later training runs. Preserve the locked schedule, seeds, token order, architectures, evaluation boundaries and analysis. Speed measurements describe the actual implementations. They do not isolate an algorithmic speed advantage.

## 20 December 2026 · T01 operational interruption

The [attempt record](../results/attempts/T01-telemetry.json) preserves the extra updates after the verified checkpoint and before a Windows replacement failure on the live dashboard file. The file writer now retries transient sharing failures. If the live display remains blocked it retains its previous snapshot. All checkpoint, evidence and configuration writes still fail on persistent errors. See [Windows sharing modes](https://learn.microsoft.com/en-us/windows/win32/api/fileapi/nf-fileapi-createfilew).

Resume at the saved optimizer state and regenerate the same sample coordinates. Retain the extra wall time separately. No parameters, data choices, objectives or analysis rules changed. Only validation, training and timing were accessible. The final panels remain sealed.

The [replay check](../results/attempts/T01-replay.json) matched the logged loss, gradient norm and learning rate on every replayed update. This checks the recorded precision of these scalars. It does not establish bitwise equality of model parameters.

## 20 December 2026 · Extra reasoning breakdown before evaluation

During T01 training we inspected the frozen synthetic prompts and their answer keys for lexical shortcuts. Training and validation observations existed. No model had scored the reasoning prompts, story test or web panel. This check is an addition after registration. It changes no prompts, answer keys, data selection, training or decision criterion.

Keep the original single-fact and combined two-fact scores. For each checkpoint additionally split the two-fact task by the already stored change field. A change to a location leaves one candidate location in the text. A change to the container leaves both candidate locations in the text. Record intact, removed and random-control performance for both subsets using the same paired intervals. The random-control rows must be subsets of the original draws. Label these breakdowns descriptive. They cannot establish a causal effect of word overlap because the templates and changed facts differ. [Motivation from prior work on shortcuts](https://aclanthology.org/P19-1334/) · [Probe generator](../src/residual_lab/probes.py)

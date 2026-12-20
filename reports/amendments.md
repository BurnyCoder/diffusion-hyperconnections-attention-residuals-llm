# Protocol amendments

Record date, stage, changed rule, reason, data already accessed and affected jobs. The initial register is [preregistration.md](preregistration.md). No amendments at registration.

## 20 December 2026 · T01 operational interruption

The [attempt record](../results/attempts/T01-telemetry.json) preserves the extra updates after the verified checkpoint and before a Windows replacement failure on the live dashboard file. The file writer now retries transient sharing failures. If the live display remains blocked it retains its previous snapshot. All checkpoint, evidence and configuration writes still fail on persistent errors. See [Windows sharing modes](https://learn.microsoft.com/en-us/windows/win32/api/fileapi/nf-fileapi-createfilew).

Resume at the saved optimizer state and regenerate the same sample coordinates. Retain the extra wall time separately. No parameters, data choices, objectives or analysis rules changed. Only validation, training and timing were accessible. The final panels remain sealed.

The [replay check](../results/attempts/T01-replay.json) matched the logged loss, gradient norm and learning rate on every replayed update. This checks the recorded precision of these scalars. It does not establish bitwise equality of model parameters.

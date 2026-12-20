# Research observations

[Earlier work](../literature-review.md) establishes the residual mechanisms individually. The [design review](../reviews/01-design.md) identifies hidden-state leakage and conditional uncertainty. The local trainer needs the [pre-1.0 Tokenizers API](https://github.com/huggingface/tokenizers/issues/2526) and explicit UTF-8 bytes for comparison hashes. The tokenizer uses the referenced release in the lock file.

- [T01](T01/learnings.md) · Validation loss changed by -6.33526 nats per token from initialization to update 16,384. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.
- [T37](T37/learnings.md) · Validation loss changed by -6.33393 nats per token from initialization to update 16,384. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.
- [T03](T03/learnings.md) · Validation loss changed by -6.29911 nats per token from initialization to update 16,384. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.
- [T05](T05/learnings.md) · Validation loss changed by -6.31119 nats per token from initialization to update 16,384. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.
- [T07](T07/learnings.md) · Validation loss changed by -6.33390 nats per token from initialization to update 16,384. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.
- [T09](T09/learnings.md) · Validation loss changed by -6.57247 nats per token from initialization to update 16,384. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.
- [T43](T43/learnings.md) · Validation loss changed by -6.52820 nats per token from initialization to update 16,384. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.
- [T10](T10/learnings.md) · Validation loss changed by -6.52783 nats per token from initialization to update 16,384. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.
- [T11](T11/learnings.md) · Validation loss changed by -6.54229 nats per token from initialization to update 16,384. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.
- [T12](T12/learnings.md) · Validation loss changed by -6.56930 nats per token from initialization to update 16,384. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.
- [T08](T08/learnings.md) · Validation loss changed by -6.95472 nats per token from initialization to update 16,384. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.
- [T38](T38/learnings.md) · Validation loss changed by -6.94033 nats per token from initialization to update 16,384. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.
- [T02](T02/learnings.md) · Validation loss changed by -6.93700 nats per token from initialization to update 16,384. This describes one checkpoint trajectory. A difference between residual designs needs the matched comparator.

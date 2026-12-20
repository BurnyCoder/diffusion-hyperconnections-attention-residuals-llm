# MSAR implementation decision

[Hardware and test record](../../results/verification.json) · [Earlier schedule and archive](../../results/checks/before-msar.json) · [Numerical derivation](04-msar-operators.md) · [Source and test revision](https://github.com/BurnyCoder/hyperconnections-attention-residuals-diffusion-llm/tree/5afd7d4cfde0f826633aa260f6a6910201f63048)

The [complete-model checks](../../tests/test_msar_fast.py) used nonzero learned filters and queries to exercise both cross-token and cross-layer mixing. They compared all parameter gradients and outputs with the direct PyTorch expression for masked, block and autoregressive layouts. They also compared cached predictions with full legal histories. Repeated provisional block reads left the clean history intact. The directed test on the filter backward pass checks for an illicit derivative to the simultaneous clean target.

The [scoring check](../../tests/test_acceleration.py) compared changing inputs, autoregressive and denoising generation, cached state and graph replay. The [training replay check](../../tests/test_runner.py) compared the updated parameter tensors after multiple steps. All tests passed, with no skipped checks. These tests exercise representative inputs. They provide no general equality proof or forecast of downstream quality. The [operator benchmark](../../results/engineering/msar-operators.json) measures isolated kernels. End-to-end throughput must be measured again on each actual training run.

**Decision before T37.** Enable the verified FP32 filter and depth-read operations in the MSAR paths. Keep the other residual operations as used in T01, retain the original registered plan, and run the multi-stream alternative second as requested. No held-out scoring has occurred.

# Parameter counts per model

The five designs span **6.10–6.55M parameters**. Each table uses the first masked checkpoint of that design. The [builder](../src/residual_lab/engine.py) selects the same network for a given residual design regardless of the objective or seed. The [run matrix](../README.md#ordered-run-matrix) lists all 45 runs and their recorded status.

The [training code](../src/residual_lab/train.py) sums the number of elements in [PyTorch model parameters](https://docs.pytorch.org/docs/stable/generated/torch.nn.Module.html#torch.nn.Module.parameters). The [optimizer](../src/residual_lab/objective.py) includes every named parameter. The [Transformer](../src/residual_lab/model.py) reuses the text rows of the input embedding to predict the next token or fill a blank. Its 786,432 entries count once, including the input-only start and mask rows. The count excludes fixed position and attention buffers, gradients, cached activations and optimizer state.

For an independent check, we verify the SHA-256 digest of each reference checkpoint and sum the products of its [Safetensors dimensions](https://huggingface.co/docs/safetensors/metadata_parsing). The star in a name stands for repeated layer indices. All stored weight tensors use FP32. Count and memory usage are different measurements. See [training resources](progress.md).

Run `uv run reslab render` to rebuild these tables from the [shape inventory](../results/parameters.json) and check every completed training total. With the reference exports under `RESLAB_HOME/models/<ID>/model.safetensors`, `uv run python -m residual_lab.parameters` rebuilds that inventory. The [tests](../tests/test_parameters.py) compare every locally available trained checkpoint to its reference.

## Standard · T03

[Training record](../results/T03/train.json) · [Weight file](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm/tree/main/checkpoints/T03)

| Tensor group | Shape | Copies | Parameters |
| --- | --- | --- | --- |
| `blocks.*.attn_norm.weight` | 192 | 12 | 2,304 |
| `blocks.*.down.weight` | 192 × 512 | 12 | 1,179,648 |
| `blocks.*.ff_norm.weight` | 192 | 12 | 2,304 |
| `blocks.*.out.weight` | 192 × 192 | 12 | 442,368 |
| `blocks.*.qkv.weight` | 576 × 192 | 12 | 1,327,104 |
| `blocks.*.up.weight` | 1024 × 192 | 12 | 2,359,296 |
| `embed.weight` | 4096 × 192 | 1 | 786,432 |
| `norm.weight` | 192 | 1 | 192 |
| **Total** |  |  | **6,099,648** |

## AttnRes · T05

[Training record](../results/T05/train.json) · [Weight file](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm/tree/main/checkpoints/T05)

| Tensor group | Shape | Copies | Parameters |
| --- | --- | --- | --- |
| `blocks.*.attn_norm.weight` | 192 | 12 | 2,304 |
| `blocks.*.down.weight` | 192 × 512 | 12 | 1,179,648 |
| `blocks.*.ff_norm.weight` | 192 | 12 | 2,304 |
| `blocks.*.out.weight` | 192 × 192 | 12 | 442,368 |
| `blocks.*.qkv.weight` | 576 × 192 | 12 | 1,327,104 |
| `blocks.*.up.weight` | 1024 × 192 | 12 | 2,359,296 |
| `embed.weight` | 4096 × 192 | 1 | 786,432 |
| `norm.weight` | 192 | 1 | 192 |
| `queries` | 25 × 192 | 1 | 4,800 |
| **Total** |  |  | **6,104,448** |

## MSAR · T37

[Training record](../results/T37/train.json) · [Weight file](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm/tree/main/checkpoints/T37)

| Tensor group | Shape | Copies | Parameters |
| --- | --- | --- | --- |
| `blocks.*.attn_norm.weight` | 192 | 12 | 2,304 |
| `blocks.*.down.weight` | 192 × 512 | 12 | 1,179,648 |
| `blocks.*.ff_norm.weight` | 192 | 12 | 2,304 |
| `blocks.*.out.weight` | 192 × 192 | 12 | 442,368 |
| `blocks.*.qkv.weight` | 576 × 192 | 12 | 1,327,104 |
| `blocks.*.up.weight` | 1024 × 192 | 12 | 2,359,296 |
| `embed.weight` | 4096 × 192 | 1 | 786,432 |
| `norm.weight` | 192 | 1 | 192 |
| `readers.*.alpha_pre` | 1 | 23 | 23 |
| `readers.*.bias_pre` | 4 | 23 | 92 |
| `readers.*.proj_pre` | 768 × 4 | 23 | 70,656 |
| `readers.*.query` | 4 × 192 | 23 | 17,664 |
| `writers.*.taps.0` | 192 × 1 × 4 | 24 | 18,432 |
| `writers.*.taps.1` | 192 × 1 × 8 | 24 | 36,864 |
| `writers.*.taps.2` | 192 × 1 × 12 | 24 | 55,296 |
| **Total** |  |  | **6,298,675** |

## mHC · T07

[Training record](../results/T07/train.json) · [Weight file](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm/tree/main/checkpoints/T07)

| Tensor group | Shape | Copies | Parameters |
| --- | --- | --- | --- |
| `blocks.*.attn_norm.weight` | 192 | 12 | 2,304 |
| `blocks.*.down.weight` | 192 × 512 | 12 | 1,179,648 |
| `blocks.*.ff_norm.weight` | 192 | 12 | 2,304 |
| `blocks.*.out.weight` | 192 × 192 | 12 | 442,368 |
| `blocks.*.qkv.weight` | 576 × 192 | 12 | 1,327,104 |
| `blocks.*.up.weight` | 1024 × 192 | 12 | 2,359,296 |
| `embed.weight` | 4096 × 192 | 1 | 786,432 |
| `mixers.*.bias` | 24 | 24 | 576 |
| `mixers.*.proj` | 24 × 768 | 24 | 442,368 |
| `mixers.*.scales` | 3 | 24 | 72 |
| `norm.weight` | 192 | 1 | 192 |
| **Total** |  |  | **6,542,664** |

## Direct hybrid · T01

[Training record](../results/T01/train.json) · [Weight file](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm/tree/main/checkpoints/T01)

| Tensor group | Shape | Copies | Parameters |
| --- | --- | --- | --- |
| `blocks.*.attn_norm.weight` | 192 | 12 | 2,304 |
| `blocks.*.down.weight` | 192 × 512 | 12 | 1,179,648 |
| `blocks.*.ff_norm.weight` | 192 | 12 | 2,304 |
| `blocks.*.out.weight` | 192 × 192 | 12 | 442,368 |
| `blocks.*.qkv.weight` | 576 × 192 | 12 | 1,327,104 |
| `blocks.*.up.weight` | 1024 × 192 | 12 | 2,359,296 |
| `embed.weight` | 4096 × 192 | 1 | 786,432 |
| `mixers.*.bias` | 24 | 24 | 576 |
| `mixers.*.proj` | 24 × 768 | 24 | 442,368 |
| `mixers.*.scales` | 3 | 24 | 72 |
| `norm.weight` | 192 | 1 | 192 |
| `queries` | 25 × 192 | 1 | 4,800 |
| **Total** |  |  | **6,547,464** |

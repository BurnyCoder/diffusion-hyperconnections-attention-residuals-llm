# Chat with the trained checkpoints

[Open model chat](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html) · [Local chat](http://127.0.0.1:8765/chat.html) · [Run matrix](../reports/runs.md) · [Weights](https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm/tree/main/checkpoints)

## Try a conversation

![A real reply from T01 to a question about a missing ball, with the selected checkpoint, token order and loading log](figures/chat.png)

[Compare the greedy replies and browser checks for every checkpoint](../reports/browser-chat.md)

1. Pick a checkpoint by objective, residual design and seed. The selector lists every trained checkpoint with a [verified Hub revision](inference/catalogue.json). It leaves out postponed jobs. T43 is a run ID from seed 17.
2. In **Dialogue**, type a message such as “Where is my red ball?” and press Enter. Shift+Enter inserts a line break. The prompt puts your message after “Lily said” and begins the next speaker’s line with “Tom replied”. The model may keep writing the story or start a new speaker. **Story continuation** uses your own opening directly on the first turn.
3. **Continue** adds another segment to the last reply. **Regenerate** replaces the last reply. Switch checkpoints and use **Retry** to compare answers with the same preceding turns. **Stop** cancels the request and keeps earlier completed turns. **New chat** clears the conversation and the on-page log.
4. Watch the numbered token positions fill. Hover over a tile for its position and vocabulary ID. Individual byte fragments can be unreadable by themselves. The final message decodes the complete output. **Save log** downloads the timestamped requests, inputs, token IDs, reveal orders and unedited replies, including regenerated variants.

These are small [TinyStories](https://huggingface.co/datasets/roneneldan/TinyStories) language models. Their [training](../reports/architecture.md) did not include instruction tuning, factual retrieval or a dialogue-specific loss. Treat replies as fictional continuations, including statements that sound factual. Interactive output is excluded from all study metrics.

## How generation works

The latest 96 tokens of the formatted conversation supply context. Longer histories lose their earliest tokens. Check the input count and log to see exactly what the model saw. The selector offers 16 or 32 new tokens, so every request fits the 128-position model. A reply can end inside a sentence.

* **Autoregression** adds a start marker and predicts from left to right with a causal mask.
* **Masked diffusion** can choose any unfilled position. **Block diffusion** finishes one block of 16 tokens before revealing the next block. If the prompt ends inside a block, its known tokens stay visible. A partial final block keeps masks beyond the requested text. These variable-length prompts extend the interactive sampler beyond the study’s fixed benchmark prefixes.
* In confidence order the most likely token’s probability ranks the blank positions. Four-at-a-time generation draws up to four positions from one forward pass. Temperature zero chooses the highest-scoring token. Temperature one uses the model distribution. Random draws use [Gumbel-max](https://arxiv.org/abs/2409.02908) in JavaScript double precision and differ from the PyTorch random stream. The browser recomputes context in full precision. The benchmark uses its own [GPU sampler](../src/residual_lab/score.py), caching and precision settings. Browser timing measures only generation and display updates after loading.

[Interactive sampling](chat-sampling.js) · [Token visibility and model implementation](../src/residual_lab/model.py) · [Browser graphs](../src/residual_lab/browser_graph.py) · [Model sizes](../reports/parameters.md)

## Data flow and requirements

Use an up-to-date browser with [WebAssembly SIMD](https://huggingface.co/docs/tokenizers/guides/wasm). Use the hosted HTTPS page or run `uv run reslab serve` from a [prepared checkout](guide.md). A local file URL cannot start the module worker. The first request needs network access to the site, jsDelivr and Hugging Face. The interface shows the download size and progress.

A [Web Worker](https://developer.mozilla.org/en-US/docs/Web/API/Web_Workers_API/Using_web_workers) loads pinned JavaScript and WebAssembly packages from jsDelivr. The site supplies the graph and training tokenizer, while Hugging Face supplies the selected weights. The interface issues file requests only. It sends no prompt to a generation API. It logs prompts and outputs in the page and developer console. Anyone with your saved file or access to the open tab may read them. Model downloads may persist in browser storage. Clear site data to remove them.

[ONNX Runtime Web](https://onnxruntime.ai/docs/get-started/with-javascript/web.html) runs on the browser CPU. Each residual design shares one exported graph across objectives and seeds. The [runtime](chat-runtime.js) checks the SHA-256 digest of every graph, tokenizer and checkpoint against the catalogue and checks the metadata. It passes the selected checkpoint’s [Safetensors](https://github.com/huggingface/safetensors#format) payload as [external tensor data](https://onnxruntime.ai/docs/tutorials/web/large-models.html) without quantization. No private optimizer state is distributed.

## Reproduce the conversion

The checked-in graphs work without installing export dependencies. To regenerate them, the study workspace needs the verified final weights under `RESLAB_HOME/models/<run>/model.safetensors`. Use the same [locked environment](../uv.lock), [PyTorch exporter](https://docs.pytorch.org/docs/stable/onnx) and [verification code](../src/residual_lab/browser_chat.py).

```powershell
uv run --frozen --with onnx==1.24.0 --with onnxscript==0.7.2 python -m residual_lab.browser_chat
uv run --frozen pytest tests/test_chat.py
node --test tests/chat.test.js
uv run --frozen python -m residual_lab.browser_verify
```

The JavaScript tests use [Node’s test runner](https://nodejs.org/api/test.html). They cover prompt formatting, causal access, reveal order, aligned and partial blocks, the maximum context and immutable prefix tokens. The final command runs all published models on CPU and in a new browser session, downloads their public checkpoints and saves a [verification record](../results/browser-chat.json). Use `uv run reslab render` to rebuild the table from that record without inference.

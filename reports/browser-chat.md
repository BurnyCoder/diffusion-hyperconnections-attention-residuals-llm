# Browser inference verification

[Chat with a checkpoint](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html) · [Guide](../docs/chat.md) · [Raw outputs and token IDs](../results/browser-chat.json) · [Verifier](../src/residual_lab/browser_verify.py)

Across checks recorded through 2026-12-21T11:32:31.497+00:00, Chromium 159.0.4402.72 and CPU PyTorch 2.16.0+cu132 agreed on 135 of 135 top-token choices at the inspected positions. The maximum absolute difference between vocabulary scores before softmax was 1.62125e-05 against a tolerance of 0.002. Generated tokens and reveal order agreed on 45 of 45 greedy replies.

The comparison uses a short prompt and a full context for vocabulary scores. It also checks a complete greedy reply to the short prompt. The browser uses its own tokenizer, attention mask and ONNX runtime. The CPU reference uses the original PyTorch network. These checks cover one dialogue prompt and do not establish parity for arbitrary text or estimate model quality.

### Exact prompt

```text
Lily said, "Where is my red ball?"
Tom replied, "
```

The output column keeps the model's continuation, including stray punctuation and unfinished sentences. Top counts matching highest scores. Exact requires identical token IDs and order over the greedy reply.

| Run | Objective | Residuals | Seed | Top | Max error | Exact | Output |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [T01](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T01) | Masked | Direct hybrid | 17 | 4/4 | 8.58e-06 | Yes | I lost it. I lost my red ball. I can&#x27;t find it.&quot; |
| [T37](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T37) | Masked | MSAR | 17 | 4/4 | 1.24e-05 | Yes | I don&#x27;t know, but I want to find it.&quot; Lily looked around and |
| [T03](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T03) | Masked | Standard | 17 | 4/4 | 1.1e-05 | Yes | I lost my red ball. I can&#x27;t find it.&quot; Lily felt sad and |
| [T05](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T05) | Masked | AttnRes | 17 | 4/4 | 1.24e-05 | Yes | I don&#x27;t know it is.&quot; They looked and looked for the red ball. |
| [T07](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T07) | Masked | mHC | 17 | 4/4 | 9.54e-06 | Yes | I lost it. I can&#x27;t find it.&quot; They looked for the red ball |
| [T09](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T09) | Block | Direct hybrid | 17 | 3/3 | 6.68e-06 | Yes | I don&#x27;t know, but I think it&#x27;s my ball.&quot; Lily thought for |
| [T43](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T43) | Block | MSAR | 17 | 3/3 | 1.38e-05 | Yes | I don&#x27;t know, but I can find it.&quot; They looked around the park |
| [T10](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T10) | Block | Standard | 17 | 3/3 | 9.42e-06 | Yes | I don&#x27;t know, but I can&#x27;t find it.&quot; Lily wanted to help |
| [T11](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T11) | Block | AttnRes | 17 | 3/3 | 7.63e-06 | Yes | I don&#x27;t know, but I think it is mine.&quot; They looked for the |
| [T12](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T12) | Block | mHC | 17 | 3/3 | 9.54e-06 | Yes | I don&#x27;t know, but I think it is my friend.&quot; Lily thought for |
| [T08](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T08) | AR | Direct hybrid | 17 | 2/2 | 7.15e-06 | Yes | I don&#x27;t know. Let&#x27;s look for it together.&quot; They looked under the |
| [T38](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T38) | AR | MSAR | 17 | 2/2 | 8.58e-06 | Yes | I don&#x27;t know, but I can help you find it.&quot; They looked and |
| [T02](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T02) | AR | Standard | 17 | 2/2 | 7.63e-06 | Yes | I don&#x27;t know, but let&#x27;s look for it together.&quot; They looked all |
| [T04](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T04) | AR | AttnRes | 17 | 2/2 | 7.27e-06 | Yes | I don&#x27;t know. Let&#x27;s look for it together.&quot; They looked under the |
| [T06](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T06) | AR | mHC | 17 | 2/2 | 8.58e-06 | Yes | I don&#x27;t know. Let&#x27;s look for it together.&quot; They looked under the |
| [T13](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T13) | Masked | Direct hybrid | 29 | 4/4 | 7.63e-06 | Yes | I think it is mine. I wonder where it is.&quot; Lily said, &quot; |
| [T39](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T39) | Masked | MSAR | 29 | 4/4 | 9.54e-06 | Yes | I can&#x27;t find my red ball.&quot; Lily looked and looked, but she could |
| [T15](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T15) | Masked | Standard | 29 | 4/4 | 1.14e-05 | Yes | I lost my red ball. I can&#x27;t find it.&quot; Lily wanted to help |
| [T17](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T17) | Masked | AttnRes | 29 | 4/4 | 1.62e-05 | Yes | It is my ball, Lily. It is my favorite ball.&quot; Lily wanted to |
| [T19](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T19) | Masked | mHC | 29 | 4/4 | 1.34e-05 | Yes | I lost my red ball. I can&#x27;t find it.&quot; They looked in the |
| [T21](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T21) | Block | Direct hybrid | 29 | 3/3 | 9.54e-06 | Yes | I don&#x27;t know, but let&#x27;s look for it together.&quot; They looked and |
| [T44](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T44) | Block | MSAR | 29 | 3/3 | 1.14e-05 | Yes | I don&#x27;t know, Lily. Let&#x27;s find it.&quot; They looked in the |
| [T22](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T22) | Block | Standard | 29 | 3/3 | 9.54e-06 | Yes | I don&#x27;t know, Lily. Let&#x27;s look for it.&quot; They looked everywhere |
| [T23](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T23) | Block | AttnRes | 29 | 3/3 | 9.54e-06 | Yes | I don&#x27;t know, but I can&#x27;t find it.&quot; Lily thought for a |
| [T24](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T24) | Block | mHC | 29 | 3/3 | 1.14e-05 | Yes | I found it in the park. I found it in the park.&quot; Lily was |
| [T20](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T20) | AR | Direct hybrid | 29 | 2/2 | 7.63e-06 | Yes | I don&#x27;t know, but I will help you find it.&quot; They looked and |
| [T40](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T40) | AR | MSAR | 29 | 2/2 | 5.72e-06 | Yes | I don&#x27;t know, Lily. Let&#x27;s look for it together.&quot; They looked |
| [T14](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T14) | AR | Standard | 29 | 2/2 | 9.54e-06 | Yes | I don&#x27;t know, but I can help you find it.&quot; They looked and |
| [T16](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T16) | AR | AttnRes | 29 | 2/2 | 6.2e-06 | Yes | I don&#x27;t know, but let&#x27;s look for it together.&quot; They looked under |
| [T18](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T18) | AR | mHC | 29 | 2/2 | 9.54e-06 | Yes | I don&#x27;t know. Let&#x27;s look for it together.&quot;<br>They looked and |
| [T25](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T25) | Masked | Direct hybrid | 43 | 4/4 | 8.76e-06 | Yes | I lost my red ball. I lost my ball.&quot; Lily looked and looked, |
| [T41](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T41) | Masked | MSAR | 43 | 4/4 | 8.58e-06 | Yes | I lost my red ball. I can&#x27;t find it.&quot; Lily was sad and |
| [T27](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T27) | Masked | Standard | 43 | 4/4 | 9.54e-06 | Yes | I lost my ball. I can&#x27;t find it.&quot; Lily was sad. Tom |
| [T29](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T29) | Masked | AttnRes | 43 | 4/4 | 1.34e-05 | Yes | I lost my red ball. I can&#x27;t find it.&quot; Lily looked and looked |
| [T31](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T31) | Masked | mHC | 43 | 4/4 | 1.17e-05 | Yes | I lost my red ball.&quot; They looked everywhere in the park, but they could |
| [T33](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T33) | Block | Direct hybrid | 43 | 3/3 | 1.1e-05 | Yes | I don&#x27;t know, but I will find it.&quot; They looked and looked, |
| [T45](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T45) | Block | MSAR | 43 | 3/3 | 1.05e-05 | Yes | I don&#x27;t know, but let&#x27;s find it.&quot; They looked and looked, |
| [T34](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T34) | Block | Standard | 43 | 3/3 | 1.24e-05 | Yes | I don&#x27;t know, Lily. Let&#x27;s look for it together.&quot; They looked |
| [T35](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T35) | Block | AttnRes | 43 | 3/3 | 1.24e-05 | Yes | I don&#x27;t know. Let&#x27;s look for it together.&quot; They looked and looked |
| [T36](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T36) | Block | mHC | 43 | 3/3 | 8.58e-06 | Yes | I don&#x27;t know, but I will help you.&quot; They walked and walked, |
| [T32](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T32) | AR | Direct hybrid | 43 | 2/2 | 8.11e-06 | Yes | I don&#x27;t know, but I will help you find it.&quot; They looked and |
| [T42](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T42) | AR | MSAR | 43 | 2/2 | 1.14e-05 | Yes | I don&#x27;t know. Maybe it is in the big tree.&quot;<br>Lily and |
| [T26](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T26) | AR | Standard | 43 | 2/2 | 8.11e-06 | Yes | I don&#x27;t know. Let&#x27;s look for it together.&quot; They looked and looked |
| [T28](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T28) | AR | AttnRes | 43 | 2/2 | 8.58e-06 | Yes | I don&#x27;t know, but let&#x27;s look for it together.&quot; They looked under |
| [T30](https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html?run=T30) | AR | mHC | 43 | 2/2 | 5.96e-06 | Yes | I don&#x27;t know. Let&#x27;s look for it together.&quot; They looked and looked |

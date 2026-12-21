# Does the summary identify the right comparison?

## What would change the conclusion?

The [opening table](../../README.md#which-model-predicted-the-endings-best) compares the mean negative log probability per token of the original TinyStories continuations. Each cell covers the same training seeds and uses the final checkpoint of its respective runs. A lower mean than standard residuals supports a gain over plain diffusion. A claim that both mechanisms are needed would also require an advantage over the stronger single-path baseline. In both diffusion families the hybrid has a slightly higher mean loss and takes more active training time than mHC alone. See the [complete model scores](../../README.md#completed-models-by-objective) and [time accounting](../compute.md).

The [archive checks](../../tests/test_heldout_reproduction.py) reconstruct the matched effects from token log probabilities. The [README checks](../../tests/test_readme.py) recalculate every mean loss and duration from individual evaluation and training records. The compact table rounds for legibility. The [significance tests](../../tests/test_pairwise.py) use the underlying paired document differences. Subtracting rounded cells can change the last displayed digit.

The [adjusted story tests](../pairwise.md#differences-by-training-seed) leave the mHC comparison inconclusive. The ranking changes across seeds, and the block hybrid wins on more seeds while losing on the average. The [follow-up analysis](../amendments.md#direct-comparisons-after-all-scores-were-public) conditions document tests on fixed checkpoints. The separate seed tests have too little resolution to establish a reliable benefit across retraining. The [primary contrast](../preregistration.md#main-hypothesis-and-decision) asks how much the hybrid improved over standard residuals in each family. A positive contrast can coexist with better absolute scores from autoregression.

## Could the illustrations mislead?

The [validation archive reader](../../src/residual_lab/examples.py) reproduces the [displayed examples](../../docs/examples.json) from the final validation records. The GIF scores the true next token after the original prefix. In the free samples the models condition on their own previous draws. The [paired replay](../token-replay.md) also changes how the next blank is selected. The [video test](../../tests/test_readme.py) compares decoded frame changes against the SVG timeline. No illustration supplies a new held-out observation.

The [fact-change table](../../README.md#a-paired-example) reports outcomes on a single training seed. The missing-fact control has opposite answers for identical contexts, which forces a deterministic scorer to fail the pair. Random guesses are a separate empirical reference. The [subset with both candidate locations](../../results/data/probe-structure.json) exposes a failure that the combined score obscures. The [fixed-weight interventions](../interventions.md) measure disruption to a trained checkpoint. Training a smaller set of paths from scratch answers a separate question.

## Preservation and reproduction

The [earlier README](https://github.com/BurnyCoder/hyperconnections-attention-residuals-diffusion-llm/blob/afc1cb3fd6438a464253adb8d1b84ae8a8a28c84/README.md) was the preservation baseline. A comparison of Markdown destinations, headings, table rows and embedded figures retained every original item. The existing images are unchanged. The public [rebuild instructions](../../docs/guide.md#rebuild-the-readme-and-media) cover the new media and comparison tables. No training, model selection, test panels or archived scores changed for this revision.

# Does answering the question require reasoning?

This descriptive audit was added [during T01 before any scoring on these tasks](../amendments.md). The [symbolic check](../../src/residual_lab/probe_check.py) rebuilds the exact [frozen prompt set](../../results/data/manifest.json) from the public tokenizer. It parses placements and container locations without access to the candidate list, then compares its conclusion to each recorded answer key. Resolving the object requires one or two links as specified. Each paired prompt changes a single study token. All candidates occupy one token. Removing the decisive fact breaks the chain.

| Task | Changed fact | Pairs | Distinct prompts | Distinct removed prompts | Option A correct in first context | One candidate appears | Both appear |
| --- | --- | --- | --- | --- | --- | --- | --- |
| recall | location | 256 | 512 | 192 | 128 | 512 | 0 |
| deduction | location | 128 | 256 | 128 | 64 | 256 | 0 |
| deduction | container | 128 | 256 | 128 | 64 | 0 | 256 |

Counts in the last two columns are prompts. All other counts refer to the indicated unit. The [machine-readable audit](../../results/data/probe-structure.json) records the questionnaire digest. A removed prompt can occur in more than one pair, so the template cases should not be treated as independent samples of possible reasoning tasks.

The correct location appears in every intact prompt. When the alternate location is absent, a rule that prefers a mentioned candidate can succeed without connecting the facts. Both locations appear when the named container changes. This subset removes that particular shortcut. Other correlations in templates, positions or names can remain. Comparing the subsets is descriptive because they differ in several ways.

The language model scores the two candidates separately at the same next-token position. It does not see a multiple-choice list. A deterministic prediction on the common removed-fact prompt cannot answer both versions correctly because the labels reverse. This structural zero is an integrity check. Beating it does not establish reasoning. The independent random comparator has a different interpretation.

See [HANS](https://aclanthology.org/P19-1334/) for a related lexical heuristic in a different task, [CheckList](https://aclanthology.org/2020.acl-main.442/) for behavioral testing and [EWoK](https://aclanthology.org/2025.tacl-1.57/) for matched contexts. These local templates are independent of their official benchmarks. See [the unmodified primary endpoint and task rules](../preregistration.md) and [outcomes](../endpoints.md).

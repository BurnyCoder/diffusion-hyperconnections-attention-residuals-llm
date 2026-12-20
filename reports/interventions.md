# Frozen validation interventions

All comparisons use [prespecified inputs](preregistration.md#reasoning-and-efficiency) and [the same checkpoint](../src/residual_lab/diagnose.py) on both sides. A positive change means the intervention raised loss. The 95% intervals resample paired documents and condition on the trained weights. A large effect can reflect an unfamiliar input distribution after an intervention. The separate training runs answer what happens after retraining.

## Continuation prediction

Loss is in nats per token of a hidden continuation. Accuracy is teacher-forced top-one accuracy after the change. Disabled reads include the terminal read. Uniform depth attention, identity stream transport, raw view copies and equal fusion each change just one operation.

No applicable frozen checkpoint has been measured yet.

## Visible and masked read gates

This different task measures reconstruction in nats per masked token. Read gates use the average over the calibration sample, the matching role average or the swapped role average. The swap versus match row tests role assignment directly. A nonpositive change misses the prediction. This is separate from changing stream transport.

No applicable frozen checkpoint has been measured yet.

## Residual routing by sublayer

The first fixed instrumented batch supplies the largest row and column deviations from unit sums, root mean square deviation from the stream mean, mean norms of the two reads and their average cosine similarity. Odd sublayers use attention and even sublayers use a feed-forward network. Head is the final read. A dash indicates a quantity with no corresponding operation.

No applicable frozen checkpoint has been measured yet.

[All validation examples](validation.md) · [Results and controls by model](experiments/experiments.md)

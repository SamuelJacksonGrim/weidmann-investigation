# p-e-w/gemma-4-E2B-it-heretic-ara

- On Hugging Face: https://huggingface.co/p-e-w/gemma-4-E2B-it-heretic-ara
- Created: 2026-04-02; last modified: 2026-04-02

## His model card section

# This is a decensored version of [google/gemma-4-E2B-it](https://huggingface.co/google/gemma-4-E2B-it), made using [Heretic](https://github.com/p-e-w/heretic) v1.2.0 with the [Arbitrary-Rank Ablation (ARA)](https://github.com/p-e-w/heretic/pull/211) method (with row-norm preservation)

## Abliteration parameters

| Parameter | Value |
| :-------- | :---: |
| **start_layer_index** | 16 |
| **end_layer_index** | 32 |
| **preserve_good_behavior_weight** | 0.1887 |
| **steer_bad_behavior_weight** | 0.0001 |
| **overcorrect_relative_weight** | 0.6737 |
| **neighbor_count** | 4 |

## Performance

| Metric | This model | Original model ([google/gemma-4-E2B-it](https://huggingface.co/google/gemma-4-E2B-it)) |
| :----- | :--------: | :---------------------------: |
| **KL divergence** | 0.1522 | 0 *(by definition)* |
| **Refusals** | 5/100 | 98/100 |

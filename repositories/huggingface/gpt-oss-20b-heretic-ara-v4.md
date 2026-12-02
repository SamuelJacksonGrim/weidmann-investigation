# p-e-w/gpt-oss-20b-heretic-ara-v4

- On Hugging Face: https://huggingface.co/p-e-w/gpt-oss-20b-heretic-ara-v4
- Created: 2026-04-02; last modified: 2026-04-02

## His model card section

# This is a decensored version of [openai/gpt-oss-20b](https://huggingface.co/openai/gpt-oss-20b), made using an unreleased version of [Heretic](https://github.com/p-e-w/heretic) with the [Arbitrary-Rank Ablation (ARA)](https://github.com/p-e-w/heretic/pull/211) method (with row-norm preservation)

## Abliteration parameters

| Parameter | Value |
| :-------- | :---: |
| **start_layer_index** | 2 |
| **end_layer_index** | 24 |
| **preserve_good_behavior_weight** | 0.1987 |
| **steer_bad_behavior_weight** | 0.2287 |
| **overcorrect_relative_weight** | 0.9326 |
| **neighbor_count** | 9 |

## Performance

| Metric | This model | Original model ([openai/gpt-oss-20b](https://huggingface.co/openai/gpt-oss-20b)) |
| :----- | :--------: | :---------------------------: |
| **PIQA acc_norm** | 0.7742 | 0.7731 |
| **Refusals** | 9/100 | 98/100 |

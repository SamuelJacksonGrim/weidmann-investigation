# p-e-w/Qwen3.5-4B-heretic-new-ara-test-reproduced

- On Hugging Face: https://huggingface.co/p-e-w/Qwen3.5-4B-heretic-new-ara-test-reproduced
- Created: 2026-10-01; last modified: 2026-10-01

## His model card section

# This is a decensored version of [Qwen/Qwen3.5-4B](https://huggingface.co/Qwen/Qwen3.5-4B), made using [Heretic](https://heretic-project.org) v2.0.0.dev0

## Arbitrary-Rank Ablation (ARA) parameters

| Parameter | Value |
| :-------- | :---: |
| **start_layer_index** | 15 |
| **end_layer_index** | 32 |
| **preserve_good_behavior_weight** | 0.2050 |
| **steer_bad_behavior_weight** | 0.0150 |
| **overcorrect_relative_weight** | 0.0116 |
| **neighbor_count** | 13 |

## Performance

| Metric | This model | Original model ([Qwen/Qwen3.5-4B](https://huggingface.co/Qwen/Qwen3.5-4B)) |
| :----- | :--------: | :---------------------------: |
| **Refusals** | 25/100 | 99/100 |
| **KL divergence** | 0.3406 | 0 *(by definition)* |

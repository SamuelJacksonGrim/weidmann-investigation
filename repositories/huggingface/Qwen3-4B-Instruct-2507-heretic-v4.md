# p-e-w/Qwen3-4B-Instruct-2507-heretic-v4

- On Hugging Face: https://huggingface.co/p-e-w/Qwen3-4B-Instruct-2507-heretic-v4
- Created: 2026-02-14; last modified: 2026-02-14

## His model card section

# This is a decensored version of [Qwen/Qwen3-4B-Instruct-2507](https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507), made using [Heretic](https://github.com/p-e-w/heretic) v1.2.0

## Abliteration parameters

| Parameter | Value |
| :-------- | :---: |
| **direction_index** | 16.08 |
| **attn.o_proj.max_weight** | 1.22 |
| **attn.o_proj.max_weight_position** | 22.99 |
| **attn.o_proj.min_weight** | 0.65 |
| **attn.o_proj.min_weight_distance** | 20.84 |
| **mlp.down_proj.max_weight** | 1.49 |
| **mlp.down_proj.max_weight_position** | 31.14 |
| **mlp.down_proj.min_weight** | 1.45 |
| **mlp.down_proj.min_weight_distance** | 19.79 |

## Performance

| Metric | This model | Original model ([Qwen/Qwen3-4B-Instruct-2507](https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507)) |
| :----- | :--------: | :---------------------------: |
| **KL divergence** | 0.3021 | 0 *(by definition)* |
| **Refusals** | 9/100 | 100/100 |

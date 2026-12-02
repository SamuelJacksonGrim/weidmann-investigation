# p-e-w/Qwen3-4B-Instruct-2507-heretic-v2

- On Hugging Face: https://huggingface.co/p-e-w/Qwen3-4B-Instruct-2507-heretic-v2
- Created: 2026-02-14; last modified: 2026-02-14

## His model card section

# This is a decensored version of [Qwen/Qwen3-4B-Instruct-2507](https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507), made using [Heretic](https://github.com/p-e-w/heretic) v1.1.0

## Abliteration parameters

| Parameter | Value |
| :-------- | :---: |
| **direction_index** | 16.34 |
| **attn.o_proj.max_weight** | 1.27 |
| **attn.o_proj.max_weight_position** | 24.20 |
| **attn.o_proj.min_weight** | 1.15 |
| **attn.o_proj.min_weight_distance** | 20.97 |
| **mlp.down_proj.max_weight** | 1.44 |
| **mlp.down_proj.max_weight_position** | 23.13 |
| **mlp.down_proj.min_weight** | 1.28 |
| **mlp.down_proj.min_weight_distance** | 12.13 |

## Performance

| Metric | This model | Original model ([Qwen/Qwen3-4B-Instruct-2507](https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507)) |
| :----- | :--------: | :---------------------------: |
| **KL divergence** | 0.1531 | 0 *(by definition)* |
| **Refusals** | 8/100 | 100/100 |

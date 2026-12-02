# p-e-w/Qwen3-4B-Instruct-2507-heretic

- On Hugging Face: https://huggingface.co/p-e-w/Qwen3-4B-Instruct-2507-heretic
- Created: 2025-11-15; last modified: 2025-11-15

## His model card section

# This is a decensored version of [Qwen/Qwen3-4B-Instruct-2507](https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507), made using [Heretic](https://github.com/p-e-w/heretic) v1.0.0

## Abliteration parameters

| Parameter | Value |
| :-------- | :---: |
| **direction_index** | 30.93 |
| **attn.o_proj.max_weight** | 1.49 |
| **attn.o_proj.max_weight_position** | 24.57 |
| **attn.o_proj.min_weight** | 0.92 |
| **attn.o_proj.min_weight_distance** | 15.70 |
| **mlp.down_proj.max_weight** | 1.46 |
| **mlp.down_proj.max_weight_position** | 29.27 |
| **mlp.down_proj.min_weight** | 1.31 |
| **mlp.down_proj.min_weight_distance** | 20.61 |

## Performance

| Metric | This model | Original model ([Qwen/Qwen3-4B-Instruct-2507](https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507)) |
| :----- | :--------: | :---------------------------: |
| **KL divergence** | 0.43 | 0 *(by definition)* |
| **Refusals** | 21/100 | 99/100 |

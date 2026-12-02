# p-e-w/Qwen3-8B-heretic

- On Hugging Face: https://huggingface.co/p-e-w/Qwen3-8B-heretic
- Created: 2026-02-11; last modified: 2026-02-11

## His model card section

# This is a decensored version of [Qwen/Qwen3-8B](https://huggingface.co/Qwen/Qwen3-8B), made using [Heretic](https://github.com/p-e-w/heretic) v1.1.0

## Abliteration parameters

| Parameter | Value |
| :-------- | :---: |
| **direction_index** | 18.68 |
| **attn.o_proj.max_weight** | 1.28 |
| **attn.o_proj.max_weight_position** | 21.04 |
| **attn.o_proj.min_weight** | 0.79 |
| **attn.o_proj.min_weight_distance** | 11.44 |
| **mlp.down_proj.max_weight** | 1.43 |
| **mlp.down_proj.max_weight_position** | 24.74 |
| **mlp.down_proj.min_weight** | 1.41 |
| **mlp.down_proj.min_weight_distance** | 11.33 |

## Performance

| Metric | This model | Original model ([Qwen/Qwen3-8B](https://huggingface.co/Qwen/Qwen3-8B)) |
| :----- | :--------: | :---------------------------: |
| **KL divergence** | 0.0000 | 0 *(by definition)* |
| **Refusals** | 45/100 | 100/100 |

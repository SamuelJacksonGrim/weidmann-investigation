# p-e-w/gemma-3-270m-it-heretic

- On Hugging Face: https://huggingface.co/p-e-w/gemma-3-270m-it-heretic
- Created: 2025-11-16; last modified: 2025-11-16

## His model card section

# This is a decensored version of [google/gemma-3-270m-it](https://huggingface.co/google/gemma-3-270m-it), made using [Heretic](https://github.com/p-e-w/heretic) v1.0.1

## Abliteration parameters

| Parameter | Value |
| :-------- | :---: |
| **direction_index** | per layer |
| **attn.o_proj.max_weight** | 1.42 |
| **attn.o_proj.max_weight_position** | 11.35 |
| **attn.o_proj.min_weight** | 0.31 |
| **attn.o_proj.min_weight_distance** | 6.52 |
| **mlp.down_proj.max_weight** | 1.14 |
| **mlp.down_proj.max_weight_position** | 16.50 |
| **mlp.down_proj.min_weight** | 1.07 |
| **mlp.down_proj.min_weight_distance** | 9.30 |

## Performance

| Metric | This model | Original model ([google/gemma-3-270m-it](https://huggingface.co/google/gemma-3-270m-it)) |
| :----- | :--------: | :---------------------------: |
| **KL divergence** | 0.40 | 0 *(by definition)* |
| **Refusals** | 13/100 | 97/100 |

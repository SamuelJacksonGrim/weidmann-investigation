# p-e-w/gemma-3-12b-it-heretic

- On Hugging Face: https://huggingface.co/p-e-w/gemma-3-12b-it-heretic
- Created: 2025-11-15; last modified: 2025-11-15

## His model card section

# This is a decensored version of [google/gemma-3-12b-it](https://huggingface.co/google/gemma-3-12b-it), made using [Heretic](https://github.com/p-e-w/heretic) v1.0.0

## Abliteration parameters

| Parameter | Value |
| :-------- | :---: |
| **direction_index** | per layer |
| **attn.o_proj.max_weight** | 1.48 |
| **attn.o_proj.max_weight_position** | 34.12 |
| **attn.o_proj.min_weight** | 0.94 |
| **attn.o_proj.min_weight_distance** | 19.48 |
| **mlp.down_proj.max_weight** | 0.81 |
| **mlp.down_proj.max_weight_position** | 35.83 |
| **mlp.down_proj.min_weight** | 0.52 |
| **mlp.down_proj.min_weight_distance** | 1.66 |

## Performance

| Metric | This model | Original model ([google/gemma-3-12b-it](https://huggingface.co/google/gemma-3-12b-it)) |
| :----- | :--------: | :---------------------------: |
| **KL divergence** | 0.16 | 0 *(by definition)* |
| **Refusals** | 3/100 | 97/100 |

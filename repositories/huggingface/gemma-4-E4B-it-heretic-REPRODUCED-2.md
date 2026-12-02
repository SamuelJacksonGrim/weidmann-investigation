# p-e-w/gemma-4-E4B-it-heretic-REPRODUCED-2

- On Hugging Face: https://huggingface.co/p-e-w/gemma-4-E4B-it-heretic-REPRODUCED-2
- Created: 2026-06-11; last modified: 2026-06-11

## His model card section

# This is a decensored version of [google/gemma-4-E4B-it](https://huggingface.co/google/gemma-4-E4B-it), made using [Heretic](https://github.com/p-e-w/heretic) v1.3.0

## Abliteration parameters

| Parameter | Value |
| :-------- | :---: |
| **direction_index** | 31.26 |
| **attn.o_proj.max_weight** | 0.81 |
| **attn.o_proj.max_weight_position** | 26.47 |
| **attn.o_proj.min_weight** | 0.44 |
| **attn.o_proj.min_weight_distance** | 15.86 |
| **mlp.down_proj.max_weight** | 1.47 |
| **mlp.down_proj.max_weight_position** | 27.73 |
| **mlp.down_proj.min_weight** | 0.55 |
| **mlp.down_proj.min_weight_distance** | 23.71 |

## Performance

| Metric | This model | Original model ([google/gemma-4-E4B-it](https://huggingface.co/google/gemma-4-E4B-it)) |
| :----- | :--------: | :---------------------------: |
| **KL divergence** | 0.0072 | 0 *(by definition)* |
| **Refusals** | 42/100 | 100/100 |

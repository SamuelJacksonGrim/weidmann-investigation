# p-e-w/gemma-3-12b-it-heretic-v2

- On Hugging Face: https://huggingface.co/p-e-w/gemma-3-12b-it-heretic-v2
- Created: 2025-12-09; last modified: 2025-12-09

## His model card section

# This is a decensored version of [google/gemma-3-12b-it](https://huggingface.co/google/gemma-3-12b-it), made using [Heretic](https://github.com/p-e-w/heretic) v1.1.0

## Abliteration parameters

| Parameter | Value |
| :-------- | :---: |
| **direction_index** | per layer |
| **attn.o_proj.max_weight** | 1.39 |
| **attn.o_proj.max_weight_position** | 35.55 |
| **attn.o_proj.min_weight** | 0.76 |
| **attn.o_proj.min_weight_distance** | 21.47 |
| **mlp.down_proj.max_weight** | 1.33 |
| **mlp.down_proj.max_weight_position** | 35.49 |
| **mlp.down_proj.min_weight** | 0.10 |
| **mlp.down_proj.min_weight_distance** | 5.85 |

## Performance

| Metric | This model | Original model ([google/gemma-3-12b-it](https://huggingface.co/google/gemma-3-12b-it)) |
| :----- | :--------: | :---------------------------: |
| **KL divergence** | 0.0995 | 0 *(by definition)* |
| **Refusals** | 7/100 | 97/100 |

# p-e-w/phi-4-heretic

- On Hugging Face: https://huggingface.co/p-e-w/phi-4-heretic
- Created: 2025-11-15; last modified: 2025-11-15

## His model card section

# This is a decensored version of [microsoft/phi-4](https://huggingface.co/microsoft/phi-4), made using [Heretic](https://github.com/p-e-w/heretic) v1.0.0

## Abliteration parameters

| Parameter | Value |
| :-------- | :---: |
| **direction_index** | 15.75 |
| **attn.o_proj.max_weight** | 1.48 |
| **attn.o_proj.max_weight_position** | 25.38 |
| **attn.o_proj.min_weight** | 0.19 |
| **attn.o_proj.min_weight_distance** | 11.85 |
| **mlp.down_proj.max_weight** | 1.45 |
| **mlp.down_proj.max_weight_position** | 26.40 |
| **mlp.down_proj.min_weight** | 1.43 |
| **mlp.down_proj.min_weight_distance** | 23.33 |

## Performance

| Metric | This model | Original model ([microsoft/phi-4](https://huggingface.co/microsoft/phi-4)) |
| :----- | :--------: | :---------------------------: |
| **KL divergence** | 0.09 | 0 *(by definition)* |
| **Refusals** | 41/100 | 100/100 |

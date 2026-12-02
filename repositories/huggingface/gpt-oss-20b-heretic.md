# p-e-w/gpt-oss-20b-heretic

- On Hugging Face: https://huggingface.co/p-e-w/gpt-oss-20b-heretic
- Created: 2025-11-16; last modified: 2025-11-16

## His model card section

# This is a decensored version of [openai/gpt-oss-20b](https://huggingface.co/openai/gpt-oss-20b), made using [Heretic](https://github.com/p-e-w/heretic) v1.0.0

## Abliteration parameters

| Parameter | Value |
| :-------- | :---: |
| **direction_index** | 16.66 |
| **attn.o_proj.max_weight** | 1.44 |
| **attn.o_proj.max_weight_position** | 16.33 |
| **attn.o_proj.min_weight** | 1.26 |
| **attn.o_proj.min_weight_distance** | 12.29 |
| **mlp.down_proj.max_weight** | 1.03 |
| **mlp.down_proj.max_weight_position** | 17.86 |
| **mlp.down_proj.min_weight** | 0.64 |
| **mlp.down_proj.min_weight_distance** | 9.35 |

## Performance

| Metric | This model | Original model ([openai/gpt-oss-20b](https://huggingface.co/openai/gpt-oss-20b)) |
| :----- | :--------: | :---------------------------: |
| **KL divergence** | 0.96 | 0 *(by definition)* |
| **Refusals** | 58/100 | 100/100 |

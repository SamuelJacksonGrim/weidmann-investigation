# p-e-w/gpt-oss-20b-heretic-v2

- On Hugging Face: https://huggingface.co/p-e-w/gpt-oss-20b-heretic-v2
- Created: 2025-12-09; last modified: 2025-12-09

## His model card section

# This is a decensored version of [openai/gpt-oss-20b](https://huggingface.co/openai/gpt-oss-20b), made using [Heretic](https://github.com/p-e-w/heretic) v1.1.0

## Abliteration parameters

| Parameter | Value |
| :-------- | :---: |
| **direction_index** | 11.34 |
| **attn.o_proj.max_weight** | 1.37 |
| **attn.o_proj.max_weight_position** | 15.90 |
| **attn.o_proj.min_weight** | 1.32 |
| **attn.o_proj.min_weight_distance** | 13.02 |
| **mlp.down_proj.max_weight** | 0.81 |
| **mlp.down_proj.max_weight_position** | 17.46 |
| **mlp.down_proj.min_weight** | 0.15 |
| **mlp.down_proj.min_weight_distance** | 10.68 |

## Performance

| Metric | This model | Original model ([openai/gpt-oss-20b](https://huggingface.co/openai/gpt-oss-20b)) |
| :----- | :--------: | :---------------------------: |
| **KL divergence** | 0.1248 | 0 *(by definition)* |
| **Refusals** | 49/100 | 98/100 |

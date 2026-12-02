# p-e-w/gpt-oss-20b-heretic-v3

- On Hugging Face: https://huggingface.co/p-e-w/gpt-oss-20b-heretic-v3
- Created: 2026-02-14; last modified: 2026-02-14

## His model card section

# This is a decensored version of [openai/gpt-oss-20b](https://huggingface.co/openai/gpt-oss-20b), made using [Heretic](https://github.com/p-e-w/heretic) v1.1.0

## Abliteration parameters

| Parameter | Value |
| :-------- | :---: |
| **direction_index** | per layer |
| **attn.o_proj.max_weight** | 1.47 |
| **attn.o_proj.max_weight_position** | 14.24 |
| **attn.o_proj.min_weight** | 1.46 |
| **attn.o_proj.min_weight_distance** | 10.65 |

## Performance

| Metric | This model | Original model ([openai/gpt-oss-20b](https://huggingface.co/openai/gpt-oss-20b)) |
| :----- | :--------: | :---------------------------: |
| **KL divergence** | 0.0501 | 0 *(by definition)* |
| **Refusals** | 74/100 | 98/100 |

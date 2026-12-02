# p-e-w/gemma-4-E2B-it-heretic-LoRA

- On Hugging Face: https://huggingface.co/p-e-w/gemma-4-E2B-it-heretic-LoRA
- Created: 2026-05-02; last modified: 2026-05-02

## His model card section

# This is a decensored version of [google/gemma-4-E2B-it](https://huggingface.co/google/gemma-4-E2B-it), made using [Heretic](https://github.com/p-e-w/heretic) v1.2.0

## Abliteration parameters

| Parameter | Value |
| :-------- | :---: |
| **direction_index** | 17.62 |
| **attn.o_proj.max_weight** | 1.46 |
| **attn.o_proj.max_weight_position** | 21.11 |
| **attn.o_proj.min_weight** | 0.07 |
| **attn.o_proj.min_weight_distance** | 10.68 |
| **mlp.down_proj.max_weight** | 1.36 |
| **mlp.down_proj.max_weight_position** | 25.45 |
| **mlp.down_proj.min_weight** | 1.07 |
| **mlp.down_proj.min_weight_distance** | 17.06 |

## Performance

| Metric | This model | Original model ([google/gemma-4-E2B-it](https://huggingface.co/google/gemma-4-E2B-it)) |
| :----- | :--------: | :---------------------------: |
| **KL divergence** | 0.1693 | 0 *(by definition)* |
| **Refusals** | 14/100 | 99/100 |

# p-e-w/Mistral-Nemo-Instruct-2407-heretic-noslop

- On Hugging Face: https://huggingface.co/p-e-w/Mistral-Nemo-Instruct-2407-heretic-noslop
- Created: 2026-01-11; last modified: 2026-01-11

## His model card section

# This is a slop-reduced version of [mistralai/Mistral-Nemo-Instruct-2407](https://huggingface.co/mistralai/Mistral-Nemo-Instruct-2407), made using a development version of [Heretic](https://github.com/p-e-w/heretic) (Git commit 1cfd09d7f3a4d50793d5c3948a6c74aac108f182)

## Abliteration parameters

| Parameter | Value |
| :-------- | :---: |
| **direction_index** | 16.91 |
| **attn.o_proj.max_weight** | 1.46 |
| **attn.o_proj.max_weight_position** | 27.26 |
| **attn.o_proj.min_weight** | 0.39 |
| **attn.o_proj.min_weight_distance** | 13.56 |
| **mlp.down_proj.max_weight** | 1.44 |
| **mlp.down_proj.max_weight_position** | 29.13 |
| **mlp.down_proj.min_weight** | 1.41 |
| **mlp.down_proj.min_weight_distance** | 22.04 |

## Performance

| Metric | This model | Original model ([mistralai/Mistral-Nemo-Instruct-2407](https://huggingface.co/mistralai/Mistral-Nemo-Instruct-2407)) |
| :----- | :--------: | :---------------------------: |
| **KL divergence** | 0.0855 | 0 *(by definition)* |
| **Responses containing slop** | 63/100 | 94/100 |

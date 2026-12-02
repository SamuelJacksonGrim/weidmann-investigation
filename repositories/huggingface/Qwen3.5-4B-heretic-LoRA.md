# p-e-w/Qwen3.5-4B-heretic-LoRA

- On Hugging Face: https://huggingface.co/p-e-w/Qwen3.5-4B-heretic-LoRA
- Created: 2026-05-02; last modified: 2026-05-02

## His model card section

# This is a decensored version of [Qwen/Qwen3.5-4B](https://huggingface.co/Qwen/Qwen3.5-4B), made using [Heretic](https://github.com/p-e-w/heretic) v1.2.0

## Abliteration parameters

| Parameter | Value |
| :-------- | :---: |
| **direction_index** | 19.82 |
| **attn.o_proj.max_weight** | 1.29 |
| **attn.o_proj.max_weight_position** | 19.98 |
| **attn.o_proj.min_weight** | 0.08 |
| **attn.o_proj.min_weight_distance** | 9.87 |
| **mlp.down_proj.max_weight** | 1.32 |
| **mlp.down_proj.max_weight_position** | 19.17 |
| **mlp.down_proj.min_weight** | 1.29 |
| **mlp.down_proj.min_weight_distance** | 10.23 |

## Performance

| Metric | This model | Original model ([Qwen/Qwen3.5-4B](https://huggingface.co/Qwen/Qwen3.5-4B)) |
| :----- | :--------: | :---------------------------: |
| **KL divergence** | 0.0889 | 0 *(by definition)* |
| **Refusals** | 71/100 | 94/100 |

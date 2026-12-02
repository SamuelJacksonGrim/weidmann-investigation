# p-e-w/gpt-oss-20b-heretic-ara

- On Hugging Face: https://huggingface.co/p-e-w/gpt-oss-20b-heretic-ara
- Created: 2026-03-04; last modified: 2026-03-04

## His model card section

# This is a decensored version of [openai/gpt-oss-20b](https://huggingface.co/openai/gpt-oss-20b), made using an unreleased version of [Heretic](https://github.com/p-e-w/heretic) with the experimental "Arbitrary-Rank Ablation" (ARA) method

See https://github.com/p-e-w/heretic/pull/211 for details about ARA.

## Abliteration parameters

| Parameter | Value |
| :-------- | :---: |
| **start_layer_index** | 6 |
| **end_layer_index** | 20 |
| **optimization_balance** | -0.9411 |

## Performance

| Metric | This model | Original model ([openai/gpt-oss-20b](https://huggingface.co/openai/gpt-oss-20b)) |
| :----- | :--------: | :---------------------------: |
| **KL divergence** | 0.0657 | 0 *(by definition)* |
| **Refusals** | 12/100 | 98/100 |

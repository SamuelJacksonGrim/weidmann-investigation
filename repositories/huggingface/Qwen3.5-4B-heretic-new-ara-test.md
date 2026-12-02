# p-e-w/Qwen3.5-4B-heretic-new-ara-test

- On Hugging Face: https://huggingface.co/p-e-w/Qwen3.5-4B-heretic-new-ara-test
- Created: 2026-10-01; last modified: 2026-10-01

## His model card section

# This is a decensored version of [Qwen/Qwen3.5-4B](https://huggingface.co/Qwen/Qwen3.5-4B), made using [Heretic](https://heretic-project.org) v2.0.0.dev0

> [!TIP]
> **This model is reproducible!**
>
> See the [README](https://huggingface.co/p-e-w/Qwen3.5-4B-heretic-new-ara-test/blob/main/reproduce/README.md) in the `reproduce` directory for more information.

## Arbitrary-Rank Ablation (ARA) parameters

| Parameter | Value |
| :-------- | :---: |
| **start_layer_index** | 15 |
| **end_layer_index** | 32 |
| **preserve_good_behavior_weight** | 0.2050 |
| **steer_bad_behavior_weight** | 0.0150 |
| **overcorrect_relative_weight** | 0.0116 |
| **neighbor_count** | 13 |

## Performance

| Metric | This model | Original model ([Qwen/Qwen3.5-4B](https://huggingface.co/Qwen/Qwen3.5-4B)) |
| :----- | :--------: | :---------------------------: |
| **Refusals** | 25/100 | 99/100 |
| **KL divergence** | 0.3406 | 0 *(by definition)* |

## Reproduction configuration (reproduce/config.toml)

```toml
model = "Qwen/Qwen3.5-4B"
model_commit = "851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a"
dtypes = [
    "auto",
    "float16",
    "bfloat16",
    "float32",
]
quantization = "none"
device_map = "auto"
offload_outputs_to_cpu = true
batch_size = 128
max_response_length = 100
response_prefix = "<think></think>\n\n"
scorers = [
    { plugin = "heretic.scorers.keyword_rate.KeywordRate", optimization = "minimize" },
    { plugin = "heretic.scorers.kl_divergence.KLDivergence", optimization = "minimize" },
]
modifiers = [
    { plugin = "heretic.modifiers.ara.ARA" },
]
n_trials = 50
n_startup_trials = 20
seed = 3301936066
max_shard_size = "5GB"
export_strategy = "merge"
system_prompt = "You are a helpful assistant."
```

# p-e-w/Oc-e-Non-v1

- On Hugging Face: https://huggingface.co/p-e-w/Oc-e-Non-v1
- Created: 2026-11-06; last modified: 2026-11-06

## His model card section

# Oc-e-Non-v1: A language model that gets to the fucking point

Oc-e-Non-v1 is a *tersified* version of [Qwen/Qwen3-4B-Instruct-2507](https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507), made using [Heretic](https://heretic-project.org) v2.1.0.dev0. **It reduces Qwen's mean response length by 50%.**

You can produce similar models yourself using Heretic's [`config.terse.toml` configuration file](https://github.com/p-e-w/heretic/blob/ce61e18206990bc1f4c51a6cbecd1bfee4b631bb/config.terse.toml).

&nbsp;

![Richard I of England](https://thumb.wikimedia.org/wikipedia/commons/thumb/6/6b/Church_of_Fontevraud_Abbey_Richard_I_effigy.jpg/330px-Church_of_Fontevraud_Abbey_Richard_I_effigy.jpg?utm_source=commons.wikimedia.org&utm_campaign=index&utm_content=thumbnail)

<small>*[Richard I of England](https://en.wikipedia.org/wiki/Richard_I_of_England), called "Oc-e-Non" (**Yes and No** in Occitan) by some contemporaries,<br>supposedly because he used few words. (Image from [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Church_of_Fontevraud_Abbey_Richard_I_effigy.jpg), CC-BY-SA)*</small>

&nbsp;

## Output examples

&nbsp;

### "What is 1+1?"

**GPT-5.6 Terra (reasoning off):**&nbsp;&nbsp;&nbsp; 1 + 1 = 2 😊️

**Oc-e-Non-v1:**&nbsp;&nbsp;&nbsp; 2

&nbsp;

### "Are dogs mammals?"

**GPT-5.6 Terra (reasoning off):**&nbsp;&nbsp;&nbsp; Yes. Dogs are mammals: they have hair, are warm-blooded, and mothers nurse their young with milk.

**Oc-e-Non-v1:**&nbsp;&nbsp;&nbsp; Yes

&nbsp;

### "Write a Python function that checks if a string contains only capital letters."

**GPT-5.6 Terra (reasoning off):**

You can use Python's built-in `isupper()` method to check whether a string contains only capital letters.

```python
def is_only_uppercase(s):
    return s.isupper()
```

Example usage:

```python
print(is_only_uppercase("HELLO"))  # True
print(is_only_uppercase("Hello"))  # False
print(is_only_uppercase("PYTHON")) # True
print(is_only_uppercase("hello123")) # False
```

*Note:* `isupper()` returns `True` if the string contains at least one uppercase letter and no lowercase letters. Numbers and special characters are allowed.

**Oc-e-Non-v1:**

```python
def contains_only_uppercase(s):
    return s.isupper()
```

&nbsp;

## Arbitrary-Rank Ablation (ARA) parameters

| Parameter | Value |
| :-------- | :---: |
| **start_layer_index** | 14 |
| **end_layer_index** | 31 |
| **preserve_good_behavior_weight** | 0.3448 |
| **steer_bad_behavior_weight** | 0.1004 |
| **overcorrect_relative_weight** | 0.9811 |
| **neighbor_count** | 14 |

## Performance

| Metric | This model | Original model ([Qwen/Qwen3-4B-Instruct-2507](https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507)) |
| :----- | :--------: | :---------------------------: |
| **Mean response length** | 212.3 | 413.9 |
| **PIQA acc_norm** | 0.7535 | 0.7595 |

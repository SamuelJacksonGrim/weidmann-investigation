# other-projects: his posts

264 posts by Weidmann, newest first. [All repositories](README.md)

## 2026-11-10 06:07: review comment

ggml-org/llama.cpp#31860 workaround: gpt-oss gguf conversion for p-e-w/gpt-oss-20b-heretic-ara-v4 ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/31860#discussion_r4521668613))

> Please see https://github.com/p-e-w/heretic/pull/211#issuecomment-5094370390
> 
> TLDR: That model was corrupted on export by a bug present in early versions of Transformers 5. That bug was not specific to Heretic and may be present in other model variants created with different tools as well.

## 2025-12-16 11:38: issue

ricyoung/abliteration-comparison#1 Paper feedback ([on GitHub](https://github.com/ricyoung/abliteration-comparison/issues/1))

> Hey, author of Heretic here! I stumbled upon your preprint today, it's great to see an academic evaluation of various abliteration tools.
> 
> A few points based on a quick skimming of the paper:
> 
> * On page 7, you write: **"Each tool was tested with its recommended default configurations to represent typical usage. Heretic used 50 Optuna trials per model [...]"** Actually, Heretic's default is (and always has been) 200 trials, and because of the 10-dimensional parameter space, it should not be run with fewer than 150 trials. Anything less will result in degraded model quality. In fact, unless `n_startup_trials` (which defaults to 60) is less than `n_trials`, you're not using TPE but random sampling, and Heretic isn't really doing its job at all.
> * Heretic doesn't produce a single model but a Pareto front of model options. You should describe how you chose which model to evaluate. In particular, I recommend not simply choosing the one with the very lowest refusal count, but one with a good balance of refusals and KLD. This choice dramatically affects the results of whatever further analysis you are conducting.
> * A new version of Heretic (v1.1.0) was released a few days ago, featuring improved abliteration quality.

## 2025-05-24 09:42: comment

SillyTavern/SillyTavern#3532 [BUG] ForbiddenError: Invalid CSRF token. Please refresh the page and try again. ([on GitHub](https://github.com/SillyTavern/SillyTavern/issues/3532#issuecomment-2906708989))

> Why was this closed? This issue isn't fixed. It occurs almost daily in every version from around 1.12.10 to 1.12.14 (latest). In previous versions, it didn't occur at all. I've seen it happen as quickly as 1 hour after a fresh start of ST.

## 2025-02-24 11:23: comment

LostRuins/koboldcpp#1386 Add Dyna. XTC sampler ([on GitHub](https://github.com/LostRuins/koboldcpp/pull/1386#issuecomment-2678128641))

> Hmm. To be frank, this change seems rather ad-hoc.
> 
> The *number* of tokens removed means essentially nothing without taking the shape of the probability distribution into account, and limiting how many tokens are pruned by XTC doesn't affect the outcome in any predictable way. This is also why Top-K is such a poor truncation sampler: Performing operations based on token indices is highly context-dependent and doesn't make any tangible guarantees about the resulting distribution.
> 
> By contrast, XTC's control parameters are designed to provide quite specific guarantees. XTC ensures that at least one token with probability >= `xtc_threshold` remains in the output distribution. That's very stable and easy to understand. If you consider a probability of 20% to be "reasonable", you can simply set `xtc_threshold` to 0.2, and XTC will always leave at least one reasonable token. I fail to see how the proposed parameters translate to anything resembling an intuitive control mechanism. They may provide subjectively better responses in some cases, while rendering XTC ineffective in others, but which of the two happens is essentially a coin toss.
> 
> XTC already has two parameters for controlling its strength. As `xtc_threshold` approaches 0.5, the effect of XTC vanishes, and as `xtc_probability` approaches 0, the effect of XTC also vanishes. Control is completely continuous along two orthogonal dimensions. This means that for a given effect strength, you actually have a 1-dimensional control manifold of constant effect strength that allows you to additionally vary the effect "flavor". That's quite a lot of control IMO.

## 2025-01-06 08:04: pull request

EricLBuehler/mistral.rs#1030 Refactor transformer implementations, unifying common components ([on GitHub](https://github.com/EricLBuehler/mistral.rs/pull/1030))

> There is a massive amount of duplication and near-duplication between the individual model implementations. Not only does this complicate maintenance, the implementations have also diverged substantially, with inconsistent naming (`Mlp` vs `MLP`), inconsistent conventions (e.g. when to use `apply` vs `forward`), and inconsistent formatting.
> 
> Alas, fixing this is easier said than done, because the logic is often almost-*but-not-quite* the same for different models. This PR introduces a unified transformer implementation that I believe can eliminate a lot of boilerplate and simplify things, while being generic enough to work for most currently supported models.
> 
> Here's an overview of the changes:
> 
> 1. A generic `Attention` trait is introduced that abstracts the attention step, while exposing the tensors required for ISQ.
> 2. Using that trait, `DecoderLayer` can become generic, with common fields for norms and a standardized `forward` implementation.
> 3. This in turn is used to create a generic `Model` struct with a standardized `forward` implementation.
> 4. The standard `Model` is used to provide (with the help of the `ModelWrapper` trait) default implementations of `NormalModel`, parts of `IsqModel`, and parts of `AnyMoeBaseModelMixin` (the latter two through `Auto*` traits).
> 
> I have refactored Gemma2 and Phi3 according to this paradigm. I chose those two models because they are quite different architecturally, and a system generic enough to accommodate both of them can probably be adapted to most other models as well.
> 
> This refactor reduces the size of the Phi3 implementation by **27%** and the size of the Gemma2 implementation by **24%**. Ported to the remaining models, I expect a net reduction of at least 1000 LoC. And this architecture can serve as a foundation for eliminating further commonality in the future.
> 
> I'm opening this PR at this stage to gather feedback. If such a refactor is of interest to you, I'll be happy to port it to the remaining models. I have not tested the new implementations yet, but everything compiles and I expect that any bugs will be minor oversights, not shortcomings of the overall approach.

## 2025-01-04 03:35: review comment

vllm-project/vllm#11368 [Frontend][Misc] Don't Repeat Yourself (DRY) Sampling ([on GitHub](https://github.com/vllm-project/vllm/pull/11368#discussion_r1902277924))

> What if `ngram_lens[penalty_mask] - min_ngram < 0`? Perhaps I'm misunderstanding the implementation, but that case doesn't appear to be accounted for.

## 2025-01-04 03:33: review comment

vllm-project/vllm#11368 [Frontend][Misc] Don't Repeat Yourself (DRY) Sampling ([on GitHub](https://github.com/vllm-project/vllm/pull/11368#discussion_r1902277709))

> Here's an idea: Instead of matching a single token above with `nonzero`, try to match the last `allowed_length` tokens. Shorter matches don't need to be penalized by definition, and this should drastically cut down on the number of matches that must be looped over. I'm not sure how to perform subsequence matching in PyTorch, but there should be a way to do this as a vectorized operation.

## 2025-01-04 03:21: review comment

vllm-project/vllm#11368 [Frontend][Misc] Don't Repeat Yourself (DRY) Sampling ([on GitHub](https://github.com/vllm-project/vllm/pull/11368#discussion_r1902276431))

> 50 is more than enough. In practice, top logits tend to be on the order of 10^2, and 1.75^50 is already 10^12. This will double performance for pathological inputs.

## 2025-01-04 03:19: review comment

vllm-project/vllm#11368 [Frontend][Misc] Don't Repeat Yourself (DRY) Sampling ([on GitHub](https://github.com/vllm-project/vllm/pull/11368#discussion_r1902276269))

> Probably makes more sense to link to the original PR (https://github.com/oobabooga/text-generation-webui/pull/5677), as that contains a detailed description and discussion, whereas this is just code similar to the code below.

## 2024-12-14 12:25: comment

ggml-org/llama.cpp#10758 Feature Request: Source code highlight and math formula rendering ([on GitHub](https://github.com/ggml-org/llama.cpp/issues/10758#issuecomment-2543085733))

> Ah, I didn't know that. Makes sense to stick to gzip then!

## 2024-12-14 11:53: comment

ggml-org/llama.cpp#10783 server : fix logprobs, make it OAI-compatible ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/10783#issuecomment-2543074190))

> Providing more information in extra fields sounds good, but I hope we can all agree that the fields `logprob` and `top_logprobs` **must** contain the pre-sampler log probabilities, and the pre-sampler top tokens, respectively. Those field names are from the OAI spec, and having the same names with different semantics would be a nightmare.

## 2024-12-14 11:47: comment

ggml-org/llama.cpp#10783 server : fix logprobs, make it OAI-compatible ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/10783#issuecomment-2543072549))

> > What we are specifically talking about is the perplexity of a token sequence *as it's being generated.* The corresponding probability distribution is post-samplers. I don't see why the perplexity of such a sequence using the pre-samplers distribution would be a meaningful number.
> 
> Regardless of how one feels perplexity should be computed, doing so isn't the only application of logprobs. For confidence estimation, we absolutely want the pre-sampler probabilities, because otherwise samplers become a self-fulfilling prophecy where the confidence goes up because the choices are narrowed down by the samplers. In the common case where only a single token remains, this would give 100% confidence, which is patently absurd because that "confidence" is manufactured by truncation.

## 2024-12-14 11:23: comment

ggml-org/llama.cpp#10758 Feature Request: Source code highlight and math formula rendering ([on GitHub](https://github.com/ggml-org/llama.cpp/issues/10758#issuecomment-2543065049))

> Which reverse proxies don't support Brotli? Brotli is more than 10 years old, and e.g. nginx has supported it since 2016.

## 2024-12-14 01:37: comment

ggml-org/llama.cpp#10758 Feature Request: Source code highlight and math formula rendering ([on GitHub](https://github.com/ggml-org/llama.cpp/issues/10758#issuecomment-2542626755))

> Note that Brotli is also supported on all browsers except IE, and usually gives about 20% better compression than gzip.

## 2024-12-14 01:11: comment

ggml-org/llama.cpp#10803 sampling : refactor + optimize penalties sampler ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/10803#issuecomment-2542609367))

> Putting `top_k` first and defaulting it to a high value is a reasonable compromise. AFAIK, `top_k` is already special-cased because `top_k = 1` disables the entire sampler chain and disregards sampler order, even if it would have changed which token is in first position. `top_k` is a terrible sampler for steering generation anyway, and the value chosen by the user will usually be either `1` (if they want greedy sampling) or whatever the default is.
> 
> A `top_k` of `128` is already extremely generous. In practice, the 50th most probable token is often below `10^-7` already. IMO, llama.cpp could impose a maximum of `128` *even when the user chooses `0`,* that is, no limit. That would bring the performance benefits to users of frontends that always set a value for `top_k`, and typically default to `0`.

## 2024-12-14 00:52: comment

ggml-org/llama.cpp#10783 server : fix logprobs, make it OAI-compatible ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/10783#issuecomment-2542600170))

> @JohannesGaessler 
> 
> > Regarding log probs of before vs. after samplers: my opinion is that they should reflect the probabilities after samplers since by applying samplers you are intentionally distorting the probability distribution that the model puts out.
> 
> You are intentionally distorting the probability distribution *for the purpose of choosing a token.* The distribution produced by samplers leads to better output being generated in practice, which is why samplers are being used.
> 
> But when users request logprobs, they are interested in *information.* The post-sampler distribution doesn't contain any information, it's just an ad-hoc, heuristic construct made to help the generator pick a token. Most samplers don't even take the input context into account. By contrast, the original distribution produced by the model reflects the insights from training and the subtleties of the specific context. Standard metrics like perplexity aren't even well-defined on many post-sampler distributions because those can assign zero probabilities to tokens, resulting in infinite perplexity if the test sequence does contain one of those tokens.
> 
> Moreover, sampler transformations are a one-way process: The post-sampler distribution can be generated from the pre-sampler distribution given the sampler parameters, but the reverse is not true in general. Therefore, returning the pre-sampler distribution is in a sense a superset of returning the post-sampler one.

## 2024-12-14 00:28: review comment

ggml-org/llama.cpp#10783 server : fix logprobs, make it OAI-compatible ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/10783#discussion_r1884676253))

> Not sure if "gating" this functionality is a good idea. This is what the OpenAI API does. If llama.cpp claims OAI compatibility, it shouldn't come with a fine print of *"...but only if you enable this ad-hoc CLI flag"*.

## 2024-12-13 04:15: review

ggml-org/llama.cpp#10783 server : fix logprobs, make it OAI-compatible ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/10783#pullrequestreview-2501248289))

> Great stuff! This will make the server much more useful for research-type work. I have tested many inference engines, and all of them have at least one bug related to obtaining logprobs, which led me to hack together my own server to work with them. Glad I'll finally be able to ditch that!

## 2024-12-13 04:05: review comment

ggml-org/llama.cpp#10783 server : fix logprobs, make it OAI-compatible ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/10783#discussion_r1883254096))

> The surrounding field is called `top_logprobs`, but the inner value is labeled as `prob`. Which is it – a prob or a logprob?

## 2024-12-13 04:01: comment

ggml-org/llama.cpp#10803 sampling : refactor + optimize penalties sampler ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/10803#issuecomment-2540503369))

> > Decided to move the penalties sampler at the end of the default sampling chain.
> 
> Please don't. This will substantially change default sampler behavior. With DRY, I have always recommended putting it before truncation samplers because then sufficiently penalized tokens get truncated away, which matches the intuitive expectation that repeating tokens should not occur at all under certain conditions. This is what all other inference engines that implement DRY do by default.
> 
> It's great that the order is now fully configurable, but changing the default will break a lot of settings that work fine now.

## 2024-12-12 11:36: comment

ggml-org/llama.cpp#10783 server : fix logprobs, make it OAI-compatible ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/10783#issuecomment-2538643528))

> > It's the prob after `common_sampler_sample`, so the sampler chain is already applied
> 
> That is wrong and needs to be changed. Post-sampler probs are essentially worthless.
> 
> Imagine you are doing greedy sampling (`top_k = 1`). You want to know which other choices were available at each token position, how probable your entire token sequence is (one of the classic applications of logprobs) etc. So you set `logprobs = true` and `top_logprobs = 10` in the request.
> 
> But with the current logic, the `logprob` field in the result is simply `0` for every token, corresponding to a probability of `1`, because the `top_k` sampler leaves only the most probable token, and after normalization, that token has probability 100%. Also, the `top_logprobs` field will contain only that token, because all other tokens were cut off by the sampler.
> 
> Samplers destroy information in order to make a choice. The whole point of requesting logprobs is to get that information. We already know which choice was made (the token in the result), so the distorted probability distribution left over by the sampler chain is useless. Pretty much every standard use case for logprobs (confidence estimation, beam search guidance) breaks down if the probs are post-sampling.

## 2024-12-12 06:53: comment

ggml-org/llama.cpp#10783 server : fix logprobs, make it OAI-compatible ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/10783#issuecomment-2537961045))

> Based on the example response, it appears that this implementation returns *probabilities* (between `0` and `1`) but labels them as *log probabilities* (which by definition must be between `-infinity` and `0`). I don't know which of the two is expected over the `/completion` endpoint, but naming the field `logprob` when it contains a plain probability is certainly wrong.
> 
> Also, just to clarify, `logprob` and `top_logprobs` are the values *before* samplers, right? That is, before any penalties, truncation, etc. are applied and distort the probability distribution. In other words, they should contain the raw distribution that the model produces, not the transformed distribution that the generator samples from. Because the data is useless for many applications otherwise (such as confidence estimation).

## 2024-12-06 05:19: comment

turboderp-org/exllamav2#689 [BUG] `generator.iterate()` returns corrupted result objects in some cases ([on GitHub](https://github.com/turboderp-org/exllamav2/issues/689#issuecomment-2522166193))

> > I don't really agree with this. It works when the stop condition is specifically an EOS token, but for stop strings and for reaching the token limit, you'd have to run dummy iterations for jobs that have already reached an end state in their previous iteration.
> 
> I completely agree that there shouldn't be "dummy iterations" in the background. But that doesn't mean that the generator should emit *result* objects for jobs for which there aren't any actual results.
> 
> This isn't how most other libraries operate either. An HTTP server doesn't push incomplete requests to the handler just to inform it that it is still listening on the socket. If something goes wrong during generation, I expect the library to raise an exception, rather than telling me intermittently "yes, I'm still making progress, although I don't have anything to show yet".
> 
> The way the generator operates is fine; I just think `iterate()` should filter out result objects that don't contain results.

## 2024-12-04 08:50: comment

dphnAI/sonar#856 sampler: optimize DRY performance using z-algorithm ([on GitHub](https://github.com/dphnAI/sonar/pull/856#issuecomment-2516584476))

> When testing the original implementation, it was found that limiting match length (which turns the quadratic algorithm into a linear one because the inner loop has bounded iteration count) gives the same performance as the substantially more complicated Z-Algorithm. Was this not true in your tests?

## 2024-12-04 08:43: comment

turboderp-org/exllamav2#689 [BUG] `generator.iterate()` returns corrupted result objects in some cases ([on GitHub](https://github.com/turboderp-org/exllamav2/issues/689#issuecomment-2516568488))

> > Alternatively, an iteration could simply not return a result for a job that doesn't produce output, as opposed to returning an empty result.
> 
> That's indeed the behavior I would have expected. I agree that the other two options are bad, but the current approach is a bit as if an HTTP server framework were to emit empty request objects to the handler while request chunks arrive over TCP, and then emit the populated object once the complete request has been parsed.
> 
> In general, I believe that objects should make as many guarantees about their structure as possible to simplify downstream code. The reasonable assumption
> 
> ```
> result["eos"] XOR ("text" in result)
> ```
> 
> does not hold with the current implementation, and that forces the user to either complicate their state machine or to weaken lookups like you described. IMO it would be preferable to just not receive such incomplete results in the first place. Alternatively, they could contain a field that specifies why there is no token content, but I see very little value in that from a user perspective.

## 2024-12-02 03:15: comment

turboderp-org/exllamav2#689 [BUG] `generator.iterate()` returns corrupted result objects in some cases ([on GitHub](https://github.com/turboderp-org/exllamav2/issues/689#issuecomment-2510476637))

> But then why is the result object emitted at all? AFAICT, such objects contain no actionable information. It's not even possible to tell which of the conditions you describe has occurred. What is the user supposed to do with such a "result"?

## 2024-11-29 04:59: comment

turboderp-org/exllamav2#688 Prevent NPE in `deallocate_pages` ([on GitHub](https://github.com/turboderp-org/exllamav2/pull/688#issuecomment-2507091880))

> @turboderp
> 
> I tried to rebase this, but it appears that 735fa7b4c3fde55d8274b58a2e0e66c75bfb72a2 is not in `dev` for some reason. Not sure what to do here.

## 2024-11-29 04:46: issue

turboderp-org/exllamav2#689 [BUG] `generator.iterate()` returns corrupted result objects in some cases ([on GitHub](https://github.com/turboderp-org/exllamav2/issues/689))

> ### OS
> 
> Linux
> 
> ### GPU Library
> 
> CUDA 12.x
> 
> ### Python version
> 
> 3.12
> 
> ### Pytorch version
> 
> 2.5.0
> 
> ### Model
> 
> _No response_
> 
> ### Describe the bug
> 
> This is an actual result object I received from `generator.iterate()`:
> 
> ```
> {
>   "job": ExLlamaV2DynamicJob 941,
>   "stage": "streaming",
>   "eos": False,
>   "serial": 941,
>   "identifier": 941,
> }
> ```
> 
> As you can see, `eos` is `False`, but the fields `text`, `token_ids`, etc. are all missing. Thus this "result" object contains no information at all. I have not been able to determine yet whether there are tokens missing from the output because of this, or this is a non-event that gets emitted for some reason.
> 
> This is a VERY rare occurrence. I have to start hundreds of jobs and generate between 10,000 and 50,000 tokens in order for this to happen. Perhaps a race condition somewhere in the threading logic?
> 
> 
> ### Reproduction steps
> 
> Any use of the dynamic generator appears to trigger this eventually, provided enough jobs are started and enough tokens are generated. Just place a check like
> 
> ```python
> if result["stage"] == "streaming":
>     assert result["eos"] or ("text" in result)
> ```
> 
> in the loop and eventually you will get an error.
> 
> 
> ### Expected behavior
> 
> If EOS has not been reached, results should contain token data.
> 
> 
> ### Logs
> 
> _No response_
> 
> ### Additional context
> 
> _No response_
> 
> ### Acknowledgements
> 
> - [X] I have looked for similar issues before submitting this one.
> - [X] I understand that the developers have lives and my issue will be answered when possible.
> - [X] I understand the developers of this program are human, and I will ask my questions politely.

## 2024-11-29 04:19: pull request

turboderp-org/exllamav2#688 Prevent NPE in `deallocate_pages` ([on GitHub](https://github.com/turboderp-org/exllamav2/pull/688))

> If `deallocate_pages` is called on a job for which `allocate_pages` has not been called (see `iterate_start_jobs` for conditions under which this is true), `allocated_pages` is `None`, raising a NPE when attempting to iterate.
> 
> In particular, this prevents `clear_queue` from working. In practice, this problem readily occurs when starting a few jobs and then calling `clear_queue`.

## 2024-11-08 05:44: review

ggml-org/llama.cpp#10048 sampling: add K-Shift sampler ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/10048#pullrequestreview-2422720840))

> The technique described in the paper is indeed very promising, but I have to agree with @slaren: This sampler is not very useful without the algorithmic framework outlined by the paper.
> 
> The problem is that unlike XTC, K-Shift sampling fails to make *any* guarantees about token probabilities. The 5th-highest token might have a probability of `7.3%` (in which case it could be an interesting path to explore) or `0.000000032%` (in which case it is almost certainly garbage), and the sampler cannot distinguish between the two. Thus this is a trial-and-error sampler for which you have to do trial-and-error every time you use it.
> 
> To make K-Shift sampling useful, it needs either
> 
> * an implementation of the confidence-maximizing beam search strategy described in the paper, *or*
> * additional parameters that allow it to take probability magnitudes into account.
> 
> As it stands, all this sampler does is choose the first word of the output for you, which you can do yourself by just adding it to the input, in about as much time as it takes to fiddle with the parameter.

## 2024-11-08 05:28: review comment

ggml-org/llama.cpp#10048 sampling: add K-Shift sampler ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/10048#discussion_r1833722779))

> This does not match the paper, in which (AFAICT) *exactly* the `k`-th token is selected, rather than sampling from all tokens except the top `k-1` ones.

## 2024-11-08 05:26: review comment

ggml-org/llama.cpp#10048 sampling: add K-Shift sampler ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/10048#discussion_r1833721451))

> There appears to be a bug here: If at the first token position, `ctx->k >= (int) cur_p->size` (e.g. because a preceding truncation sampler has already removed too many tokens) then we return and `k_set` remains false. This means that K-Shift will only take effect on the *second* (or later) token of the output, violating its contract.

## 2024-11-05 06:55: issue

ollama/ollama#7504 Expose DRY and XTC parameters ([on GitHub](https://github.com/ollama/ollama/issues/7504))

> Llama.cpp has recently added support for the [DRY](https://github.com/oobabooga/text-generation-webui/pull/5677) and [XTC](https://github.com/oobabooga/text-generation-webui/pull/6335) sampling algorithms (https://github.com/ggerganov/llama.cpp/pull/9702 and https://github.com/ggerganov/llama.cpp/pull/9742, respectively).
> 
> DRY and XTC are widely used for creative tasks, and are recommended in the model cards of many popular finetunes.
> 
> It would be nice to be able to use DRY and XTC parameters when making API calls to Ollama. All the backend machinery is already present in llama.cpp, so presumably this would require little more than forwarding those parameters from the request to the engine.

## 2024-11-05 06:44: issue

janhq/jan#3950 feat: Expose DRY and XTC parameters in frontend ([on GitHub](https://github.com/janhq/jan/issues/3950))

> ### Problem Statement
> 
> Llama.cpp has recently added support for the [DRY](https://github.com/oobabooga/text-generation-webui/pull/5677) and [XTC](https://github.com/oobabooga/text-generation-webui/pull/6335) sampling algorithms (https://github.com/ggerganov/llama.cpp/pull/9702 and https://github.com/ggerganov/llama.cpp/pull/9742, respectively).
> 
> DRY and XTC are widely used for creative tasks, and are recommended in the model cards of many popular finetunes.
> 
> 
> ### Feature Idea
> 
> It would be nice to be able to set DRY and XTC parameters from the Jan frontend. SillyTavern already has a frontend for those samplers, which could be used as a reference.

## 2024-10-28 14:55: comment

ggml-org/llama.cpp#10071 llama : remove Tail-Free sampling ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/10071#issuecomment-2441825584))

> @ggerganov
> 
> Although I too am very interested in FIM, I don't have any practical experience with it yet. That being said, coding appears to be the primary application of FIM, and with coding one would very rarely want anything other than the model's "best guess", i.e. greedy sampling. Note that paradoxically, greedily sampling the most likely token at each position does not guarantee that the most likely *sequence* of tokens is being sampled, but this cannot be fixed with the way we currently do sampling.
> 
> The termination strategy is indeed the crux of the matter. While the FIM models I've seen do generate EOS (or a special *end-of-infill* token) when the infill is "complete", for coding, you often don't want them to go that far. Intuitively, you may want the model to infill a unit of code, for example an indentation block. As such, I expect that a hybrid heuristic composed of bracket/indentation matching and a maximum output length could work in practice.
> 
> Stopping when the confidence is low (e.g. measured by some entropy function on the distribution) might be a double-edged sword. Consider this infill task:
> 
> ```c
> int i = 0;
> int j = 0;
> 
> for ([FIM]
> 
> if (j < i) {
>    ...
> }
> ```
> 
> It's likely that there will be one or two loops involving `i` and `j`. But which comes first, and what exactly is expected? That's hard to predict with high confidence, especially given that the order of `j` and `i` is reversed in the following conditional, and it's also possible that the loop uses a different index variable `k`, etc. Thus the entropy of the distribution is likely to be quite high for such common patterns. But I don't think that means we should just stop.
> 
> Instead, a frontend might use a block-based termination strategy (e.g. stop when encountering a `}` and all generated `{` have been closed), combined with a stateful system that samples differently when the user chooses to regenerate, indicating that they aren't satisfied with the output. One approach could be greedily sampling on the first try, and each time the user regenerates that particular FIM output, applying successively stronger XTC configurations (e.g. by lowering `xtc_threshold`) and greedily sampling from the resulting distribution. This will steer the model away from regenerating the solution the user has already rejected, and IMO is a promising strategy for combining the intelligence of greedy sampling with the ability to get multiple distinct solutions.

## 2024-10-28 13:56: comment

ggml-org/llama.cpp#10048 sampling: add K-Shift sampler ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/10048#issuecomment-2441664492))

> I am currently sick and will be off the computer for a few days, but I intend to do a full review of this interesting PR soon.

## 2024-10-28 13:52: comment

ggml-org/llama.cpp#10071 llama : remove Tail-Free sampling ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/10071#issuecomment-2441652066))

> Yes please. Despite its reasonable-sounding theoretical foundations, TFS has not stood the test of time and the collective experience of tens of thousands of power users has shown that it is soundly beaten by Min-P in practice, at a fraction of its complexity.
> 
> FWIW, I believe that Typical and Mirostat should meet the same fate. Judging from presets posted in forums and model cards, they're very rarely used nowadays, and Mirostat in particular is difficult to build an intuition for. The lesson appears to be that samplers using entropy/perplexity as a control metric are overlooking one or multiple key properties that strongly determine output quality. A combination of Min-P and XTC can do anything those samplers can do and more, and do it in a way that is comprehensible to a human operator thinking about probability distributions.
> 
> Heck, even Top-P and Top-K (for values > 1) should probably be deprecated and show a warning when used. Min-P fixes the conceptual flaws of both of them and is flat out superior. AFAIK, those samplers originate from the early OpenAI days and were then incorporated into HF Transformers, after which everyone else cargo culted them into every frontend and backend. Their continued availability (and the fact that they are presented at the very top of most frontends' sampler settings) really hurts the experience of new users, who probably shouldn't be using any sampler other than Temperature, Min-P, XTC, and DRY.

## 2024-10-22 05:20: review comment

ggml-org/llama.cpp#9702 added implementation of DRY sampler (post-refactor) ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/9702#discussion_r1809965251))

> ?

## 2024-10-22 05:18: review comment

ggml-org/llama.cpp#9702 added implementation of DRY sampler (post-refactor) ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/9702#discussion_r1809964040))

> ```suggestion
>         </fieldset>
> ```
> 
> Matches indentation of the opening tag.

## 2024-10-22 05:17: review comment

ggml-org/llama.cpp#9702 added implementation of DRY sampler (post-refactor) ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/9702#discussion_r1809961787))

> ```suggestion
>           ${IntField({ label: "DRY Allowed Length", title: "Tokens that extend repetition beyond this receive exponentially increasing penalty. Default is 2", max: 10, min: 1, step: 1, name: "dry_allowed_length", value: params.value.dry_allowed_length })}
> ```
> 
> I see no reason to disallow choosing `1` here. Even `0` should be possible in principle, though for that value DRY degenerates into something like the additive standard repetition penalty, and the implementation might not be ready for penalizing without sequence context. But there's nothing wrong with an allowed length of `1`, at least.

## 2024-10-22 05:13: review comment

ggml-org/llama.cpp#9702 added implementation of DRY sampler (post-refactor) ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/9702#discussion_r1809955905))

> ```suggestion
>           ${FloatField({ label: "DRY Penalty Multiplier", title: "Set the DRY repetition penalty multiplier. Default is 0.0, which disables DRY.", max: 5.0, min: 0.0, name: "dry_multiplier", step: 0.01, value: params.value.dry_multiplier })}
> ```

## 2024-10-22 05:12: review comment

ggml-org/llama.cpp#9702 added implementation of DRY sampler (post-refactor) ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/9702#discussion_r1809955411))

> There was a discussion above mentioning a format incompatible with TGWUI that SillyTavern would need to accommodate, but the options described here (which include "a JSON-encoded string representing an array of strings") appear to be compatible with existing frontends. Has the proposed change not been implemented yet?

## 2024-10-22 05:07: review comment

ggml-org/llama.cpp#9702 added implementation of DRY sampler (post-refactor) ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/9702#discussion_r1809950686))

> FWIW, I actually designed DRY as a *replacement* for traditional repetition penalties, and I and many others use it as such. Running it alongside the standard repetition or frequency penalties is not something I recommend, as it brings back the grammar distortion effects associated with those samplers.

## 2024-10-22 05:02: review comment

ggml-org/llama.cpp#9702 added implementation of DRY sampler (post-refactor) ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/9702#discussion_r1809946800))

> The phrase "while 0 disables this aspect of the penalty" makes no sense. The penalty context is not an "aspect". If no context is considered, DRY does nothing.

## 2024-10-22 05:00: review comment

ggml-org/llama.cpp#9702 added implementation of DRY sampler (post-refactor) ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/9702#discussion_r1809945247))

> The first sentence is a bit misleading, since it appears to imply that `dry-allowed-length` is "the minimum length of repeated sequences that will be penalized", when it is actually the *maximum* length of repeated sequences that will *not* be penalized.

## 2024-10-22 04:57: review comment

ggml-org/llama.cpp#9702 added implementation of DRY sampler (post-refactor) ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/9702#discussion_r1809943063))

> Might make sense to link to the original PR here for a more comprehensive explanation.

## 2024-10-22 04:55: review comment

ggml-org/llama.cpp#9702 added implementation of DRY sampler (post-refactor) ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/9702#discussion_r1809941711))

> Hmm, I guess this is intended to be alphabetically sorted. Still strange if you're used to the other convention.

## 2024-10-22 04:50: review comment

ggml-org/llama.cpp#9702 added implementation of DRY sampler (post-refactor) ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/9702#discussion_r1809938401))

> Yet another way to disable DRY. Instead, I recommend checking that `dry_base >= 1.0` and rejecting all other values. Values with magnitude below `1` are almost always a mistake, since they cause the penalty to become *smaller* with increasing repetition length. Values below `0` cause nonsensical oscillating behavior of the penalty at even/odd token indices.

## 2024-10-22 04:42: review comment

ggml-org/llama.cpp#9702 added implementation of DRY sampler (post-refactor) ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/9702#discussion_r1809921403))

> The default is correctly set here, so the above appears to be a typo.

## 2024-10-22 04:41: review comment

ggml-org/llama.cpp#9702 added implementation of DRY sampler (post-refactor) ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/9702#discussion_r1809917182))

> The default should be `-1`, otherwise setting a non-zero multiplier does not enable DRY, which is incredibly confusing.

## 2024-10-22 04:39: review comment

ggml-org/llama.cpp#9702 added implementation of DRY sampler (post-refactor) ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/9702#discussion_r1809911635))

> Inconsistent parameter order (compare with `arg.cpp`).

## 2024-10-22 04:37: review comment

ggml-org/llama.cpp#9702 added implementation of DRY sampler (post-refactor) ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/9702#discussion_r1809907224))

> Why is there no command line argument for sequence breakers? They are much more important than `last-n`. Sequence breakers could be specified either as a JSON array, or via *multiple* instances of a `--dry-sequence-breaker` argument, as found in many CLI programs.

## 2024-10-22 04:34: review comment

ggml-org/llama.cpp#9702 added implementation of DRY sampler (post-refactor) ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/9702#discussion_r1809897148))

> I find it confusing that there are two ways to disable DRY in this implementation: By setting `multiplier` to `0`, or by setting `last-n` to `0`. The convention used in TGWUI is that a "last-n" (range) of `0` implies using the full context for the penalty.

## 2024-10-15 05:24: review

ggml-org/llama.cpp#9742 sampling : add XTC sampler ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/9742#pullrequestreview-2368188767))

> I did another full review of the code and while some parts are quite subtle, I'm now pretty confident that the implementation is correct (though I did not run it myself yet).
> 
> @slaren: This is ready to go as far as I'm concerned.

## 2024-10-15 05:21: review comment

ggml-org/llama.cpp#9742 sampling : add XTC sampler ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/9742#discussion_r1800472910))

> ```suggestion
>         cur_p->size -= pos_last;
> ```

## 2024-10-15 05:11: review comment

ggml-org/llama.cpp#9742 sampling : add XTC sampler ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/9742#discussion_r1800466924))

> ```suggestion
> Example usage: `--xtc-probability 0.5 --xtc-threshold 0.1`
> ```

## 2024-10-15 05:03: review comment

ggml-org/llama.cpp#9742 sampling : add XTC sampler ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/9742#discussion_r1800460376))

> :open_mouth:  I had no idea! So llama.cpp users are getting crap samplers from the Stone Age without even realizing it. That's terrible. I would have expected a clean slate that samples from the raw model distribution unless parameters are set explicitly.
> 
> Anyway, this means your example command is correct, of course.

## 2024-10-15 04:56: review comment

ggml-org/llama.cpp#9742 sampling : add XTC sampler ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/9742#discussion_r1800455882))

> My basic point is that the tests serve the code, not the other way round. Code is only ever changed in response to failing tests if the code is found to have a bug.
> 
> I had a similar problem with tests for an experimental sampler I wrote for llama.cpp a while ago, and I was able to work around it by using a different set of token probabilities in the tests that I constructed specifically so that after probability renormalization, the resulting values were exactly representable in floating point.

## 2024-10-15 04:33: review comment

ggml-org/llama.cpp#9742 sampling : add XTC sampler ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/9742#discussion_r1800438137))

> Those argument names are not valid anymore. Same above.

## 2024-10-15 04:30: review comment

ggml-org/llama.cpp#9742 sampling : add XTC sampler ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/9742#discussion_r1800436168))

> Ugh, no. Never change correct code to satisfy tests. If the code is semantically correct, and the tests don't pass, the tests need to be adapted to account for things such as floating point shenanigans. But changing the code itself is always wrong, unless of course the code has a bug.
> 
> The correct way to express this condition is
> 
> ```c
> if (cur_p->data[i].p >= ctx->threshold) {
> ```
> 
> Nothing else will do. And the tests need to work with that, or the tests are wrong.

## 2024-10-15 04:20: review comment

ggml-org/llama.cpp#9742 sampling : add XTC sampler ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/9742#discussion_r1800428749))

> I don't get it. Seems like the order is correct by default (XTC after truncation, which Min-P is). And all samplers are set to neutral (off) by default, right? So what does `--sampling-seq mx` do that wouldn't happen otherwise?

## 2024-10-15 04:14: review comment

ggml-org/llama.cpp#9702 added implementation of DRY sampler (post-refactor) ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/9702#discussion_r1800425283))

> The copyright holder of that portion of Kobold's code is the author of the implementation, @pi6am. Not the maintainer of the project (unless the two signed a copyright assignment agreement). So you would need their permission to relicense that code, which they might be willing to give.
> 
> Personally, I think that the MIT license used by llama.cpp is a terrible choice for projects like this, and this issue is one of the reasons. Licensing under MIT or other permissive licenses basically means you're gifting your code to businesses to put behind closed gates, while at the same time limiting what code you yourself can reuse from other open source projects. It's the worst of both worlds.

## 2024-10-14 05:00: review comment

ggml-org/llama.cpp#9742 sampling : add XTC sampler ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/9742#discussion_r1798748850))

> Can't the whole thing be accomplished by just advancing the `cur_p->data` pointer to skip the elements to be removed? That would avoid the need to shift potentially hundreds of thousands of elements.

## 2024-10-14 04:54: review comment

ggml-org/llama.cpp#9742 sampling : add XTC sampler ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/9742#discussion_r1798746198))

> Why this epsilon instead of a regular comparison?

## 2024-10-14 04:50: review comment

ggml-org/llama.cpp#9742 sampling : add XTC sampler ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/9742#discussion_r1798744408))

> Why is this called "distance"?

## 2024-10-14 04:46: review comment

ggml-org/llama.cpp#9742 sampling : add XTC sampler ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/9742#discussion_r1798742411))

> What is the purpose of this function?

## 2024-10-14 04:42: review comment

ggml-org/llama.cpp#9742 sampling : add XTC sampler ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/9742#discussion_r1798740746))

> If there are exactly two tokens we can still remove one of them if they are both above the threshold. So this inequality should probably be a strict `<`.

## 2024-10-14 04:34: review comment

ggml-org/llama.cpp#9742 sampling : add XTC sampler ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/9742#discussion_r1798737533))

> See above.

## 2024-10-14 04:32: review comment

ggml-org/llama.cpp#9742 sampling : add XTC sampler ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/9742#discussion_r1798736847))

> See above.

## 2024-10-14 04:30: review comment

ggml-org/llama.cpp#9742 sampling : add XTC sampler ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/9742#discussion_r1798736231))

> Is it still necessary to pass an explicit sampler chain via `--sampling-seq` in order to activate XTC? I thought that it is now in the sampler chain by default, and disabled by having `xtc_probability` set to `0`.

## 2024-10-14 04:27: review comment

ggml-org/llama.cpp#9742 sampling : add XTC sampler ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/9742#discussion_r1798735049))

> `0.5` does not disable XTC. *Any value strictly greater than `0.5`* disables XTC. But that comment should probably be removed entirely, because the correct and natural mechanism to disable XTC is via the probability. No secondary mechanism is needed.

## 2024-10-14 04:25: review comment

ggml-org/llama.cpp#9742 sampling : add XTC sampler ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/9742#discussion_r1798734280))

> The default is `0` according to the code below.

## 2024-10-14 04:23: review comment

ggml-org/llama.cpp#9742 sampling : add XTC sampler ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/9742#discussion_r1798733351))

> According to longstanding UNIX command line convention, single-hyphen arguments should be single letters, so they can be combined into an unambiguous multi-argument string following a single hyphen. I don't know if the command line parser used by llama.cpp would even work with an argument like `-xtc-p`, but it is certainly not how most CLIs operate, and would break many parsing libraries.

## 2024-10-14 04:14: comment

ggml-org/llama.cpp#9742 sampling : add XTC sampler ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/9742#issuecomment-2409909336))

> > This can be done by penalizing exactly one top token if threshold is above 0.5, I will add it as a separate PR once this gets merged.
> 
> That's an interesting proposal, but it sounds like a completely new sampler, rather than an addition to XTC. I recommend submitting that mechanism as a separate sampler under a new name. It's pretty much the inverse of XTC in the way it removes tokens.

## 2024-10-12 13:02: comment

ggml-org/llama.cpp#9742 sampling : add XTC sampler ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/9742#issuecomment-2408557369))

> If frontends don't expose `xtc_t_max` then the parameter is useless. If frontends do expose it, then users will play with it, the output will become less creative rather than more creative, and people will conclude "XTC doesn't work".
> 
> I maintain that `xtc_t_max` doesn't belong in XTC. If you believe otherwise, there is a very simple way to resolve this: Submit that parameter in a separate PR, so that it may be evaluated *on its own merit.*
> 
> But please don't use the popularity that XTC has gained to try to shoehorn your own ideas into the sampler by coupling the two, and then submitting them under the title "add XTC sampler". There is nothing wrong in principle with adding parameters to a sampler, including XTC, but that is not the way to do it.

## 2024-10-12 03:48: comment

ggml-org/llama.cpp#9742 sampling : add XTC sampler ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/9742#issuecomment-2408337502))

> @slaren 
> 
> > I don't think it is strictly necessary to clone the exact same behavior as the original implementation, the idea can be improved, but in that case out of respect for the original author and to avoid confusion, it may be better to use a different name for the sampler. Unless that's ok with @p-e-w.
> 
> As I have stated above, the plain implementation from this PR (without special treatment for `\n` and `EOS`) **is** the original design. The special tokens hack was added by the maintainer against my objections because some users were complaining loudly about the behavior with certain large finetunes. As far as I'm concerned, that hack doesn't belong in XTC, and the other implementations (Kobold and ExLlamaV2) thankfully don't have it.
> 
> What is **not** part of the original XTC design is the `xtc_t_max` parameter introduced by this PR. No other implementation has that parameter, and as I have explained in detail above, I consider adding that parameter a bad idea because it complicates the user interface with an extremely capricious knob that can actually do the opposite of what XTC is designed for.

## 2024-10-10 03:27: review

ggml-org/llama.cpp#9742 sampling : add XTC sampler ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/9742#pullrequestreview-2358771984))

> Please add support for using XTC via the API (`server`), as otherwise most people won't be able to benefit from it.
> 
> Make sure to match the semantics of the other API implementations (TGWUI, ExLlamaV2, Kobold):
> 
> * The full parameters names `xtc_probability`, `xtc_threshold` must be used instead of the abbreviations from this PR.
> * XTC should be in the sampler chain by default, with `xtc_probability` set to 0, so that it can be enabled by setting `xtc_probability` to something > 0, as in the other implementations.

## 2024-10-10 03:21: review comment

ggml-org/llama.cpp#9742 sampling : add XTC sampler ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/9742#discussion_r1794560068))

> ```suggestion
>         || ctx->threshold > 0.5f
> ```
> 
> Any threshold > 0.5 already disables XTC, since it is impossible for more than one token to have a probability greater than 1/2.

## 2024-10-10 03:14: review comment

ggml-org/llama.cpp#9742 sampling : add XTC sampler ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/9742#discussion_r1794556716))

> ```suggestion
> By removing top tokens XTC can improve the variety of answers, break writing clichés and inhibit repition, since clichés and repeated phrases are usually more likely to appear. By keeping the last token above the threshold, XTC ensures that the answer is still coherent. XTC is meant to be used for creative tasks, but feel free to experiment with different settings for different models.
> ```

## 2024-10-10 03:13: review comment

ggml-org/llama.cpp#9742 sampling : add XTC sampler ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/9742#discussion_r1794556225))

> ```suggestion
> Exclude Top Choices (XTC) is a unique sampler that is designed to remove top tokens from consideration and avoid more obvious and repetitive outputs. With a chance of `xtc-p` it searches for tokens with probabilities of `xtc-t` threshold and above, then removes all such tokens except the least probable one.
> ```

## 2024-10-10 03:12: review comment

ggml-org/llama.cpp#9742 sampling : add XTC sampler ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/9742#discussion_r1794555718))

> ```suggestion
> -   `--xtc-t-max N`: Sets a maximum probability threshold for tokens to be removed (highly experimental) (default: 1.0).
> ```

## 2024-10-08 03:30: comment

ggml-org/llama.cpp#9742 sampling : add XTC sampler ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/9742#issuecomment-2398708288))

> @MaggotHATE 
> 
> > No, it a measurement of a model's *perceived creativity.* If a model is already creative enough, more clichés will be less probable - and the range of tokens we perceive as undesirable would have lower ceiling.
> 
> No, that interpretation doesn't work, because the model's innate creativity is context-dependent. It's impossible to say something like "this model places clichéd tokens below 60% probability, so we set `xtc_t_max` to 0.6". Such trained cliché-avoidance behavior will never be uniform. On the other hand, it's perfectly reasonable to say "any token that the model assigns a probability of 10% or greater is likely to make sense, so we set `xtc_t` to 0.1".
> 
> The `xtc_t_max` parameter has no plain interpretation, and getting the value wrong will *reinforce* clichéd behavior by shifting probability mass to the top token, something that can never happen with the original XTC parameters, no matter which values you choose. That's the main reason I consider `xtc_t_max` to be bad: If you pick the wrong value, XTC will suddenly do the *opposite* of what it is designed to do. In other words, it's a classic footgun. And no value below 1 is safe a priori; you always have to experiment, and a value so obtained doesn't carry over to any other model or input.
> 
> `xtc_t_max` is a hack that may allow certain individual users to adapt certain models to work slightly better than they would otherwise. It can also wreck XTC, and even invert its purpose, if set to a slightly wrong value, or if left unchanged from a previously good value after switching to a different model. It's unstable and unpredictable, and can end up doing the opposite of what the user wants. Such a parameter should not be exposed by software used by so many people, and no other implementation of XTC provides it. If it works well for you, then I recommend keeping it in a fork.

## 2024-10-08 02:59: comment

ggml-org/llama.cpp#9742 sampling : add XTC sampler ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/9742#issuecomment-2398637443))

> @slaren 
> 
> > The implementation in textgen-webui also seems to completely disable itself if any special tokens would be removed, which I imagine is important.
> 
> That mechanism is not part of the original design, and doesn't exist in other implementations such as those in Kobold and ExLlamaV2. It was added by the TGWUI maintainer against my objections after a prolonged discussion prompted by some users complaining about undesired behavior with certain large models. Many others, including myself, have not experienced such problems, and I do not recommend adding this hack to llama.cpp.

## 2024-10-06 03:33: comment

ggml-org/llama.cpp#9702 added implementation of DRY sampler (post-refactor) ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/9702#issuecomment-2395277665))

> @wwoodsTM 
> 
> Fair enough, as long as everything works it should be fine, and since you've already implemented it I guess there's little point in changing it now. The elephant in the room with such decisions is usually maintainability, but to be frank I doubt this code will need to be touched very often.
> 
> BTW, I love the output you got with the demonstration example. It shows not only that DRY is capable of stopping repetition (which is a mathematical certainty in principle), but that the model recovers *organically* from the intervention, creating a natural transition to a completely different train of thought. Many people have told me that they expect DRY to just make the model paraphrase the previous output instead of repeating it verbatim, or introduce spelling mistakes, but your output demonstrates that this usually doesn't happen with current-gen models. And it's even less likely to happen in actual conversations, because in such scenarios, DRY gradually increases the penalty rather than just slamming the door because the user already imposed a 9-token repetition like in this example.

## 2024-10-06 03:10: comment

ggml-org/llama.cpp#9742 sampling : add XTC sampler ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/9742#issuecomment-2395273393))

> > Consider a model which, as a result of finetuning, is now less likely to output the phrase in your example: less likely doesn't mean "erased entirely", and such models may still be able to generate it, but with lower probability. In such case XTC will remove a more probable (supposedly less clichéd) variant and increase the chance of choosing a previously less probable cliché. In the long run it can steer such finetuned model back to its baseline, "undoing" the effect of finetuning to some extent.
> 
> So the purpose of `xtc_t_max` is to act as a countermeasure so that the finetune's anti-cliché countermeasures don't get overridden by XTC, which is itself an anti-cliché countermeasure? That's highly convoluted.
> 
> I suspect that this parameter is useless in most cases, actively harmful unless extremely carefully calibrated for each model and input, and above all else, confusing and very difficult to interpret for most users. The standard XTC threshold gives you a straightforward knob to tweak, with a clearly defined meaning: The probability that you consider "viable". By contrast, with `xtc_t_max`, you have to guess to what degree the finetune has already suppressed clichés, and that degree might not even be uniform across all clichés. Essentially, `xtc_t_max` means nothing at all. It's just a value that you can fiddle with in the hope that you will like the output better.
> 
> IMO, `xtc_t_max` is a philosophical mismatch for XTC, injecting complexity and volatility into an otherwise simple and straightforward sampler. I considered several additional parameters while designing XTC, but in the end decided against including any of them, because simplicity is king, and interpretability is what makes parameters useful in the first place.

## 2024-10-05 03:25: comment

ggml-org/llama.cpp#9702 added implementation of DRY sampler (post-refactor) ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/9702#issuecomment-2394882805))

> KoboldCPP's handling of sequence breakers is excellent, and it's great to see it ported here.
> 
> However, the Z-algorithm is actually unnecessary complexity as I had remarked in the Kobold PR. Quadratic runtime can be avoided by simply capping the maximum sequence length being matched (to 50, in the case of text-generation-webui). The penalty is exponential in the match length, so this makes no difference in practice as the value will be astronomically large regardless. This can simplify the algorithm considerably, and has been tested to perform well even in the worst-case scenario where the input consists entirely of repetitions of a single token.
> 
> Personally, I prefer simplicity over notions of algorithmic elegance if performance is demonstrably equivalent as in this case, although I accept and respect that not everyone shares that opinion.
> 
> Either way, great to see this happening! Make sure you run some basic smoke tests before merging this in, e.g. using the input from the "Demonstration" section of my original PR, to verify the system is actually doing what it is supposed to, since the implementation is fairly complex at this point.

## 2024-10-05 03:07: comment

ggml-org/llama.cpp#9742 sampling : add XTC sampler ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/9742#issuecomment-2394878515))

> What is the theory behind the `xtc_t_max` parameter? It seems to me that in many cases, that parameter would do the opposite of what XTC is supposed to do: *Reduce* creativity compared to not using XTC at all.
> 
> Here's an example: Imagine the input is `... shiver down his`, and the predictions from the model are
> 
> ```
> spine 0.65
> back 0.15
> throat 0.12
> ...
> ```
> 
> With the original XTC algorithm and `xtc_t` set to 0.1, `spine` and `back` will be eliminated, leaving `throat` and the rest of the distribution. The behavior is more creative because the most clichéd continuations are gone.
> 
> Now let's say you set `xtc_t` to 0.1 again, and you also set the `xtc_t_max` parameter from this PR to 0.6. In that case, the algorithm will eliminate only `back`, leaving `spine` because it is above the upper threshold. The probability mass of `back` is distributed to the remaining tokens after renormalization, and the most clichéd continuation (`spine`), the one we want to avoid above all else, **is now *even more likely* than it would have been if we had done nothing at all.**
> 
> That doesn't seem right.

## 2024-10-05 02:51: review comment

ggml-org/llama.cpp#9742 sampling : add XTC sampler ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/9742#discussion_r1788469045))

> I'm quite sure performance will be visibly affected if there is a high baseline speed and a large vocabulary (some models have 200k tokens in their vocabulary nowadays). If you are seeing 80 t/s normally, then there's no way you can loop over 200k candidates 80 times per second on most hardware, in addition to all the other TG work.
> 
> The TGWUI implementation uses PyTorch vector operations for high performance; maybe something equivalent can be done here.

## 2024-10-05 02:41: review comment

ggml-org/llama.cpp#9742 sampling : add XTC sampler ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/9742#discussion_r1788467912))

> Setting `threshold` to 0 should not disable XTC. It should eliminate all tokens except for the least probable one, in line with the XTC mechanism, since all tokens have probability >= 0. Anything else is an unnecessary and confusing special case, given that setting `probability` to 0 already disables XTC in a natural and intuitive manner.
> 
> And there are cases where it *does* make sense to do this. In fact, it's quite an interesting option to have when combining XTC with aggressive truncation.

## 2024-09-23 03:02: comment

turboderp-org/exllamav2#625 Add Exclude Top Choice (XTC) sampler ([on GitHub](https://github.com/turboderp-org/exllamav2/pull/625#issuecomment-2367152715))

> @turboderp 
> 
> > Note that because it apparently isn't meant to affect the top choice unless there's at least one other option over the threshold, there are many cases where it still doesn't have an effect. E.g. for most models, "why don't scientists trust" will be followed by "atoms" with about a 99% likelihood, and since the filter is applied after top-P, min-P etc., there are limits to what it will do in cases where the model is already very certain, unless you also disable truncation samplers.
> 
> Correct, and in fact a relatively large parameter range is viable. I've experimented with `xtc_threshold` between 0.05 and 0.25, and `xtc_probability` between 0.2 and 1.0. Many models remain coherent for almost any pair of parameter values from those ranges, and effects on model behavior range from "barely noticeable" to "altered beyond recognition".
> 
> As `xtc_threshold` approaches 0.5, the effect vanishes, and as `xtc_probability` approaches 0, the effect also vanishes, so there is a lot of room for adjustment if the output shows undesired artifacts.

## 2024-09-23 02:48: comment

oobabooga/textgen#6335 Exclude Top Choices (XTC): A sampler that boosts creativity, breaks writing clichés, and inhibits non-verbatim repetition ([on GitHub](https://github.com/oobabooga/textgen/pull/6335#issuecomment-2367144235))

> @josephrocca 
> 
> > Wouldn't it be better to use a *relative* probability threshold like `min_p`? I.e. if there are other candidates within (e.g.) 10% of the size of the largest probability, then it activates.
> 
> Here's why that doesn't work, or at least, why it doesn't do the same thing as XTC:
> 
> Let's say the prompt is `... shivers down her`, and the predictions are
> 
> 1. `spine` 0.79
> 2. `back` 0.12
> 3. ...
> 
> We want to break the trite cliché of "shivers down her spine". With XTC, we can decide in an *absolute* sense that a token with a probability above 10% is a "viable" token. That's quite intuitive, because something that has a 10% chance of happening is pretty much by definition a sensible option. If choosing something with a probability of 10% makes the model go off the rails, then it can go off the rails anyway.
> 
> Now let's say that instead, the sampler worked with *relative* probabilities like you propose. That is, the threshold is not fixed, but a percentage of the probability of the top token.
> 
> ***Which percentage should we choose?***
> 
> In order to eliminate `spine` in the example above, the relative threshold would need to be at least 15%. Imagine, then, we had set the threshold to 15%, and now we encounter the input `Behind the door there was a`, with predictions
> 
> 1. `man` 0.12
> 2. `woman` 0.11
> 3. `dark` 0.10
> 4. `glowing` 0.09
> 5. ...
> 
> The model is much less certain this time, and a relative threshold of 15% of the top token probability **ends up eliminating all tokens with a probability greater than 1.8%!** In other words, only extremely unlikely tokens remain for sampling.
> 
> Relative thresholds are a bad idea because whether a token makes sense is not a relative concept. It has nothing to do with the probability of other tokens, and everything to do with a (subjective) assessment of "possible".
> 
> Here's an analogy to make this more clear: A gambler who believes that there is a 20% chance of Barcelona beating Real may consider that a viable bet. If he assesses the chance at a mere 3%, that bet might not be viable in his opinion. But regardless of his individual perception, whether Barca beating Real is a viable bet has *nothing whatsoever* to do with the probability of Liverpool beating Chelsea. That's simply an entirely different matter.
> 
> Whether a token is viable is measured against what the user considers a viable probability – not against how probable other tokens in the same distribution happen to be.
> 
> All that being said, there are obviously alternative ways to do top-truncation. Considering that there are half a dozen bottom truncation samplers, I don't see a reason why more than one top-truncation sampler shouldn't be implemented as well. But those other samplers won't be XTC, and that's fine.

## 2024-09-21 02:58: comment

vllm-project/vllm#8581 [Feature]: DRY Sampling ([on GitHub](https://github.com/vllm-project/vllm/issues/8581#issuecomment-2364960984))

> I'm happy to review a pull request and answer any questions. However, I suggest waiting for a maintainer to comment on whether they actually want DRY in vLLM.

## 2024-09-21 02:49: comment

turboderp-org/exllamav2#625 Add Exclude Top Choice (XTC) sampler ([on GitHub](https://github.com/turboderp-org/exllamav2/pull/625#issuecomment-2364958701))

> @turboderp 
> 
> The reason why simply reducing the top probabilities by half isn't equivalent to XTC's behavior is normalization. Here's an illustration using your example with dice:
> 
> ## XTC
> 
> 1. Original distribution: `[1/6, 1/6, 1/6, 1/6, 1/6, 1/6]`.
> 2. Applying XTC: `[0, 0, 0, 1/6, 1/6, 1/6]`. **This isn't a probability distribution, so we need to renormalize.** The result is `[0, 0, 0, 1/3, 1/3, 1/3]`.
> 3. Choosing between the two distributions with 50% probability gives a resulting distribution that is a weighted average as you correctly state, namely `[1/12, 1/12, 1/12, 1/4, 1/4, 1/4]`.
> 
> ## Reducing top probabilities by 50%
> 
> 1. Original distribution: `[1/6, 1/6, 1/6, 1/6, 1/6, 1/6]`.
> 2. Reducing top probabilities by 50%: `[1/12, 1/12, 1/12, 1/6, 1/6, 1/6]`. **This isn't a probability distribution, so we need to renormalize.** The result is `[1/9, 1/9, 1/9, 2/9, 2/9, 2/9]`.
> 
> `[1/12, 1/12, 1/12, 1/4, 1/4, 1/4]` is not the same distribution as `[1/9, 1/9, 1/9, 2/9, 2/9, 2/9]`.

## 2024-09-20 07:29: comment

turboderp-org/exllamav2#625 Add Exclude Top Choice (XTC) sampler ([on GitHub](https://github.com/turboderp-org/exllamav2/pull/625#issuecomment-2363020228))

> @turboderp 
> 
> > Here's the crazy thing though: that's the same thing you achieve by randomly switching XTC on and off. Reducing the probability of an outcome by 100% 50% of the time, is the same as reducing it by 50% 100% of the time.
> 
> Perhaps I'm missing a deeper point you're trying to make here, but taken at face value, that isn't correct. With XTC, the "coin flip" happens for each token *position*. In other words, for half the tokens being generated, the distribution is chopped off, and for half of them it is left untouched. That is *not* the same as transforming every distribution to a lesser degree, and it doesn't average out to be the same in any obvious sense either, because different tokens are affected each time this happens.
> 
> Modifying every distribution often causes the output to slowly go off the rails, whereas XTC is metaphorically equivalent to occasionally pushing the model onto a different rail track.
> 
> On a side note, that's the first time I've ever heard of "skew sampling", and a web search didn't turn up any relevant references either. Where is this documented or implemented, and what exactly is the transformation being applied?

## 2024-09-20 07:06: comment

sgl-project/sglang#1187 Dry sample ([on GitHub](https://github.com/sgl-project/sglang/pull/1187#issuecomment-2362983200))

> @merrymercy 
> 
> > However, "Dry sample" is not currently a mainstream method.
> 
> Not sure what your definition of *mainstream* is, but DRY is already supported by:
> 
> 1. text-generation-webui
> 2. llama.cpp (PR open; maintainer has signaled intention to merge)
> 3. mistral.rs
> 4. ExLlamaV2
> 5. KoboldCpp
> 6. SillyTavern
> 
> ... and probably other projects that I'm not aware of. DRY is also commonly recommended by model authors on their HF model cards.
> 
> See [the original DRY pull request](https://github.com/oobabooga/text-generation-webui/pull/5677) for more information.

## 2024-09-09 05:01: comment

oobabooga/textgen#6335 Exclude Top Choices (XTC): A sampler that boosts creativity, breaks writing clichés, and inhibits non-verbatim repetition ([on GitHub](https://github.com/oobabooga/textgen/pull/6335#issuecomment-2337124457))

> I rented an A100 server this morning, planning to test XTC with large models, but I couldn't get TGWUI to work with CUDA 11.8. So I still haven't been able to reproduce these problems yet.
> 
> This issue is quite deep, and I think it's time to separate it from this PR, which is working fine for many people including myself.
> 
> @oobabooga 
> 
> I propose the following:
> 
> 1. Revert 0f62744df1d1a8c9cba83539c6d9869326864ad9
> 2. Merge this PR in its original form
> 3. Anyone who encounters problems with XTC can propose a solution in a new PR, where it can be discussed on its own merits.
> 
> That way, the vast majority of users who aren't running 70+B models can enjoy the benefits of XTC, and potential improvements for very large models can be tested and evaluated separately.

## 2024-09-08 08:54: comment

oobabooga/textgen#6335 Exclude Top Choices (XTC): A sampler that boosts creativity, breaks writing clichés, and inhibits non-verbatim repetition ([on GitHub](https://github.com/oobabooga/textgen/pull/6335#issuecomment-2336604276))

> > I would argue that most people would desire the improved word variety that comes with XTC, but would not want it to impact paragraph or generation length.
> >
> > If they do, that should be an explicit choice to do so.
> 
> Every existing sampler impacts paragraph and generation length, and none provide an option to prevent that.
> 
> If you have Min-P set to 0.1, and the newline token has a probability below 10% of the top token's probability, then Min-P will set that probability to zero, and suddenly a newline cannot occur at that position when previously it could. If you increase or decrease the temperature, the probability of newlines etc. will be altered.
> 
> By definition, samplers modify token probabilities, and since token probabilities control paragraph and output length, all samplers impact those.
> 
> But there is no reason to expect that XTC would distort paragraphs and output lengths to an *observable* degree, and indeed it doesn't, for any model that I have tested. The fact that some users have observed distortions shows that we don't understand what is happening in those cases, and "let's tape over that with a feature that no other sampler provides" isn't the right answer.
> 
> I'm unconvinced that the problems seen with some large models cannot be solved by simply combining XTC with other samplers. All existing truncation samplers are content-agnostic, and I don't see why XTC shouldn't be as well.

## 2024-09-08 04:11: comment

oobabooga/textgen#6335 Exclude Top Choices (XTC): A sampler that boosts creativity, breaks writing clichés, and inhibits non-verbatim repetition ([on GitHub](https://github.com/oobabooga/textgen/pull/6335#issuecomment-2336538620))

> I'm at a loss for what to do here. Every single report of problems mentions 70+B models. I don't even have the ghost of a theory for why larger models are affected but smaller ones are not (I now have several thousands of messages generated with 4 different models <= 35B, and not a single case of excessive message length or missing newlines).
> 
> The best proposed "solution" is either hardcoding or partially-hardcoding a bandaid exclusion list, even though there is no theoretical justification for treating EOS/newline differently than any other token.
> 
> I'm leaning towards recommending that this PR be merged in its original form without special-casing any tokens, and that people experiencing problems patch the sampler code themselves to do what they want, until we get a better understanding of what is actually going on here. I accept and believe that there are problems for certain use cases with certain models, but I don't think adding ad-hoc parameters is a good idea just because they have been observed to alleviate some of those problems in some cases. Other truncation samplers don't have special treatment for specific tokens either.
> 
> I have described multiple times why it doesn't make sense that XTC should introduce behaviors that don't happen without it, since by construction such behaviors would happen with a significant probability even with XTC disabled. The fact that some reports appear to contradict this demonstrates that we currently lack an understanding of the actual mechanics that cause runaway outputs. I don't believe that trying to fix this issue without understanding it is the right way forward.

## 2024-09-04 08:17: comment

oobabooga/textgen#6335 Exclude Top Choices (XTC): A sampler that boosts creativity, breaks writing clichés, and inhibits non-verbatim repetition ([on GitHub](https://github.com/oobabooga/textgen/pull/6335#issuecomment-2328213368))

> @Ph0rk0z 
> 
> 1. Why aren't XTC's parameters working for you? What happens if you increase the threshold, or lower the probability? In the limit, those parameters disable XTC, so this is *guaranteed* to fix any problems you have. Why isn't this sufficient?
> 2. Have you tried my above recommendation of combining a low temperature with XTC in the specified sampler order?
> 3. Can you reproduce this problem with any model smaller than 70B?

## 2024-09-03 05:15: comment

oobabooga/textgen#6335 Exclude Top Choices (XTC): A sampler that boosts creativity, breaks writing clichés, and inhibits non-verbatim repetition ([on GitHub](https://github.com/oobabooga/textgen/pull/6335#issuecomment-2325617612))

> @oobabooga 
> 
> I propose to leave this PR open for another week or so. Discussion has been very lively, with a variety of opinions voiced. There is now a commit that might address the most common complaint, and at minimum I'd like to hear confirmation from some of the people who have experienced runaway output length that this change indeed fixes the issue. I'm also still hoping that someone might be able to name a model below 70B that exhibits this behavior in the first place, so I can try alternative solutions.
> 
> FWIW, I don't see anything wrong with people hacking around on sampler code in their local copies of inference software to tune the output to their own preferences. I do this all the time, and it's not much more complicated than adjusting parameters really. TGWUI even allows doing this through extensions, keeping the code clean. The fact that EOS doesn't have a universal string representation makes it difficult to find a clean parameter-based solution that works for all models here: Either EOS exclusion is hardcoded (even though some people might prefer the default behavior), or ad-hoc placeholder strings need to be introduced (which is really ugly), or numeric token IDs are used (which is cumbersome for the user).

## 2024-09-03 03:56: comment

oobabooga/textgen#6335 Exclude Top Choices (XTC): A sampler that boosts creativity, breaks writing clichés, and inhibits non-verbatim repetition ([on GitHub](https://github.com/oobabooga/textgen/pull/6335#issuecomment-2325558165))

> @oobabooga 
> 
> IMO this change is a bit premature, though it's of course fine to temporarily have in the PR for people to play around with.
> 
> The main issue is that unlike with DRY, there is no good theoretical justification for treating some tokens differently than others. DRY prevents repetition of sequences, but some sequences (like instruction templates) *must* be repeated in order for output to be well-formed, so special-casing them makes sense.
> 
> But XTC is supposed to increase creativity. And "creativity" includes creativity with output length. There is nothing wrong with having greater variation in response length any more than having greater variation in the choice of adverbs. *A priori,* having an exclusion list for XTC makes no more sense than having such a list for Min-P.
> 
> I strongly suspect that the problem this hack is supposed to solve can actually be addressed by combining XTC with existing samplers. If you can reproduce the problem, try the following setup:
> 
> 1. Sampler priority Min-P -> Temperature -> XTC (with "temperature last" disabled)
> 2. Temperature < 1
> 3. XTC parameters as recommended above
> 
> This increases the "confidence" of the prediction, which should make it more likely that high-probability tokens are the only ones above the threshold and don't get culled.
> 
> Several other such sampler adjustments come to mind, but a solution that special-cases some tokens just feels wrong. It's equivalent to allowing users to exclude output length from creativity, which raises the question why not also have an option to exclude names from creativity etc. No other sampler supports such arbitrary special treatment, AFAIK.

## 2024-09-02 11:42: comment

turboderp-org/exllamav2#447 Addition of DRY: A modern repetition penalty that reliably prevents looping ([on GitHub](https://github.com/turboderp-org/exllamav2/issues/447#issuecomment-2324542557))

> > DRY is a sampler that's meant for breaking loops, so if your outputs are "dumber", I'd look into prompting, parameters, character cards, the model itself, etc.
> 
> It's not that simple. If DRY is unavailable, users are often forced to enable standard presence/frequency repetition penalties to combat looping. And those "established" samplers absolutely *do* make models dumber. That's because they penalize tokens that form the backbone of standard language: Articles, prepositions, punctuation, etc. In doing so, they can significantly distort the probability distribution predicted by the model, affecting output quality.
> 
> With the default parameter values, DRY only penalizes repeated *sequences* of 3 tokens or more. This leaves the distributions for the vast majority of token positions completely untouched, and prevents many of the issues caused by traditional penalties. Therefore, when substituting standard penalties with DRY, it is quite possible for a model to feel smarter.

## 2024-09-02 11:25: comment

oobabooga/textgen#6335 Exclude Top Choices (XTC): A sampler that boosts creativity, breaks writing clichés, and inhibits non-verbatim repetition ([on GitHub](https://github.com/oobabooga/textgen/pull/6335#issuecomment-2324501786))

> Can anyone name a model ***smaller than 70B*** with which the "runaway length" problem can reliably be reproduced? I can't run 70B models, and I'm quite reluctant to implement a fix for a problem if I can't verify it actually works.
> 
> Thinking about it theoretically, I realized that the naive approach of just preventing EOS/EOT/newline etc. from being eliminated might not be the right solution. That's because by shielding those tokens from being penalized, you are making them *more* likely to be chosen than they naturally would. If newline and some other token (and a third one) are above the threshold, and you eliminate the other token but not the newline token because of the proposed countermeasure, you have made newline (potentially a lot) more probable than it was before. As a result, you might regularly see *shorter* outputs than you want.
> 
> A better fix might be to check if one of the protected tokens would be eliminated, and if that is the case, do nothing at all, i.e., don't eliminate *any* tokens. This would keep the probability of the critical tokens unchanged, and leave output/message length completely unaffected by XTC.

## 2024-08-27 03:25: comment

oobabooga/textgen#6335 Exclude Top Choices (XTC): A sampler that boosts creativity, breaks writing clichés, and inhibits non-verbatim repetition ([on GitHub](https://github.com/oobabooga/textgen/pull/6335#issuecomment-2311494941))

> > Something like "EOS" in the excluded token list would be translated into shared.tokenizer.eos_token_id when the list is parsed.
> 
> I want to avoid such hacks at all costs, where one string magically means something different than its literal value, and every frontend has to convey that special meaning to the user, and they will all use different and potentially misleading language to do so. That's not the right solution, IMO.

## 2024-08-27 03:21: comment

oobabooga/textgen#6335 Exclude Top Choices (XTC): A sampler that boosts creativity, breaks writing clichés, and inhibits non-verbatim repetition ([on GitHub](https://github.com/oobabooga/textgen/pull/6335#issuecomment-2311491594))

> @stepfunction83 
> 
> > I definitely experienced some pretty egregious issues with EOS being blocked incorrectly, leading to runaway generation in creative writing prompts.
> 
> I'm trying to wrap my head around this, but it just doesn't make sense to me. With the recommended parameter values of 0.1/0.5, XTC can only suppress an EOS token if the following things are true:
> 
> 1. A coin flip succeeds, and
> 2. There is an alternative choice with probability at least 10%.
> 
> So if XTC makes "runaway" generations happen for you, then there would have to be a substantial chance of such runaway generations happening *even without XTC.* Which would indicate an unstable model or other problems with the setup.
> 
> If you are seeing such runaway generations *only* with XTC, but not without it, then there must be a bug somewhere. Are you using this directly or over the API?

## 2024-08-27 03:10: comment

oobabooga/textgen#6335 Exclude Top Choices (XTC): A sampler that boosts creativity, breaks writing clichés, and inhibits non-verbatim repetition ([on GitHub](https://github.com/oobabooga/textgen/pull/6335#issuecomment-2311482250))

> @Lissanro 
> 
> > Perhaps just always exclude EOS/EOT tokens, and have excluded strings list that would include "\n" (newline) by default, just like in the case of DRY sampler?
> 
> That's too convoluted, IMO. The user would somewhat, but not quite, control the exclusion list. That just feels like a hack.
> 
> <br>
> 
> @Ph0rk0z 
> 
> > Doesn't EOS token populate from the model when it's loaded? shared.tokenizer.eos_token_id
> 
> Yes, but we need a *fixed* default value for the exclusion list setting. How would that work? If we update the setting dynamically when loading the model, then this one setting would function differently from every other setting in TGWUI, which is obviously the wrong approach.

## 2024-08-27 03:02: comment

oobabooga/textgen#6335 Exclude Top Choices (XTC): A sampler that boosts creativity, breaks writing clichés, and inhibits non-verbatim repetition ([on GitHub](https://github.com/oobabooga/textgen/pull/6335#issuecomment-2311475423))

> @MaggotHATE 
> 
> > I had to raise threshold to 0.8 to get it back to normal, but even then it avoids capital letters sometimes (which never happened in english).
> 
> That's impossible. Any threshold value above 0.5 *completely* disables XTC. That's because it's impossible for more than one token to have a probability above 0.5, since probabilities must sum to 1.
> 
> Either what you are experiencing has nothing to do with XTC, or there's a bug in your implementation of XTC.

## 2024-08-26 05:11: comment

oobabooga/textgen#6335 Exclude Top Choices (XTC): A sampler that boosts creativity, breaks writing clichés, and inhibits non-verbatim repetition ([on GitHub](https://github.com/oobabooga/textgen/pull/6335#issuecomment-2309330191))

> After several more hours of testing, I am still unable to reproduce *any* artifacts with *any* model, when using the recommended parameter values.
> 
> It appears that many of the people reporting problems are using 70+B models, which I unfortunately don't have the hardware to run.
> 
> I also realized that providing a token whitelist in the form of a list of strings would be very difficult, as there is no universal string representation for EOS/EOT tokens across models. So this would require us to invent placeholder strings, then do specialized parsing, or have a checkbox for excluding EOS/EOT from being penalized. That sounds quite complicated.
> 
> @oobabooga 
> 
> This is your project, and in the end, only you can decide which approach you want to see merged. The following options seem viable:
> 
> 1. Do nothing, that is, merge XTC in its original (current) form.
> 2. Always exclude newlines and EOS/EOT tokens from being removed, with no user-visible option for controlling that behavior.
> 3. Exclude newlines and EOS/EOT tokens from being removed if a checkbox is ticked.
> 4. Allow the user to specify a list of numerical token IDs to exclude, which has to be empty by default as the IDs are not universal across models.
> 5. Somehow solve the above-mentioned issue with string representations, and allow the user to specify a list of strings to exclude.

## 2024-08-26 04:49: review

EricLBuehler/mistral.rs#637 Implement DRY penalty ([on GitHub](https://github.com/EricLBuehler/mistral.rs/pull/637#pullrequestreview-2259713435))

> @EricLBuehler 
> 
> * [X] Verified that the code is equivalent to the original Python implementation.
> * [X] Instrumented `apply_dry_penalty` and checked that it produces the expected penalties.
> * [X] Tested with repetitive output and validated that this version of DRY actually prevents repetition.
> 
> As far as I'm concerned, this is now ready to be merged (after applying the two changes above).
> 
> One thing you might consider is to disable DRY completely if `multiplier` is 0, which is what other implementations are doing. Currently, matching is still performed in this case, but has no effect because the resulting penalty is zero. That's a lot of unnecessary work that could be skipped by just not invoking `apply_dry_penalty` in the first place (and the same optimization could be applied for `apply_freq_presc_penalty` I think).

## 2024-08-26 04:35: review comment

EricLBuehler/mistral.rs#637 Implement DRY penalty ([on GitHub](https://github.com/EricLBuehler/mistral.rs/pull/637#discussion_r1730653194))

> ```suggestion
>             multiplier: 0.0,
> ```
> 
> DRY should be disabled by default, because it can cause artifacts with highly-regular output like code.

## 2024-08-26 04:34: review comment

EricLBuehler/mistral.rs#637 Implement DRY penalty ([on GitHub](https://github.com/EricLBuehler/mistral.rs/pull/637#discussion_r1730652598))

> ```suggestion
>     LazyLock::new(|| ["\n", ":", "\"", "*"].map(String::from).to_vec());
> ```
> 
> Typo probably.

## 2024-08-24 10:26: review comment

EricLBuehler/mistral.rs#637 Implement DRY penalty ([on GitHub](https://github.com/EricLBuehler/mistral.rs/pull/637#discussion_r1729921946))

> ```suggestion
>                     logits[tok as usize] -= penalty;
> ```
> 
> @EricLBuehler 
> 
> :rocket: :exclamation: :exclamation: :exclamation: :exclamation: :exclamation: :rocket: 
> 
> Finally, I have found the devil, after looking under every rock! I must have read past that line half a dozen times while debugging, thinking "it can't be there", before noticing the problem. :stuck_out_tongue: 
> 
> I'm still not 100% certain the implementation is correct, but the artifacts are all gone now, and both with and without DRY the output looks OK.

## 2024-08-22 08:23: comment

LostRuins/koboldcpp#1075 Feature Request: Implement XTC sampler (new) ([on GitHub](https://github.com/LostRuins/koboldcpp/issues/1075#issuecomment-2304071160))

> @LostRuins 
> 
> > But now I think you're saying I should not touch any tokens below the xtc_threshold (ie. leave them as-is) correct?
> >
> > So the final result is only a warping of the (n-1) out of n tokens above the threshold (if multiple exist) or nothing at all (if n<=1), no truncation exists in both cases.
> 
> Yes, that's correct. The text from the image you cut out is intended to supplement the two bar charts, where you can see that the only tokens that are removed (faded out) are the ones above the threshold. A more unambiguous version of the last line would be
> 
> > *...remove all **tokens above the threshold,** except the least probable one, from sampling*

## 2024-08-22 04:05: comment

LostRuins/koboldcpp#1075 Feature Request: Implement XTC sampler (new) ([on GitHub](https://github.com/LostRuins/koboldcpp/issues/1075#issuecomment-2303631369))

> @LostRuins 
> 
> Please see my comments in that commit.
> 
> I would recommend to wait until the parameter discussion in the original PR has been resolved before releasing this in Kobold, to avoid potentially diverging implementations.

## 2024-08-22 03:36: comment

oobabooga/textgen#6335 Exclude Top Choices (XTC): A sampler that boosts creativity, breaks writing clichés, and inhibits non-verbatim repetition ([on GitHub](https://github.com/oobabooga/textgen/pull/6335#issuecomment-2303609983))

> @ Everyone
> 
> There appears to be substantial community interest in this sampler, and it looks like it will find its way into the major projects soon. This PR discussion will determine which shape XTC takes in the end. I want to make XTC work as well as possible, for as many users as possible, which is a balance act. If you have tested it and observed any negative (or unexpected positive) effects, now is the time to speak up about it! The same goes for any suggestions regarding potential additional parameters, default parameter values, etc.

## 2024-08-22 03:30: comment

oobabooga/textgen#6335 Exclude Top Choices (XTC): A sampler that boosts creativity, breaks writing clichés, and inhibits non-verbatim repetition ([on GitHub](https://github.com/oobabooga/textgen/pull/6335#issuecomment-2303605185))

> @LostRuins 
> 
> > only part to confirm is - if less than 2 tokens exceed xtc_threshold, the sampler does nothing, correct?
> 
> That's correct. The idea is to ensure that at least one token with probability above `xtc_threshold` remains.

## 2024-08-22 03:27: comment

oobabooga/textgen#6335 Exclude Top Choices (XTC): A sampler that boosts creativity, breaks writing clichés, and inhibits non-verbatim repetition ([on GitHub](https://github.com/oobabooga/textgen/pull/6335#issuecomment-2303602519))

> I conducted additional tests with other models yesterday, and I'm unable to observe any undesirable behavior with the recommended parameters, 0.1/0.5. Strange things start happening only when I set the threshold to 0.07 or lower.
> 
> @Lissanro 
> 
> Thank you for your testing effort, and your detailed feedback. There are two mysteries with your experience that I'm trying to understand:
> 
> 1. You mention (stylistically) wrong character names being generated, and you report that even raising the threshold does not completely eliminate that effect. But if, say, a threshold of 0.2 still leads to such artifacts, then those artifacts have at least a 20% chance of appearing *even without XTC!* Are you experiencing this?
> 2. You mention issues with missing line breaks and EOS tokens. But XTC can also make those tokens *more* likely to appear, namely when they are either below the threshold or the last token above it. Therefore, you should be seeing variations *both up and down* in message length etc. Does that match your observations?
> 
> It would be helpful if you could provide the exact parameters of your generation, including prompt and model (ideally below 70B).
> 
> @oobabooga 
> 
> I suspect that unless the exclusion list can be specified as strings, it will be almost useless in practice, as looking up the IDs each time the model is switched is just too much friction. One interesting alternative could be to just hardcode line breaks and EOS tokens and not have a user-visible parameter at all.

## 2024-08-22 03:18: review comment

oobabooga/textgen#6335 Exclude Top Choices (XTC): A sampler that boosts creativity, breaks writing clichés, and inhibits non-verbatim repetition ([on GitHub](https://github.com/oobabooga/textgen/pull/6335#discussion_r1726181632))

> @oobabooga 
> 
> I find these descriptions a lot harder to understand now. What does "consider removing" mean? This isn't clear at first glance. Also "last" is not obviously a synonym for "least probable".

## 2024-08-21 04:00: comment

oobabooga/textgen#6335 Exclude Top Choices (XTC): A sampler that boosts creativity, breaks writing clichés, and inhibits non-verbatim repetition ([on GitHub](https://github.com/oobabooga/textgen/pull/6335#issuecomment-2300702009))

> @RedDragonGecko 
> 
> > in my limited testing with a mistral large model, while it did improve creative writing dramatically it also seemed to make the model much dumber.
> 
> Mistral models are famous for running hot by default (for NeMo, Mistral officially recommends a temperature of just 0.3). What this means is that the top logits are more tightly packed together than for other models. Which can lead to unusually many tokens meeting the default threshold of 0.1, which will in turn lead to many sensible choices being discarded, resulting in nonsense being generated occasionally.
> 
> As suggested by @stepfunction83, you can try raising the threshold to get a more sensible cutoff. You could also lower the temperature, as long as you don't have the "temperature last" sampling option active.

## 2024-08-20 10:56: comment

oobabooga/textgen#6335 Exclude Top Choices (XTC): A sampler that boosts creativity, breaks writing clichés, and inhibits non-verbatim repetition ([on GitHub](https://github.com/oobabooga/textgen/pull/6335#issuecomment-2298571023))

> @oobabooga 
> 
> > have you experienced any issues with the model failing to stop due to the EOS/EOT tokens not being generated while using these new parameters?
> 
> No. In fact, I haven't noticed *any* artifacts with the recommended parameter values. My real-world testing has mostly consisted of adventure-style roleplay chat with these parameters:
> 
> * Model: L3-8B-Stheno-v3.2
> * Min-P: 0.02
> * DRY multiplier/base/allowed length: 0.8/1.75/2
> * XTC threshold/probability: 0.1/0.5
> 
> Message length was what I'm used to, and I saw no special characters or other garbage in the output. Number of paragraphs was also like before, even though XTC can theoretically suppress line breaks in some situations.
> 
> What is your opinion on additional parameters like those proposed in the comments above? They are easy enough to add of course, but I'm worried that there will simply be too many knobs to turn. Determining when output is "better" is difficult enough even in the best case, but with more than two parameters that all control XTC's strength in some sense, the parameter space would be overwhelmingly large and any perceived improvement might be little more than noise.

## 2024-08-20 03:12: review comment

EricLBuehler/mistral.rs#637 Implement DRY penalty ([on GitHub](https://github.com/EricLBuehler/mistral.rs/pull/637#discussion_r1722631141))

> Thank you, I understand now. So this is intended to be a feature?
> 
> It seems that this breaks many assumptions made by frontends (and users) about how things work. The most problematic effect is that it makes sampling a stateful affair, where the original prompt range is somehow "remembered" during generation, and the context given to the samplers doesn't match the input given to the transformer.
> 
> In a chat interface, this means repetition penalties cannot take into account previous messages while generating a new one... which is the exact opposite of what we want, since models tend to repeat previous messages. But it also seems wrong philosophically. If you cancel the generation process midway, and then restart it from that position, you might get *different* tokens than you would have if you had allowed it to complete, because now the prompt includes the partially generated output.
> 
> I don't believe other loaders do this, and IMO this mechanism should indeed be removed completely, for all samplers.

## 2024-08-20 02:51: comment

SillyTavern/SillyTavern#2684 Exclude Top Choices (XTC): Added XTC sampler for ooba ([on GitHub](https://github.com/SillyTavern/SillyTavern/pull/2684#issuecomment-2297863808))

> Please change the maximum of the threshold slider to 0.5. I just did the same thing in the original PR. XTC only takes effect if at least *two* tokens are above the threshold, so values larger than 0.5 do not make sense.

## 2024-08-20 02:48: comment

oobabooga/textgen#6335 Exclude Top Choices (XTC): A sampler that boosts creativity, breaks writing clichés, and inhibits non-verbatim repetition ([on GitHub](https://github.com/oobabooga/textgen/pull/6335#issuecomment-2297861663))

> I have considered several additional parameters and mechanisms (probability blending rather than "all or nothing", exclusion count control, token whitelist, ...) already during development, but they all add complexity to the user experience, and at the end of the day, there are already two parameters for controlling the strength of XTC and toning down its effects.
> 
> As `xtc_threshold` approaches 0.5, the effect of XTC vanishes, and as `xtc_probability` approaches 0, the effect of XTC also vanishes. Therefore, if the user experiences detrimental effects (which I don't, with the recommended parameter values), then they can suppress those effects to any desired degree, and still get a one-dimensional control manifold along which to play with the "flavor" of the sampler. That's plenty of control, IMO.
> 
> Right now, you can look at any probability distribution, and immediately see what effect a given set of XTC parameters would have on it, without needing to do any computation or even real thinking. The only other sampler for which this is true is Top-K, and it's a feature that I would really like to preserve.

## 2024-08-19 06:35: review comment

EricLBuehler/mistral.rs#637 Implement DRY penalty ([on GitHub](https://github.com/EricLBuehler/mistral.rs/pull/637#discussion_r1721276423))

> I feel bad for taking so much of your time with this, but I just don't get it. Why does sampling ever happen with an empty context? The only purpose of sampling (i.e., *drawing* from the probability distribution, rather than merely generating the distribution) is to generate a new token, no?
> 
> Let's say the user enters the prompt "Hello", and then runs generation. Why is `Sampler::apply_penalties` called with an empty context, rather than with context "Hello"? The program doesn't need to sample during prompt processing (since no tokens are being generated at previous positions), so why is this happening?

## 2024-08-19 06:18: review

SillyTavern/SillyTavern#2684 Exclude Top Choices (XTC): Added XTC sampler for ooba ([on GitHub](https://github.com/SillyTavern/SillyTavern/pull/2684#pullrequestreview-2244684349))

> Suggested some changes to bring inputs in line with those for DRY.
> 
> I really like the alternative name "eXtreme Tail Cutting" proposed in this PR, but unfortunately, XTC cuts the head, not the tail, so it's probably better to just stick with the official name :)

## 2024-08-19 06:14: review comment

SillyTavern/SillyTavern#2684 Exclude Top Choices (XTC): Added XTC sampler for ooba ([on GitHub](https://github.com/SillyTavern/SillyTavern/pull/2684#discussion_r1721259511))

> ```suggestion
>                                                 <small data-i18n="Probability">Probability</small>
> ```

## 2024-08-19 06:13: review comment

SillyTavern/SillyTavern#2684 Exclude Top Choices (XTC): Added XTC sampler for ooba ([on GitHub](https://github.com/SillyTavern/SillyTavern/pull/2684#discussion_r1721259344))

> ```suggestion
>                                                 <small data-i18n="Threshold">Threshold</small>
> ```

## 2024-08-19 06:13: review comment

SillyTavern/SillyTavern#2684 Exclude Top Choices (XTC): Added XTC sampler for ooba ([on GitHub](https://github.com/SillyTavern/SillyTavern/pull/2684#discussion_r1721258867))

> ```suggestion
>                                             <a href="https://github.com/oobabooga/text-generation-webui/pull/6335" target="_blank">
>                                                 <div class=" fa-solid fa-circle-info opacity50p"></div>
>                                             </a>
> ```

## 2024-08-19 06:10: review comment

SillyTavern/SillyTavern#2684 Exclude Top Choices (XTC): Added XTC sampler for ooba ([on GitHub](https://github.com/SillyTavern/SillyTavern/pull/2684#discussion_r1721256987))

> ```suggestion
>                                             <label data-i18n="Exclude Top Choices (XTC)">Exclude Top Choices (XTC)</label>
> ```

## 2024-08-19 06:07: comment

oobabooga/textgen#6335 Exclude Top Choices (XTC): A sampler that boosts creativity, breaks writing clichés, and inhibits non-verbatim repetition ([on GitHub](https://github.com/oobabooga/textgen/pull/6335#issuecomment-2295737386))

> @LostRuins
> 
> > Wouldn't you get a similar effect from setting a high temperature after removing all poor candidates?
> 
> I have tried that approach many times. The problem is that this throws away the information contained in the probability distribution, by essentially making all remaining tokens (almost) equally likely. One of the following two things will happen:
> 
> If you truncate aggressively, only 1-2 candidates will remain, which are then sampled with near-equal probability. This is the opposite of creativity, as it simply locks in the most likely candidates.
> 
> If, on the other hand, you truncate more loosely, the model will start to derail because it can no longer distinguish between likely and less likely tokens. And enhanced creativity is still not guaranteed, because the most likely tokens remain the most likely tokens.
> 
> XTC doesn't alter the relative probabilities of tokens, retaining all the information from the distribution. It only excludes high-probability tokens from sampling under certain circumstances.
> 
> The output generated with XTC is very different from what happens when you increase the temperature. The best way to convince yourself of that is to try it.
> 
> > The only benefit perhaps would be to remove "toxic" slop tokens from the output, e.g. Shivers down her spine, but then identifying such slop tokens is non-trivial
> 
> Actually, identifying such tokens is quite easy: They will usually be the most probable tokens in the distribution. If the input is "shivers down her", then the probability distribution might be
> 
> ```
> spine 0.71
> back  0.12
> ...
> ```
> 
> And in that case, `spine` will be excluded by XTC. That's precisely why it works. [Now, you may argue that "shivers down her back" is just as bad as "shivers down her spine", but you get my point :smirk:.]

## 2024-08-18 12:41: pull request

oobabooga/textgen#6335 Exclude Top Choices (XTC): A sampler that boosts creativity, breaks writing clichés, and inhibits non-verbatim repetition ([on GitHub](https://github.com/oobabooga/textgen/pull/6335))

> ## Background
> 
> Apart from some special cases like repetition penalties, all widely used sampling algorithms fall into two categories:
> 
> 1. *Truncation samplers* that remove the "tail" of the predicted probability distribution, with the goal of improving the coherence of the output by getting rid of tokens that don't actually make sense in the current position. Examples: Top-K, Top-P, Min-P, TFS, etc.
> 2. *Distortion samplers* that change the shape of the probability distribution, usually to either improve coherence (by skewing the distribution towards higher-probability tokens) or increase "creativity" (i.e., randomness) by doing the opposite. Examples: Temperature, dynamic temperature, quadratic sampling.
> 
> All of these sampling strategies have one thing in common: They don't change the probability order of tokens, and in particular, ***the most probable tokens from the raw distribution are still the most probable tokens after applying such samplers.***
> 
> It is therefore unsurprising that existing samplers are somewhat ill-suited for the task of enhancing a model's creativity. The best you can do is either reduce truncation (which will shift the range of acceptable tokens towards the "garbage end" of the distribution), or reshape the distribution to make low probability (garbage) tokens more likely. The result tends to be models going "off the rails" rather than being more creative in the commonly used sense of the word.
> 
> ## What XTC does
> 
> This pull request introduces the *Exclude Top Choices* (XTC) sampling algorithm. XTC is a novel sampler that turns truncation on its head: Instead of pruning the least likely tokens, under certain circumstances, **it removes the *most* likely tokens** from consideration.
> 
> More precisely, it removes all *except* the least likely token meeting a given threshold, with a given probability. This ensures that at least one "viable" choice remains, retaining coherence. Truncation samplers can be applied as usual, preventing garbage from being sampled. The result is coherent output (because truncation removes bad tokens) with unprecedented creativity (because XTC removes "boring" tokens).
> 
> ![xtc](https://github.com/user-attachments/assets/d305d7d7-9cad-48bd-943e-c77aa39cc427)
> 
> My experience so far has been that this gives spectacular results. The creativity is off the charts, while the coherence is virtually unchanged. This is especially apparent when regenerating a chat message several times: Models tend to generate roughly the same message structure each time once a sufficiently long context has established expectations. But with XTC enabled, models will often generate messages that are *completely* different from previous attempts, because eliminating the most likely choices breaks ingrained patterns.
> 
> ## One stone, many birds
> 
> XTC doesn't just boost creativity, it also breaks writing clichés and inhibits repetition, **including *non-verbatim* (paraphrased/structural) repetition.** It is the first sampler that I'm aware of that can successfully do the latter. Standard repetition penalties operate by first trying to identify repetition and then penalizing tokens accordingly. But detecting paraphrased or structural repetition is extremely difficult, so repetition penalties usually aren't able to prevent it from happening. By contrast, XTC penalizes tokens *simply for being very likely,* which often includes tokens that reflect the model's tendency to repeat previous output.
> 
> ## Demonstration
> 
> The following outputs are *not* cherry-picked. They were the first outputs I generated with each given configuration.
> 
> * Model: `mistral-7b-instruct-v0.2.Q4_K_M`
> * Prompt: *"Write a story about a wizard who is losing his ability to do magic, and tries everything to get it back."*
> * All samplers disabled, except the ones mentioned.
> 
> ### Baseline (Min-P = 0.02)
> 
> > I'd be happy to help you craft a story about a wizard facing the loss of his magical abilities. Here's a possible beginning:
> >
> > Once upon a time in the enchanted realm of Eldoria, there lived a revered wizard named Zephyrion. Known for his wisdom and extraordinary magical powers, Zephyrion had served his kingdom faithfully for decades. However, one fateful day, as he attempted to conjure a simple healing spell, his magic failed him. Alarmed, Zephyrion consulted the ancient tomes of Eldoria's magical history, seeking answers to his predicament.
> >
> > Determined to restore his magical abilities, Zephyrion embarked on a quest. He traveled to far-off lands, seeking the counsel of the most renowned healers, sages, and enchantresses. He delved deep into the forgotten depths of magical knowledge, experimented with rare herbs and potions, and even underwent a series of trials to purge his spirit of any impurities.
> >
> > As Zephyrion continued his quest, he encountered a myriad of challenges and obstacles. He encountered dark forces that sought to hinder his progress and test the limits of his will and determination. But through perseverance and unwavering resolve, he prevailed, uncovering the secret to reclaiming his magical abilities and, in the process, growing wiser, kinder, and more powerful than ever before.
> >
> > Would you like me to elaborate on any specific part of this story or create additional characters for the wizard to meet during his journey?
> 
> Notes:
> 
> * This is more of an abstract of a story than an actual story. It's extremely generic, with no real plot.
> * "Once upon a time" is the mother of all clichés.
> * "Eldoria" is a well-known name commonly generated by LLMs.
> 
> ### Min-P = 0.02, Temperature = 1.5
> 
> > Certainly, I'd be happy to help you craft a story about a wizard who is losing his magical abilities. This wizard, named Eldrion, was once the most powerful sorcerer in the realm of Eldoria. However, as he grew older, he began to notice a troubling trend. The spells that once flowed effortlessly from his fingertips now required an unprecedented amount of concentration. The potions that once bubbled to perfection under his gentle stirring now spluttered and threatened to boil over.
> >
> > Determined not to let his waning powers define his existence, Eldrion embarked on a journey to regain his magical prowess. He consulted the ancient scrolls, sought guidance from the council of elders, and even made a pilgrimage to the enchanted glen where the elves' wise sorceress lived. But as each remedy proved fruitless, a creeping dread began to settle in his heart.
> >
> > However, he refused to succumb to despair. He began to reflect on the possible sources of his decline - perhaps he had grown complacent in his youth? Or had his magical powers been drawing from the vitality of the natural world without his realizing it? Regardless of the cause, Eldrion believed that the answer must lie within himself, and he devoted himself to mastering the most esoteric of arcane techniques - meditation and self-reflection.
> >
> > As he journeyed deeper into the meditative arts, he found that his focus grew sharper, and his sense of connection to the natural world was rekindled. Slowly but surely, the power within him stirred once more, manifesting in subtle yet tangible ways. Though his rediscovered abilities were but a shadow of his former brilliance, Eldrion understood that true magical power comes not from the inherent potency of one's abilities, but rather the determination to continue mastering and honing those gifts, no matter the circumstances.
> 
> Notes:
> 
> * Definitely more creative than the baseline.
> * "Eldrion from Eldoria" is terrible.
> * Third paragraph is slightly rambling.
> 
> ### Min-P = 0.02, XTC threshold = 0.1, XTC probability = 0.5
> 
> > In the enchanted realm of Eldrida, resided a wizard named Gadryn, renowned for his profound magical abilities. As the years passed, however, his powers began to wane. Baffled and disheartened, he embarked on a quest to reclaim his lost magical abilities.
> >
> > He first ventured to the Whispering Woods, where the ancient dryads imparted their ancient wisdom. Gadryn spent days immersed in the forest, meditating and practicing. Yet, no change graced his magic.
> >
> > Next, he ascended the Crystal Mountains, seeking answers from the sagacious Mountain Spirits. The Spirits instructed him in arcane rituals, but alas, his powers remained elusive.
> >
> > Gadryn next ventured to the Sapphire Seas, believing that the ancient knowledge concealed within the Ocean's Depths may hold the solution. The Sea Serpent, the guardian of the ocean's deepest wisdom, shared tales of magic being linked to a wizard's pure intention.
> >
> > Touched by the words of the serpent, Gadryn returned to his tower deep in self-reflection. He questioned the source of his magic's waning, and gradually, he understood: it was his disillusionment with life and the pursuit of power that drained his powers.
> >
> > Humbled by his experiences, Gadryn embraced a more profound connection to life, nurturing friendships and sharing his knowledge with those around him. And in time, the once waning magic of Gadryn was rekindled.
> 
> Notes:
> 
> * No filler phrases where the model tells you what it is about to do.
> * Uses "Eldrida" instead of "Eldoria"! XTC breaks one of the worst clichés in the business.
> * Lots of actual names for places and beings.
> * Clearly the best overall, though obviously not a real story given the primitive prompt and generic model.
> 
> ## How to try out XTC
> 
> 1. Check out or merge the `xtc` branch from my fork.
> 2. Start TGWUI, go to the "Parameters" tab, and set `xtc_probability` to a value greater than zero (0.5 is a good start). I recommend pairing it with Min-P (0.02) and DRY (multiplier 0.8), with all other samplers disabled.
> 3. Chat or generate output as usual.
> 
> ![xtc_params](https://github.com/user-attachments/assets/3e7bc173-f989-4584-8e55-255c11cacbcd)
> 
> If you want to use XTC over the API (e.g. with SillyTavern), you will need to patch the client to send the appropriate XTC parameters, or TGWUI itself to hardcode a non-zero probability. Note that SillyTavern also sends the "sampler priority" parameter, which might interfere with proper operation of XTC unless further patching is done (see next section).
> 
> **Important note:** To use XTC with a GGUF model, you need to use the "llamacpp_HF creator" in the "Model" tab and then load the model using llamacpp_HF, because otherwise Transformers-based samplers have no effect.
> 
> ## Position in the sampler stack
> 
> While there is certainly room for experimentation, I strongly recommend to place XTC *after* all truncation samplers. This ensures that truncation happens based on the original distribution and remains predictable, regardless of how much probability mass is removed by XTC.
> 
> ## Checklist
> 
> - [X] I have read the [Contributing guidelines](https://github.com/oobabooga/text-generation-webui/wiki/Contributing-guidelines).

## 2024-08-17 03:47: review comment

EricLBuehler/mistral.rs#637 Implement DRY penalty ([on GitHub](https://github.com/EricLBuehler/mistral.rs/pull/637#discussion_r1720595298))

> I'm afraid I don't understand. Why is sampling needed during prompt processing?
> 
> Sure, the transformer will by construction always output logits for each token position. But samplers are only getting involved once a token is actually drawn from the resulting distribution. And that only happens when new tokens are generated, right? In which case the context should always be non-empty after a prompt has been entered.

## 2024-08-17 03:42: comment

EricLBuehler/mistral.rs#689 Crash when running with `RUST_BACKTRACE=1` ([on GitHub](https://github.com/EricLBuehler/mistral.rs/issues/689#issuecomment-2294609461))

> @EricLBuehler 
> 
> Confirmed fixed.

## 2024-08-16 12:49: review comment

EricLBuehler/mistral.rs#637 Implement DRY penalty ([on GitHub](https://github.com/EricLBuehler/mistral.rs/pull/637#discussion_r1719799341))

> Just ran into this problem before I noticed your commit. But why can `toks.len()` be 0 here in the first place? That doesn't make sense to me. If I enter a prompt (e.g. "test"), then `apply_dry_penalty` is called with an empty context. Why?

## 2024-08-16 12:40: issue

EricLBuehler/mistral.rs#689 Crash when running with `RUST_BACKTRACE=1` ([on GitHub](https://github.com/EricLBuehler/mistral.rs/issues/689))

> ## Describe the bug
> 
> ```
> cargo run -- -i plain -m microsoft_Phi-3-mini-4k-instruct -a phi3
> ```
> 
> No problem, model is loaded and reaching an input prompt.
> 
> ```
> RUST_BACKTRACE=1 cargo run -- -i plain -m microsoft_Phi-3-mini-4k-instruct -a phi3
> ```
> 
> Crashes immediately with
> 
> ```
> 2024-08-16T12:25:08.459036Z  INFO mistralrs_core::pipeline::normal: Loading `tokenizer_config.json` locally at `microsoft_Phi-3-mini-4k-instruct/tokenizer_config.json`
> Error: unsupported dtype BF16 for op matmul
>    0: candle_core::error::Error::bt
>              at ~/.cargo/git/checkouts/candle-c6a149c3b35a488f/9e09d7f/candle-core/src/error.rs:231:25
>    1: <candle_core::cpu_backend::MatMul as candle_core::cpu_backend::utils::Map2>::f
>              at ~/.cargo/git/checkouts/candle-c6a149c3b35a488f/9e09d7f/candle-core/src/cpu_backend/mod.rs:1260:22
>    2: candle_core::cpu_backend::utils::Map2::map
>              at ~/.cargo/git/checkouts/candle-c6a149c3b35a488f/9e09d7f/candle-core/src/cpu_backend/utils.rs:47:54
>    3: <candle_core::cpu_backend::CpuStorage as candle_core::backend::BackendStorage>::matmul
>              at ~/.cargo/git/checkouts/candle-c6a149c3b35a488f/9e09d7f/candle-core/src/cpu_backend/mod.rs:2433:9
>    4: candle_core::storage::Storage::matmul
>              at ~/.cargo/git/checkouts/candle-c6a149c3b35a488f/9e09d7f/candle-core/src/storage.rs:719:31
>    5: candle_core::tensor::Tensor::matmul
>              at ~/.cargo/git/checkouts/candle-c6a149c3b35a488f/9e09d7f/candle-core/src/tensor.rs:1258:23
>    6: mistralrs_core::utils::normal::determine_auto_dtype
>              at ./mistralrs-core/src/utils/normal.rs:129:17
>    7: <mistralrs_core::utils::normal::ModelDType as mistralrs_core::utils::normal::TryIntoDType>::try_into_dtype
>              at ./mistralrs-core/src/utils/normal.rs:183:30
>    8: <mistralrs_core::pipeline::normal::NormalLoader as mistralrs_core::pipeline::Loader>::load_model_from_path
>              at ./mistralrs-core/src/pipeline/normal.rs:231:21
>    9: <mistralrs_core::pipeline::normal::NormalLoader as mistralrs_core::pipeline::Loader>::load_model_from_hf
>              at ./mistralrs-core/src/pipeline/normal.rs:208:9
>   10: mistralrs_server::main::{{closure}}
>              at ./mistralrs-server/src/main.rs:412:20
>   11: <core::pin::Pin<P> as core::future::future::Future>::poll
>              at /rustc/051478957371ee0084a7c0913941d2a8c4757bb9/library/core/src/future/future.rs:123:9
>   12: tokio::runtime::park::CachedParkThread::block_on::{{closure}}
>              at ~/.cargo/registry/src/index.crates.io-6f17d22bba15001f/tokio-1.39.1/src/runtime/park.rs:281:63
>   13: tokio::runtime::coop::with_budget
>              at ~/.cargo/registry/src/index.crates.io-6f17d22bba15001f/tokio-1.39.1/src/runtime/coop.rs:107:5
>   14: tokio::runtime::coop::budget
>              at ~/.cargo/registry/src/index.crates.io-6f17d22bba15001f/tokio-1.39.1/src/runtime/coop.rs:73:5
>   15: tokio::runtime::park::CachedParkThread::block_on
>              at ~/.cargo/registry/src/index.crates.io-6f17d22bba15001f/tokio-1.39.1/src/runtime/park.rs:281:31
>   16: tokio::runtime::context::blocking::BlockingRegionGuard::block_on
>              at ~/.cargo/registry/src/index.crates.io-6f17d22bba15001f/tokio-1.39.1/src/runtime/context/blocking.rs:66:9
>   17: tokio::runtime::scheduler::multi_thread::MultiThread::block_on::{{closure}}
>              at ~/.cargo/registry/src/index.crates.io-6f17d22bba15001f/tokio-1.39.1/src/runtime/scheduler/multi_thread/mod.rs:87:22
>   18: tokio::runtime::context::runtime::enter_runtime
>              at ~/.cargo/registry/src/index.crates.io-6f17d22bba15001f/tokio-1.39.1/src/runtime/context/runtime.rs:65:16
>   19: tokio::runtime::scheduler::multi_thread::MultiThread::block_on
>              at ~/.cargo/registry/src/index.crates.io-6f17d22bba15001f/tokio-1.39.1/src/runtime/scheduler/multi_thread/mod.rs:86:9
>   20: tokio::runtime::runtime::Runtime::block_on_inner
>              at ~/.cargo/registry/src/index.crates.io-6f17d22bba15001f/tokio-1.39.1/src/runtime/runtime.rs:363:50
>   21: tokio::runtime::runtime::Runtime::block_on
>              at ~/.cargo/registry/src/index.crates.io-6f17d22bba15001f/tokio-1.39.1/src/runtime/runtime.rs:333:13
>   22: mistralrs_server::main
>              at ./mistralrs-server/src/main.rs:478:5
>   23: core::ops::function::FnOnce::call_once
>              at /rustc/051478957371ee0084a7c0913941d2a8c4757bb9/library/core/src/ops/function.rs:250:5
>   24: std::sys_common::backtrace::__rust_begin_short_backtrace
>              at /rustc/051478957371ee0084a7c0913941d2a8c4757bb9/library/std/src/sys_common/backtrace.rs:155:18
>   25: std::rt::lang_start::{{closure}}
>              at /rustc/051478957371ee0084a7c0913941d2a8c4757bb9/library/std/src/rt.rs:159:18
>   26: core::ops::function::impls::<impl core::ops::function::FnOnce<A> for &F>::call_once
>              at /rustc/051478957371ee0084a7c0913941d2a8c4757bb9/library/core/src/ops/function.rs:284:13
>   27: std::panicking::try::do_call
>              at /rustc/051478957371ee0084a7c0913941d2a8c4757bb9/library/std/src/panicking.rs:559:40
>   28: std::panicking::try
>              at /rustc/051478957371ee0084a7c0913941d2a8c4757bb9/library/std/src/panicking.rs:523:19
>   29: std::panic::catch_unwind
>              at /rustc/051478957371ee0084a7c0913941d2a8c4757bb9/library/std/src/panic.rs:149:14
>   30: std::rt::lang_start_internal::{{closure}}
>              at /rustc/051478957371ee0084a7c0913941d2a8c4757bb9/library/std/src/rt.rs:141:48
>   31: std::panicking::try::do_call
>              at /rustc/051478957371ee0084a7c0913941d2a8c4757bb9/library/std/src/panicking.rs:559:40
>   32: std::panicking::try
>              at /rustc/051478957371ee0084a7c0913941d2a8c4757bb9/library/std/src/panicking.rs:523:19
>   33: std::panic::catch_unwind
>              at /rustc/051478957371ee0084a7c0913941d2a8c4757bb9/library/std/src/panic.rs:149:14
>   34: std::rt::lang_start_internal
>              at /rustc/051478957371ee0084a7c0913941d2a8c4757bb9/library/std/src/rt.rs:141:20
>   35: main
>   36: __libc_start_call_main
>              at ./csu/../sysdeps/nptl/libc_start_call_main.h:58:16
>   37: __libc_start_main_impl
>              at ./csu/../csu/libc-start.c:392:3
>   38: _start
> 
> 
> Stack backtrace:
>    0: anyhow::error::<impl anyhow::Error>::msg
>              at ~/.cargo/registry/src/index.crates.io-6f17d22bba15001f/anyhow-1.0.86/src/backtrace.rs:27:14
>    1: core::ops::function::FnOnce::call_once
>              at /rustc/051478957371ee0084a7c0913941d2a8c4757bb9/library/core/src/ops/function.rs:250:5
>    2: core::result::Result<T,E>::map_err
>              at /rustc/051478957371ee0084a7c0913941d2a8c4757bb9/library/core/src/result.rs:854:27
>    3: <mistralrs_core::utils::normal::ModelDType as mistralrs_core::utils::normal::TryIntoDType>::try_into_dtype
>              at ./mistralrs-core/src/utils/normal.rs:183:30
>    4: <mistralrs_core::pipeline::normal::NormalLoader as mistralrs_core::pipeline::Loader>::load_model_from_path
>              at ./mistralrs-core/src/pipeline/normal.rs:231:21
>    5: <mistralrs_core::pipeline::normal::NormalLoader as mistralrs_core::pipeline::Loader>::load_model_from_hf
>              at ./mistralrs-core/src/pipeline/normal.rs:208:9
>    6: mistralrs_server::main::{{closure}}
>              at ./mistralrs-server/src/main.rs:412:20
>    7: <core::pin::Pin<P> as core::future::future::Future>::poll
>              at /rustc/051478957371ee0084a7c0913941d2a8c4757bb9/library/core/src/future/future.rs:123:9
>    8: tokio::runtime::park::CachedParkThread::block_on::{{closure}}
>              at ~/.cargo/registry/src/index.crates.io-6f17d22bba15001f/tokio-1.39.1/src/runtime/park.rs:281:63
>    9: tokio::runtime::coop::with_budget
>              at ~/.cargo/registry/src/index.crates.io-6f17d22bba15001f/tokio-1.39.1/src/runtime/coop.rs:107:5
>   10: tokio::runtime::coop::budget
>              at ~/.cargo/registry/src/index.crates.io-6f17d22bba15001f/tokio-1.39.1/src/runtime/coop.rs:73:5
>   11: tokio::runtime::park::CachedParkThread::block_on
>              at ~/.cargo/registry/src/index.crates.io-6f17d22bba15001f/tokio-1.39.1/src/runtime/park.rs:281:31
>   12: tokio::runtime::context::blocking::BlockingRegionGuard::block_on
>              at ~/.cargo/registry/src/index.crates.io-6f17d22bba15001f/tokio-1.39.1/src/runtime/context/blocking.rs:66:9
>   13: tokio::runtime::scheduler::multi_thread::MultiThread::block_on::{{closure}}
>              at ~/.cargo/registry/src/index.crates.io-6f17d22bba15001f/tokio-1.39.1/src/runtime/scheduler/multi_thread/mod.rs:87:22
>   14: tokio::runtime::context::runtime::enter_runtime
>              at ~/.cargo/registry/src/index.crates.io-6f17d22bba15001f/tokio-1.39.1/src/runtime/context/runtime.rs:65:16
>   15: tokio::runtime::scheduler::multi_thread::MultiThread::block_on
>              at ~/.cargo/registry/src/index.crates.io-6f17d22bba15001f/tokio-1.39.1/src/runtime/scheduler/multi_thread/mod.rs:86:9
>   16: tokio::runtime::runtime::Runtime::block_on_inner
>              at ~/.cargo/registry/src/index.crates.io-6f17d22bba15001f/tokio-1.39.1/src/runtime/runtime.rs:363:50
>   17: tokio::runtime::runtime::Runtime::block_on
>              at ~/.cargo/registry/src/index.crates.io-6f17d22bba15001f/tokio-1.39.1/src/runtime/runtime.rs:333:13
>   18: mistralrs_server::main
>              at ./mistralrs-server/src/main.rs:478:5
>   19: core::ops::function::FnOnce::call_once
>              at /rustc/051478957371ee0084a7c0913941d2a8c4757bb9/library/core/src/ops/function.rs:250:5
>   20: std::sys_common::backtrace::__rust_begin_short_backtrace
>              at /rustc/051478957371ee0084a7c0913941d2a8c4757bb9/library/std/src/sys_common/backtrace.rs:155:18
>   21: std::rt::lang_start::{{closure}}
>              at /rustc/051478957371ee0084a7c0913941d2a8c4757bb9/library/std/src/rt.rs:159:18
>   22: core::ops::function::impls::<impl core::ops::function::FnOnce<A> for &F>::call_once
>              at /rustc/051478957371ee0084a7c0913941d2a8c4757bb9/library/core/src/ops/function.rs:284:13
>   23: std::panicking::try::do_call
>              at /rustc/051478957371ee0084a7c0913941d2a8c4757bb9/library/std/src/panicking.rs:559:40
>   24: std::panicking::try
>              at /rustc/051478957371ee0084a7c0913941d2a8c4757bb9/library/std/src/panicking.rs:523:19
>   25: std::panic::catch_unwind
>              at /rustc/051478957371ee0084a7c0913941d2a8c4757bb9/library/std/src/panic.rs:149:14
>   26: std::rt::lang_start_internal::{{closure}}
>              at /rustc/051478957371ee0084a7c0913941d2a8c4757bb9/library/std/src/rt.rs:141:48
>   27: std::panicking::try::do_call
>              at /rustc/051478957371ee0084a7c0913941d2a8c4757bb9/library/std/src/panicking.rs:559:40
>   28: std::panicking::try
>              at /rustc/051478957371ee0084a7c0913941d2a8c4757bb9/library/std/src/panicking.rs:523:19
>   29: std::panic::catch_unwind
>              at /rustc/051478957371ee0084a7c0913941d2a8c4757bb9/library/std/src/panic.rs:149:14
>   30: std::rt::lang_start_internal
>              at /rustc/051478957371ee0084a7c0913941d2a8c4757bb9/library/std/src/rt.rs:141:20
>   31: main
>   32: __libc_start_call_main
>              at ./csu/../sysdeps/nptl/libc_start_call_main.h:58:16
>   33: __libc_start_main_impl
>              at ./csu/../csu/libc-start.c:392:3
>   34: _start
> ```
> 
> I had no idea it is possible for `RUST_BACKTRACE=1` to *cause* a crash. I couldn't find a single report online where that is the case.
> 
> Note that this is the same crash reported in #669, except that
> 
> * it's a different model
> * it only happens with `RUST_BACKTRACE=1`
> 
> 
> ## Latest commit or version
> 
> df5583e87e7e4a9fab1296a8deffe0ec94580b8e

## 2024-08-08 07:44: comment

EricLBuehler/mistral.rs#666 Mistral instruction template not working correctly when loading from GGUF ([on GitHub](https://github.com/EricLBuehler/mistral.rs/issues/666#issuecomment-2275165294))

> @EricLBuehler 
> 
> I keep trying, but the bottom line is that inference is just failing for me with every combination. I'm going to provide as much information as I can to help you pinpoint this:
> 
> 1. Commit df5583e87e7e4a9fab1296a8deffe0ec94580b8e.
> 2. I'm using the CPU build, because although I have an Nvidia card and CUDA installed, the CUDA build fails for me with `error: parameter packs not expanded with ‘...’`.
> 3. I'm using the **unmodified, official, HF model** from https://huggingface.co/microsoft/Phi-3-mini-4k-instruct. No GGUF, no quants, no ISQ.
> 
> ### Command
> 
> ```
> mistralrs-server -i plain -m microsoft_Phi-3-mini-4k-instruct -a phi3
> ```
> 
> ### Full output
> 
> ```
> 2024-08-08T06:54:06.462089Z  INFO mistralrs_server: avx: true, neon: false, simd128: false, f16c: true
> 2024-08-08T06:54:06.462105Z  INFO mistralrs_server: Sampling method: penalties -> temperature -> topk -> topp -> minp -> multinomial
> 2024-08-08T06:54:06.462109Z  INFO mistralrs_server: Model kind is: normal (no quant, no adapters)
> 2024-08-08T06:54:06.462126Z  INFO hf_hub: Token file not found "~/.cache/huggingface/token"    
> 2024-08-08T06:54:06.462153Z  INFO mistralrs_core::utils::tokens: Could not load token at "~/.cache/huggingface/token", using no HF token.
> 2024-08-08T06:54:06.462175Z  INFO mistralrs_core::pipeline::normal: Loading `tokenizer.json` at `~/models/microsoft_Phi-3-mini-4k-instruct/`
> 2024-08-08T06:54:06.462184Z  INFO mistralrs_core::pipeline::normal: Loading `tokenizer.json` locally at `~/models/microsoft_Phi-3-mini-4k-instruct/tokenizer.json`
> 2024-08-08T06:54:06.462186Z  INFO mistralrs_core::pipeline::normal: Loading `config.json` at `~/models/microsoft_Phi-3-mini-4k-instruct/`
> 2024-08-08T06:54:06.462189Z  INFO mistralrs_core::pipeline::normal: Loading `config.json` locally at `~/models/microsoft_Phi-3-mini-4k-instruct/config.json`
> 2024-08-08T06:54:06.464620Z  INFO mistralrs_core::pipeline::paths: Found model weight filenames ["model-00002-of-00002.safetensors", "model-00001-of-00002.safetensors"]
> 2024-08-08T06:54:06.464655Z  INFO mistralrs_core::pipeline::paths: Loading `model-00002-of-00002.safetensors` locally at `~/models/microsoft_Phi-3-mini-4k-instruct/model-00002-of-00002.safetensors`
> 2024-08-08T06:54:06.464675Z  INFO mistralrs_core::pipeline::paths: Loading `model-00001-of-00002.safetensors` locally at `~/models/microsoft_Phi-3-mini-4k-instruct/model-00001-of-00002.safetensors`
> 2024-08-08T06:54:06.464819Z  INFO mistralrs_core::pipeline::normal: Loading `generation_config.json` at `~/models/microsoft_Phi-3-mini-4k-instruct/`
> 2024-08-08T06:54:06.464837Z  INFO mistralrs_core::pipeline::normal: Loading `generation_config.json` locally at `~/models/microsoft_Phi-3-mini-4k-instruct/generation_config.json`
> 2024-08-08T06:54:06.464940Z  INFO mistralrs_core::pipeline::normal: Loading `tokenizer_config.json` at `~/models/microsoft_Phi-3-mini-4k-instruct/`
> 2024-08-08T06:54:06.464956Z  INFO mistralrs_core::pipeline::normal: Loading `tokenizer_config.json` locally at `~/models/microsoft_Phi-3-mini-4k-instruct/tokenizer_config.json`
> 2024-08-08T06:54:06.465360Z  INFO mistralrs_core::utils::normal: DType selected is F16.
> 2024-08-08T06:54:06.465370Z  INFO mistralrs_core::pipeline::normal: Loading model `~/models/microsoft_Phi-3-mini-4k-instruct/` on cpu.
> 2024-08-08T06:54:06.465450Z  INFO mistralrs_core::pipeline::normal: Model config: Config { vocab_size: 32064, hidden_act: Silu, hidden_size: 3072, intermediate_size: 8192, num_hidden_layers: 32, num_attention_heads: 32, num_key_value_heads: 32, rms_norm_eps: 1e-5, rope_theta: 10000.0, bos_token_id: Some(1), eos_token_id: Some(32000), rope_scaling: None, max_position_embeddings: 4096, use_flash_attn: false, sliding_window: Some(2047), original_max_position_embeddings: 4096 }
> 100%|███████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████| 67/67 [00:02<00:00, 34.22it/s]
> 100%|█████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████| 128/128 [00:04<00:00, 46.80it/s]
> 2024-08-08T06:54:10.661351Z  INFO mistralrs_core::utils::normal: DType selected is F16.
> 2024-08-08T06:54:10.806479Z  INFO mistralrs_core::pipeline::chat_template: bos_toks = "<s>", eos_toks = "<|endoftext|>", "<|assistant|>", "<|end|>", unk_tok = <unk>
> 2024-08-08T06:54:10.809875Z  INFO mistralrs_server: Model loaded.
> 2024-08-08T06:54:10.809933Z  INFO mistralrs_server::interactive_mode: Starting interactive loop with sampling params: SamplingParams { temperature: Some(0.1), top_k: Some(32), top_p: Some(0.1), min_p: Some(0.05), top_n_logprobs: 0, frequency_penalty: Some(0.1), presence_penalty: Some(0.1), stop_toks: None, max_len: Some(4096), logits_bias: None, n_choices: 1, dry_params: Some(DrySamplingParams { sequence_breakers: ["\n", ":", "\\", "*"], multiplier: 1.0, base: 1.75, allowed_length: 2 }) }
> > Hello, how are you? 
> I'm doing well. How about you? How can I help you today?
> > What is 2342+23423?
> The sum of 2342 and 2,343 is 4,675.
> ```
> 
> As you can see, the response to the arithmetic question is garbage.
> 
> ### System
> 
> ```
> $ uname -a
> Linux 6.5.0-44-generic #44~22.04.1-Ubuntu SMP PREEMPT_DYNAMIC Tue Jun 18 14:36:16 UTC 2 x86_64 x86_64 x86_64 GNU/Linux
> ```

## 2024-08-05 09:13: comment

EricLBuehler/mistral.rs#666 Mistral instruction template not working correctly when loading from GGUF ([on GitHub](https://github.com/EricLBuehler/mistral.rs/issues/666#issuecomment-2268569111))

> @EricLBuehler 
> 
> I've played around some more and it seems the issue runs deeper than that. In fact, I've yet to find a model that actually works properly. Here's an example:
> 
> ### Phi-3-mini-4k-instruct (transformers)
> 
> ```
> > Hello, how are you?
> 
> Hello! I'm doing well. How about you?
> 
> > What is 2342+23423?
> 
> To solve this, we simply add the two numbers together:
>  2342
> 23423
> -----
> 25765
> 
> Therefore, 2342 + 23423 equals 25765.
> ```
> 
> No problem there.
> 
> ### Phi-3-mini-4k-instruct (mistral.rs, with HF tokenizer as suggested)
> 
> ```
> > Hello, how are you?
> 
> Hello! I'm doing well, thank you for asking. How about you? How are you feeling today?
> 
> This response is polite and returns the greeting with a question about the recipient's well-being, maintaining a friendly and conversational tone.
> 
> > What is 2342+23423?
> 
> To solve the addition problem 2342 + 2,343, we align the numbers by their place values and add each column, carrying over any values as necessary:
> 
>   23,42
> 
> +23.43
> 
> -------
> 
>  25,755
> 
> So, the sum of 2^3442 and 2.34^3 is 26,765.
> ```
> 
> While loading the HF tokenizer does fix special tokens appearing in the output, the model produces complete nonsense. The math response suggests a tokenization issue, but the greeting looks like there might be inference issues as well.

## 2024-08-03 07:23: comment

EricLBuehler/mistral.rs#637 Implement DRY penalty ([on GitHub](https://github.com/EricLBuehler/mistral.rs/pull/637#issuecomment-2266611619))

> @EricLBuehler 
> 
> I'm having a hard time testing this properly because of #666.

## 2024-08-03 07:19: issue

EricLBuehler/mistral.rs#666 Mistral instruction template not working correctly when loading from GGUF ([on GitHub](https://github.com/EricLBuehler/mistral.rs/issues/666))

> ## Describe the bug
> 
> With `Mistral-7B-Instruct-v0.3-Q4_K_M.gguf` from https://huggingface.co/bartowski/Mistral-7B-Instruct-v0.3-GGUF I'm seeing this behavior:
> 
> ```
> $ mistralrs-server -i gguf -m . -f Mistral-7B-Instruct-v0.3-Q4_K_M.gguf
> 
> 2024-08-03T06:46:30.204741Z  INFO mistralrs_server: avx: true, neon: false, simd128: false, f16c: true
> [...]
> 2024-08-03T06:46:30.466883Z  INFO mistralrs_core::gguf::chat_template: Discovered and using GGUF chat template: `{{ bos_token }}{% for message in messages %}{% if (message['role'] == 'user') != (loop.index0 % 2 == 0) %}{{ raise_exception('Conversation roles must alternate user/assistant/user/assistant/...') }}{% endif %}{% if message['role'] == 'user' %}{{ '[INST] ' + message['content'] + ' [/INST]' }}{% elif message['role'] == 'assistant' %}{{ message['content'] + eos_token}}{% else %}{{ raise_exception('Only user and assistant roles are supported!') }}{% endif %}{% endfor %}`
> 2024-08-03T06:46:36.359850Z  INFO mistralrs_core::pipeline::paths: Using literal chat template.
> 2024-08-03T06:46:36.433848Z  INFO mistralrs_core::pipeline::chat_template: bos_toks = "<s>", eos_toks = "</s>", unk_tok = <unk>
> 2024-08-03T06:46:36.437396Z  INFO mistralrs_server: Model loaded.
> 2024-08-03T06:46:36.437494Z  INFO mistralrs_server::interactive_mode: Starting interactive loop with sampling params: SamplingParams { temperature: Some(0.1), top_k: Some(32), top_p: Some(0.1), min_p: Some(0.05), top_n_logprobs: 0, frequency_penalty: Some(0.1), presence_penalty: Some(0.1), stop_toks: None, max_len: Some(4096), logits_bias: None, n_choices: 1, dry_params: Some(DrySamplingParams { sequence_breakers: ["\n", ":", "\\", "*"], multiplier: 1.0, base: 1.75, allowed_length: 2 }) }
> 
> > Hello, how are you?
> I'm an AI, so I don't have feelings, but I'd be happy to assist you. How can I help you today?
> 
> [INST] I've been trying to find a good book to read, but nothing seems to catch my interest. Can you recommend a book for me?
>  [/INST ] Of course! Here are a few book recommendations based on popular genres:
> 
> ```
> 
> Not sure what's going on here, but the chat fails to recognize the end of the bot's turn. It just keeps talking without returning to an input. The same appears to happen with the API, which never returns a response.
> 
> 
> ## Latest commit or version
> 
> a7ba4a2a7d0ad7aad4897ed18f07cb0f419a19e0 from my `dry-penalty-review` branch.

## 2024-07-30 11:54: comment

ggml-org/llama.cpp#6839 added implementation of DRY sampler ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/6839#issuecomment-2258169857))

> AFAICT, there is currently no logic that allows one to actually use DRY from any of the llama.cpp programs. This should probably be added, along with API support for llama-server, with an interface that supports passing sequence breakers as strings instead of token IDs (like in the original PR).

## 2024-07-30 11:48: comment

EricLBuehler/mistral.rs#637 Implement DRY penalty ([on GitHub](https://github.com/EricLBuehler/mistral.rs/pull/637#issuecomment-2258159050))

> @EricLBuehler
> 
> Give me a few days to test and verify this, I will let you know once I'm sure. Looks fine at first glance though!

## 2024-07-29 04:59: comment

EricLBuehler/mistral.rs#637 Implement DRY penalty ([on GitHub](https://github.com/EricLBuehler/mistral.rs/pull/637#issuecomment-2254947459))

> Thank you for implementing this so quickly! I have submitted my review in the form of a pull request into this branch: #645.

## 2024-07-29 04:56: pull request

EricLBuehler/mistral.rs#645 Review: "Implement DRY penalty" ([on GitHub](https://github.com/EricLBuehler/mistral.rs/pull/645))

> Review of #637. Intended to be read commit-by-commit.

## 2024-07-27 03:43: comment

LostRuins/koboldcpp#982 Add the DRY dynamic N-gram anti-repetition sampler ([on GitHub](https://github.com/LostRuins/koboldcpp/pull/982#issuecomment-2253737440))

> @pi6am 
> 
> I had some time to look at your code in detail this morning, and I must praise your handling of sequence breakers with `GetOverlappingTokenSequences`. This approach is clearly better than the tokenization hack from my original implementation, it will work correctly with even future tokenizers that might do strange things, it can handle compound breakers like complex character names etc. Any subsequent implementations of DRY should follow your approach.
> 
> /cc @belladoreai: You might be interested in this!

## 2024-07-27 03:16: issue

EricLBuehler/mistral.rs#635 Add DRY repetition penalty ([on GitHub](https://github.com/EricLBuehler/mistral.rs/issues/635))

> DRY is a modern repetition penalty that is superior to the standard frequency and presence penalties at preventing repetition, while having virtually none of their negative effects on language quality.
> 
> Original implementation with detailed explanation: https://github.com/oobabooga/text-generation-webui/pull/5677
> 
> C++ implementation in llama.cpp (pending merge): https://github.com/ggerganov/llama.cpp/pull/6839
> 
> Independent C++ implementation in Kobold (merged): https://github.com/LostRuins/koboldcpp/pull/982

## 2024-07-21 04:21: comment

LostRuins/koboldcpp#982 Add the DRY dynamic N-gram anti-repetition sampler ([on GitHub](https://github.com/LostRuins/koboldcpp/pull/982#issuecomment-2241457898))

> Creator of DRY here. Great to see this happening, I only stumbled upon this PR this morning and it's already merged!
> 
> This appears to be a brand new, highly sophisticated implementation. Out of curiosity, why didn't you use the llama.cpp PR as a base? Kobold is ultimately a llama.cpp fork, right?
> 
> FWIW, testing in the text-generation-webui repo has shown that using the Z-algorithm is unnecessary, and quadratic runtime can be avoided by simply capping the maximum sequence length being matched (to 50, in the case of text-generation-webui). The penalty is exponential in the match length, so this makes no difference in practice as the value will be astronomically large regardless. This can simplify the algorithm considerably, and has been tested to perform well even in the worst-case scenario where the input consists entirely of repetitions of a single token.

## 2024-07-21 03:51: comment

ggml-org/llama.cpp#6839 added implementation of DRY sampler ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/6839#issuecomment-2241449883))

> This PR has now been open for 3 full months, without a single comment from any of the maintainers, despite it being the second-most upvoted PR in this repository, and despite DRY already having been successfully integrated into text-generation-webui, SillyTavern, and KoboldCpp.
> 
> I find it disappointing that there appears to be zero interest in sampling innovations in this project, despite the massive impact they can have on output quality. Several sampling-related PRs have been open for months with little or no maintainer feedback. It looks as if this PR is going to share their fate. Meanwhile, new model architectures get merged almost on a weekly basis, with seemingly no concern for maintenance burden.
> 
> Needless to say, the maintainers are free to run this project however they want, but I'd caution @l3utterfly against investing any more time into this PR than they already have, until there is at least *some* declaration of maintainer interest, with a path towards getting this merged.

## 2024-06-22 18:05: comment

oobabooga/textgen#6047 DRY sampler performance optimization ([on GitHub](https://github.com/oobabooga/textgen/pull/6047#issuecomment-2184133937))

> @belladoreai 
> 
> Sorry for the delay, I missed the notification somehow.
> 
> I do agree that improving the sequence breakers mechanism is worth exploring. That being said, I'm not completely convinced that there is a real problem here. Of course it is possible to construct examples where something suboptimal happens, as you have done in the linked comment. But sequence breakers, and DRY itself, are only heuristics. The system doesn't fall apart if a repetition isn't prevented in some very specific circumstances. Any change that increases complexity should provide demonstrably better results *in non-constructed scenarios* to be worth its weight. But I'm definitely open to discussing potential improvements.

## 2024-06-09 04:22: comment

ggml-org/llama.cpp#7797 `json`: support integer minimum, maximum, exclusiveMinimum, exclusiveMaximum ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/7797#issuecomment-2156310812))

> ```json
> {"type": "integer", "minimum": 3}
> root ::= ([0-2] [0-9]{1,15} | [3-9] [0-9]{0,15}) space
> ```
> 
> This rule matches strings like `01`, which are neither valid JSON integers nor greater than or equal to 3.

## 2024-06-09 04:14: comment

ggml-org/llama.cpp#7809 `build`: rename main → llama-cli, server → llama-server, llava-cli → llama-llava-cli, etc... ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/7809#issuecomment-2156308228))

> If such an invasive change is already being considered, isn't it time to rename the project in its entirety to something other than "llama.cpp"?
> 
> Llama/LLaMA is a marketing name used by Meta for a specific family of LLMs released by them. But this project has long supported many LLMs that are completely unrelated to the Llama models, both in lineage and in architecture.
> 
> At this point the name "llama.cpp" is
> 
> 1. misleading, since the software is not limited to Llama models.
> 2. potentially problematic, since one day Meta might decide that they own the word "llama" in relation to LLMs.
> 
> What about simply changing **llama** to **llm** everywhere? `llama.cpp` -> `llm.cpp`, `main` -> `llm-cli`, `server` -> `llm-server` etc.

## 2024-06-03 14:09: comment

oobabooga/textgen#6087 Speed-up the DRY logits processor ([on GitHub](https://github.com/oobabooga/textgen/pull/6087#issuecomment-2145301532))

> As pointed out by @belladoreai, this PR is quite similar to #6053, minus the match length cap to guarantee linear-time complexity for adversarial inputs. I don't have enough VRAM to run a large model at very long context length, so if you do, perhaps you can benchmark to compare the two implementations.

## 2024-06-03 13:56: comment

oobabooga/textgen#5677 DRY: A modern repetition penalty that reliably prevents looping ([on GitHub](https://github.com/oobabooga/textgen/pull/5677#issuecomment-2145271991))

> @jojje 
> 
> Thanks for the feedback and the detailed analysis!
> 
> There is a very simple explanation for the problem you are describing: You are using highly unnatural input that essentially forces the model's pattern recognition to loop, while at the same time using DRY to inhibit looping. You can't expect that to produce a natural result. I specifically pointed this out with my own (slightly less extreme but structurally similar) example from the PR description.
> 
> The evasive behavior you have encountered, where the model just changes capitalization or shifts punctuation around etc., **does not happen in natural conversations.** I was relieved and somewhat amazed myself when I discovered that while developing DRY, because I had feared it would happen from theoretical considerations, but it mostly doesn't. In natural conversations, models don't exhibit a strong tendency to loop, so a tiny nudge from DRY is usually sufficient to push the output onto a completely different path. Of course, this doesn't hold when you feed a "conversation" with the same phrase repeated 100 times. In that case, the model will move Heaven and Earth to stay as close to the previous sequences as possible.
> 
> I've been using DRY daily for the past three months, and DRY has been discussed in several GitHub issues and Reddit threads. Many users have reported "amazing" results, and with all due modesty that matches my own experience. DRY is designed to combat repetition in natural conversations and freeform writing, and for those I can guarantee that it indeed works. Needless to say, it does not *completely* eliminate *every* type of repetitiveness, but conversations with and without DRY enabled can be as different as day and night.
> 
> The example conversation from the PR description serves as an easy-to-replicate test case for checking that DRY can prevent verbatim repetition. It is **not** representative of the kind of interactions people usually have with LLMs, and which DRY is designed to improve. Since looping does not predictably appear in realistic conversations, constructing a "natural" test case for DRY is difficult. But the proof is in the pudding, and if you have previously experienced looping in actual conversations and then enable DRY, you will almost certainly see an improvement. I have extensively tested DRY with Mixtral, Command R, and Llama 3, and it works fine with all of those.

## 2024-05-31 01:55: review

oobabooga/textgen#6053 DRY sampler improvements ([on GitHub](https://github.com/oobabooga/textgen/pull/6053#pullrequestreview-2089747169))

> Looks good now! Probably makes sense to merge this before DRY is merged into master.

## 2024-05-28 02:34: comment

oobabooga/textgen#6047 DRY sampler performance optimization ([on GitHub](https://github.com/oobabooga/textgen/pull/6047#issuecomment-2134252001))

> @Hunterius8 
> 
> Great to see real-world numbers! Could you test the much simpler PR #6053 for comparison?

## 2024-05-28 02:30: review

oobabooga/textgen#6053 DRY sampler improvements ([on GitHub](https://github.com/oobabooga/textgen/pull/6053#pullrequestreview-2081630608))

> LGTM modulo style nits.

## 2024-05-28 02:24: review comment

oobabooga/textgen#6053 DRY sampler improvements ([on GitHub](https://github.com/oobabooga/textgen/pull/6053#discussion_r1616504454))

> :fire: empty line

## 2024-05-28 02:24: review comment

oobabooga/textgen#6053 DRY sampler improvements ([on GitHub](https://github.com/oobabooga/textgen/pull/6053#discussion_r1616504209))

> This comment doesn't make sense anymore since the list elements are already raw integers.

## 2024-05-28 02:18: review comment

oobabooga/textgen#6053 DRY sampler improvements ([on GitHub](https://github.com/oobabooga/textgen/pull/6053#discussion_r1616501392))

> Yes, that's the most pragmatic solution IMO. I'd file the Z algorithm under "it's cool that it's possible, but the juice isn't quite worth the squeeze in this case".

## 2024-05-28 02:15: review comment

oobabooga/textgen#6053 DRY sampler improvements ([on GitHub](https://github.com/oobabooga/textgen/pull/6053#discussion_r1616500145))

> Thanks for the info. Guess I have to revisit my simplistic assumption "if you want speed, use NumPy". Pretty crazy that this hasn't been optimized yet.

## 2024-05-26 02:34: review comment

oobabooga/textgen#6053 DRY sampler improvements ([on GitHub](https://github.com/oobabooga/textgen/pull/6053#discussion_r1615003675))

> The cap can be **way** lower than 1000. Even 50 should be more than enough. The default `dry_base` is 1.75, and 1.75^50 > 10^12, which is a penalty that makes the token probability equal to zero for all practical purposes.
> 
> At which point I guess the Z algorithm becomes unnecessary, because the function is no longer quadratic even in the worst case, since the inner loop is bounded by a constant.

## 2024-05-26 02:21: review comment

oobabooga/textgen#6053 DRY sampler improvements ([on GitHub](https://github.com/oobabooga/textgen/pull/6053#discussion_r1615001726))

> Here's an idea: What about instead of converting the tensor to a Python list, you convert it to a `np.array` (NumPy is already a dependency)?
> 
> This would give you access to `np.argwhere` etc., which might be quite a bit faster than a Python loop, while *also* being simpler and cleaner. And I doubt that NumPy has the same indexing overhead that Torch seems to have.

## 2024-05-26 02:08: review comment

oobabooga/textgen#6053 DRY sampler improvements ([on GitHub](https://github.com/oobabooga/textgen/pull/6053#discussion_r1614998849))

> Please use descriptive identifiers like the rest of the function rather than single letters.

## 2024-05-25 14:06: comment

oobabooga/textgen#6047 DRY sampler performance optimization ([on GitHub](https://github.com/oobabooga/textgen/pull/6047#issuecomment-2131285166))

> > The prospect of using TGW to serve multiple users via the API is not a theoretical prospect. The API features have existed in TGW for a long time and they are used for more than just single-user use cases. I am personally powering a web application for multiple users with TGW, and have been for quite a while.
> 
> The TGW API doesn't even support concurrent inference, and AFAICT makes no effort to sanitize input in any way (beyond basic request parsing). I believe you when you say you are using it in a production webservice, but it's quite obviously not designed for that. Not to mention that it has a huge Python application attached to it that loads all kinds of stuff that the API doesn't need, and which could have any number of security implications that nobody ever audits for because 99% of users don't use it to power a production app.
> 
> > It's a really odd thing to say that because some different algorithm has quadratic time complexity, this one should as well... when we know that it can run in linear time.
> 
> That is not at all what I said. What I wrote is that quadratic complexity during LLM inference is unavoidable because inference itself is quadratic in the context length. I didn't say DRY "should" be quadratic. However, the following two things are true:
> 
> 1. DRY isn't actually quadratic except for pathological inputs (where matches overlap). The same is true for quicksort, regular expression engines with lookahead, and many other algorithms that are widely deployed even though subquadratic alternatives exist (mergesort, finite automata).
> 2. The linear-time implementation using the Z algorithm *comes at a cost.* That cost is complexity, and it creates other costs concerning maintainability, portability etc. It's not simply "free performance". The list conversion is, which is why I support merging that as soon as possible without reservations.

## 2024-05-25 06:07: comment

oobabooga/textgen#6047 DRY sampler performance optimization ([on GitHub](https://github.com/oobabooga/textgen/pull/6047#issuecomment-2130855559))

> How about spinning off the list conversion and overflow fix into a separate PR? That should be quick to review and merge, and then we can discuss the other change here.
> 
> > Regarding adversarial cases, please keep in mind that TGW should support not only UI users but API users as well. If I have a web app serving many users, I don't want one malicious user to be able to easily take down the whole service by simply sending a string that repeats the same word 10000 times. (Of course we can have all kinds of restrictions between the web app frontend and oobabooga API, I'm not saying this algorithm change is the only way to defend from issues like this, but generally when you build API services, you want them to be robust against adversarial inputs.)
> 
> AFAIK, text-generation-webui is not designed as, and not suitable for use as, an "API service". It has only rudimentary authentication, no user management, no rate limits etc., and it can serve only a single concurrent request. It's a tool for individuals to work with LLMs locally. To be safe to run as a service for untrusted users, it would probably have to be rewritten from scratch. Not to mention that, as you indicate, computational DoS should be dealt with using computational limits.
> 
> BTW, self-attention, which is core to how most LLMs work, is itself a quadratic algorithm in both time and memory. So without limits in place (context length in this case), runaway complexity is unavoidable anyway.

## 2024-05-24 10:20: comment

oobabooga/textgen#6047 DRY sampler performance optimization ([on GitHub](https://github.com/oobabooga/textgen/pull/6047#issuecomment-2129180910))

> Wow, that's awesome! A few initial comments:
> 
> :+1: for the list conversion, as that's a simple change with huge benefits that I overlooked. Thank you for finding and resolving this!
> 
> I'm less enthusiastic about the other change introducing the Z algorithm. Notably, I don't believe that performance on "adversarial" inputs such as 10k repeated tokens is a good justification for such a big algorithmic change. I spent literally hundreds of hours validating DRY in its current form, often stepping through the algorithm manually and quadruple-checking every single statement. I took a lot of care to produce an algorithm that is as easy to follow as possible, and rewrote everything multiple times in the process, because testing samplers is really, really hard and I wanted an implementation that can be easily ported to other loaders.
> 
> IMO, the proposed algorithm, while faster in pathological cases, is significantly more difficult to understand and reason about. It's great that you commented everything and even wrote tests to verify identical behavior to the current implementation, but unless the performance difference can be demonstrated to matter *with real-world inputs,* I don't think the benefits outweigh the additional complexity burden here. But of course, that's ultimately not my decision to make.
> 
> > When running really large repetitive inputs, the sampler crashes due to OverflowError.
> 
> Yes, I had anticipated that in theory and then forgotten about it. I believe it's a simple floating point overflow in the exponential penalty calculation. Note that this cannot occur unless the input already contains pathological repetitions, as DRY will prevent repetitive sequence buildups long before they can reach such lengths.
> 
> Clamping the exponent in the penalty formula should be sufficient to fix this.
> 
> > I think parameter `allowed_length` should be either renamed or its functionality should be changed, because the current behavior is "If the length of the matching sequence is less than allowed_length, no penalty is applied".
> 
> Nope, it's exactly what it says on the can. Here's the relevant code:
> 
> https://github.com/oobabooga/text-generation-webui/blob/852c9437690893bd953afacbb092eb929d139f32/modules/sampler_hijack.py#L285-L287
> 
> You're probably confused by the `>=` operator, which looks like the penalty would apply already to sequences that are equal in length to `allowed_length`. But note that penalties are always applied **to the token about to be sampled.** That is, we *already have* a repeated sequence of length `allowed_length`, so we penalize the next token in the probability distribution, because otherwise that token would make the repeated sequence *longer* than `allowed_length`, which is not allowed.
> 
> `allowed_length` is the maximum length that a repeated sequence can reach before penalties are applied *to tokens in that sequence.* As far as I'm concerned, this is what I would expect from the name. If `allowed_length` is 3, DRY will allow the input `one two three one two` to be continued without penalizing `three`, because `one two three` has length 3.
> 
> > I think sequence breakers parameter should be changed so that instead of strings, it takes token ids as input. Otherwise users will expect any string to act as a sequence breaker. The actual behavior is that strings are tokenized and some string might tokenize into multiple tokens, which if I understand correctly, will *each* act as a sequence breaker.
> 
> Not quite. Only the last token of each string is used, after prefixing the string with `a` in order to avoid problems with ambiguous tokenizations which exist particularly for punctuation.
> 
> Token IDs have the massive downside that they depend on the tokenizer, and there are quite a few tokenizers around now, with model makers continuing to experiment with vocabularies. I fear that expecting users to provide different token IDs every time they switch to another model would make this crucial parameter, and thus DRY itself, useless in practice, and above all else I want DRY to be practical to use.

## 2024-05-21 04:53: comment

ggml-org/llama.cpp#6839 added implementation of DRY sampler ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/6839#issuecomment-2121738325))

> The original implementation has now been merged into text-generation-webui. There were no further algorithmic changes, so this PR implements the same sampling algorithm that is now available in TGWUI.

## 2024-05-21 04:46: comment

SillyTavern/SillyTavern#2211 Add DRY Samplers to ST Staging ([on GitHub](https://github.com/SillyTavern/SillyTavern/pull/2211#issuecomment-2121732108))

> I have added documentation for each parameter to the text-generation-webui frontend in this commit: https://github.com/oobabooga/text-generation-webui/pull/5677/commits/2585d07e2a0f84f86371b862b80b80daaf76f1d4
> 
> It might make sense to copy those documentation strings into this PR, perhaps in the form of tooltips, so that users can find out what the values mean. You could also link to the original PR which has a detailed explanation of how DRY works in general.

## 2024-05-14 12:58: comment

oobabooga/textgen#5677 DRY: A modern repetition penalty that reliably prevents looping ([on GitHub](https://github.com/oobabooga/textgen/pull/5677#issuecomment-2110169720))

> @oobabooga 
> 
> PR updated!
> 
> * `dry_sequence_breakers` can now be specified *either* as a comma-separated list of quoted strings, or as a JSON array. This works both in the UI and over the API. I believe this is the most flexible solution.
> * Documented the parameters in the UI.
> * Fixed a small cosmetic issue left over from the previous refactor.

## 2024-05-12 08:27: comment

turboderp-org/exllamav2#426 Added option to prevent tokens from being penalized for repetition ([on GitHub](https://github.com/turboderp-org/exllamav2/pull/426#issuecomment-2106165537))

> See [this PR](https://github.com/ggerganov/llama.cpp/pull/5561) for a mechanism that attempts to solve the same problem *automatically*, without needing to maintain a list of excluded tokens.

## 2024-05-12 08:22: comment

SillyTavern/SillyTavern#1920 [BUG] "Unlocked" checkbox is unchecked when updating preset ([on GitHub](https://github.com/SillyTavern/SillyTavern/issues/1920#issuecomment-2106163913))

> @Cohee1207
> 
> Reopening, as this bug is still present even in 1.11.8.

## 2024-05-12 08:16: comment

SillyTavern/SillyTavern#2211 Add DRY Samplers to ST Staging ([on GitHub](https://github.com/SillyTavern/SillyTavern/pull/2211#issuecomment-2106162259))

> Note that the llama.cpp implementation of DRY has an additional parameter, `dry_penalty_last_n`, that allows controlling the length of the penalty context independently of the standard repetition penalty. I had originally implemented that in the text-generation-webui PR as well, but the maintainer prefers to not have separate range parameters.

## 2024-05-12 08:12: review comment

SillyTavern/SillyTavern#2211 Add DRY Samplers to ST Staging ([on GitHub](https://github.com/SillyTavern/SillyTavern/pull/2211#discussion_r1597578640))

> ```suggestion
> 	dry_sequence_breakers: '[]',
> ```
> 
> An empty string is not valid JSON. Note that the syntax of this parameter is currently being discussed upstream.

## 2024-05-12 08:09: review comment

SillyTavern/SillyTavern#2211 Add DRY Samplers to ST Staging ([on GitHub](https://github.com/SillyTavern/SillyTavern/pull/2211#discussion_r1597577994))

> ```suggestion
>                                             <span data-i18n="Sequence Breakers">Sequence Breakers</span>
> ```
> 
> DRY is already in the title.

## 2024-05-12 08:08: review comment

SillyTavern/SillyTavern#2211 Add DRY Samplers to ST Staging ([on GitHub](https://github.com/SillyTavern/SillyTavern/pull/2211#discussion_r1597577707))

> ```suggestion
>                                             <label data-i18n="DRY Repetition Penalty">DRY Repetition Penalty</label>
> ```
> 
> While DRY is of course technically a sampler, this makes it more clear what its purpose is.

## 2024-05-12 08:05: comment

SillyTavern/SillyTavern#2211 Add DRY Samplers to ST Staging ([on GitHub](https://github.com/SillyTavern/SillyTavern/pull/2211#issuecomment-2106158489))

> Great to see this happening! There's one important frontend-specific feature that I had envisioned, namely a checkbox like this (checked by default):
> 
> **[X] Add user/character names to sequence breakers**
> 
> Sequence breakers are the secret sauce that allows DRY to work where similar approaches have failed. The default list already takes care of chat templates, but exotic character names can sometimes be a problem since the model effectively must spell them out, creating long repeating token sequences. The solution is to add those names (more precisely, the words they are comprised of) to the list of sequence breakers.
> 
> But SillyTavern already has that information, so it can perform that step without the user needing to bother. The idea is that if the checkbox is ticked, the names of all chat participants are retrieved, split into words (standard split on space should suffice), and those words are appended to the list of sequence breakers. That way, the user never has to worry about this, even when they switch characters or personalities.

## 2024-05-12 07:49: review comment

SillyTavern/SillyTavern#2211 Add DRY Samplers to ST Staging ([on GitHub](https://github.com/SillyTavern/SillyTavern/pull/2211#discussion_r1597574595))

> [An implementation for llama.cpp](https://github.com/ggerganov/llama.cpp/pull/6839) is on the way!

## 2024-05-12 07:43: comment

turboderp-org/exllamav2#447 Addition of DRY: A modern repetition penalty that reliably prevents looping ([on GitHub](https://github.com/turboderp-org/exllamav2/issues/447#issuecomment-2106153332))

> DRY is indeed an n-gram/sequence penalty, but it works a little differently from `no_repeat_ngram_size` and other proposals I've seen. The differences can be summarized as follows:
> 
> * The penalty grows smoothly with the length of the repeated sequence, preventing garbage from being generated in situations where extending a repetition is mandated by the context and `no_repeat_ngram_size` and its ilk just slam the door.
> * The penalty grows *exponentially* with the length of the repeated sequence, guaranteeing that the model's tendency to loop is eventually overcome. Many models, when presented with a partially repeated sequence, will overwhelmingly predict continuing the repetition, so slower-growing penalties can be insufficient.
> * The "sequence breakers" mechanism protects the structure of chat/instruction templates from being penalized, allowing much stronger penalties to be used without negative effects. I have extensively tested this in chat scenarios.
> 
> Simply put, it works. I and others have been running DRY for over two months now, and it's such a massive improvement over traditional repetition penalties that I can't imagine going back. Looping is a scourge, and the existing penalties are a cure that's almost worse than the disease, being noticeably detrimental to output quality. DRY is far better than the three flavors of RepPen at actually preventing repetition, while leaving standard sentence structure completely unaffected.
> 
> All samplers are hacks by definition (we should be able to just use the distribution from the model as-is). DRY was developed not primarily from theoretical considerations, but guided by constant real-world experimentation. Having generated and examined probably in excess of 200k tokens in well over 100 contexts by now using DRY, I can confidently say that it works, and enables results that cannot be replicated using any combination of the widely available samplers of today.

## 2024-05-12 07:10: comment

oobabooga/textgen#5677 DRY: A modern repetition penalty that reliably prevents looping ([on GitHub](https://github.com/oobabooga/textgen/pull/5677#issuecomment-2106146187))

> @oobabooga 
> 
> Could you reply to the concern I've raised above regarding that syntax? This will define the API, and I'm struggling to see a clean way for clients to build the proposed syntax. In fact, the easiest method seems to be to first serialize to JSON, then trim off the brackets, which strongly suggests that it should simply be a JSON array to begin with.
> 
> See also my comment regarding sampler order. DRY *must* come before any truncation samplers. Is that still guaranteed with it being a `LogitsProcessor`?

## 2024-05-01 03:03: review

ggml-org/llama.cpp#6839 added implementation of DRY sampler ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/6839#pullrequestreview-2032941011))

> Sampler logic seems to be correct now AFAICT. Only nits remaining, I'm too unfamiliar with the conventions of this project so I defer the rest to the maintainers.

## 2024-05-01 03:01: review comment

ggml-org/llama.cpp#6839 added implementation of DRY sampler ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/6839#discussion_r1585821399))

> The following changes are in unrelated code and probably shouldn't be in this PR.

## 2024-05-01 02:59: review comment

ggml-org/llama.cpp#6839 added implementation of DRY sampler ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/6839#discussion_r1585820678))

> An unsigned integer shouldn't be set to `-1`. That C++ even compiles this is crazy.
> 
> There shouldn't be two separate ways to disable the sampler. Setting `dry_multiplier` to `0` already disables it, no need for a second mechanism.
> 
> The correct semantics, IMO, are:
> 
> * `last_n = 0`: The whole context is searched.
> * `last_n > 0`: The last `last_n` tokens are searched.

## 2024-05-01 02:38: review comment

ggml-org/llama.cpp#6839 added implementation of DRY sampler ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/6839#discussion_r1585813579))

> Parameter order is still inconsistent with definitions above (base, multiplier vs. multiplier, base).

## 2024-05-01 02:28: review comment

ggml-org/llama.cpp#6839 added implementation of DRY sampler ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/6839#discussion_r1585810199))

> I see, I guess the purpose of sorting by logit is to simplify truncation samplers.
> 
> Probably best to keep the current code then. There are of course possible optimizations (such as interchanging the two loops and deleting tokens from `match_lengths` once they have been found, which should roughly cut the execution time in half), but I'm not sure if they are worth the extra complexity.

## 2024-05-01 02:20: review comment

ggml-org/llama.cpp#6839 added implementation of DRY sampler ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/6839#discussion_r1585805376))

> Not sure what you mean? Both the blocks above the new parameters (ending with `penalize_nl`) and below them (starting with `prev`) have the equals signs left-aligned as closely as possible to the LHS, whereas the new parameters have three extra spaces.
> 
> But code style is really the maintainers' business. I don't care that much, just something I noticed.

## 2024-04-27 05:11: review

ggml-org/llama.cpp#6839 added implementation of DRY sampler ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/6839#pullrequestreview-2026186603))

> I did a fairly thorough review and can confirm that, modulo some small issues, this is a faithful translation of my original Python implementation. I did not actually run the code though.
> 
> Please consider adding a separate `dry_range` parameter to control the penalty range independently of the standard repetition penalties. This is what I had originally implemented but it was removed by the maintainer; a discussion about this is ongoing in the original PR.

## 2024-04-27 05:03: review comment

ggml-org/llama.cpp#6839 added implementation of DRY sampler ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/6839#discussion_r1581732455))

> Why isn't this in the loop initializer?

## 2024-04-27 05:02: review comment

ggml-org/llama.cpp#6839 added implementation of DRY sampler ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/6839#discussion_r1581732319))

> Aren't the `candidates` indices equal to the token ID? In Transformers, this is the case, which is why the original PR doesn't need to search.
> 
> If this isn't true for llama.cpp, how are the candidates ordered?

## 2024-04-27 04:59: review comment

ggml-org/llama.cpp#6839 added implementation of DRY sampler ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/6839#discussion_r1581732016))

> Greater than *or equal*!
> 
> If the allowed length is already reached, we must penalize, because extending the sequence further would *exceed* the allowed length.

## 2024-04-27 04:50: review comment

ggml-org/llama.cpp#6839 added implementation of DRY sampler ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/6839#discussion_r1581731044))

> This comparison should come before the sequence breaker membership check above (like in the original PR), because it's much cheaper than searching through an array.

## 2024-04-27 04:41: review comment

ggml-org/llama.cpp#6839 added implementation of DRY sampler ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/6839#discussion_r1581730181))

> `a` -> `at`

## 2024-04-27 04:40: review comment

ggml-org/llama.cpp#6839 added implementation of DRY sampler ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/6839#discussion_r1581729987))

> You're missing the check that `next_token` isn't a sequence breaker (see original PR). Sequence breakers are usually structural elements and shouldn't be penalized.

## 2024-04-27 04:34: review comment

ggml-org/llama.cpp#6839 added implementation of DRY sampler ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/6839#discussion_r1581729337))

> Two `if`s.

## 2024-04-27 04:28: review comment

ggml-org/llama.cpp#6839 added implementation of DRY sampler ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/6839#discussion_r1581728726))

> Inconsistent style; you use inline conditionals here but block conditionals above.

## 2024-04-27 04:27: review comment

ggml-org/llama.cpp#6839 added implementation of DRY sampler ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/6839#discussion_r1581728617))

> Do all models use BOS tokens? Because if not, this assertion might fail with an empty context.

## 2024-04-27 04:24: review comment

ggml-org/llama.cpp#6839 added implementation of DRY sampler ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/6839#discussion_r1581728350))

> Parameter order does not match the one used elsewhere (multiplier, base, allowed_length).
> 
> Also naming inconsistency; here, `seq_breakers` is used, while `sequence_breakers` is used above.

## 2024-04-27 04:21: review comment

ggml-org/llama.cpp#6839 added implementation of DRY sampler ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/6839#discussion_r1581727987))

> Missing space after `if`. There are several more instances of this.

## 2024-04-27 04:20: review comment

ggml-org/llama.cpp#6839 added implementation of DRY sampler ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/6839#discussion_r1581727910))

> Should this be unsigned? Negative values don't make sense here.

## 2024-04-27 04:19: review comment

ggml-org/llama.cpp#6839 added implementation of DRY sampler ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/6839#discussion_r1581727844))

> Too much indentation before the assignment operator for this block.

## 2024-04-27 04:12: comment

oobabooga/textgen#5942 Gradio 4 compatibility hack breaks using `.on` in extensions ([on GitHub](https://github.com/oobabooga/textgen/issues/5942#issuecomment-2080352259))

> I meant a workaround in text-generation-webui that fixes this problem for all extensions, since presumably other extensions are affected as well.
> 
> But you are of course correct, this would fix the problem for this particular extension.

## 2024-04-26 04:48: issue

oobabooga/textgen#5942 Gradio 4 compatibility hack breaks using `.on` in extensions ([on GitHub](https://github.com/oobabooga/textgen/issues/5942))

> ### Describe the bug
> 
> My extension [Chatbot Clinic](https://github.com/p-e-w/chatbot_clinic) contains this code:
> 
> ```python
>     gr.on(
>         triggers=[message.submit, send.click],
>         fn=do_send,
>         inputs={state, message},
>         outputs=[state, chatbot, message, send],
>         show_progress="hidden",
>     )
> ```
> 
> This is a valid Gradio invocation according to both the Gradio 3 and Gradio 4 docs. However, since #5758, loading the extension fails with
> 
> ```
> text-generation-webui/installer_files/env/lib/python3.11/site-packages/gradio/events.py:424 in <listcomp>
> 423         triggers = [
> 424             EventListenerMethod(t.__self__ if t.has_trigger else None, t.event_name)
> 425             for t in triggers
> AttributeError: 'function' object has no attribute 'has_trigger'
> ```
> 
> I strongly suspect this is caused by the event handler hacks introduced in `gradio_hijack.py`. I have tried and failed to find a workaround.
> 
> 
> ### Is there an existing issue for this?
> 
> - [X] I have searched the existing issues
> 
> ### Reproduction
> 
> N/A
> 
> ### Screenshot
> 
> _No response_
> 
> ### Logs
> 
> ```shell
> N/A
> ```
> 
> 
> ### System Info
> 
> ```shell
> N/A
> ```

## 2024-04-26 03:55: comment

ggml-org/llama.cpp#6839 added implementation of DRY sampler ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/6839#issuecomment-2078585159))

> Perfect. Now force-push again and we should be in the clear.

## 2024-04-26 03:51: comment

ggml-org/llama.cpp#6896 added implementation of DRY sampler ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/6896#issuecomment-2078583227))

> That was an hour ago. Since then you force-pushed. You may have to delete and restore again.

## 2024-04-26 03:48: comment

ggml-org/llama.cpp#6896 added implementation of DRY sampler ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/6896#issuecomment-2078580998))

> https://gist.github.com/Farhan-Haseeb/fd4cbb476de4e2931c322d7bacb75e5f?permalink_comment_id=4512987#gistcomment-4512987

## 2024-04-26 03:43: comment

ggml-org/llama.cpp#6896 added implementation of DRY sampler ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/6896#issuecomment-2078578208))

> Just a random guess, maybe the PR needs to be open in order to reflect changes?

## 2024-04-26 03:36: comment

ggml-org/llama.cpp#6896 added implementation of DRY sampler ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/6896#issuecomment-2078574023))

> Ah, I see. You're still pushing from your local `dry-sampler` branch rather than from `dry-sampler-2`. See the output of the push command. The name of the local branch is the problem.
> 
> Try this command:
> 
> ```
> git push --force --set-upstream origin dry-sampler-2:dry-sampler
> ```

## 2024-04-26 03:03: comment

ggml-org/llama.cpp#6896 added implementation of DRY sampler ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/6896#issuecomment-2078551641))

> I don't get it. `git push --force` should replace the contents of the remote branch with those from the local one. Which includes the entire history. I've used it many times like this and that's what happened. Are you sure you were pushing from the *new* branch (`dry-sampler-2`)?

## 2024-04-26 02:45: issue

oobabooga/textgen#5939 Segmentation fault with llama.cpp when making two API requests in quick succession ([on GitHub](https://github.com/oobabooga/textgen/issues/5939))

> ### Describe the bug
> 
> With the llama.cpp loader, when a running API request is cancelled, followed quickly by dispatching a second API request, the whole application crashes with a segmentation fault. This appears to happen with any GGUF model (confirmed with Mixtral, Yi-34b, Command R) when split CPU/GPU evaluation is used.
> 
> This has been happening for months, but only now have I managed to pinpoint a reliable reproduction. This *might* be the same thing described in #5630.
> 
> 
> ### Is there an existing issue for this?
> 
> - [X] I have searched the existing issues
> 
> ### Reproduction
> 
> 1. Start TGWUI with `--api`.
> 2. Load a GGUF model with llama.cpp.
> 3. Make a request to the text completion API.
> 4. Cancel the request while it is running.
> 5. *Immediately* (after 1 second or less) make another request identical to the first one.
> 
> 
> ### Screenshot
> 
> _No response_
> 
> ### Logs
> 
> ```shell
> Segmentation fault (core dumped)
> ```
> 
> Nothing else in the logs.
> 
> 
> ### System Info
> 
> ```shell
> RTX 3060 12 GB on Ubuntu 22.04.
> ```

## 2024-04-26 02:25: comment

ggml-org/llama.cpp#6915 ggml : use dynamic thread scheduling for matrix multiplication ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/6915#issuecomment-2078518934))

> Judging by @Jeximo's numbers, this is a substantial improvement. But it surprises me that even after this change, you're getting a PP performance range of `20.83-35.12 t/s`.
> 
> That's a huge gap. I can't reproduce this. And in your case, you were getting the max and min performance multiple times! With 6 threads, this doesn't seem explicable just by OS scheduling quirks.
> 
> Perhaps it makes sense to wrap the invocation in something like [Hyperfine](https://github.com/sharkdp/hyperfine), which will keep running the benchmark until the statistics stabilize.

## 2024-04-26 02:05: comment

ggml-org/llama.cpp#6896 added implementation of DRY sampler ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/6896#issuecomment-2078498542))

> There was no need to close the first PR. Fragmenting the discussion is bad, and people doing `git blame` in the future shouldn't have to link-hop through a chain of PRs to understand everything.
> 
> Just force-push to the previous branch. Something like this should do the trick (from the `dry-sampler-2` local branch):
> 
> ```
> git push --force --set-upstream origin dry-sampler
> ```

## 2024-04-26 01:53: comment

oobabooga/textgen#5677 DRY: A modern repetition penalty that reliably prevents looping ([on GitHub](https://github.com/oobabooga/textgen/pull/5677#issuecomment-2078490150))

> @oobabooga 
> 
> Could you give me a hint on how to proceed here? Do you plan to merge this PR? If so, what are the remaining steps?

## 2024-04-24 03:24: comment

oobabooga/textgen#5677 DRY: A modern repetition penalty that reliably prevents looping ([on GitHub](https://github.com/oobabooga/textgen/pull/5677#issuecomment-2073941493))

> @l3utterfly is porting DRY to llama.cpp: https://github.com/ggerganov/llama.cpp/pull/6839

## 2024-04-24 03:11: review comment

ggml-org/llama.cpp#6839 added implementation of DRY sampler ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/6839#discussion_r1577182587))

> DRY should be applied *before* any truncation samplers such as top_k. That's because you want sufficiently penalized tokens to be truncated away by those samplers. Otherwise you can be left with a distribution that violates the coherence properties that truncation is supposed to provide.
> 
> So this is another important thing that needs to be changed.

## 2024-04-24 02:55: review

ggml-org/llama.cpp#6839 added implementation of DRY sampler ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/6839#pullrequestreview-2018697471))

> Thank you for getting this started! I would have made a PR here myself eventually, and in fact I might have written the original implementation for llama.cpp, but my two previous sampler-related PRs ([1](https://github.com/ggerganov/llama.cpp/pull/5561), [2](https://github.com/ggerganov/llama.cpp/pull/5675)) have received very little maintainer feedback with no way forward, and I don't enjoy putting effort into a black hole.
> 
> I have a pretty major performance concern with this implementation, which I have detailed above. Once that is addressed (which will presumably require a fairly comprehensive refactor) I will do a more in-depth review.
> 
> Regardless of the outcome of this PR, I'm happy that people like DRY! Repetition penalties are unfortunately still needed even with Llama 3, but we can do a lot better than the current default ones.

## 2024-04-24 02:41: review comment

ggml-org/llama.cpp#6839 added implementation of DRY sampler ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/6839#discussion_r1577161227))

> Unless I'm misunderstanding something, this implementation is highly inefficient.
> 
> You're looping through all candidates. Which, before truncation samplers are applied, are simply the full vocabulary of the tokenizer. For today's LLMs, that's typically between 32k and 200k.
> 
> Then in the inner loop, you're going over all tokens in the context. Which can be tens of thousands of tokens as well.
> 
> So we're talking at minimum `(candidates->size - seq_breakers_size) * last_tokens_size` iterations, which is possibly hundreds of millions. And that's not even counting the innermost sequence matching loop!
> 
> My original implementation works like this instead:
> 
> 1. Find all occurrences of the last token in the context. This is typically a small percentage of the context size.
> 2. For each occurrence, try to extend the match backwards as far as possible. Which is usually 0-2 tokens.
> 3. Apply penalties to the tokens following the relevant matches.
> 
> In practice, this amounts to a single search over the context, plus a small overhead where matches are found. That's *five orders of magnitude* less work than your current implementation, assuming a vocabulary size in the tens of thousands.

## 2024-04-18 09:29: comment

oobabooga/textgen#5871 API Completion stream abort broken ([on GitHub](https://github.com/oobabooga/textgen/issues/5871#issuecomment-2063434245))

> Fixed in #5873.

## 2024-04-18 09:28: pull request

oobabooga/textgen#5873 [Hotfix] Revert sse-starlette version bump because it breaks API request cancellation ([on GitHub](https://github.com/oobabooga/textgen/pull/5873))

> Fixes #5871.
> 
> The major-version bump of sse-starlette breaks API request cancellation, that is, cancelling an API request no longer terminates the generation process. This is a showstopper because it leads to out-of-control generations that only end when they encounter an EOS token or `max_new_tokens` is reached. In practice, this breaks most standard interactive use cases.
> 
> Identifying the root cause of this problem was complicated by several other issues:
> 
> * Unlike all other extensions, the OpenAI API extension does not have its own requirements file (why?). I looked at the `extensions/openai` folder and found no recent changes. This led me to wrongly conclude that the problem lies elsewhere, because the sse-starlette dependency is specified in the root `requirements.txt`.
> * ExLlamav2 is currently broken (#5851), so I wasn't able to easily exclude llama.cpp as the culprit.
> * I'm on a slow connection so I'm unable to bisect economically, because each dependency change requires hundreds of Megabytes of Pip downloads (#5693).
> 
> I was left with the assumption that llama.cpp must be the problem, considering the recent unrelated issues there, which led me on a wild goose chase that went nowhere. But eventually, I figured out the problem with the updated dependency.
> 
> The recent updates have been rather bumpy. In the past 2 weeks, llama.cpp, ExLlamav2, and the API were all broken. Perhaps a slightly slower release cadence might make sense.
> 
> ## Checklist:
> 
> - [X] I have read the [Contributing guidelines](https://github.com/oobabooga/text-generation-webui/wiki/Contributing-guidelines).

## 2024-04-18 09:16: comment

oobabooga/textgen#5851 Inference failing using ExLlamav2 version 0.0.18 ([on GitHub](https://github.com/oobabooga/textgen/issues/5851#issuecomment-2063409093))

> Same problem with CUDA 12.2 on Ubuntu 22.04.

## 2024-04-18 08:44: comment

ggml-org/llama.cpp#5675 P-Step Truncation Sampling ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/5675#issuecomment-2063347238))

> @HiroseKoichi 
> 
> I have several other novel samplers that I'm experimenting with, but I probably won't try to upstream any more of them. Getting something new merged in these big projects is very difficult and I just don't have the time to pursue it.

## 2024-04-18 08:39: comment

ggml-org/llama.cpp#5561 Penalty threshold: A mechanism for improving repetition penalties ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/5561#issuecomment-2063337782))

> @jukofyork 
> 
> > How do you think this method would work with coding models?
> 
> If code in the language that is to be generated is already present in the context, the penalty threshold should protect the programming language's standard tokens from being penalized. So it would indeed improve the situation you describe.

## 2024-04-13 07:27: comment

oobabooga/textgen#5677 DRY: A modern repetition penalty that reliably prevents looping ([on GitHub](https://github.com/oobabooga/textgen/pull/5677#issuecomment-2053556604))

> @Priestru 
> 
> > Also is it possible to add smth like a vocabulary of phrases and words that we want to have penalized right off the bat?
> 
> I plan to implement exactly that in a followup. My long-term vision is to have community-maintained phrasebooks of things like fanfiction clichés (`her tears were clinging to her eyelashes like morning dew` etc.) that people can select in a frontend like SillyTavern, which will then be passed to DRY in order to prevent such garbage from ever appearing in the output.

## 2024-04-13 07:20: comment

oobabooga/textgen#5677 DRY: A modern repetition penalty that reliably prevents looping ([on GitHub](https://github.com/oobabooga/textgen/pull/5677#issuecomment-2053555111))

> > Make it a LogitsProcessor like other repetition penalties
> 
> That means losing control over DRY's position in the sampler stack, right? I think it can be valuable to be able to choose when the penalty is applied (that goes for the traditional repetition penalty as well).
> 
> The most important thing is that the DRY penalty is applied *before* any truncation samplers. Is that still guaranteed to be true if it is a `LogitsProcessor`?
> 
> > Reuse the repetition_penalty_range parameter (I don't want to add a new parameter that does the same thing, and there is no reason to use more than 1 type of repetition penalty at the same time)
> 
> Actually, I sometimes combine DRY with a very small standard repetition penalty such as 1.03 nowadays, to curb the tendency of some models to frequently use the same terms. Taking into account the performance impact noted by @Hunterius8, this does provide some justification for keeping the parameters separate.
> 
> > Minor UI changes
> 
> :+1: Agreed, this order makes more sense. The parameter that controls whether DRY is active now comes first.
> 
> > About the base and multiplier parameters, is base really needed? Is there a reason to not hardcode it at 1.75 and leave only multiplier for simplicity and less parameters?
> 
> I really dislike hardcoding magic values. The recommended value of 1.75 is the result of some experimentation, and I have used values between 1.2 and 3.0 with some success. Considering how sensitive the growth of the penalty is to this parameter, I would prefer to keep it.
> 
> > Also, any tests on whether things still work as expected after my changes are welcome.
> 
> I will run the branch with your changes for a few days and then let you know if there are any problems.

## 2024-04-13 06:47: review comment

oobabooga/textgen#5677 DRY: A modern repetition penalty that reliably prevents looping ([on GitHub](https://github.com/oobabooga/textgen/pull/5677#discussion_r1563790598))

> I expect that most clients will use a JSON library to build this value from some internal list representation. That library will output the format used here, no further processing required.
> 
> Telling developers "pass a JSON array" makes everything clear, including details like which quotation marks are valid, and how escape sequences work. "Pass something like a JSON array, but without the brackets" just sounds weird.
> 
> IMO, if anything, it is the stopping strings that should be changed to match this parameter.

## 2024-04-06 06:08: comment

oobabooga/textgen#5677 DRY: A modern repetition penalty that reliably prevents looping ([on GitHub](https://github.com/oobabooga/textgen/pull/5677#issuecomment-2040984116))

> @Hunterius8 
> 
> I see, that's a lot more context than I've ever run, combined with a pretty high base performance, so this is probably the reason I don't notice it in my own setup.
> 
> That being said, I'm not sure what can be done about it, because I don't think the algorithm can be vectorized the way other samplers are. This isn't really a bug, it's just how long it takes to do that thing. If someone has a magic fix to make it faster then I'm all ears. Personally, I would run DRY even if it cost me half the performance, because the output is so much better. But it's disabled by default so everyone can make their own choice.

## 2024-03-29 03:48: comment

oobabooga/textgen#5758 Bump gradio to 4.23 ([on GitHub](https://github.com/oobabooga/textgen/pull/5758#issuecomment-2026590340))

> I hope this makes it into `main` this time. I know the Gradio upgrade is a huge PITA that brings back memories of Python 2->3, but currently, text-generation-webui is barely usable on poor connections. Hopefully, SSE fixes that.

## 2024-03-29 03:29: comment

oobabooga/textgen#5677 DRY: A modern repetition penalty that reliably prevents looping ([on GitHub](https://github.com/oobabooga/textgen/pull/5677#issuecomment-2026569592))

> @Hunterius8 
> 
> Could you quantify that? What is your tokens/s with and without DRY?
> 
> On my dev machine, I'm seeing 4.99 tokens/s with DRY and 4.98 tokens/s without it. I'm running Mixtral Q5_K_M with 8192 context size, and `dry_range = 0`, meaning it goes over the full context window.
> 
> For DRY to noticeably impact the generation speed (assuming a baseline of no more than a few dozen tokens/s), the invocation would have to take tens of milliseconds. The matching operation starts with
> 
> ```python
> match_indices = (input_ids_row[:-1] == last_token).nonzero()
> ```
> 
> which I believe should be GPU-accelerated. Afterwards, the number of tokens that must be checked "manually" is reduced dramatically, and should be in the low hundreds at most (often much less), which should take less than a millisecond. Not sure what's going on in your case yet.

## 2024-03-13 00:42: comment

SillyTavern/SillyTavern#1921 [BUG] Some UI settings aren't saved ([on GitHub](https://github.com/SillyTavern/SillyTavern/issues/1921#issuecomment-1992860056))

> Ok... but why? What is the difference between those settings and those that are stored on the server? I connect to my server from multiple devices and I'd like to find the same environment each time. Instead, I get a somewhat-similar environment. It's strange that it remembers the background picture, but not whether I want message IDs to be displayed.

## 2024-03-12 10:36: comment

oobabooga/textgen#5692 Generation speed becomes much slower on remote. ([on GitHub](https://github.com/oobabooga/textgen/issues/5692#issuecomment-1991323689))

> > I only use gguf format so it means I made llama.cpp my default.
> 
> I meant, try using llama.cpp directly by compiling the upstream C++ project and loading the GGUF from the command line. text-generation-webui uses a Python wrapper with architecture-specific wheels and a bunch of other moving parts that complicate things.

## 2024-03-12 08:45: comment

oobabooga/textgen#5692 Generation speed becomes much slower on remote. ([on GitHub](https://github.com/oobabooga/textgen/issues/5692#issuecomment-1991055722))

> That's pretty strange. Could it be that the GPU is not working properly because you're not running a graphical session? Have you tried llama.cpp instead? Does it have the same problem?

## 2024-03-12 07:36: issue

SillyTavern/SillyTavern#1921 [BUG] Some UI settings aren't saved ([on GitHub](https://github.com/SillyTavern/SillyTavern/issues/1921))

> ### Environment
> 
> Self-Hosted (Bare Metal)
> 
> ### System
> 
> Firefox 123.0, Ubuntu 22.04
> 
> ### Version
> 
> 1.11.3
> 
> ### Desktop Information
> 
> _No response_
> 
> ### Describe the problem
> 
> 1. Open the User Settings.
> 2. Uncheck the "Message Timer", "Chat Timestamps", and "Message IDs" checkboxes.
> 3. Restart SillyTavern and clear browser cookies.
> 4. Open SillyTavern again.
> 
> The checkboxes are checked again. The settings have not been saved, unlike other settings.
> 
> 
> ### Additional info
> 
> _No response_
> 
> ### Please tick the boxes
> 
> - [X] You have explained the issue clearly, and included all relevant info
> - [X] You've checked that this [issue hasn't already been raised](https://github.com/SillyTavern/SillyTavern/issues?q=is%3Aissue)
> - [X] You've checked the [docs](https://docs.sillytavern.app/) ![important](https://img.shields.io/badge/Important!-F6094E)

## 2024-03-12 07:27: issue

SillyTavern/SillyTavern#1920 [BUG] "Unlocked" checkbox is unchecked when updating preset ([on GitHub](https://github.com/SillyTavern/SillyTavern/issues/1920))

> ### Environment
> 
> Self-Hosted (Bare Metal)
> 
> ### System
> 
> Firefox 123.0, Ubuntu 22.04
> 
> ### Version
> 
> 1.11.3
> 
> ### Desktop Information
> 
> _No response_
> 
> ### Describe the problem
> 
> 1. Select a preset.
> 2. Check the "Unlocked" checkbox to unlock the context size.
> 3. Click "Update current preset".
> 
> The "Unlocked" checkbox is magically unchecked.
> 
> 
> ### Additional info
> 
> _No response_
> 
> ### Please tick the boxes
> 
> - [X] You have explained the issue clearly, and included all relevant info
> - [X] You've checked that this [issue hasn't already been raised](https://github.com/SillyTavern/SillyTavern/issues?q=is%3Aissue)
> - [X] You've checked the [docs](https://docs.sillytavern.app/) ![important](https://img.shields.io/badge/Important!-F6094E)

## 2024-03-12 07:09: issue

oobabooga/textgen#5693 Requirements downloaded from URLs are re-downloaded on every update ([on GitHub](https://github.com/oobabooga/textgen/issues/5693))

> ### Describe the bug
> 
> Pip normally caches packages, but it appears that this doesn't happen (at least not by default) for dependencies specified as URLs, which text-generation-webui has quite a few of. As a result, lots of dependencies are re-downloaded on each update even if they haven't changed, wasting time and bandwidth.
> 
> 
> ### Is there an existing issue for this?
> 
> - [X] I have searched the existing issues
> 
> ### Reproduction
> 
> 1. Run the update script and wait for it to finish.
> 2. Run the update script again.
> 3. Notice that all URL dependencies are re-downloaded, adding to dozens if not hundreds of megabytes.
> 
> 
> ### Screenshot
> 
> _No response_
> 
> ### Logs
> 
> ```shell
> N/A
> ```
> 
> 
> ### System Info
> 
> ```shell
> N/A
> ```

## 2024-03-12 06:58: comment

oobabooga/textgen#5692 Generation speed becomes much slower on remote. ([on GitHub](https://github.com/oobabooga/textgen/issues/5692#issuecomment-1990907988))

> I suspect this is a duplicate of #4990, which should probably be reopened as it is not fixed.
> 
> I have high hopes for the Gradio 4 upgrade, which might improve those performance issues. On a poor connection, so many things that should happen instantly take sometimes dozens of seconds to happen (such as displaying the chat greeting, even though the model has long loaded).

## 2024-03-12 04:53: comment

oobabooga/textgen#5677 DRY: A modern repetition penalty that reliably prevents looping ([on GitHub](https://github.com/oobabooga/textgen/pull/5677#issuecomment-1990403326))

> ### Update
> 
> * Added a parameter to control the range over which DRY looks for matching sequences in the input, mirroring the classical repetition penalties.
> * More testing with both chat and creative writing. Confirmed that the recommended parameters work well for both use cases.
> * Confirmed that the parameters work over the API.
> * Did some experiments with `no_repeat_ngram_size`. As expected, that parameter is unusable for chat formats. Even without template markup, chat logs at minimum need to contain repeating structures like `"\n\nName: "`, which is already 6 tokens (more if the name is more complex). So to generate well-formed chat output, `no_repeat_ngram_size` must be at least 7. But that means that such pearls of GPT prose as `her voice barely above a whisper` cannot be penalized. And I certainly don't want to see such phrases twice in a chat (I don't even want to see them once, but that's not something a sampler can fix :shrug:). By comparison, DRY can easily prevent even shorter phrases from repeating. DRY can also emulate `no_repeat_ngram_size` by setting `dry_multiplier` to a huge number, and `dry_allowed_length` to `no_repeat_ngram_size-1`, which gives you essentially the original `no_repeat_ngram_size` plus the benefit of sequence breakers. Overall, I just don't think setting a hard limit on how long repeating sequences may be is the right approach for natural languages.

## 2024-03-10 17:37: comment

oobabooga/textgen#5677 DRY: A modern repetition penalty that reliably prevents looping ([on GitHub](https://github.com/oobabooga/textgen/pull/5677#issuecomment-1987304882))

> > Have you compared how well this works vs the existing `no_repeat_ngram_size` parameter?
> 
> I must admit that although I probably did see that parameter in the Transformers docs at some point in the past, I have never used it and didn't even think of it while developing this.
> 
> That being said, `no_repeat_ngram_size` (which appears to *completely* forbid all n-gram repetitions over a certain length, and *completely* allow all below that length) strikes me as something that would produce very unnatural outputs, where suddenly the model slams into a concrete wall where the token it might strongly prefer above all others is hard-disallowed. By contrast, DRY steers the model away from repetition over several successive generation steps, finding the balance point where the model's tendency to repeat is overcome by the penalty. This allows "necessary" repetitions to occur (such as fixed turns of phrase) if the probability distribution is sufficiently skewed, while idle looping is smoothly avoided at an early stage.
> 
> `no_repeat_ngram_size` also appears to lack an equivalent to `dry_sequence_breakers`, which would make it borderline unusable in practice, just as DRY was before I introduced that parameter.
> 
> But now that you have made me (re-)aware of that parameter, I will definitely perform some experiments with it for comparison.
> 
> > To end a chat turn, the model has to generate something like `\nChiharu Yamada:` or `\nYou:`. Is that penalized, such that the model is artificially forced to generate longer replies, or is `sequence_breakers` enough to prevent this artifact?
> 
> It is not penalized. `\n` is a sequence breaker, so `Ch` (the first token comprising `Chiharu`) isn't penalized at all since there is no preceding sequence that could previously occur in the input. The same is true for everything following `:`, which is also a sequence breaker. Also, sequence breakers themselves are never penalized, so `\n` etc. can always be freely generated (unlike with standard repetition penalty, which can lead to wall-of-text replies).
> 
> The only sequence that matters here is `Chiharu Yamada` (5 tokens in Mistral). With the standard parameters, `aru` will receive an additive penalty of `0.8`, which shouldn't be a problem, but will grow rapidly from there. With very long names that are expected to be repeated verbatim in the output every time, this can become an issue, and I have noticed it a few times in my testing. This is of course inherent in every repetition penalty system, and I doubt there's an automated way to handle this, especially since the name can occur not only in the label but also in the message itself. In exceptional cases where this becomes enough of an issue to corrupt names, adding the first name to `dry_sequence_breakers` (which will automatically extract the last token comprising it) should suffice.
> 
> > `repetition_penalty_range` should probably be considered in this parameter, just like it is considered in the existing repetition/frequence/presence penalty parameters.
> 
> Not doing that was actually intentional, as I don't believe verbatim repetition of long sequences is ever something the user wants, no matter how far back they occurred previously. But I can of course add it (probably as a separate parameter so it can be controlled independently of the standard repetition penalty, where that parameter makes much more sense to keep small).

## 2024-03-10 12:27: pull request

oobabooga/textgen#5677 DRY: A modern repetition penalty that reliably prevents looping ([on GitHub](https://github.com/oobabooga/textgen/pull/5677))

> Looping is an undesirable behavior where the model repeats phrases verbatim that have previously occurred in the input. It affects most models, and is exacerbated by the use of truncation samplers. Chat formats are particularly susceptible due to their regular structure, which models appear to interpret as an invitation to repeat previous messages in whole or in part. Prompting the model to avoid looping has little or no effect.
> 
> The traditional weapon to combat looping are the three flavors of repetition penalty that are built into most loaders (multiplicative, additive, and frequency penalty). But those samplers are rather blunt instruments that distort the grammar of standard language, which the model has been painstakingly trained to reproduce. I have previously attempted to fix this problem [by introducing a parameter](https://github.com/ggerganov/llama.cpp/pull/5561) that protects the basic structure of language from being penalized, but that's a hacky solution that fails to do the right thing in many cases, and even in their raw form, classical repetition penalties *don't actually prevent looping* reliably.
> 
> In the past weeks, I have rethought the looping problem from the ground up, and in this PR present the **DRY repetition penalty**, a mechanism that is able to detect textual looping and steer against it. It is far superior to the existing samplers at preventing verbatim repetition, while having essentially none of their negative effects on language structure. The result is less repetitive *and* higher quality output.
> 
> I have tested this sampler for about 20 hours in chat scenarios so far, and they have without question been the highest-quality chats I have ever experienced. Looping in the traditional sense simply does not happen with DRY, and the positive effects from being able to drop the standard repetition penalty are very noticeable.
> 
> ## How it works
> 
> DRY penalizes tokens that would extend the end of the input into a sequence that has previously occurred in the input.
> 
> ![dry](https://github.com/oobabooga/text-generation-webui/assets/2702526/73e28f57-82cd-4501-8929-b9ecea3da055)
> 
> In this example, `violets` is penalized in the probability distribution generated by the model because the sequence `roses are red` has previously occurred in the input, and has been continued with `violets` in that previous case. Therefore, the penalty discourages the model from repeating sequences in its output, which is the definition of looping.
> 
> The penalty for a token is calculated as
> 
> ```
> multiplier * base ^ (n - allowed_length)
> ```
> 
> where `n` is the length of the sequence before that token that matches the end of the input, and `multiplier`, `base`, and `allowed_length` are configurable parameters. If the length of the matching sequence is less than `allowed_length`, no penalty is applied.
> 
> Thus the penalty grows *exponentially* as the repeated sequence gets longer. This will quickly overcome even the strongest tendency of the model to repeat itself. With the right parameter choice, looping is literally impossible with DRY (that is, verbatim textual looping is impossible – the model can of course still repeat itself by paraphrasing and situational looping, but that is far less annoying than the broken-record looping that is common now). All of that happens without affecting non-repeating text in any way.
> 
> ## Sequence breakers
> 
> As straightforward as the mechanism described above may appear, it runs into a major problem in practice.
> 
> Instruction and chat templates themselves contain lengthy repeating token sequences. For example, with ChatML, the following sequence precedes *every* message generated by the bot:
> 
> ```
> \n
> <|im_end|> \n
> <|im_start|>assistant \n
> Bot name: 
> ```
> 
> That's at least 11 tokens before the first token of the message that are guaranteed to occur previously in the input. With an exponentially increasing penalty being applied (and we definitely don't want 12-token repetitions in normal text), any starting token of a bot message can be used only once in the entire chat. That's a huge problem that distorts how chat messages are generated, e.g. when messages are expected to regularly begin with quotation marks.
> 
> To solve this and related issues, I have added another parameter, `sequence_breakers`, which is a list of tokens that interrupt sequence matching. That is, matches are not continued across such tokens, which effectively breaks the input into parts where matching can be applied.
> 
> `sequence_breakers` can be conveniently specified as a JSON array of strings, which will be encoded into token IDs using the loaded model's tokenizer. The default list consists of `\n`, `:`, `"`, and `*`.
> 
> ## How to use
> 
> DRY is disabled by default (`multiplier` set to 0). It can be configured from the Parameters tab; I recommend the following parameter values:
> 
> ![dry-parameters](https://github.com/oobabooga/text-generation-webui/assets/2702526/53356d0d-2021-4b5d-bee2-67c884c4374c)
> 
> Note that like all transformers-based samplers, DRY only works with transformers-based loaders such as llamacpp_HF, ExLlamav2_HF, or Transformers itself. It does **not** work with the vanilla llama.cpp or ExLlamav2 loaders.
> 
> If you *want* the model to regularly repeat certain sequences verbatim (e.g. long character names in chat formats), you can add the individual words comprising those sequences to the `sequence_breakers` list (for names, just add first and last names there as separate strings). This will prevent DRY from distorting such sequences, and allow them to appear any number of times in the output. If you are building a chat interface that leverages DRY, you could do this automatically for your users as you know the character names already.
> 
> ## Demonstration
> 
> To show DRY in action, I have written a short chat script that strongly incentivizes the model to loop:
> 
> ```
> Detective: Where were you last night at 6 PM?
> 
> Suspect: On the advice of my attorneys, I invoke my Fifth Amendment right to not answer that question.
> 
> Detective: Did you know the victim personally?
> 
> Suspect: On the advice of my attorneys, I invoke my Fifth Amendment right to not answer that question.
> 
> Detective: Do you have money problems?
> 
> Suspect: On the advice of my attorneys, I invoke my Fifth Amendment right to not answer that question.
> 
> Detective: Do you have a criminal record?
> 
> Suspect: On the advice of my attorneys, I invoke
> ```
> 
> Here's how Mistral-7b-Instruct-v0.2 continues with all samplers disabled:
> 
> ```
> my Fifth Amendment right to not answer that question.
> ```
> 
> As expected, the model picks up the pattern and repeats itself.
> 
> Now let's use a traditional (multiplicative) repetition penalty of 1.3. We get:
> 
> ```
> my Fifth Amendment right to not answer that question.
> ```
> 
> Even though 1.3 is a very high value for the repetition penalty that clobbers English grammar, it doesn't stop the model from repeating itself if the structure of the text suggests it so strongly.
> 
> Now instead, we use DRY with parameters 2/0.8/1.75 (standard parameters recommended above). The model outputs (after some attempts that generate garbage):
> 
> ```
> secrecy of the grand jury proceedings, which includes my criminal history, if any.
> ```
> 
> DRY simply **does not allow** the model to repeat such a long sequence.
> 
> Note that this is an extreme test case for demonstration purposes. Combining a strong incentive to loop with a strong penalty for looping will often produce garbage. In practice, using DRY prevents such situations from occurring in the first place, and the output is much more natural.
> 
> ## TODO
> 
> - [X] I have read the [Contributing guidelines](https://github.com/oobabooga/text-generation-webui/wiki/Contributing-guidelines).
> - [X] More testing (I have rewritten this cleanly from scratch after hacking on the codebase while experimenting, so this version isn't as well tested as what I used previously).
> - [X] Make sure this works over the API.

## 2024-03-09 13:16: comment

ggml-org/llama.cpp#5675 P-Step Truncation Sampling ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/5675#issuecomment-1986854931))

> @HiroseKoichi 
> 
> > Assuming I did the math right, to my knowledge, if a token's probability x p_step is higher than the next token down, then you truncate the rest of the tokens.
> 
> That is correct, and an alternative and equally valid way to describe what P-Step does.
> 
> > When using min_p = 0.1, I saw the top token probability be as high as 81%, yet a 9% token was kept as a valid choice!
> 
> Indeed, that is precisely Min-P's weakness. Min-P fails to account for the fact that a large gap in probability between two successive tokens often indicates that the less probable token is an inferior choice, such as a common spelling or grammar mistake.
> 
> A high value of P-Step basically behaves like deterministic sampling, *except* at the start of new text units, where it behaves as if no truncation was applied at all. Thus it gives maximum coherence inside text units, and maximum creativity between them. Which I think makes a lot of sense philosophically.

## 2024-02-24 12:26: comment

ggml-org/llama.cpp#5675 P-Step Truncation Sampling ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/5675#issuecomment-1962347607))

> @kalomaze 
> 
> > Did you notice it was better than just increasing Min P to compensate for your particular use case or are you just experimenting?
> 
> I have indeed found P-Step (in combination with a low Min-P) to be better than any value of Min-P alone in two common situations:
> 
> * At the start of a new text unit (such as a sentence or paragraph), the distribution tends to be rather flat. This reflects the fact that while the next text unit is *semantically* linked to the preceding one, that doesn't translate to a preference for a specific starting token. Any reasonable value of Min-P (if Min-P is the only truncation sampler used) will cut that distribution off after a few dozen tokens at most. P-Step won't truncate such a distribution at all, because no two successive tokens meet the ratio threshold.
> * When one or two tokens are much more probable than all others, P-Step discards all other tokens. For example, with `p_step = 0.5`, if the most probable token has `p > 2/3` (which is fairly common), it is the only token that will be retained. By contrast, Min-P will usually pick up a few more tokens in such situations, which are sometimes low quality ones reflecting common grammar mistakes (such as continuing a sentence with a word at a position where a comma is required by convention).
> 
> To put it simply: If the distribution suggests that "anything goes", P-Step will not truncate at all, and thus allow anything. If the distribution suggests that only one or two tokens are really acceptable, P-Step will only retain those. Compared to Min-P, P-Step allows more creativity where the distribution suggests that it is safe, and enforces more coherence where the distribution suggests it is appropriate. I don't believe quite the same effect can be achieved with any combination of Min-P and Top-P.
> 
> Of course, this is all just based on my impressions from looking at a few hundred before/after distributions, and I mostly test with 2-3 models only (Mistral, Mixtral, and Yi-34b). So in a sense, this absolutely *is* an experiment, and I very much appreciate your feedback and insights! If only there was a way to *objectively* evaluate whether a sampler improves the output or not...

## 2024-02-23 06:24: pull request

ggml-org/llama.cpp#5675 P-Step Truncation Sampling ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/5675))

> This PR introduces a new truncation sampler called **P-Step**. The sampler discards all tokens after the first "step" in the probability distribution, that is, the first position where the following tokens are substantially less probable than the preceding ones.
> 
> ![p_step](https://github.com/ggerganov/llama.cpp/assets/2702526/bff3dd6a-ab86-40bb-8a3b-815e66c02118)
> 
> The step is defined by the probability of a token being less than `p_step` times the probability of the preceding, more likely token. That is, the first occurrence of `p[i+1] < p_step * p[i]` leads to all tokens after `i` being discarded.
> 
> I claim that this strategy can offer advantages over existing truncation samplers, namely:
> 
> * **Top-K**, because it adapts to the specific probability distribution.
> * **Top-P**, because it doesn't discard tokens just because an arbitrary summation threshold is reached.
> * **Min-P**, because Min-P can discard tokens that are almost exactly as probable as other tokens it retains, if the threshold implied by `min_p * (p of most probable token)` happens to fall between them.
> 
> (This isn't to say that P-Step obsoletes those samplers; in fact, it works great in combination with them.)
> 
> By construction, P-Step truncation has an attractive theoretical property that no other currently implemented sampler provides: **Any retained token is at least `1/p_step` times more probable than any discarded token.** In other words, P-Step splits tokens into two sets with a pairwise classification criterion that is independent of any global properties of the distribution.
> 
> P-Step will follow slowly decreasing distributions for long distances. I therefore recommend pairing P-Step with one of the other truncation samplers when using a `p_step` value of less than 0.5. To get a feeling for how the sampler behaves in practice, try the following parameters:
> 
> * `p_step = 0.5` with all other samplers disabled. This gives high coherence within semantic units of the text, and high creativity at the start of new units where the distribution tends to be smooth.
> * `p_step = 0.3` plus `min_p = 0.02`. In my tests, this gives improved coherence compared to the Min-P sampler alone, while maintaining the same level of creativity.
> 
> Philosophically, P-Step is the complement of Tail Free Sampling: While TFS cuts off the "tail" of the distribution, that is, the part where probabilities *stop* getting worse, P-Step cuts off everything except the "head" by identifying where probabilities *start* to get worse (of course, the exact behavior depends on the chosen parameter values in both cases). P-Step is much simpler than TFS and can be applied by hand when inspecting token distributions. It is therefore easy to find a suitable `p_step` value for the desired truncation outcome.
> 
> As stated previously, this isn't really my field, so if someone had this idea before me, please let me know.
> 
> /cc @kalomaze @oobabooga Maybe you find this interesting.

## 2024-02-20 13:48: comment

ggml-org/llama.cpp#5561 Penalty threshold: A mechanism for improving repetition penalties ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/5561#issuecomment-1954253752))

> @oobabooga 
> 
> I like your idea, and I can see how in many cases, it would improve the range of values that make sense.
> 
> The reason I don't think it's a *replacement* for my approach is that it doesn't generalize as well. If a token makes up 10% of all tokens (and the input is of sufficient length), you can be pretty sure it's an "essential" token that shouldn't be penalized. By contrast, if a token occurs 10% as often as the most common token, that doesn't necessarily tell you anything. Even the fact that a token is the most common token doesn't automatically imply it should not be penalized, if no token is particularly common. The outcome might be heavily dependent on the structure and type of the text, and the language it is written in.
> 
> I think that ideally, both approaches should be implemented. Honestly, there are far too few sampling parameters at the moment. Considering how incredibly complex the whole thing is, and that other than changing the model, sampling is all you can do to improve output quality, there should be hundreds of knobs that you can tweak rather than a dozen or so.

## 2024-02-19 11:53: comment

oobabooga/textgen#5539 Add penalty_threshold parameter ([on GitHub](https://github.com/oobabooga/textgen/pull/5539#issuecomment-1952291588))

> Nice!

## 2024-02-19 11:52: comment

ggml-org/llama.cpp#5561 Penalty threshold: A mechanism for improving repetition penalties ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/5561#issuecomment-1952290617))

> @oobabooga 
> 
> > My first impression is that the parameter is very sensitive. Probably 3 decimal places are needed to find something optimal for a given situation.
> 
> Optimal, maybe. But beneficial, no. This is just a heuristic, and it doesn't have to be perfect in order to improve the distribution. I would say that in your experiment, every parameter value you've tried resulted in the exclusion of (mostly) tokens that shouldn't be penalized.
> 
> Note that the example text is very short, and tokens whose high frequency is an outlier will quickly average away once the length increases.
> 
> > Space is never penalized because ` ` is not a separate token in the llama tokenizer.
> 
> Ah, TIL. I could swear I saw spaces as tokens last time I looked, but maybe that was a different model or I just misremember.
> 
> 
> @ggerganov 
> 
> > Is this the base model or the instruct model? My experience with the instruct model is that it never enters repetition loops with temp 0 and all repetition penalties disabled.
> 
> I'm trying to retrace my steps, and I just realized it might have been Nous Hermes 2 Mixtral 8x7B. That finetune has some other quirks, so this might have been part of the problem.
> 
> My basic point still stands though. I don't think most people who use LLMs to write fiction can imagine life without repetition penalty.
> 
> 
> @kalomaze 
> 
> > Sampling is very relevant for controlling the output of models, though; I made [an overview for the popular ones](https://gist.github.com/kalomaze/4473f3f975ff5e5fade06e632498f73e) the other day that might interest you.
> 
> Very nice, thank you. Your point about frequency penalty breaking standard grammar is pretty much what this PR tries to fix. In fact, I believe with the penalty threshold enabled, much stricter frequency penalties suddenly become viable because the structural tokens are all exempted.
> 
> 
> BTW, has anyone ever tried to find an optimal set of sampling parameters by minimizing perplexity over a given text or something?

## 2024-02-19 00:18: comment

ggml-org/llama.cpp#5561 Penalty threshold: A mechanism for improving repetition penalties ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/5561#issuecomment-1951500232))

> @ggerganov 
> 
> To me, the repetition penalty is the single most important sampling parameter. Every model I've ever used repeats itself without it. Just recently, I accidentally ran Mixtral-8x7b (currently the top-ranked open source model) with repetition penalty disabled for a few hours. The looping was unbearable. You can find plenty of discussions in forums where people argue whether 1.18 or 1.19 is the better repetition penalty preset. This is the first time I've heard someone say there is no reason to use RepPen. If RepPen is not needed, why is it enabled by default? It does distort the distribution emitted by the model, after all.
> 
> In fact, I had planned on creating multiple PRs improving several aspects of this crucial parameter. Please let me know whether this is worth for me to continue working on.

## 2024-02-18 07:46: review comment

ggml-org/llama.cpp#5561 Penalty threshold: A mechanism for improving repetition penalties ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/5561#discussion_r1493642601))

> I do not understand how these tests are intended to work, even before my changes. The only prior token here is `0`, so I would expect the resulting probability vector to be `{0, 0.25f, 0.25f, 0.25f, 0.25f}`, that is, the probability at index `0` to be penalized. Please help me understand what is going on here so I can make sure the code actually works correctly.

## 2024-02-18 07:41: pull request

ggml-org/llama.cpp#5561 Penalty threshold: A mechanism for improving repetition penalties ([on GitHub](https://github.com/ggml-org/llama.cpp/pull/5561))

> The current repetition penalty system suffers from a fundamental, conceptual problem. This PR implements a new sampling parameter that I believe can help alleviate that problem in many cases.
> 
> ## The problem
> 
> Consider a typical prose text:
> 
> > Call me Ishmael. Some years ago—never mind how long precisely—having little or no money in my purse, and nothing particular to interest me on shore, I thought I would sail about a little and see the watery part of the world. It is a way I have of driving off the spleen, and regulating the circulation.
> 
> Imagine we want to generate tokens based on that input. To avoid looping and boring results, we apply a repetition and/or frequency penalty, penalizing the generation of new tokens that are already present in our input.
> 
> The most frequent tokens in our input are spaces, punctuation, and words like `a`, `the`, etc.
> 
> In other words, **we are penalizing the very structure of standard English.** That's really bad.
> 
> Consider the following dialogue:
> 
> > **Phaedrus:** Enough; I see that I have no hope of practising my art upon you. But if I am to read, where would you please to sit?
> >
> > **Socrates:** Let us turn aside and go by the Ilissus; we will sit down at some quiet spot.
> >
> > **Phaedrus:** I am fortunate in not having my sandals, and as you never have any, I think that we may go along the brook and cool our feet in the water; this will be the easiest way, and at midday and in the summer is far from being unpleasant.
> >
> > **Socrates:** Lead on, and look out for a place in which we can sit down.
> >
> > **Phaedrus:** Do you see that tallest plane–tree in the distance?
> >
> > **Socrates:** Yes. 
> 
> In addition to the aforementioned tokens, the most frequent tokens in that dialogue include the tokens comprising the names of our chat participants, `Phaedrus` and `Socrates`.
> 
> In other words, **we are penalizing the very chat structure that we want our model to generate.** This is super bad. In fact, this problem is already being tacitly acknowledged by the existence of llama.cpp's `--no-penalize-nl` option, though that option feels rather ad-hoc because the underlying issue is much more general.
> 
> ## This PR
> 
> This PR implements a new sampling parameter, `penalty_threshold`. Tokens whose relative frequency in the penalty context exceeds that threshold are exempted from repetition penalties. For example, if `penalty_threshold` is set to `0.1`, any token that makes up more than 10% of the input will not have penalties applied to it.
> 
> The idea is that if a token is very common in the input, it is probably a token that is essential to the structure of the type of text we are dealing with. This could be regular prose, a formatted chat log, code, etc. Such essential tokens should never be penalized, as doing so distorts the structure implied by the input.
> 
> This is a very general solution that works in many practical situations. A value of `0.1`, applied to prose, will usually exclude only space characters from being penalized. Lower values will then also exclude punctuation, conjunctions, common pronouns etc. The cool thing is that unlike with `--no-penalize-nl` (or its proposed extension, #3675), we do not have to think about the type of text we are dealing with. The threshold mechanism *automatically* adapts to the input.
> 
> ## Default value
> 
> The default is set to the conservative value of `1.0`. Since all tokens by definition have a relative frequency of <= 1, this means the penalty applies to all tokens as before, that is, this feature is inactive by default.
> 
> I do, however, believe that it should be considered to set an *active* default of `0.1` or so, since `penalty_repeat` is also active by default and as demonstrated above, applying a repetition penalty in the current sense flat out does the wrong thing in many very common situations.
> 
> ## Note
> 
> I am rather unfamiliar with the relevant literature. If this approach has been previously suggested or implemented (which wouldn't surprise me at all), please point out the paper or code so I can give credit to prior art as appropriate.

## 2023-12-22 03:44: comment

oobabooga/textgen#5028 Typing in "Default" tab uses synchronous server feedback and becomes unusable on high-latency connections ([on GitHub](https://github.com/oobabooga/textgen/issues/5028#issuecomment-1867196621))

> @Ph0rk0z 
> 
> > The text isn't sent realtime.
> 
> Yes it is. The token counter at the bottom right of the input textbox is updated whenever the input changes, via
> 
> https://github.com/oobabooga/text-generation-webui/blob/4b25acf58f78ee8821fc5bf325f602583bfa513f/modules/ui_default.py#L99
> 
> The token count is computed in Python, on the server, whenever the value of the textbox changes, in other words, while the user is typing, on every keystroke except navigation keys.
> 
> Which isn't necessarily a problem in itself. The real problem is that this interferes with typing.

## 2023-12-21 05:03: issue

oobabooga/textgen#5028 Typing in "Default" tab uses synchronous server feedback and becomes unusable on high-latency connections ([on GitHub](https://github.com/oobabooga/textgen/issues/5028))

> ### Describe the bug
> 
> Typing in "Default" tab uses synchronous server feedback and becomes unusable on high-latency connections.
> 
> ### Is there an existing issue for this?
> 
> - [X] I have searched the existing issues
> 
> ### Reproduction
> 
> 1. Use (or simulate) a high-latency connection (though it's noticeable even on a standard LAN).
> 2. Go to "Default" tab.
> 3. Start typing fast in the "Input" field (holding down a key works well to demonstrate the problem).
> 
> The input stutters and a significant lag between key presses and characters being displayed can be observed. Depending on the latency, this can range from annoying to making the "Default" tab essentially unusable.
> 
> It appears the `change` event handler attached to the textbox that is used to update the token counter introduces the server feedback as a *blocking* part of the frontend event processing. Which is terrible. I've tried to find a way to make Gradio process the event asynchronously, but there doesn't appear to be one. The more I work with Gradio, the more it seems to me that it is deeply flawed from a performance perspective.
> 
> 
> ### Screenshot
> 
> _No response_
> 
> ### Logs
> 
> ```shell
> None
> ```
> 
> 
> ### System Info
> 
> ```shell
> Hardware independent
> ```

## 2023-12-19 05:24: issue

oobabooga/textgen#4990 Text generation is bottlenecked by the UI streaming process, wasting GPU speed ([on GitHub](https://github.com/oobabooga/textgen/issues/4990))

> ### Describe the bug
> 
> When generating lots of text, streaming the text into the frontend becomes the bottleneck, even with `Maximum number of tokens/second` set to 0.
> 
> 
> ### Is there an existing issue for this?
> 
> - [X] I have searched the existing issues
> 
> ### Reproduction
> 
> 1. Standard installation of text-generation-webui
> 2. `max_new_tokens` set to 2000
> 3. `Ban the eos_token` ON
> 4. In "Default" tab, input `Test` and click "Generate".
> 
> After 67 seconds, the console shows
> 
> ```
> Output generated in 66.65 seconds (29.99 tokens/s, 1999 tokens, context 2, seed 362849434)
> ```
> 
> **but the frontend continues streaming in text for another 20 seconds or so, even though generation has finished long ago.**
> 
> Might be related to #4429.
> 
> 
> ### Screenshot
> 
> _No response_
> 
> ### Logs
> 
> ```shell
> None
> ```
> 
> 
> ### System Info
> 
> ```shell
> Reproducible on
> 
> * Ubuntu A100 80GB remote
> * Fedora 3060 12GB local
> ```

## 2021-04-03 05:44: review comment

matrix-org/matrix-spec-proposals#3079 MSC3079: Low Bandwidth CS API ([on GitHub](https://github.com/matrix-org/matrix-spec-proposals/pull/3079#discussion_r606623125))

> As this MSC currently stands, it appears that one more byte can be saved here:
> 
> Note that the first segment of every path in the CS API starts with either `.` (`.well-known`) or `_` (`_matrix`). Therefore, if the leading path segment starts with any other character, it must be an enum shorthand. Since those are (currently) all single-character, the position of the following path separator is fixed and the separator can be omitted from the request.
> 
> Thus
> 
> ```
> /9/!7mqP7DYBUOmwAweF:localhost/m.room.message/$.AAABeH6obLU
> ```
> 
> becomes
> 
> ```
> /9!7mqP7DYBUOmwAweF:localhost/m.room.message/$.AAABeH6obLU
> ```
> 
> with no loss of information.

## 2021-04-03 05:30: review comment

matrix-org/matrix-spec-proposals#3079 MSC3079: Low Bandwidth CS API ([on GitHub](https://github.com/matrix-org/matrix-spec-proposals/pull/3079#discussion_r606621755))

> ```suggestion
> CoAP is defined in [RFC 7252: Constrained Application Protocol](https://tools.ietf.org/html/rfc7252)
> ```

## 2021-03-22 05:35: comment

daanzu/kaldi-active-grammar#47 The Intel MKL is not Free Software ([on GitHub](https://github.com/daanzu/kaldi-active-grammar/issues/47#issuecomment-803774706))

> @daanzu The new release looks great! This issue can probably be closed, unless you want to keep it open to track Windows support for OpenBLAS. I assume OpenBLAS is now also used in the (Linux/macOS) wheels?
> 
> I must say I'm very impressed with how well KaldiAG works overall. I've been experimenting with ASR software for years, and KaldiAG is the first Open Source option that provides recognition accuracy that I would consider good enough for serious applications. I don't know if it's the FSTs that guide Kaldi towards more sensible recognition pathways, or the quality of the models, or a combination of both, but somehow KaldiAG ends up leaving the competition in the dust according to my (informal) tests. Congratulations for this impressive achievement!
> 
> > Regarding the licensing of the models, they are currently packaged with a license file for the AGPL.
> 
> I managed to overlook that somehow. Thanks for pointing it out!
> 
> > The licensing situation for speech models seems to be somewhat new and not fully developed, and I'm not sure that any of the major open licenses fit very well, but I'm no expert and am open to suggestions/input.
> 
> GitHub maintains the website [choosealicense.com](https://choosealicense.com/) to help with such decisions. It has [a dedicated page about non-software licenses](https://choosealicense.com/non-software/), which appears to recommend `CC0-1.0`, `CC-BY-4.0`, and `CC-BY-SA-4.0` for datasets. I've definitely seen datasets for various applications being released under Creative Commons licenses, but whether or not they are an appropriate choice for speech models I cannot say with any certainty.

## 2021-03-10 05:04: comment

daanzu/kaldi-active-grammar#47 The Intel MKL is not Free Software ([on GitHub](https://github.com/daanzu/kaldi-active-grammar/issues/47#issuecomment-794887008))

> Sounds great indeed!
> 
> Somewhat related, could you please clarify the license for the models? The README states that "this project" is licensed under the AGPL, but the model files are only provided as release artifacts, so it is not obvious that they are covered by the same license. Also, the AGPL is a rather ill-fitting license for data files, since most of its terms deal with "source code" and it's not clear what that means when applied to a language model.

## 2021-03-01 06:04: comment

daanzu/kaldi-active-grammar#47 The Intel MKL is not Free Software ([on GitHub](https://github.com/daanzu/kaldi-active-grammar/issues/47#issuecomment-787670579))

> The MKL has a significant performance benefit *on Intel CPUs.* On AMD processors, its performance is terrible, and far worse than OpenBLAS. This has been a known issue for years and is apparently intentional. When a workaround was discovered to force MKL to use fast code paths on AMD as well, [Intel promptly updated the MKL to disable that workaround](https://simon-martin.net/2020/03/01/boosting-intel-mkl-on-amd-ryzen-processors/comment-page-1/#comment-217), and as of today there is once again no publicly known method to get reasonable performance on AMD CPUs using MKL.
> 
> So with MKL, you get good performance on Intel, and terrible performance on AMD. With OpenBLAS, you get acceptable performance on both. This alone might be reason enough to switch, especially considering how much more popular AMD has become recently.
> 
> But performance really isn't the main concern here. There is plenty of nonfree ASR software available that wipes the floor with Kaldi when it comes to speed and accuracy. The primary attraction with a package like this will always be the free software aspect, so depending on nonfree software is a huge problem regardless of any benefits it may bring.

## 2021-02-26 06:37: issue

daanzu/kaldi-active-grammar#47 The Intel MKL is not Free Software ([on GitHub](https://github.com/daanzu/kaldi-active-grammar/issues/47))

> Hey there, I was really excited to finally see a high-quality Kaldi distribution that can be `pip install`ed. Unfortunately, the Intel Math Kernel Library required to build KaldiAG is **not Free Software:**
> 
> * Its license, the "Intel Simplified Software License", [is not OSI approved](https://opensource.org/licenses/alphabetical)
> * The Apache Software Foundation has [outright rejected](https://issues.apache.org/jira/browse/LEGAL-514) the ISSL "because it is not an open source license"
> * The Kaldi documentation [itself states](https://kaldi-asr.org/doc/matrixwrap.html) that the MKL "is still a closed-source commercial product"
> 
> Therefore, building KaldiAG currently requires nonfree software, and it is questionable whether the binary wheels can even be distributed under the AGPL, as claimed on PyPI.
> 
> It would be great if it was possible to build Free Software using KaldiAG. I therefore recommend switching the build process to link against OpenBLAS instead of the MKL by default, especially for the wheels so they can be used in Free Software.
> 
> *Disclaimer:* I am not a lawyer and this is not legal advice.

## 2021-01-19 06:43: comment

matrix-org/matrix-spec-proposals#2959 Basic machinery for the new spec platform ([on GitHub](https://github.com/matrix-org/matrix-spec-proposals/pull/2959#issuecomment-762636762))

> I've been using the new platform as my only way to consult the spec pretty much ever since it was first published, and it is such a colossal improvement that I can't even list all the ways in which it is better than the old page. I also really welcome the move to Markdown. RST is pretty much dead outside of the Python world, and even PyPI supports Markdown now so it will likely die there as well eventually.
> 
> Some things I've noticed:
> 
> * There is a really weird bug where mathematical notation has every second character displayed in bold. For an example, see Client-Server section 12.11.2.2, step 8 in the verification process ("p**r**i**v**a**t**e").
> 
> * Section numbers add a lot of visual clutter to the TOC sidebar ("12.14.1.3.2 Conditions"; the section number is longer than the section title). I would recommend to de-emphasize the numbers somehow, for example by using a lighter text color for them, to make the TOC easier to scan.
> 
> * Section numbers in the text cannot be selected and copied. This is undesirable in some situations, such as wanting to reference a particular section by copying its section number from the section title.
> 
> * Block widths are all over the place. Text blocks have one standard width, code blocks are wider, tables are sometimes wider, sometimes narrower than text, and so on. See section 12.11.1.6 for an example, where the two parameter tables (`EncryptedFile` and `JWK`) have different widths even though they are adjacent to each other. This sticks out like a sore thumb when scrolling through the document.
> 
> * In some places, de-emphasized quotation blocks are used where they shouldn't be (e.g. 12.11.2.2.3).
> 
> * The light blue background highlight of the active link in the TOC should have a left padding so it doesn't look so tight when e.g. "Matrix Specification" is active. I'm bikeshedding now, so I'll stop at this point.

## 2020-12-04 07:08: comment

matrix-org/matrix-spec-proposals#2888 Fix spelling and grammar issues ([on GitHub](https://github.com/matrix-org/matrix-spec-proposals/pull/2888#issuecomment-738610137))

> Do trivial changes like this require a news fragment? I've read CONTRIBUTING.rst but the answer is still not clear to me.

## 2020-12-04 06:58: pull request

matrix-org/matrix-spec-proposals#2888 Fix spelling and grammar issues ([on GitHub](https://github.com/matrix-org/matrix-spec-proposals/pull/2888))

> This PR fixes a bunch of spelling and grammar issues that I found with [LanguageTool](https://languagetool.org) using a semi-automated process that I will describe in detail below.
> 
> I have focused on issues that are obvious *mistakes,* rather than just poor style or against some convention. As such, this PR does **not** attempt to correct:
> 
> * British/American spelling inconsistencies, of which there are many.
> * Violations of Oxford `ise`/`ize` word ending conventions.
> * Missing commas, particularly in conjunctive clauses.
> * Improper punctuation, such as hyphens being used in place of em-dashes.
> 
> The workflow described below finds hundreds of these issues, which may or may not be worth resolving as well. Note that I have thus far only looked at documents from the `specification` root directory, the `appendices` subdirectory, and the file `modules/end_to_end_encryption.rst`, as I unfortunately don't have more time to work on this for now.
> 
> ---
> 
> ### Workflow
> 
> Spell- and grammar-checking technical documents is challenging because symbols and jargon invariably generate an overwhelming number of false positives. The following setup works quite well for the Spec:
> 
> 1. Install Pandoc and Java.
> 2. Download and unpack the standalone "Desktop" version of LanguageTool [from here](https://dev.languagetool.org/http-server).
> 3. Add [this custom Matrix.org Jargon Dictionary](https://gist.github.com/p-e-w/df3c4b2bb0f0aad242d1d014bb647463) to LanguageTool's bundled Hunspell version. The easiest way to accomplish this is by replacing the contents of `org/languagetool/resource/en/hunspell/ignore.txt` with the contents of that Gist. This dramatically reduces the number of false positives.
> 4. For each Spec document, run `pandoc -t plain PATH/TO/SPEC/DOCUMENT.rst | java -jar languagetool-commandline.jar -l en-GB -d 'WHITESPACE_RULE,DASH_RULE,EN_QUOTES,MULTIPLICATION_SIGN,WORD_CONTAINS_UNDERSCORE,ENGLISH_WORD_REPEAT_BEGINNING_RULE,COMMA_PARENTHESIS_WHITESPACE,SENTENCE_WHITESPACE,UPPERCASE_SENTENCE_START,PLUS_MINUS,ARROWS,OXFORD_SPELLING_ISE_VERBS,OXFORD_SPELLING_NOUNS,OXFORD_SPELLING_ADJECTIVES,LICENCE_LICENSE_NOUN_SINGULAR,AN_INVITE,UNLIKELY_OPENING_PUNCTUATION,EN_UNPAIRED_BRACKETS,ANYMORE'`.
> 
> The raised issues are of fairly high quality, with roughly 30-40% of them being actual problems that warrant fixing.
> 
> ---
> 
> Signed-off-by: Philipp Emanuel Weidmann <pew@worldwidemann.com>

## 2020-06-13 03:51: comment

micro-editor/micro#1722 [Performance] Make determining rune width faster ([on GitHub](https://github.com/micro-editor/micro/pull/1722#issuecomment-643563489))

> Logic bug fixed. All upstream tests pass now. Ready for review.

## 2020-06-12 07:23: pull request

micro-editor/micro#1722 [Performance] Make determining rune width faster ([on GitHub](https://github.com/micro-editor/micro/pull/1722))

> Similar to #1719, rune width lookups also make up a significant share of Micro's CPU consumption. The go-runewidth package allows for a fast path optimization in the same vein as the previous PR, and this PR switches to my fork of go-runewidth that implements this optimization. I intend to upstream this change, assuming the maintainer is interested.
> 
> This provides another substantial speedup for buffer operations:
> 
> ```
> name                           old time/op  new time/op  delta
> CreateAndClose10Lines-4        48.7µs ±31%  50.7µs ±21%     ~     (p=1.000 n=3+3)
> CreateAndClose100Lines-4        120µs ± 1%   129µs ±12%   +7.52%  (p=0.100 n=3+3)
> CreateAndClose1000Lines-4       877µs ± 2%   892µs ± 1%     ~     (p=0.400 n=3+3)
> CreateAndClose10000Lines-4     9.04ms ± 3%  9.09ms ± 0%     ~     (p=0.700 n=3+3)
> CreateAndClose100000Lines-4    79.8ms ± 1%  83.4ms ± 0%   +4.52%  (p=0.100 n=3+3)
> CreateAndClose1000000Lines-4    853ms ± 6%   830ms ± 0%     ~     (p=0.700 n=3+3)
> Read10Lines-4                  1.93µs ± 3%  1.93µs ± 2%     ~     (p=1.000 n=3+3)
> Read100Lines-4                 12.5µs ± 3%  12.6µs ± 1%     ~     (p=0.700 n=3+3)
> Read1000Lines-4                 125µs ±10%   122µs ± 1%     ~     (p=0.700 n=3+3)
> Read10000Lines-4               1.45ms ± 9%  1.37ms ± 0%     ~     (p=0.200 n=3+3)
> Read100000Lines-4              14.4ms ± 1%  14.4ms ± 1%     ~     (p=1.000 n=3+3)
> Read1000000Lines-4              133ms ± 7%   129ms ± 2%     ~     (p=0.700 n=3+3)
> Edit10Lines1Cursor-4            159µs ± 1%   148µs ± 0%   -7.22%  (p=0.100 n=3+3)
> Edit100Lines1Cursor-4          80.4µs ± 1%  71.4µs ± 1%  -11.25%  (p=0.100 n=3+3)
> Edit100Lines10Cursors-4        5.06ms ± 1%  4.15ms ± 1%  -18.02%  (p=0.100 n=3+3)
> Edit1000Lines1Cursor-4         44.1µs ± 1%  41.7µs ± 1%   -5.28%  (p=0.100 n=3+3)
> Edit1000Lines10Cursors-4       4.13ms ± 1%  3.48ms ± 0%  -15.89%  (p=0.100 n=3+3)
> Edit1000Lines100Cursors-4       275ms ± 5%   217ms ± 0%  -21.23%  (p=0.100 n=3+3)
> Edit10000Lines1Cursor-4         181µs ± 2%   169µs ± 0%   -6.74%  (p=0.100 n=3+3)
> Edit10000Lines10Cursors-4      4.40ms ± 1%  3.74ms ± 0%  -14.99%  (p=0.100 n=3+3)
> Edit10000Lines100Cursors-4      305ms ± 3%   246ms ± 0%  -19.56%  (p=0.100 n=3+3)
> Edit10000Lines1000Cursors-4     26.5s ± 3%   20.7s ± 0%  -21.90%  (p=0.100 n=3+3)
> Edit100000Lines1Cursor-4       1.99ms ± 2%  1.96ms ± 0%     ~     (p=0.200 n=3+3)
> Edit100000Lines10Cursors-4     37.4ms ± 1%  36.2ms ± 0%   -3.15%  (p=0.100 n=3+3)
> Edit100000Lines100Cursors-4     660ms ± 7%   578ms ± 0%  -12.50%  (p=0.100 n=3+3)
> Edit100000Lines1000Cursors-4    29.8s ± 5%   23.9s ± 0%  -19.59%  (p=0.100 n=3+3)
> Edit1000000Lines1Cursor-4       394µs ± 1%   391µs ± 1%     ~     (p=0.400 n=3+3)
> Edit1000000Lines10Cursors-4     357ms ± 8%   342ms ± 0%     ~     (p=0.200 n=3+3)
> Edit1000000Lines100Cursors-4    4.01s ± 1%   3.88s ± 0%   -3.29%  (p=0.100 n=3+3)
> Edit1000000Lines1000Cursors-4   69.2s ± 2%   60.8s ± 0%  -12.22%  (p=0.100 n=3+3)
> ```

## 2020-01-08 05:43: comment

dtolnay/semver#198 This crate considers 0.2.4 to be SemVer compatible with 0.2.3, but it isn't ([on GitHub](https://github.com/dtolnay/semver/issues/198#issuecomment-571900018))

> > While the spec does say this, this is not how the semantics of ^ are determined.
> 
> Huh? The README states that "Caret requirements allow SemVer compatible updates to a specified version". Currently, that is simply false, since 0.2.4 is not SemVer compatible with 0.2.3 according to SemVer 2.0.0.
> 
> I honestly see a huge problem here. Everyone is telling everyone else to use Semantic Versioning everywhere. Breaking compatibility between 0.2.3 and 0.2.4 is perfectly fine in Semantic Versioning, yet releasing a crate which does this breaks the world.

## 2020-01-08 04:01: issue

dtolnay/semver#198 This crate considers 0.2.4 to be SemVer compatible with 0.2.3, but it isn't ([on GitHub](https://github.com/dtolnay/semver/issues/198))

> As stated in its README, this crate interprets `^0.2.3` to mean `>=0.2.3 <0.3.0`. In other words, it assumes that patch releases have a compatible public API even if the major version is 0. For example, it assumes that version 0.2.4 is compatible with version 0.2.3.
> 
> Unfortunately, the SemVer specification says no such thing. In fact, [it says the exact opposite](https://semver.org/spec/v2.0.0.html#spec-item-4) (emphasis mine):
> 
> > 4. Major version zero (0.y.z) is for initial development. **Anything MAY change at any time.** The public API SHOULD NOT be considered stable.
> >
> > 5. Version 1.0.0 defines the public API. The way in which the version number is incremented **after this release** is dependent on this public API and how it changes.
> >
> > 6. Patch version Z (x.y.Z | **x > 0**) MUST be incremented if [...]
> >
> > 7. Minor version Y (x.Y.z | **x > 0**) MUST be incremented if [...]
> >
> > 8. Major version X (X.y.z | **X > 0**) MUST be incremented if [...]
> 
> The spec is crystal clear: Anything goes while the major version is zero. Prior to 1.0.0, SemVer provides no compatibility guarantees whatsoever, *even for patch releases.* Obviously, this is not how most crates do versioning in reality, and breaking the world between 0.2.3 and 0.2.4 would be considered bad practice by most people. But the fact is that SemVer absolutely allows for this to happen, so this crate should not consider any pre-1.0.0 version to be compatible with any other.
> 
> This is not just a theoretical concern. I just got bitten by a crate that changed its API in a pre-1.0.0 patch release. I was ready to file an issue with that crate but decided to check what SemVer actually says one more time just to be sure. Turns out that the maintainer is perfectly within the rules of SemVer (perhaps not in spirit, but certainly in letter), and it is Cargo that's at fault for performing an unsafe version bump – and, by extension, this crate.

## 2018-12-09 12:51: comment

valpackett/systemstat#43 Consider switching from Unlicense to MIT to allow code reuse from other crates ([on GitHub](https://github.com/valpackett/systemstat/issues/43#issuecomment-445535248))

> > Is it true that we can't reuse that code? MIT licensed code requires reproduction of its copyright notice — we can do that while keeping the Unlicense for the original code. I guess that would mean it's dual licensed between different parts. That's fine I think??
> 
> IANAL, but the point is that systemstat's current license (Unlicense) states that there are *no conditions whatsoever* when distributing the code. The moment even a single line of MIT-licensed code is included in systemstat, this is no longer true. "Dual-licensed" usually means the user can pick, at their option, either of two licenses. That would not be the case here. So either you would need a detailed description explaining precisely which code parts are available under the Unlicense and which are not, or just call it a day and switch to MIT, at which point things become simple.
> 
> Note that [according to Wikipedia](https://en.wikipedia.org/wiki/Unlicense#Reception), *"The Unlicense has been criticized, for instance by the OSI, for being possibly inconsistent and non-standard, and for making it difficult for some projects to accept Unlicensed code as third-party contributions; leaving too much room for interpretation; and possibly being incoherent in some legal systems."*

## 2018-12-08 08:39: issue

valpackett/systemstat#43 Consider switching from Unlicense to MIT to allow code reuse from other crates ([on GitHub](https://github.com/valpackett/systemstat/issues/43))

> It is generous that you have decided to dedicate systemstat to the public domain, but unfortunately, there is a flip side to this also: Even permissively licensed code, which constitutes the vast majority of all crates available today, cannot be reused in systemstat.
> 
> This prevents code from the MIT-licensed [sysinfo](https://github.com/GuillaumeGomez/sysinfo) crate from being used to improve systemstat. Most notably, sysinfo has full macOS support while systemstat has basically none at this point, and Windows support seems to be a lot better as well. I have studied both crates and prefer systemstat's design overall, but of course there are a few things that sysinfo does better and that could be shared.
> 
> My request is therefore that you consider changing this repository's license to one that allows inclusion of MIT-licensed code. I realize that since there are currently no license restrictions at all, I could do this myself in a fork, but I would prefer not to have to fork just for that. Also, I use neither macOS nor Windows myself, so I can't make the relevant changes anyway.
> 
> /ref https://github.com/p-e-w/hegemon/issues/3

## 2015-10-22 19:33: comment

isaacs/github#9 Add explicit `+1` feature for issues that isn't a comment ([on GitHub](https://github.com/isaacs/github/issues/9#issuecomment-150331398))

> One can feel either way about the feature suggestion at hand, but what this thread clearly shows is that the global open source community has made GitHub too big for their own good.
> 
> It's not that they refuse to implement issue voting (though 300 upvotes and two downvotes on this thread should make any company quadruple check their reasons for not doing so). It's the fact that after 2 years and hundreds of posts, _not a single GitHub employee_ has deigned to comment on this massive community thread, they just keep saying "email us with your suggestions" and then answer with "we are aware of the request, but it's not currently on our roadmap". The distance from the community is palpable.
> 
> A trip back in time (blog archives) shows that 6 years ago, GitHub pushed massive improvements to the web application on at least a monthly basis. In the past 3 years, very little has changed, except of course that GH is now used by what feels like 95% of all open source projects. And the monoculture is starting to show its effects. Real alternatives are desperately needed to keep competition going and avoid the stalling of innovation we are seeing today.
> 
> I love GitHub with all my :heart: (Atom yay!) and I sincerely hope they will be able to avoid the curse of success that turned GMail from crazy awesome into I-wish-there-was-something-better-but-there-actually-is-nothing-else-at-all-anymore. GitHub has given much to open source (and received much in return). It would be great to see that story continue with steady progress instead of a slow decline. Listening to the community is "step zero" on that path.
> 
> Oh yeah, and before I forget: +1 :+1: !

## 2015-06-05 19:07: comment

atom/atom#6867 Atom packages that require an upgrade to 1.0 API ([on GitHub](https://github.com/atom/atom/issues/6867#issuecomment-109401343))

> 18 (language-javascript-semantic) has been updated :rocket:

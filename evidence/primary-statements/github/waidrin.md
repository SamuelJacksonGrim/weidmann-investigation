# waidrin: his posts

124 posts by Weidmann, newest first. [All repositories](README.md)

## 2025-09-06 11:26: comment

on #34 Add context management and compression ([on GitHub](https://github.com/p-e-w/waidrin/pull/34#issuecomment-3261907488))

> Merged! I appreciate your patience in seeing this through.

## 2025-08-28 04:58: comment

on #34 Add context management and compression ([on GitHub](https://github.com/p-e-w/waidrin/pull/34#issuecomment-3231888806))

> I've looked into some more docs, and it appears that regrettably, automatic context length determination for an abstract "OpenAI compatible" backend just isn't going to happen. I desperately wanted Waidrin to not require the user to provide that parameter, which many users will have no understanding of, but that doesn't seem to be possible in the current ecosystem.
> 
> I therefore decided to bite the bullet and add a context length field to the configuration screen, which I just pushed. The state object now contains `contextLength` and `inputLength` fields. Only `contextLength` is set by the user; `inputLength` is calculated from it with a simple heuristic that takes GPT-5 constraints into account.
> 
> You can therefore remove `getContextLength`, as well as the `tokenBudget` parameters everywhere. `state.inputLength` is the token budget, and can be directly obtained from the global state object wherever needed, eliminating the requirement to pass it around.
> 
> Your implementation of `getContextLength` might find future use in custom backend plugins, such as a dedicated OpenRouter backend (see #28), where we know that the specific backend supports that interface.

## 2025-08-28 02:13: comment

on #34 Add context management and compression ([on GitHub](https://github.com/p-e-w/waidrin/pull/34#issuecomment-3231260329))

> The [llama.cpp docs](https://github.com/ggml-org/llama.cpp/tree/master/tools/server#get-v1models-openai-compatible-model-info-api) claim OpenAI compatibility, which unfortunately seems to include not providing the context length over the API, even though that information is easily available to the engine.
> 
> This is just an absolute shitshow. It's a terrible user experience to have to provide the context length manually, but there doesn't seem to be any choice.

## 2025-08-28 02:08: comment

on #34 Add context management and compression ([on GitHub](https://github.com/p-e-w/waidrin/pull/34#issuecomment-3231213773))

> The implementation of `getContextLength` fails with the llama.cpp server. It throws the error "Model not found". I don't know what the best solution is here, but llama.cpp is the core local engine I intend to support, so unfortunately, this cannot be merged without a fix.

## 2025-08-27 09:55: comment

on #34 Add context management and compression ([on GitHub](https://github.com/p-e-w/waidrin/pull/34#issuecomment-3227554725))

> Thanks! I'm now doing intensive testing, and then this is going in.

## 2025-08-27 06:50: comment

on #37 Recognise (if only to strip/ignore) <think> tags ([on GitHub](https://github.com/p-e-w/waidrin/issues/37#issuecomment-3226980156))

> Yes, that makes sense.

## 2025-08-25 06:46: comment

on #34 Add context management and compression ([on GitHub](https://github.com/p-e-w/waidrin/pull/34#issuecomment-3219038805))

> Ok, good. I think we now have something mergeable. I'm going to make a few architectural adjustments soon, but those are easier to just do than explain, so I'll just take care of them myself.
> 
> Please run `npx @biomejs/biome check --write` to fix the CI errors.

## 2025-08-25 06:35: comment

on #36 Add Docker support for containerized deployment ([on GitHub](https://github.com/p-e-w/waidrin/pull/36#issuecomment-3219013270))

> You can submit using tools, I have no problem with that. You just need to know what you are doing. What I don't want is someone typing "create a pull request that adds Docker support to Waidrin" into an assistant and clicking the button, without understanding what has actually been submitted, and being able to follow up on it.

## 2025-08-25 05:19: comment

on #35 Error [ "too_small", "minimum": 1, ([on GitHub](https://github.com/p-e-w/waidrin/issues/35#issuecomment-3218867262))

> Duplicate of #27.

## 2025-08-25 05:07: comment

on #36 Add Docker support for containerized deployment ([on GitHub](https://github.com/p-e-w/waidrin/pull/36#issuecomment-3218847932))

> > Generated with Claude Code
> 
> Hi there! I don't accept pull requests from LLMs, but I do accept pull requests from humans using LLMs as tools. I'm trying to figure out which of these this PR is.
> 
> How have you tested this (full usage or just build)? Do plugins still work with an external directory? Can the Docker-related files be moved to a subdirectory to avoid polluting the project root? Can the duplication between `.dockerignore` and `.gitignore` be eliminated? What is the purpose of having dev mode in Docker, when you can't edit the files inside the container? Can the port be changed without modifying `docker-compose.yml`?

## 2025-08-19 03:23: review (commented)

on #34 Add context management and compression ([on GitHub](https://github.com/p-e-w/waidrin/pull/34#pullrequestreview-3130493021))

> I just can't wrap my head around what's going on here. What are the three types of "context unit" for? My understanding of the correct algorithm is this:
> 
> 1. Break the entire context into scenes (everything that happens in one location). Each scene has a text (introduction + all of its narration), and a summary (which was obtained on location change).
> 2. For each scene, keep either the text, or the summary, or nothing.
> 
> So what are the different types doing? Isn't there only one type?

## 2025-08-19 03:22: review comment

on #34 Add context management and compression, file lib/prompts.ts ([on GitHub](https://github.com/p-e-w/waidrin/pull/34#discussion_r2283964269))

> What is a "timer" here?

## 2025-08-19 03:07: review comment

on #34 Add context management and compression, file lib/prompts.ts ([on GitHub](https://github.com/p-e-w/waidrin/pull/34#discussion_r2283950692))

> This introduction is still duplicated from above.

## 2025-08-19 03:04: review comment

on #34 Add context management and compression, file lib/context.ts ([on GitHub](https://github.com/p-e-w/waidrin/pull/34#discussion_r2283946013))

> What is the purpose of having narration events as a context unit? The only units that matter are location scenes, since we either keep them in their entirety, or replace them with summaries.

## 2025-08-19 02:59: review comment

on #34 Add context management and compression, file lib/context.ts ([on GitHub](https://github.com/p-e-w/waidrin/pull/34#discussion_r2283932523))

> Why do we need this? Isn't the summary in `LocationChangeContextUnit`?

## 2025-08-19 02:49: review comment

on #34 Add context management and compression, file lib/backend.ts ([on GitHub](https://github.com/p-e-w/waidrin/pull/34#discussion_r2283922489))

> You're already calling `getSettings` above, just use `settings` here.

## 2025-08-11 07:43: review (changes_requested)

on #34 Add context management and compression ([on GitHub](https://github.com/p-e-w/waidrin/pull/34#pullrequestreview-3104187592))

> I looked a bit deeper into the code today, and I must admit I fear the complexity of this system. This isn't necessarily a critique of your approach; it's the problem itself that is extremely complex. Add to that the fact that we're working with imperfect information (token counts) and that prompt building is tricky, and we're dealing with something that I foresee will be very difficult to test and reason about.
> 
> After thinking about this some more, I believe we should limit ourselves to compressing scenes (all events in one location) rather than scenes + narration events. The two-level approach is responsible for much of the complexity, even though event-level compression provides only a modest degree of compaction.
> 
> In practice, I expect that most players will be using a context length between 32k and 128k. If we assume that a typical scene is 5k-10k tokens, but compresses to 3-5 paragraphs (about 500 tokens), we can always keep at least 2-3 complete scenes in the context, while having space for dozens more in compressed form. That's equivalent to multiple novels worth of narrative before we ever have to remove scenes, and we can always bring them back contextually depending e.g. on the characters involved.
> 
> The algorithm could be similar to your current approach:
> 
> 1. Put everything into the context. If it fits, that's the context used.
> 2. Replace scenes before the current one with their summaries, starting with the oldest one, until the result fits the context.
> 3. If that isn't enough, remove scene summaries, starting with the oldest one, until the result fits the context.
> 4. If that still isn't enough (i.e. the current scene doesn't fit the context even by itself), throw an error. We need to see this happen in practice to be able to decide what to do about it.
> 
> Another important benefit of this approach is that summarization only needs to be done on location change, when there's a bunch of other processing happening anyway. This is a much smoother experience for the player than having to wait for summarization to complete after each narration event, when they're itching to do something.
> 
> Please tell me what you think. This is indeed a very difficult problem to solve.

## 2025-08-11 07:34: review comment

on #34 Add context management and compression, file lib/engine.ts ([on GitHub](https://github.com/p-e-w/waidrin/pull/34#discussion_r2265908435))

> What about the other 50%?

## 2025-08-11 07:08: review comment

on #34 Add context management and compression, file lib/prompts.ts ([on GitHub](https://github.com/p-e-w/waidrin/pull/34#discussion_r2265862444))

> This is duplicated or near-duplicated from `convertLocationChangeEventToText`. We need to DRY this up, or the complexity will explode.

## 2025-08-11 07:06: review comment

on #34 Add context management and compression, file lib/prompts.ts ([on GitHub](https://github.com/p-e-w/waidrin/pull/34#discussion_r2265858484))

> This part is a duplicate of above. We don't want duplicate strings anywhere.

## 2025-08-11 07:03: review comment

on #34 Add context management and compression, file lib/prompts.ts ([on GitHub](https://github.com/p-e-w/waidrin/pull/34#discussion_r2265853509))

> On second thought, I'm not sure the above calculations even make sense. Our estimate is so rough that 10% deviation is nothing. Even for just 16k context, that's already 1600 tokens. But the prompt and preamble are much less than that. Thus the correction term is dwarfed by the error term of the later approximation, making it meaningless.

## 2025-08-11 06:57: review comment

on #34 Add context management and compression, file lib/prompts.ts ([on GitHub](https://github.com/p-e-w/waidrin/pull/34#discussion_r2265844268))

> This is not precise because you're adding additional tokens below (the newlines between the prompt components), but since we're only estimating the token count anyway simplicity wins here.

## 2025-08-11 06:34: review comment

on #34 Add context management and compression, file lib/context.ts ([on GitHub](https://github.com/p-e-w/waidrin/pull/34#discussion_r2265806716))

> Please add a license header to this file like the others have, with your own name (pseudonym is fine if you don't want to use your real name).

## 2025-08-11 06:29: review comment

on #34 Add context management and compression, file lib/backend.ts ([on GitHub](https://github.com/p-e-w/waidrin/pull/34#discussion_r2265800869))

> If the format doesn't match what we expect we throw an error and that's it.

## 2025-08-11 06:25: review comment

on #34 Add context management and compression, file lib/prompts.ts ([on GitHub](https://github.com/p-e-w/waidrin/pull/34#discussion_r2265795223))

> `makePrompt` keeps double newlines, but collapses single newlines. Basically how Markdown works. This means that your bulleted list will be inlined. You can see this by enabling `logPrompts` in the state debugger. I haven't used bullet points in my prompts because in my experience, the more formal your prompt is, the less natural the output sounds because the model leans heavily into its coding training.

## 2025-08-11 06:21: review comment

on #34 Add context management and compression, file lib/backend.ts ([on GitHub](https://github.com/p-e-w/waidrin/pull/34#discussion_r2265788377))

> Yes. We only code defensively to prevent security issues. Everywhere else we let reality be our guide.

## 2025-08-11 06:20: review comment

on #34 Add context management and compression, file lib/backend.ts ([on GitHub](https://github.com/p-e-w/waidrin/pull/34#discussion_r2265785929))

> As mentioned on Discord, I think the only way is something like this:
> 
> ```typescript
> if (apiUrl === "https://api.deepseek.com/v1/") {
>   // All DeepSeek models support at least this size.
>   return 65536;
> } else if (apiUrl === "...") {
>   return ...;
> } else if ...
> ```
> 
> At the beginning of `getContextLength`. It's ugly, but reality often is.

## 2025-08-10 11:15: comment

on #28 Openrouter plugin ([on GitHub](https://github.com/p-e-w/waidrin/pull/28#issuecomment-3172554854))

> @Piktrip 
> 
> Just checking, are you still interested in this?

## 2025-08-10 11:13: review (changes_requested)

on #34 Add context management and compression ([on GitHub](https://github.com/p-e-w/waidrin/pull/34#pullrequestreview-3103573997))

> Thanks for the PR! I'm a big fan of the overall code and comment quality :+1: 
> 
> Waidrin is a complex project and will only become more complex in the future; to keep things manageable, it's important to avoid unnecessary complexity wherever possible. For this reason, it's imperative that we build complexity *bottom up*, not top down. In other words, we should start with a simple solution, and add more complexity only when practical experience has shown that it is unavoidable for solving a specific problem.
> 
> Having multiple "compression strategies" is an interesting idea, but very hard to reason about. For now, please pare this PR down to the absolute minimum complexity required to make context management work at all. This is a major change, and even in its most basic form it will be difficult to verify its correctness.

## 2025-08-10 11:02: review comment

on #34 Add context management and compression, file lib/prompts.ts ([on GitHub](https://github.com/p-e-w/waidrin/pull/34#discussion_r2265231196))

> `makePrompt` erases newlines, so the model will not see this the way it looks here.

## 2025-08-10 11:00: review comment

on #34 Add context management and compression, file lib/schemas.ts ([on GitHub](https://github.com/p-e-w/waidrin/pull/34#discussion_r2265230564))

> Storing token counts makes no sense. If we stick with the simple approximation of dividing by some constant, storing the count is unnecessary as this is a trivial operation to execute whenever needed. And if we ever move to using an actual tokenizer, storing the value actually becomes a problem because it changes if the model/tokenizer changes.

## 2025-08-10 10:55: review comment

on #34 Add context management and compression, file lib/context.ts ([on GitHub](https://github.com/p-e-w/waidrin/pull/34#discussion_r2265228673))

> It might make sense to use 3 instead to have a safety margin for inefficient tokenizers.

## 2025-08-10 10:52: review comment

on #34 Add context management and compression, file lib/context.ts ([on GitHub](https://github.com/p-e-w/waidrin/pull/34#discussion_r2265227491))

> I like that you have thought this through so deeply, but this is *way* too complicated for the start. We need a simple algorithm that is obviously correct, and then we roll it out and see where the weaknesses are in practice, then iterate from there. Even just event summarization would be a great start.

## 2025-08-10 10:49: review comment

on #34 Add context management and compression, file lib/context.ts ([on GitHub](https://github.com/p-e-w/waidrin/pull/34#discussion_r2265226445))

> TypeScript enums are now widely considered an anti-pattern. Use literal unions like the state does. Also, use descriptive names, not "one" and "two".

## 2025-08-10 10:47: review comment

on #34 Add context management and compression, file lib/backend.ts ([on GitHub](https://github.com/p-e-w/waidrin/pull/34#discussion_r2265225872))

> There can be no limit. See above. Not being able to figure out the context length is not an option.

## 2025-08-10 10:47: review comment

on #34 Add context management and compression, file lib/backend.ts ([on GitHub](https://github.com/p-e-w/waidrin/pull/34#discussion_r2265225716))

> Nope. This creates problems rather than solving them. There is no safe default. Knowing the correct context length is required for Waidrin to operate correctly. Not being able to retrieve it constitutes a full system failure from which we cannot recover other than by retrying.

## 2025-08-10 10:45: review comment

on #34 Add context management and compression, file lib/backend.ts ([on GitHub](https://github.com/p-e-w/waidrin/pull/34#discussion_r2265225185))

> Unfortunately, caching this doesn't work. If the user switches the backend or model in the configuration, the context length becomes invalid. Even worse, the user might change the backend server to serve a different model, or the same model with a different context length, and Waidrin wouldn't know about it, so even adding invalidation logic for settings updates isn't sufficient.

## 2025-08-10 10:36: comment

on #29 OpenAI compatibility with gpt-4.1 ([on GitHub](https://github.com/p-e-w/waidrin/issues/29#issuecomment-3172534395))

> > It would be straightforward to get a free API key at aistudio.google.com in order to reproduce the issue.
> 
> That requires providing a phone number where I live, and handing out my personal information just to reproduce a GitHub issue is a non-starter for me.
> 
> Waidrin is a Free Software project. I have little interest in cloud services and support isn't going to happen unless there is sufficient interest from the community to at least copy and paste whatever error message pops up.

## 2025-08-10 10:30: comment

on #16 Feature Request: OpenRouter Support ([on GitHub](https://github.com/p-e-w/waidrin/issues/16#issuecomment-3172531217))

> > Sorry to bug you, but does this have support with ChutesAPI?
> 
> No idea, please test it! That's precisely what we need the community for. If you encounter problems, please file an issue with the details. You can also join the Waidrin Discord (https://discord.gg/WwGWyk2tXR) to communicate faster as I'm not always online here.

## 2025-08-10 10:19: comment

on #33 Feature Request: Option to stop the narration at a specific point. ([on GitHub](https://github.com/p-e-w/waidrin/issues/33#issuecomment-3172526146))

> That's not possible, sorry.
> 
> Waidrin maintains a stateful world model. It's not just a chat frontend. Updates are atomic and "just stopping" in the middle of them would corrupt the state, which is why each update is rolled back completely when the user cancels. There are things happening inside the engine that are not visible to the user, and they cannot be interrupted mid-way.

## 2025-08-10 10:15: comment

on #32 AI often ignores custom choices ([on GitHub](https://github.com/p-e-w/waidrin/issues/32#issuecomment-3172524451))

> > I am using the model Nous-Hermes-13B.Q6_K
> 
> That's an ancient, very small model that has no chance of following Waidrin's complex instructions correctly. Mistral Small 24B is the smallest model that I can recommend, though some people have had success with NeMo as well.
> 
> The trope toggles are dummies currently. Scenario controls are not implemented in the engine yet.

## 2025-08-04 06:09: comment

on #29 OpenAI compatibility with gpt-4.1 ([on GitHub](https://github.com/p-e-w/waidrin/issues/29#issuecomment-3149249113))

> @sheikheddy 
> 
> Which error(s) are you getting with those models?

## 2025-08-04 06:08: comment

on #27 Empty model responses cause validation errors ([on GitHub](https://github.com/p-e-w/waidrin/issues/27#issuecomment-3149245299))

> Ok. From the information you provided, it appears that the LLM doesn't generate *any* content (empty response) despite being instructed to do so. This is basically the model's fault for completely ignoring instructions, but Waidrin should handle this more gracefully in the UI.

## 2025-08-04 06:01: comment

on #30 Would be nice to work on the other Themes for the story! + custom characters that you want to interact with yourself in the future ([on GitHub](https://github.com/p-e-w/waidrin/issues/30#issuecomment-3149230372))

> I have thought about this quite a bit in the past days, and frankly, I don't see how player-provided characters can possibly work.
> 
> Imagine you run a standard high fantasy scenario with wizards and elves. Then the player uploads a character chard that is a detective from a 1950s noir story set in LA. What is Waidrin supposed to do in that case? Obviously, this is an extreme example, but there are many levels of inconsistencies that are possible if the player can suddenly drop random content that may conflict with Waidrin's internal world model.
> 
> The bottom line is that there needs to be **one** entity in control of the story. It's either the player, or the engine. The engine has already made decisions that are invisible to the player and stored in its state. Letting the player interfere with the story arbitrarily based on the information that's displayed in the UI cannot work.
> 
> I believe that player-provided content is ultimately incompatible with engine-generated content in a single system, or that at minimum, it would create an endless long tail of problems where things happen in the story that are obviously wrong. Therefore, I have no plans to work on such a feature, at least not until there is a *concrete* proposal for how this could be implemented without causing problems. "Have a form for users to upload character cards" is not sufficient.

## 2025-07-29 11:29: comment

on #30 Would be nice to work on the other Themes for the story! + custom characters that you want to interact with yourself in the future ([on GitHub](https://github.com/p-e-w/waidrin/issues/30#issuecomment-3132034843))

> I don't get it. If you want to decide which characters appear, and what they do, what do you need Waidrin for? Waidrin is built around the idea that it does this for the player, so the player doesn't have to write their own story before experiencing it.
> 
> Doesn't the traditional approach to RP with SillyTavern and character cards do exactly what you want already? Waidrin is not trying to replicate this approach.
> 
> Note also that there can't be any "chapters" in Waidrin, as the player's actions determine what happens next. Having chapters presupposes a pre-written storyline, which, as I mentioned, is not what Waidrin is about.

## 2025-07-29 11:23: comment

on #27 Empty model responses cause validation errors ([on GitHub](https://github.com/p-e-w/waidrin/issues/27#issuecomment-3132013080))

> Thanks for the update. Please enable `logParams` and `logResponses` (using the state debugger, top right corner). Then reproduce the error, open your browser console, and paste its last few messages into a Gist. Then go to the storage view in your browser dev tools, go to "Local Storage", and copy and paste the entire contents of the `state` key into another Gist.
> 
> Note that this will expose your game history and connection parameters (including the API key, if any), so you should only do it with a throwaway session initiated for the purpose of debugging, and manually purge the output of any identifying information before pasting it.

## 2025-07-28 05:24: comment

on #29 OpenAI compatibility with gpt-4.1 ([on GitHub](https://github.com/p-e-w/waidrin/issues/29#issuecomment-3125561058))

> Thank you for filing this issue, this is very valuable information. I hadn't tested Waidrin with the OpenAI API myself yet, and didn't know how deep the incompatibility would run.
> 
> These are relatively easy to work around, with the huge exception of the JSON schema issue. That one is a nasty surprise. It makes no sense to me why they wouldn't support non-object schemas, and fixing this without ugly special-case code might negatively impact the generation quality for backends that do, because the more wrapping layers you add, the more robotic responses tend to be.

## 2025-07-28 05:12: comment

on #28 Openrouter plugin ([on GitHub](https://github.com/p-e-w/waidrin/pull/28#issuecomment-3125516648))

> I have pushed 3 improvements that I hope should provide most of the missing puzzle pieces for this plugin:
> 
> 1. `DefaultBackend` is now exported and can be conveniently customized by overriding utility methods. To get complete control over connection parameters, `OpenRouterBackend` only needs to subclass `DefaultBackend` and override `getSettings`. It does not need to re-implement any of the actual generation logic.
> 2. Plugin and backend instances are now automatically removed from the state object before it is persisted. Therefore, you no longer need to worry about whether your plugin is serializable.
> 3. You can now use `context.saveSettings(settings)` from your plugin's UI code to save your custom settings back to the global state. Those settings *will* be persisted by the application, and automatically provided to your plugin's `init` method when the plugin is loaded.

## 2025-07-26 12:39: comment

on #26 Old error returns. :/ ([on GitHub](https://github.com/p-e-w/waidrin/issues/26#issuecomment-3121757041))

> > I don't see (from ignorance i'm sure) how the theme of the text would be so complicated mechanically.
> 
> The whole point of Waidrin is that it uses *structured* information, not just plain text. It has specialized object schemas that contain fields like character races (currently "human/elf/dwarf"), location types ("tavern/market/road") etc. These are used to drive frontend features like flavor images, which are highly genre-specific. The UI itself is also currently designed to evoke a fantasy atmosphere, and I would want it to look very different for a sci-fi setup.

## 2025-07-26 12:14: comment

on #28 Openrouter plugin ([on GitHub](https://github.com/p-e-w/waidrin/pull/28#issuecomment-3121728613))

> The implementation has always been universally OpenAI-compatible. That's the point of using the official OpenAI client library. All I did yesterday was add two text inputs to allow the user to provide an API key and a model ID. The logic is completely unchanged. It may already work with OpenRouter, though I did not test this.
> 
> The purpose of the plugin isn't to re-implement the request logic (unless of course the backend is not OpenAI-compatible), it's to make it as easy as possible for the user to use the specific provider. In the case of OpenRouter, this could mean:
> 
> * A searchable list of available models, prefiltered to show only models that support schema constraints.
> * OAuth authentication so the user doesn't have to manually create and copy API keys.
> * Showing account balance and other relevant information.

## 2025-07-25 14:48: comment

on #26 Old error returns. :/ ([on GitHub](https://github.com/p-e-w/waidrin/issues/26#issuecomment-3118272311))

> I can't reproduce it either. It's difficult to understand what is going on here.
> 
> Regarding non-fantasy scenarios, I need to be completely frank: I don't see those coming for the next 2 months or so. Generalizing over scenario types will involve a substantial rewrite of much of the engine and state schemas, and that's only going to happen once the fantasy setup is rock-solid, because fixing the same problems three times is much more work than fixing them once.

## 2025-07-25 14:41: review comment

on #28 Openrouter plugin, file plugins/openrouter-plugin/tsconfig.json ([on GitHub](https://github.com/p-e-w/waidrin/pull/28#discussion_r2231293603))

> Are those options needed, when everything is built by tsup?

## 2025-07-25 14:38: review comment

on #28 Openrouter plugin, file plugins/openrouter-plugin/src/backend.ts ([on GitHub](https://github.com/p-e-w/waidrin/pull/28#discussion_r2231284252))

> We're going to do this a bit differently. Requiring such a method everywhere is an undue burden on plugin authors, and manually selecting what should be serialized is error-prone. It's also a leaky abstraction, and the plugin shouldn't need to worry about the mechanics of serialization in the first place.
> 
> Instead, the plugin should store everything it wants persisted in the settings object that Waidrin already manages. The context will provide a method for writing to the plugin's settings. The plugin and backend objects themselves will not be serialized at all (I'll modify the Zustand `persist` logic to ensure this), which solves this and many related issues.

## 2025-07-25 14:28: comment

on #28 Openrouter plugin ([on GitHub](https://github.com/p-e-w/waidrin/pull/28#issuecomment-3118069109))

> This PR has lost 3000 LoC overnight! That's very promising :+1:
> 
> I just pushed the API that allows plugins to provide configuration UIs. It's very easy to use:
> 
> ```javascript
> context.addBackendUI("backend-name", "Tab Title", "Configuration Page");
> ```
> 
> The second and third arguments can be arbitrary React nodes.
> 
> Next, I'm going to look into generalizing the `DefaultBackend` so it can be reused by your plugin and we can get rid of the near-identical code in your backend.

## 2025-07-24 15:14: review (changes_requested)

on #28 Openrouter plugin ([on GitHub](https://github.com/p-e-w/waidrin/pull/28#pullrequestreview-3051801861))

> Thanks for the PR! Great to see this moving forward.
> 
> I see that you have made a valiant effort to make models and backends work with Waidrin that don't really work with Waidrin. In the process, this implementation has picked up quite a few hacks and complexity that I don't believe is needed. In the interest of maintainability and user experience in the future, here's my simple policy:
> 
> Waidrin **requires** streaming and strict schema enforcement. We will not support setups that don't offer these.
> 
> The priority is having things work well, not supporting every possible everything. Prompting the model with a JSON schema and hoping for the best is a recipe for random errors at inconvenient times, and non-streaming modes lead to very poor user experience (not to mention that streaming is supported by virtually all providers). Please get rid of all the code related to those things. At which point I suspect that `OpenRouterBackend` will look quite similar to `DefaultBackend`, and we should figure out how they can share code.
> 
> Above all else, we need to keep complexity under control, considering that there might end up being several more plugins like this one. Tomorrow I intend to push the frontend API, and then we will see which parts of the code are actually required to power the plugin.

## 2025-07-24 15:10: review comment

on #28 Openrouter plugin, file plugins/openrouter-plugin/src/backend.ts ([on GitHub](https://github.com/p-e-w/waidrin/pull/28#discussion_r2228810706))

> This is extremely hacky because you have no idea what actually happened. There could be a connection error, a backend problem, a malformed URL, or a thousand other things. Reacting to every error by immediately trying again is definitely the wrong approach.

## 2025-07-24 15:04: review comment

on #28 Openrouter plugin, file plugins/openrouter-plugin/src/openrouter-provider.ts ([on GitHub](https://github.com/p-e-w/waidrin/pull/28#discussion_r2228794541))

> This is already being done by the engine (which also checks for schema enforcement). We need to figure out how to de-duplicate this.

## 2025-07-24 14:21: review comment

on #28 Openrouter plugin, file plugins/openrouter-plugin/tsup.config.ts ([on GitHub](https://github.com/p-e-w/waidrin/pull/28#discussion_r2228674816))

> Using tsup seems like a good choice for plugins!

## 2025-07-24 14:20: review comment

on #28 Openrouter plugin, file plugins/openrouter-plugin/tsconfig.json ([on GitHub](https://github.com/p-e-w/waidrin/pull/28#discussion_r2228671365))

> We want the same base config for Waidrin itself and all plugins. Use the `extends` property supported by `tsconfig.json` to inherit from the main config so we don't have to maintain separate parameters.

## 2025-07-24 14:17: review comment

on #28 Openrouter plugin, file plugins/openrouter-plugin/src/types.ts ([on GitHub](https://github.com/p-e-w/waidrin/pull/28#discussion_r2228661376))

> The ability to list models is part of the OpenAI API, and AFAICT, OpenRouter is compatible with it. So this should be done through the `openai-node` package, not with handwritten requests.

## 2025-07-24 14:14: review comment

on #28 Openrouter plugin, file plugins/openrouter-plugin/src/types.ts ([on GitHub](https://github.com/p-e-w/waidrin/pull/28#discussion_r2228651694))

> We absolutely don't want to share this information with a cloud service.

## 2025-07-24 14:13: review comment

on #28 Openrouter plugin, file plugins/openrouter-plugin/src/types.ts ([on GitHub](https://github.com/p-e-w/waidrin/pull/28#discussion_r2228649637))

> I don't believe this test works, because IIRC models can be fetched even without an API key.

## 2025-07-24 14:12: review comment

on #28 Openrouter plugin, file plugins/openrouter-plugin/src/types.ts ([on GitHub](https://github.com/p-e-w/waidrin/pull/28#discussion_r2228646931))

> Interfaces that are intended to be abstracted over do not belong in a plugin.

## 2025-07-24 14:11: review comment

on #28 Openrouter plugin, file plugins/openrouter-plugin/src/types.ts ([on GitHub](https://github.com/p-e-w/waidrin/pull/28#discussion_r2228643744))

> What exactly are we gaining by specifying this in Zod, instead of regular TypeScript interfaces? Are they used for validation somewhere?

## 2025-07-24 14:08: review comment

on #28 Openrouter plugin, file plugins/openrouter-plugin/src/main.tsx ([on GitHub](https://github.com/p-e-w/waidrin/pull/28#discussion_r2228634764))

> The `.tsx` file extension is for files containing JSX, which this one does not.

## 2025-07-24 14:06: review comment

on #28 Openrouter plugin, file plugins/openrouter-plugin/src/backend.ts ([on GitHub](https://github.com/p-e-w/waidrin/pull/28#discussion_r2228630966))

> Params must be configurable, not hardcoded.

## 2025-07-24 14:06: review comment

on #28 Openrouter plugin, file plugins/openrouter-plugin/src/backend.ts ([on GitHub](https://github.com/p-e-w/waidrin/pull/28#discussion_r2228629547))

> What does this `Math.random` code do?!?

## 2025-07-24 14:05: review comment

on #28 Openrouter plugin, file plugins/openrouter-plugin/src/backend.ts ([on GitHub](https://github.com/p-e-w/waidrin/pull/28#discussion_r2228627737))

> What exactly differentiates this code from the code we already have in `DefaultBackend`? Why can't we just reuse that?

## 2025-07-24 14:04: review comment

on #28 Openrouter plugin, file plugins/openrouter-plugin/src/backend.ts ([on GitHub](https://github.com/p-e-w/waidrin/pull/28#discussion_r2228623550))

> Why? We want streaming everywhere so we can show progress. What purpose does this code serve? Why are there three invocations of `client.chat.completions.create`?

## 2025-07-24 14:01: review comment

on #28 Openrouter plugin, file plugins/openrouter-plugin/src/backend.ts ([on GitHub](https://github.com/p-e-w/waidrin/pull/28#discussion_r2228616740))

> Please explain in more detail. What is the problem here?

## 2025-07-24 14:00: review comment

on #28 Openrouter plugin, file plugins/openrouter-plugin/package.json ([on GitHub](https://github.com/p-e-w/waidrin/pull/28#discussion_r2228613604))

> We don't use Windows path styles. Please check this everywhere. Also, no CRLF anywhere.

## 2025-07-24 13:59: review comment

on #28 Openrouter plugin, file plugins/openrouter-plugin/package.json ([on GitHub](https://github.com/p-e-w/waidrin/pull/28#discussion_r2228611452))

> Unused dependency; maybe others too.

## 2025-07-24 13:59: review comment

on #28 Openrouter plugin, file .gitignore ([on GitHub](https://github.com/p-e-w/waidrin/pull/28#discussion_r2228609450))

> This ignore rule belongs in the plugin's `.gitignore`.

## 2025-07-24 07:50: comment

on #27 Empty model responses cause validation errors ([on GitHub](https://github.com/p-e-w/waidrin/issues/27#issuecomment-3112435717))

> Likely related to #26. It appears that string length constraints are not always respected by the inference engine.

## 2025-07-24 07:46: comment

on #24 RFC: Backend provider plugins ([on GitHub](https://github.com/p-e-w/waidrin/issues/24#issuecomment-3112412824))

> I have pushed two precautionary changes to guard against state issues:
> 
> 1. Waidrin now guarantees that plugins are only loaded once state hydration is complete.
> 2. All properties containing functions are removed from the state debugger, making it impossible to corrupt them by editing those or other properties.
> 
> The frontend API for adding backend configuration UIs is coming soon.

## 2025-07-23 04:46: comment

on #26 Old error returns. :/ ([on GitHub](https://github.com/p-e-w/waidrin/issues/26#issuecomment-3105671365))

> Releases will happen once Waidrin is sufficiently stable. Currently, everything is WIP.
> 
> I don't quite understand how an action longer than 200 characters could appear in your setup. The next time it happens, please post more details, especially whether you typed the action yourself or chose it from the list, and what Waidrin was doing (status bar message) before the error appeared.
> 
> Also, what backend are you using? It might be that it doesn't respect the JSON schema length constraint.

## 2025-07-23 04:10: comment

on #26 Old error returns. :/ ([on GitHub](https://github.com/p-e-w/waidrin/issues/26#issuecomment-3105613530))

> Please test if you can type arbitrarily long text in the action input. If you can, you're not running the latest version. It should prevent you from entering more than 200 characters.

## 2025-07-23 03:47: comment

on #26 Old error returns. :/ ([on GitHub](https://github.com/p-e-w/waidrin/issues/26#issuecomment-3105567568))

> The input box *has* sanity checking, namely a limit of 200 characters, exactly as required. Are you sure you're running the latest version of Waidrin?

## 2025-07-23 03:13: comment

on #26 Old error returns. :/ ([on GitHub](https://github.com/p-e-w/waidrin/issues/26#issuecomment-3105519611))

> The error message is telling you exactly where the problem occurs: at `events[15].action`. Open the state debugger (click the icon in the top right corner) and look at that value. What is it? Is it longer than 200 characters? Was it generated by the model, or typed by you?

## 2025-07-23 03:07: comment

on #24 RFC: Backend provider plugins ([on GitHub](https://github.com/p-e-w/waidrin/issues/24#issuecomment-3105510233))

> I can't actually reproduce the problem you're describing. Here is my plugin for testing purposes:
> 
> ```javascript
> class TestBackend {
>   async getNarration(prompt, onToken) {
>     return "test";
>   }
> 
>   async getObject(prompt, schema, onToken) {
>     // Required to pass connection test.
>     return "waidrin";
>   }
> 
>   abort() {
>     //
>   }
> 
>   isAbortError(error) {
>     return false;
>   }
> }
> 
> export default class BackendTest {
>   async getBackends() {
>     return { "test-backend": new TestBackend() };
>   }
> }
> ```
> 
> This plugin will only get you past the connection test, because further output doesn't validate, but it can do so again and again, even after hydration from state persistence, exactly as intended. Not sure what is happening in your case.

## 2025-07-22 14:31: comment

on #24 RFC: Backend provider plugins ([on GitHub](https://github.com/p-e-w/waidrin/issues/24#issuecomment-3103028894))

> Looking into the Zustand docs appears to confirm my suspicion. The persistence middleware offers an `onFinishHydration` hook to get notified when the state has fully loaded. I will change the main page logic to wait for this to happen, which should not only fix the issue you're experiencing, but also the annoying FOUC that's sometimes visible when refreshing the page.

## 2025-07-22 14:14: comment

on #24 RFC: Backend provider plugins ([on GitHub](https://github.com/p-e-w/waidrin/issues/24#issuecomment-3102940554))

> I had anticipated this problem, and thought I had coded around it: Note that when loading the plugins in `page.tsx`, I first clear out `state.backends`, and then re-populate it by calling `getBackends()` on the freshly loaded plugins.
> 
> My understanding (apparently flawed) was that on page load, Zustand would first load the persisted state, then the plugins are loaded, which clears the stale backend objects and replaces them with fresh ones. But now I'm wondering if there is maybe a race condition between loading the persisted state and loading the plugins, which could result in the fresh plugin interfaces being overwritten by the state loaded from persistence.

## 2025-07-22 13:59: comment

on #25 security: update form-data from 4.0.2 to 4.0.4 ([on GitHub](https://github.com/p-e-w/waidrin/pull/25#issuecomment-3102869501))

> Thanks! I'm enabling Dependabot to automate this in the future.

## 2025-07-22 06:24: comment

on #24 RFC: Backend provider plugins ([on GitHub](https://github.com/p-e-w/waidrin/issues/24#issuecomment-3101247459))

> I have implemented the engine part of my proposal (2d1474e42a0fc42ac51bfee2652817242e7bcf75). See `state.ts` for the method signature that the plugin must implement, and `backend.ts` for the actual `Backend` interface.
> 
> Backends provided by plugins are loaded automatically on startup. You can use the state debugger to set `activeBackend` to the name of your plugin's backend, and it should be used instead of the default backend.
> 
> Note that I have not tested this at all yet (except for the default backend, of course), so if you encounter bugs, please let me know.
> 
> Two important points regarding plugins:
> 
> 1. The plugin loader uses `import()` to load the plugin's main module, which expects a vanilla ES6 JavaScript module. If you want to use TypeScript, JSX, or external dependencies, your plugin will need its own build process. In the future, I intend to add a plugin installer, which will run `npm install` and `npm run build` in the plugin's directory after cloning.
> 2. Since the plan is to ship your plugin with Waidrin by default, make sure you add it as an exception to `.gitignore`. This will also ensure that Biome runs on the plugin's files.

## 2025-07-21 15:11: comment

on #24 RFC: Backend provider plugins ([on GitHub](https://github.com/p-e-w/waidrin/issues/24#issuecomment-3097183525))

> Eventually yes. There will be a configuration screen that can be brought up at any time, and where this and other parameters can be changed. I also plan to have the option to specify different backends for narration and object generation, which is already hinted at by the current code that supports having different generation parameters for the two.

## 2025-07-21 10:38: comment

on #16 Feature Request: OpenRouter Support ([on GitHub](https://github.com/p-e-w/waidrin/issues/16#issuecomment-3096135016))

> I am working on a generic interface, leveraging the brand-new plugin system, that will make it possible for plugins to provide connectors for arbitrary backends, as well as UI for configuring them. If you are interested in the details, check out #24, and make your voice heard if you have any comments!

## 2025-07-21 10:34: comment

on #23 Openrouter integration ([on GitHub](https://github.com/p-e-w/waidrin/pull/23#issuecomment-3096110910))

> The plugin system has landed, and I've opened #24, an RFC containing a rough sketch of how I imagine integration with backends could work.
> 
> I propose that we close this PR, continue the discussion in #24, and, once we have settled on the details, open a clean new PR for any implementation.

## 2025-07-21 10:30: issue

#24 RFC: Backend provider plugins ([on GitHub](https://github.com/p-e-w/waidrin/issues/24))

> With the basic plugin system now landed (ffaf2b6a405abd90710b5afcc157bc696493e049), and @Piktrip's excellent work on OpenRouter integration (#23) as a starting point, it's time to make it possible for plugins to provide backends that Waidrin can use for inference. The main challenges are being generic enough to serve all possible plugins of this type, and maintaining a clean engine/frontend separation.
> 
> Here's my current plan to achieve this:
> 
> ### The engine interface
> 
> Waidrin's engine relies on just two functions to communicate with the LLM: `getResponse`, and `getResponseAsObject`. The logical first step would be to extract those function's signatures (without the `params`, as those aren't generic) into a `Backend` TypeScript interface. The plugin would then provide an implementation of this interface, or, better, any number of them, as a plugin might want to provide multiple backends:
> 
> ```typescript
> type Plugin = {
>   ...
>   getBackends(): Promise<Record<string, Backend>>;
> };
> ```
> 
> The response is a map from the backend name to the implementation, and can contain arbitrarily many entries. When the plugin is loaded, the loader checks whether it implements `getBackends`, and, if it does, calls it and adds the resulting backend entries to a `Record<string, Backend>` map in the global state. The state also contains an `activeBackend: string` field that decides which of the backends is used by the engine.
> 
> ### The frontend
> 
> The `Plugin` interface is frontend-agnostic. Any frontend-specific logic is handled by the opaque `context` parameter passed to `init`. The context provides environment-specific functionality to the plugin, and for Waidrin's React frontend, will contain various functions that allow the plugin to interact with it.
> 
> My idea is to add something like the following function to the context:
> 
> ```typescript
> addBackendConfigurationPage(backendName: string, displayName: string, pageComponent: () => React.ReactNode): void
> ```
> 
> When the plugin calls that function, Waidrin adds a new tab to the connection screen, titled `displayName`, with `pageComponent` as its contents. The plugin is free to do whatever it wants in this component, and can connect it to the `Backend` implementation it provides in whatever way it wants. When the user selects this tab, Waidrin sets `activeBackend` to `backendName`, and everything should magically work. This way, plugins can provide any number of backend implementations, and separate configuration pages for each of them, while activation is completely controlled by the application. Waidrin's plugin system already has a rudimentary mechanism for plugin-specific settings, which can be used and extended as needed to serve backend plugins.
> 
> Backend provider plugins will be a critical feature making Waidrin usable by more people, and it's very important to get them right. If you have any comments on this proposal, now is the time!

## 2025-07-20 07:39: comment

on #23 Openrouter integration ([on GitHub](https://github.com/p-e-w/waidrin/pull/23#issuecomment-3093968955))

> In anticipation of future requirements, I have decided to re-architecture the plugin system to fully support `async` code, including, crucially, at initialization. Waidrin will `await` every plugin's `init()` function before the user can interact with the frontend; this eliminates various race conditions and makes some things a lot easier to implement for plugin authors. Similarly, generation hooks will be awaited during generation, giving plugins the chance to intervene in the generation process using data fetched from external services.
> 
> I'm implementing this now because such things tend to be extremely difficult to change later, and it is strictly more general than having synchronous code. Unfortunately, this means I won't be able to finish the system today as I had hoped. I am confident, however, that I'll be able to do so tomorrow.

## 2025-07-20 03:50: comment

on #23 Openrouter integration ([on GitHub](https://github.com/p-e-w/waidrin/pull/23#issuecomment-3093159482))

> Wow. I'm amazed by the depth and quality of the integration you implemented here. This is easily one of the best first contributions I have ever received in my open source career.
> 
> Instead of going through your code point by point, here is the bottom line: I don't want provider-specific code in the core engine, especially not for cloud providers, and certainly not anywhere near as much code as this PR contains. The fact that with this PR, 3 out of 7 engine modules would be dedicated to a single commercial cloud service is a pretty strong hint that something is off. With this PR, almost 40% of the entire engine code would consist of OpenRouter-specific logic. That is not going to happen.
> 
> However, **your effort is not wasted.** Because the plugin system is coming (in fact, I intend to push an initial version today), and stuff like this is exactly what I'm building it for.
> 
> The plan is to have a plugin API that allows the plugin to provide a UI that is displayed in a separate tab in the connection screen, one tab per plugin. The plugin is free to do whatever it wants there, including fancy stuff like OAuth authentication so the user doesn't have to create and copy keys manually, or various provider-specific settings. Based on the user's choices in this UI, the plugin will provide an implementation of a *generic* backend interface (to be specified) to Waidrin. The engine then invokes that interface, common to all backends, without having to care about provider details. This is much cleaner and easier to extend to other providers than riddling the engine code with conditional logic and provider-specific settings.
> 
> Because OpenRouter is a very popular provider, I would have no problem shipping an OpenRouter plugin with Waidrin by default.
> 
> If you are interested, I would be happy to collaborate with you on specifying the plugin interface for backend providers. In a few hours, I should have the basic plugin system pushed, and then we could start discussing what needs to happen so that your code can become a Waidrin plugin.

## 2025-07-20 03:40: review comment

on #23 Openrouter integration, file lib/openrouter-provider.ts ([on GitHub](https://github.com/p-e-w/waidrin/pull/23#discussion_r2217550628))

> I am not the copyright holder of the code in this module, you are. You should put your own name here :slightly_smiling_face:

## 2025-07-20 03:14: review comment

on #23 Openrouter integration, file .gitignore ([on GitHub](https://github.com/p-e-w/waidrin/pull/23#discussion_r2217546297))

> This file seems to have slipped through the LF check somehow.

## 2025-07-20 03:13: review comment

on #23 Openrouter integration, file .gitattributes ([on GitHub](https://github.com/p-e-w/waidrin/pull/23#discussion_r2217546203))

> Line endings are already enforced by the Biome formatter, for all files it checks, but it's probably still good to have this. You should also configure your editor to add newlines at the end of files to match Unix text file standards, which GitHub is flagging here. Maybe this requirement can also be put into `.gitattributes`?

## 2025-07-17 02:21: comment

on #13 Thoughts on integration with BAML? ([on GitHub](https://github.com/p-e-w/waidrin/issues/13#issuecomment-3082215232))

> > This can tend to be relatively inefficient and token consuming
> 
> You are misunderstanding how JSON schema constraints work in modern inference engines. The blog post you linked to is talking about a different thing, namely schema *prompting,* which is not what I'm doing.
> 
> With schema constraints, the JSON schema is **not** provided to the model, at all. It is not added to the prompt. The LLM never gets to see it in any way. And it is never tokenized, so talking about it being "token consuming" is completely missing the point. It doesn't matter at all whether the schema is one token or ten million tokens, because it is never tokenized.
> 
> Here's what actually happens:
> 
> 1. The JSON schema is parsed by the inference engine and translated to a state machine. This doesn't involve the LLM at all.
> 2. The LLM performs a regular inference step, producing a probability distribution over the vocabulary. This doesn't involve the JSON schema at all.
> 3. The inference engine transforms the probability distribution, removing (or setting to zero) the tokens that cannot occur at the current position in the output, according to the formal grammar implied by the schema. This again does not involve the LLM at all.
> 
> Waidrin does not use the old approach of telling the model to adhere to some schema. The inference engine leaves the model no choice, and the model isn't even aware of it. This feature is supported by almost all inference engines, and by most cloud providers, including OpenRouter and even OpenAI itself.

## 2025-07-17 02:03: comment

on #19 Feature Request: Non-Location Based Triggering ([on GitHub](https://github.com/p-e-w/waidrin/issues/19#issuecomment-3082182546))

> > In a scenario where you e.g. play as a shopkeep, I could imagine a different sort of trigger
> 
> That is undoubtedly true, but to be perfectly frank, I don't think the state-of-the-art is quite ready to support *every possible* scenario.
> 
> If everything is variable, then Waidrin would effectively become a programming language, and those already exist. Someone who wants *complete* freedom to create highly unusual scenarios, and process every bit of information exactly as they want, should probably just create their own LLM client.
> 
> Waidrin will become much more flexible in the future than it currently is, but I will not turn it into some kind of meta-platform where absolutely everything is possible. That platform already exists, and it's called an LLM API.

## 2025-07-16 06:00: comment

on #22 what's the recommended way to update currently? ([on GitHub](https://github.com/p-e-w/waidrin/issues/22#issuecomment-3076957037))

> ```
> git pull
> npm run build
> ```
> 
> Note that the state schema isn't stable and there's no migrations in place, so you may have to reset your progress for some updates (or fiddle with the state debugger).

## 2025-07-16 04:57: comment

on #21 Potential Partnership ([on GitHub](https://github.com/p-e-w/waidrin/issues/21#issuecomment-3076742801))

> Ah, I didn't realize this is a paid product.
> 
> I have nothing against paid products in general, but Waidrin is strictly open source and will remain 100% open source, without any integrations with cloud services shipped by default.
> 
> However, I am currently working on a plugin system that will allow third parties to provide all kinds of additional functionality to Waidrin, including custom character/location images, as well as deep hooks into the state management system.
> 
> Once the plugin system is ready, you could write a plugin that integrates Codex Anima into Waidrin, then offer it to your users. This would benefit both projects through cross-exposure. I believe that Waidrin is currently (or will soon be) the only local system that can provide such deep integration capabilities.

## 2025-07-16 02:50: comment

on #5 Feature request: Image generation ([on GitHub](https://github.com/p-e-w/waidrin/issues/5#issuecomment-3076535814))

> I'm working on a plugin system that will (among other features) allow plugins to override the function that generates image URLs for objects like characters and locations, which will make this and many other things possible.

## 2025-07-16 02:45: comment

on #13 Thoughts on integration with BAML? ([on GitHub](https://github.com/p-e-w/waidrin/issues/13#issuecomment-3076529970))

> Everything you describe is already working today.
> 
> The JSON schema is not enforced by the model. It doesn't require any support from the model. JSON schema enforcement is a feature of the *inference engine*, which modifies the probability distribution on the fly to adhere to some formal grammar. This works with *every* model the inference engine can load.

## 2025-07-16 02:40: comment

on #16 Feature Request: OpenRouter Support ([on GitHub](https://github.com/p-e-w/waidrin/issues/16#issuecomment-3076522928))

> @draedr 
> 
> The models that support JSON schemas on OpenRouter are the ones tagged with `structured_outputs`. This is mentioned in the docs.

## 2025-07-16 02:33: comment

on #19 Feature Request: Non-Location Based Triggering ([on GitHub](https://github.com/p-e-w/waidrin/issues/19#issuecomment-3076514611))

> Locations will likely remain the basic unit of narration, because they are an incredibly fundamental feature of reality, and virtually every story is naturally based around moving between them.
> 
> However, I am currently working on a plugin system that will allow others to hook into state transformations and observe/modify/override them, which will open up a vast array of additional possibilities, including everything you mentioned and much more.
> 
> If you have more detailed thoughts on this matter, don't hesitate to post them here.

## 2025-07-16 02:28: comment

on #20 Feature Request: Multiple Models / Backends for Different Tasks ([on GitHub](https://github.com/p-e-w/waidrin/issues/20#issuecomment-3076507636))

> Yes, this is indeed planned. Note that different sampling parameters for generation vs. narration are already supported.

## 2025-07-15 15:30: comment

on #18 🚀 Add free Pollinations AI Integration ([on GitHub](https://github.com/p-e-w/waidrin/pull/18#issuecomment-3074141150))

> Can you link to those Cloudflare-hosted models?

## 2025-07-15 14:42: comment

on #18 🚀 Add free Pollinations AI Integration ([on GitHub](https://github.com/p-e-w/waidrin/pull/18#issuecomment-3073910165))

> This PR removes the well-tested reference to the llama.cpp server and replaces it with a cloud service. As a hardcoded default, no less.
> 
> It's hard to overemphasize how much that isn't going to happen.
> 
> Broader backend support is coming soon, but not like this.

## 2025-07-15 14:36: review comment

on #18 🚀 Add free Pollinations AI Integration, file views/ConnectionSetup.tsx ([on GitHub](https://github.com/p-e-w/waidrin/pull/18#discussion_r2207698815))

> Waidrin is not a billboard for you to advertise your service.

## 2025-07-15 14:36: review comment

on #18 🚀 Add free Pollinations AI Integration, file views/ConnectionSetup.tsx ([on GitHub](https://github.com/p-e-w/waidrin/pull/18#discussion_r2207697621))

> Wiping the existing llama.cpp reference, which has been carefully tested, from the code is a big no.

## 2025-07-15 14:35: review comment

on #18 🚀 Add free Pollinations AI Integration, file lib/state.ts ([on GitHub](https://github.com/p-e-w/waidrin/pull/18#discussion_r2207695413))

> There's no way we're hardcoding a cloud service into Waidrin as a default.

## 2025-07-15 11:27: comment

on #14 Selecting "reality" kinda does nothing. ([on GitHub](https://github.com/p-e-w/waidrin/issues/14#issuecomment-3073237970))

> While this is indeed documented in the README, this is the second time an issue has been filed about it. To prevent further confusion in the future, I have now added this information to the genre selection screen itself, and disabled the unsupported options.

## 2025-07-15 10:28: comment

on #16 Feature Request: OpenRouter Support ([on GitHub](https://github.com/p-e-w/waidrin/issues/16#issuecomment-3073066207))

> I'm working on it, and I expect to have stable Kobold, Ollama, and OpenRouter support by the end of the week.

## 2025-07-15 10:26: comment

on #13 Thoughts on integration with BAML? ([on GitHub](https://github.com/p-e-w/waidrin/issues/13#issuecomment-3073061592))

> > Awesome project, but I noticed it only supports anything with tool calling
> 
> Waidrin doesn't use tool calling at all, not sure where you got that impression?

## 2025-07-15 10:24: comment

on #12 Installation error: Build failed because of webpack errors ([on GitHub](https://github.com/p-e-w/waidrin/issues/12#issuecomment-3073056503))

> I use neither Windows nor Android, so I can't readily reproduce this. However, the error originates from a file inside the Next.js package, not from Waidrin's code, so I'm inclined to close this as "not my bug". Note also that a web search brings up thousands of instances of this error, across many projects.
> 
> If you have additional information, feel free to comment it here. I will reopen if I'm convinced that Waidrin itself is doing something wrong here.

## 2025-07-14 13:05: comment

on #9 Error: KoboldCCP JSON and Token generation ([on GitHub](https://github.com/p-e-w/waidrin/issues/9#issuecomment-3069550076))

> Thanks to Reddit user "postfactumgenius", who provided debugging information from their system, this bug should now be fixed.
> 
> The root cause of the problem was a subtle difference between Kobold and llama.cpp in how their streams are structured: At the end of the stream, llama.cpp sends the last token in a chunk, and then sends another chunk without a token and with a `finish_reason` set. But Kobold, at least in some cases, sends the last token and *in the same chunk* sets the `finish_reason`.
> 
> I don't know which of the two behaviors is "correct", but Waidrin can now handle both of them.

## 2025-07-14 04:52: comment

on #9 Error: KoboldCCP JSON and Token generation ([on GitHub](https://github.com/p-e-w/waidrin/issues/9#issuecomment-3067829234))

> Hmm. That's certainly far less than 4096 tokens, so it's not getting cut off because of that. Plus, it seems to be *exactly* the closing brackets that are missing.
> 
> @henk717: Is this a Kobold bug?

## 2025-07-14 04:46: comment

on #4 Error: Too big: expected string to have <=200 characters ([on GitHub](https://github.com/p-e-w/waidrin/issues/4#issuecomment-3067820108))

> I've limited the input to 200 characters, matching the constraint. I'm not yet sure what the best way to handle actions is, but at least this will prevent the error.

## 2025-07-14 04:24: comment

on #9 Error: KoboldCCP JSON and Token generation ([on GitHub](https://github.com/p-e-w/waidrin/issues/9#issuecomment-3067788993))

> Please do the following:
> 
> 1. Start Waidrin
> 2. Open the state debugger (icon in the top right corner)
> 3. Set `logResponses` to `true`.
> 4. Reproduce the error.
> 5. Open the browser dev tools and copy and paste the logged response here.

## 2025-07-14 03:37: comment

on #9 Error: KoboldCCP JSON and Token generation ([on GitHub](https://github.com/p-e-w/waidrin/issues/9#issuecomment-3067719963))

> Please update Waidrin and try again. The token limit issue should be fixed.

## 2025-07-14 03:37: comment

on #8 Json error with some Nemo models ([on GitHub](https://github.com/p-e-w/waidrin/issues/8#issuecomment-3067719645))

> Please update Waidrin and try again.

## 2025-07-14 03:14: comment

on #8 Json error with some Nemo models ([on GitHub](https://github.com/p-e-w/waidrin/issues/8#issuecomment-3067693577))

> This is probably the same as the second issue mentioned in #9. I will investigate.

## 2025-07-14 02:09: comment

on #7 response_format adjustment ([on GitHub](https://github.com/p-e-w/waidrin/pull/7#issuecomment-3067549525))

> @henk717 
> 
> > If waidrin wants a project showcase channel in our discord we'd happily provide one.
> 
> What do you mean by this? I'm not familiar with the Kobold Discord, I'll join today to have a look.

## 2025-07-14 02:07: comment

on #6 My attempt to make koboldcpp play nice. ([on GitHub](https://github.com/p-e-w/waidrin/issues/6#issuecomment-3067546462))

> Kobold should now work thanks to #7, so I'm closing this.
> 
> @henk717 
> 
> > Are these json_schema calls relying on it being streamed?
> 
> In theory, they could work with non-streaming mode as well, but waiting for a minute or more while objects are being generated in the background, with no indication that progress is being made, is a terrible user experience.

## 2025-07-14 02:01: comment

on #3 JSON.parse: unexpected character at line 1 column 1 of the JSON data ([on GitHub](https://github.com/p-e-w/waidrin/issues/3#issuecomment-3067534577))

> Kobold should now work thanks to #7. Ooba doesn't support schemas at all AFAICT, so there's nothing we can do there at the moment.

## 2025-07-14 01:49: comment

on #7 response_format adjustment ([on GitHub](https://github.com/p-e-w/waidrin/pull/7#issuecomment-3067517079))

> > I did test it with llama.cpp on windows, and it still seemed to work.
> 
> I'm going to take your word for it, and welcome you as the first Waidrin contributor! :+1:

## 2025-07-14 01:36: comment

on #7 response_format adjustment ([on GitHub](https://github.com/p-e-w/waidrin/pull/7#issuecomment-3067502298))

> Thanks, you did this faster than I could get to my desk.
> 
> Please make CI happy. Running `npx @biomejs/biome check --write` should suffice.
> 
> Did you test whether Waidrin still works with llama.cpp after this change?

## 2025-07-13 16:20: issue

#1 README screenshots ([on GitHub](https://github.com/p-e-w/waidrin/issues/1))

> <img width="1054" height="1625" alt="main" src="https://github.com/user-attachments/assets/f0040c07-86c4-456e-8b3a-c25c7ab85293" />
> 
> <img width="1054" height="748" alt="genre" src="https://github.com/user-attachments/assets/d3d168f6-2d19-4917-8be9-cc3b2869a56a" />
> 
> <img width="1054" height="811" alt="character" src="https://github.com/user-attachments/assets/844eb154-4379-4331-8a69-25ff3596695a" />
> 
> <img width="1054" height="811" alt="generating" src="https://github.com/user-attachments/assets/22c4e6b3-f891-4c00-a0a8-ce242635660e" />

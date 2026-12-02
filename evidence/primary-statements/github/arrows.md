# arrows: his posts

10 posts by Weidmann, newest first. [All repositories](README.md)

## 2025-07-15 15:02: comment

on #10 Getting "Error: Connection Error" when accessing via web server ([on GitHub](https://github.com/p-e-w/arrows/issues/10#issuecomment-3073988644))

> My guess is that you're accessing Arrows over HTTPS, and trying to connect to a locally hosted inference server over plain HTTP. Browsers don't allow that. This is not an issue with Arrows.

## 2025-05-24 09:56: comment

on #10 Getting "Error: Connection Error" when accessing via web server ([on GitHub](https://github.com/p-e-w/arrows/issues/10#issuecomment-2906716998))

> What do you mean by "returns" an error? Where is the error displayed? Please post a screenshot.

## 2024-08-08 08:03: comment

on #8 Enabled configuration of remote APIs by moving model name parameter from main.ts to config.ts ([on GitHub](https://github.com/p-e-w/arrows/pull/8#issuecomment-2275199684))

> This has been brought up several times before and I have laid out my reason for not having the model name as a parameter. Namely, with the actual OpenAI API, the model can **not** be freely changed because the newer OpenAI models don't support the text completion API.
> 
> I am currently testing several experimental changes on my local Arrows instance, and once I have integrated those, I plan to reconsider how the ability to select the model for alternative providers can best be reconciled with the constraints OpenAI places on that parameter.
> 
> Incidentally, the `PARAMS` object is spread into `params`, so it is already possible to override `model` without needing to change the application code.

## 2024-06-24 10:38: comment

on #4 Added support to Chat Completion model ([on GitHub](https://github.com/p-e-w/arrows/issues/4#issuecomment-2186238283))

> See my response in #5.

## 2024-06-24 10:35: comment

on #5 Added support for Chat Completion Model ([on GitHub](https://github.com/p-e-w/arrows/pull/5#issuecomment-2186232219))

> Thanks for the effort, but this is not the right way to broaden loader support. The right way is to add support for the text completion endpoint to those loaders (which I believe is currently happening in Ollama). Chat completion is a semantic mismatch for text completion, and using it to do the latter is a hack that I don't want in the code.
> 
> The fact that OpenAI restricts GPT-4 to the chat completion endpoint is unfortunate (and clearly intended to further limit what users can do with their models), but not a sufficient reason for doing things the wrong way.
> 
> As for local models, they all support text completion ("chat completion" is just text completion with a specific template), so no changes are required to use e.g. Llama 3 Instruct. The only problem is that some loaders, notably Ollama and Kobold, don't expose that endpoint, but that is their bug to fix.
> 
> > currently PARAMS from config.ts seems to be unused. Should we remove it?
> 
> It's not unused, it's included into the `params` variable, though somehow you seem to have removed it in this PR.

## 2024-06-24 10:18: comment

on #6 There is no way to give feed back on how to continue the story ([on GitHub](https://github.com/p-e-w/arrows/issues/6#issuecomment-2186196636))

> This is by design. As stated in the README, Arrows is intended for a completion-based workflow, not an instruction-based one. If instruction-based writing is what you want, I recommend using SillyTavern instead.

## 2024-06-23 11:10: comment

on #3 Stablehorde and openrouter support ([on GitHub](https://github.com/p-e-w/arrows/issues/3#issuecomment-2184946542))

> The *de facto* standard for frontend-backend communication is the OpenAI API, which Arrows supports. If the backends you mention implement that standard, they are already supported. If not, they should implement it. I have no intention of adding specialized interfaces to Arrows.

## 2024-06-23 11:04: comment

on #2 Model should be configurable ([on GitHub](https://github.com/p-e-w/arrows/issues/2#issuecomment-2184944884))

> > We have so many more models than those from OpenAI. And changing the source code I could easily switch between them.
> 
> No need to change the source. Note that the `PARAMS` config constant is spread into `params`, so you can just specify a different value for `model` inside `PARAMS` and it will override the default.
> 
> But I will not add a separate configuration option for this, because most loaders ignore that value, and choosing a value that is not an OpenAI model name will result in an error with the official OpenAI API.

## 2024-06-22 17:32: comment

on #2 Model should be configurable ([on GitHub](https://github.com/p-e-w/arrows/issues/2#issuecomment-2184119418))

> `gpt-3.5-turbo-instruct` is hardcoded because that's the *only* modern OpenAI model that supports the text completion (rather than chat completion) endpoint that Arrows relies on. Local loaders ignore that parameter, as documented in the source code.
> 
> A configuration UI such as a model list isn't going to happen. The proper place to select the model is in the loader.
> 
> > This feature is important when you don't run the AI server with just one model locally but instead you have a campus server that serves multiple models at the same time.
> 
> The OpenAI API, which Arrows uses, does not support such a configuration. The `model` parameter is not arbitrary but an enumeration of OpenAI models. Local OpenAI-compatible providers don't use that parameter but (if anything) only support globally switching the loaded model (for all users), not the multi-model server you are describing.

## 2024-06-22 12:18: issue

#1 Video ([on GitHub](https://github.com/p-e-w/arrows/issues/1))

> https://github.com/p-e-w/arrows/assets/2702526/a3f21e54-9dbd-43a1-9b2a-ea8873e9d5ec

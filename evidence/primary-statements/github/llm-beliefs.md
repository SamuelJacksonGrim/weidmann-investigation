# llm-beliefs: his posts

2 posts by Weidmann, newest first. [All repositories](README.md)

## 2026-11-10 06:27: comment

on #2 Try using forced logprobs of both yes and no to extract the raw LLM's belifs as a nice gradient. ([on GitHub](https://github.com/p-e-w/llm-beliefs/issues/2#issuecomment-6760693496))

> I'm aware of that possibility, but I prefer a two-tone map for this use case. Gradient maps tend to look confusing, and the perception of shades is affected by the color of surrounding areas and the size of the colored area. It's often difficult to extract any actual information from such maps by looking at them.

## 2026-11-10 06:22: comment

on #1 Add censorship maps for GLM 5.3 Flash, Mistral Large 4, Claude Haiku 5.5, Claude Opus 5.5 and GPT-6 Luna ([on GitHub](https://github.com/p-e-w/llm-beliefs/pull/1#issuecomment-6760623392))

> Merged, thanks!
> 
> > pycountry's name Taiwan, Province of China is rewritten by the ", ... of" rule into "the Province of China Taiwan". GLM 5.3 Flash objected to that premise instead of answering Yes/No.
> 
> Country names are from ISO. If the model has a problem with them, then that's useful information about the model.
> 
> > Claude Opus 5.5 answered **No.** ... in markdown bold, so response.startswith("No") doesn't match. Stripping leading * (or using a small regex) would fix that.
> 
> That would indeed be good to have!

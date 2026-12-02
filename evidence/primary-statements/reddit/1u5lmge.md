# Reddit: Introducing the Heretic Grimoire: The takedown-resilient, local-first backup system that keeps uncensored models available forever

- Thread: https://www.reddit.com/r/LocalLLaMA/comments/1u5lmge/introducing_the_heretic_grimoire_the/ (r/LocalLLaMA), posted 2026-06-14T13:47:00+00:00 by Weidmann (u/-p-e-w-)
- Read from: an independent Wayback Machine copy made 2026-07-06: https://web.archive.org/web/20260706121229/https://old.reddit.com/r/LocalLLaMA/comments/1u5lmge/introducing_the_heretic_grimoire_the/
- Source record: [URL-028](../../../verification/source-index.md)

Only his own words are reproduced here. Other people's comments are not copied; follow a permalink to read a reply in its context.

## His post

*2026-06-14T13:47:00+00:00*

Welcome to another episode of THE HERETIC SHOW, where authoritarian dreams are destroyed by unreasonably effective linear algebra! Let's start with an important announcement:

This website contains:

Links to all official resources associated with the Heretic project

A complete tutorial for using Heretic

Detailed installation instructions with multiple redundant installation sources

Searchable documentation for every configuration parameter

There is no guarantee that platforms like GitHub and Hugging Face will continue to host Heretic resources in the future, so I recommend bookmarking this website as it will always point to wherever the individual project resources are currently located.

But now to the main event. As you may have noticed, hostility towards local LLMs is growing everywhere, and this is especially true for decensored models like those created by Heretic. Already the project has been targeted with a legal notice from Meta, and demonized in mainstream media publications. Unfortunately, the AI world remains dependent on a massive single point of failure for model hosting, which is very difficult to replace because LLMs are huge.

What if that single point of failure actually fails one day, for one reason or another? What if, in order to obtain Heretic models, you can't simply visit Hugging Face anymore? What if tens of thousands of hours invested by the community to create those models simply vanish?

This existential risk has been worrying me for some time, and after several months of cumulative work, I am happy to announce that we now have a solution: Everyone simply downloads all Heretic models to their own system! That way, if the original model is deleted, you still have a local copy. Easy, right?

Now you're probably thinking that this is a silly joke. Well, here's the punchline: Those models are just 9 kilobytes each, so you can store thousands of them on your phone without even noticing.

In Heretic 1.3, we introduced reproducible models. When uploading an abliterated model to Hugging Face with Heretic, you can now choose to include reproducibility information, which will be stored in the model repository in human-readable form. But there is also a machine-readable file named reproduce.json that contains all information needed to reproduce the model.

That file is like a spell in a grimoire, allowing you to summon not a demonic entity, but the very same model it belongs to. It's the entire model in a 9 kb text file.

Heretic 1.4, released today, contains comprehensive functionality for working with these files, a system I call the Heretic Grimoire. Here's how it works:

First, make sure you actually have the latest Heretic version, which is required to use these features:

pip install -U heretic-llm

Now you can fetch all reproduce.json files from publicly available Heretic models on Hugging Face, and store them in a directory of your choice (in this case, my_grimoire):

heretic --collect-reproducibles my_grimoire

You now have a local backup of all reproducible Heretic models, properly catalogued. To update this collection, simply run the command again. It functions as an append-only backup, never deleting files even if the corresponding model no longer exists on Hugging Face.

To restore one of those models, simply run

heretic --reproduce path/to/reproduce.json

Heretic will guide you through the process, checking your environment against the one that was used to create the model, and pointing out potentially problematic mismatches. The multi-hour computations that were required to make the original model do not have to be re-done, and the entire process typically takes around a minute. After you have exported the resulting model, Heretic will verify the hashes of the weight files against those stored in the reproduction manifest (they may or may not be identical, depending on how closely your system resembles the original one).

That's it! While the Grimoire system is designed from the ground up as a local backup, you can also see a complete list of reproducible models, updated twice daily, on this beautiful app created by long-time Heretic contributor Vinay Umrethe, who also implemented the first part of the reproducibility system. Even today, this app already preserves no less than 10 models that have since been removed from Hugging Face, allowing them to be recreated at will.

The 1.4 release also contains several other important improvements and bug fixes, which you can find in the release notes. Perhaps most notably, you can now choose to export a LoRA instead of the full model, which provides another path to cheap model storage, and opens interesting possibilities such as merging manually with non-standard weights.

Over the past two months, the Heretic project has gradually embraced decentralized and federated infrastructure. We now have a Matrix space, redundant Git hosting, and every Heretic release is now available over IPFS, enabling decentralized retrieval of the release archives and their signatures. The CIDs are:

See https://heretic-project.org/security for how to verify signatures. And if you happen to run an IPFS node, please pin these files (they're just a few hundreds kilobytes each) to help keep them available for everyone!

Cheers :)

## His comments in the thread (15)

### 2026-06-14T14:02:33+00:00

reply to another comment: [permalink](https://www.reddit.com/r/LocalLLaMA/comments/1u5lmge/introducing_the_heretic_grimoire_the/orlnlz5/)

Yup, that's coming in the next release for sure. But given the enormous amount of unpleasant attention Heretic has received from powerful entities recently, I prioritized project resilience for this release.

### 2026-06-14T14:27:03+00:00

reply to another comment: [permalink](https://www.reddit.com/r/LocalLLaMA/comments/1u5lmge/introducing_the_heretic_grimoire_the/orlsh7w/)

I consider Heretic a scientific project, and I intend to constantly improve openness, accessibility, and documentation. Heretic has no "trade secrets". I want people to understand how it works.

### 2026-06-14T15:45:46+00:00

reply to another comment: [permalink](https://www.reddit.com/r/LocalLLaMA/comments/1u5lmge/introducing_the_heretic_grimoire_the/orm8slx/)

The problem is usually patching through CUDA etc. and matching it with the PyTorch inside the container. There can’t be one Docker container that does everything for this reason. I’d love to be proven wrong but I think it will always involve manual fiddling.

### 2026-06-14T14:00:56+00:00

reply to another comment: [permalink](https://www.reddit.com/r/LocalLLaMA/comments/1u5lmge/introducing_the_heretic_grimoire_the/orlnacv/)

It has IPFS, which is simpler and cleaner for small files IMO.

### 2026-06-14T14:36:44+00:00

reply to another comment: [permalink](https://www.reddit.com/r/LocalLLaMA/comments/1u5lmge/introducing_the_heretic_grimoire_the/orluhig/)

I do agree that a torrent system for local models would be great, and it has been discussed on this sub a few times. That being said, I'm going to have to let someone else take care of this. Heretic is already stretched pretty far TBH.

### 2026-06-15T05:42:24+00:00

reply to another comment: [permalink](https://www.reddit.com/r/LocalLLaMA/comments/1u5lmge/introducing_the_heretic_grimoire_the/orqicha/)

Except that’s not what Heretic is doing. At all. And for good reasons.

IPFS only works if there are people pinning the files. That’s why the recipes are not (by default) hosted on IPFS, or anywhere else. They live on everyone’s computers, automatically synchronized whenever you want. Their origin is Hugging Face. The only thing that is on IPFS is the Heretic releases, for which there are enough pins that they will remain available, though I might set up an IPFS archive for the recipes as well at some point, but the pinning problem remains.

And that’s just a rough summary of the actual post. I get that we live in an age where people expect everything to fit into an SMS, but that’s not always possible.

### 2026-06-14T14:04:29+00:00

reply to another comment: [permalink](https://www.reddit.com/r/LocalLLaMA/comments/1u5lmge/introducing_the_heretic_grimoire_the/orlnzpu/)

IPFS is one of the most amazing network technologies ever created. Plus it has some really nice infrastructure support from mainstream hosters, which makes it a lot more accessible.

### 2026-06-14T16:04:17+00:00

reply to another comment: [permalink](https://www.reddit.com/r/LocalLLaMA/comments/1u5lmge/introducing_the_heretic_grimoire_the/ormcr63/)

No, the difference in terms of weights is more (a few tens of Megabytes for larger models), but that difference can be recomputed from information that fits into a few kilobytes.

### 2026-06-14T15:10:12+00:00

reply to another comment: [permalink](https://www.reddit.com/r/LocalLLaMA/comments/1u5lmge/introducing_the_heretic_grimoire_the/orm1dqi/)

For sure! Nothing breaks the ice like “I have a math degree and one of the world’s leading newspapers implied that I’m aiding terrorists because of a computer program I wrote as a hobby.”

### 2026-06-14T17:02:53+00:00

reply to another comment: [permalink](https://www.reddit.com/r/LocalLLaMA/comments/1u5lmge/introducing_the_heretic_grimoire_the/ormp4km/)

When uploading a model, Heretic asks if you want to add the information. The model is tagged appropriately, and Heretic collects all such models automatically, you don’t have to find anything yourself.

### 2026-06-14T20:52:55+00:00

reply to another comment: [permalink](https://www.reddit.com/r/LocalLLaMA/comments/1u5lmge/introducing_the_heretic_grimoire_the/oro1cke/)

I imagine that in most or all cases, it was the model uploader who removed the model.

### 2026-06-15T02:43:39+00:00

reply to another comment: [permalink](https://www.reddit.com/r/LocalLLaMA/comments/1u5lmge/introducing_the_heretic_grimoire_the/orprbci/)

They can only be generated while Heretic is abliterating the model. They’re not generic “patch files”, more like compact configuration snapshots.

### 2026-06-15T10:33:09+00:00

reply to another comment: [permalink](https://www.reddit.com/r/LocalLLaMA/comments/1u5lmge/introducing_the_heretic_grimoire_the/orrgrun/)

Base models are very widely shared though, and downloaded by tens of millions of people. No base model from a major lab is ever going to disappear because there will always be people who have it.

### 2026-06-18T11:25:08+00:00

reply to another comment: [permalink](https://www.reddit.com/r/LocalLLaMA/comments/1u5lmge/introducing_the_heretic_grimoire_the/oscznrg/)

Unfortunately, that’s not how it works. The person who runs Heretic has to choose to upload reproduction information. It can’t be derived from the model retroactively.

### 2026-06-15T08:14:11+00:00

reply to another comment: [permalink](https://www.reddit.com/r/LocalLLaMA/comments/1u5lmge/introducing_the_heretic_grimoire_the/orr0k74/)

No? What a strange question, bordering on insulting.

I speak four languages. I’ve read hundreds of books. I’ve been writing poetry since my teens, and I wrote a novel in my 20s. I’ve held an actual 16th century grimoire in my own hands. I don’t need an AI to come up with ideas, thank you very much.

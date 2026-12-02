# argos: his posts

166 posts by Weidmann, newest first. [All repositories](README.md)

## 2026-05-31 10:10: comment

on #186 feat: UX/Performance AI Improvements ([on GitHub](https://github.com/p-e-w/argos/pull/186#issuecomment-4586381847))

> AI is a tool and I'm not against its use, but at the very minimum you should describe what this PR actually does, in your own words.
> 
> How does this "improve performance"? I don't see how this is possible with the changes from this PR.

## 2022-07-19 07:28: review comment

on #137 Update README.md extend info about env, file README.md ([on GitHub](https://github.com/p-e-w/argos/pull/137#discussion_r924154000))

> What you're describing sounds like a GNOME Shell bug. If you look in the `_update` function responsible for running the plugin script you will find this:
> 
> https://github.com/p-e-w/argos/blob/118056863633ccc1bf927079ed0ba131576232b9/argos%40pew.worldwidemann.com/button.js#L80-L88
> 
> As you can see, the `ARGOS_MENU_OPEN` variable is set unconditionally. There is absolutely no connection to the `+` in the filename. And I know for a fact that this used to work just fine, as I have tested it extensively when I added that feature.
> 
> There is nothing to add to the documentation here. Instead, I recommend you file an issue describing exactly what is happening in your case, along with the full contents of your script and your Argos and GNOME Shell versions.

## 2022-07-16 08:51: review comment

on #137 Update README.md extend info about env, file README.md ([on GitHub](https://github.com/p-e-w/argos/pull/137#discussion_r922653972))

> I believe you are confusing two separate things. Adding `+` to the filename re-runs the plugin whenever the user opens the menu, *even if the plugin is not scheduled for a re-run based on its update interval.* So the effect of `ARGOS_MENU_OPEN` is visible immediately regardless of the update interval.
> 
> But whether or not the `+` is present, `ARGOS_MENU_OPEN` is always set *when the plugin is run.* Of course, if the interval is large and you open the menu at some random point, you may have to wait a long time for the scheduled re-run to happen and the effect of the environment variable to be reflected in the output.

## 2022-07-16 08:43: review comment

on #137 Update README.md extend info about env, file README.md ([on GitHub](https://github.com/p-e-w/argos/pull/137#discussion_r922652733))

> That's incorrect. `ARGOS_MENU_OPEN` is set regardless of whether the filename contains `+` or not.

## 2022-07-09 06:46: comment

on #134 Javascript Fixes for GNOME shell 42 ([on GitHub](https://github.com/p-e-w/argos/pull/134#issuecomment-1179491263))

> Yes, that sounds reasonable. @mwilck, feel free to merge this whenever you think it's ready, and arrange the branches however you think is best.

## 2022-06-25 08:43: comment

on #134 Javascript Fixes for GNOME shell 42 ([on GitHub](https://github.com/p-e-w/argos/pull/134#issuecomment-1166230039))

> Should this be merged into a separate `gnome-42` branch maybe? Since EGO has rejected the most recent Argos update, currently the only way to install is by cloning this repository, and many users aren't on GNOME 42 yet. Therefore, it might make sense to have separate branches so people can easily install the version that's appropriate for them. I always wanted to avoid that but with the problems we are facing (no backward compatibility + no EGO) it looks like the only reasonable option.

## 2022-06-25 08:28: comment

on #108 Future of argos discussion (co-maintainer, maintenance-only) ([on GitHub](https://github.com/p-e-w/argos/issues/108#issuecomment-1166227434))

> @jubalfh 
> 
> > were you really interested in having the project survive your ego trips [...]
> 
> > [...] so that your precious name don't get sullied
> 
> I have **zero tolerance** for personal attacks. I am blocking you from all my repositories, and marking your hostile comment as abuse. Go away and stay away.
> 
> To everyone else, you are welcome to discuss this project's direction in a civil manner. If I see any more remarks like the above I will lock this thread.

## 2022-06-23 07:23: comment

on #108 Future of argos discussion (co-maintainer, maintenance-only) ([on GitHub](https://github.com/p-e-w/argos/issues/108#issuecomment-1164048151))

> @jubalfh 
> 
> > the primary issue – as i see it – is that you don't have a problem with gate-keeping per se, the problem you seem to have is that you want to be the sole gate-keeper for the application.
> 
> You mean I want to prevent low-quality code and functionality that I oppose for ideological reasons from entering an application that has my name attached to it?
> 
> You better believe it.
> 
> > so i think that hard fork is now not only years overdue
> 
> Oh, go right ahead! As long as you make it clear that your repository is indeed a fork and I am not responsible for that particular version of the code, I have no problem with that whatsoever. Maybe you will actually succeed in reviving Argos. But from my own experience, I consider it more likely that you will find that:
> 
> * Maintaining this extension is a far more complicated and subtle task than it appears.
> * Your issue tracker will be flooded with spam-like questions that have nothing to do with the extension at all.
> * Code contributions you receive (if any) range in quality from OK-ish to abysmal (no offense intended to those who have contributed to Argos in the past). The review process to fix those problems takes almost as much effort as it would have taken you to write the code yourself. If you take the shortcut of ignoring quality issues and just merging whatever you get, the codebase will become unmaintainable very quickly.
> * Even if you succeed in appeasing the GNOME overlords and get your fork of Argos published on EGO, there is no guarantee that your next update won't be rejected for reasons that sound like the reviewer just made them up. EGO doesn't have any objective rules for what is and isn't acceptable. You can then chase down decision makers on their Matrix channel and hope they actually make a decision, which they may or may not do.
> * If you fail in any of those efforts, random people who never contributed anything to Argos will feel entitled to tell you and the community what "needs to happen"... just like you did in this thread.
> 
> Best of luck!

## 2022-06-09 07:58: comment

on #108 Future of argos discussion (co-maintainer, maintenance-only) ([on GitHub](https://github.com/p-e-w/argos/issues/108#issuecomment-1150797553))

> There will be no user-visible changes to Argos for the sole purpose of getting the extension into EGO. No confirmation dialog, no removal of the welcome script, absolutely no departure from how Argos looks and feels today. This is non-negotiable.
> 
> It's cool that EGO exists, and if they want Argos in their repository, I'm happy to have it there. If they have certain technical requirements (manifest files, usage of certain APIs etc.), I'm happy to make the changes necessary to fulfill them. But under no circumstances am I willing to change *what Argos does* for the privilege of having it listed in someone else's software store.
> 
> If I was OK with an unaccountable cabal deciding what my software may and may not do, I would write for the iOS and Android app stores instead, where there is a vastly larger audience and even realistic monetization opportunities. Free Software isn't a "nice to have" for me, it's the reason I write software in the first place. I'll be damned before I let anyone else tell me what my software is "allowed" to do. If they want to be gatekeepers, I'll stay outside of the gate. Anyone who has a problem with that should simply fork and rename Argos.

## 2022-05-09 12:48: comment

on #108 Future of argos discussion (co-maintainer, maintenance-only) ([on GitHub](https://github.com/p-e-w/argos/issues/108#issuecomment-1121056161))

> I just want to address two of the points that have been brought up above:
> 
> > The security concerns are IMO real, and all argos users should be aware of them to some degree. Some discussion about possible improvements in this area would be worthwhile. I can imagine some additional checks, e.g. argos asking for explicit confirmation before executing a newly encountered script, or even some sort of sandboxing.
> 
> It's clearly documented in the README that Argos runs executable files that are placed in its config directory. That's simply the core functionality of Argos, and I consider this an important part of the "smooth" experience Argos provides. Hot reloading combined with file monitoring makes for an amazingly fast iterative development process. I wouldn't want to give that up.
> 
> Adding a confirmation prompt before running plugins is a bit like adding a confirmation prompt to a shell, asking whether you *really* want to execute the command you just entered. Executables don't get placed in the Argos config dir by accident. Within the context of Argos, placing them there means that yes, I want to run them. Blindly copying an executable into the config dir is like blindly copying some random text into a shell prompt.
> 
> As for a malicious actor placing executables there, this was brought up by a reviewer on Matrix as well, and it's the argument that convinces me the least. Such a malicious actor would already need write access to the home directory, at which point you're completely compromised almost by definition, especially on a desktop system. The `.bashrc` example given by @real-or-random is exactly what I told the reviewer in question during our discussion.
> 
> > Maybe the welcome script can actually be dropped? On startup, we could simply check whether the argos directory is empty, and if it is, send the user a notification with a link to a "getting started" page?
> 
> The idea of the welcome script is to have a menu appear immediately after installing Argos to make it clear the installation succeeded, while providing a live example of how an Argos plugin looks like, and giving the user the ability to open the welcome plugin's script file for editing with a single click, in order to start experimenting with their own functionality right away.
> 
> I carefully designed that experience for minimum onboarding friction and instant enjoyment. I don't think opening a web page would provide the same quality of experience, where you then need to manually open a text editor, manually copy & paste some code, manually save the file to the config directory, and manually make it executable, just to see your first plugin appear.

## 2022-05-09 12:13: comment

on #108 Future of argos discussion (co-maintainer, maintenance-only) ([on GitHub](https://github.com/p-e-w/argos/issues/108#issuecomment-1121020269))

> I have somehow managed to overlook @sthesing's above offer to co-maintain with @mwilck. My apologies for that.
> 
> @mwilck, @sthesing: I have invited both of you to become collaborators with write access to the Argos repository. You have my permission and encouragement to commit and merge PRs as you see fit in order to keep Argos up to date with the GNOME Shell API, add new functionality to Argos, or make any other changes that benefit Argos.

## 2022-05-09 05:45: comment

on #108 Future of argos discussion (co-maintainer, maintenance-only) ([on GitHub](https://github.com/p-e-w/argos/issues/108#issuecomment-1120668469))

> More bad news I'm afraid: The updated version of Argos with #127 merged [was rejected by the extensions.gnome.org reviewers](https://extensions.gnome.org/review/29514) because of code that
> 
> * has been in Argos since 2016
> * wasn't touched at all by the update
> * is also contained in the three Argos releases currently distributed by EGO, which remain approved(!)
> 
> I had a discussion with some reviewers on their Matrix channel, and additionally they voiced general security concerns about Argos' ability to run arbitrary code upon executable files being placed in its config directory (the core function provided by Argos). I debated this for a while but the conversation didn't really go anywhere, and I have no idea what changes are "required" to get the working version into the EGO store.
> 
> This is all just so very disappointing. It's bad enough that almost every GNOME Shell release breaks everything, but now it seems I have to deal with Apple/Google style gatekeeping on top of that. Argos is the [5th most popular GNOME Shell extension on GitHub](https://github.com/topics/gnome-shell-extension). If this was Apple or Google, making sure such a high-profile app continues to work would be a priority for them. But the GNOME maintainers not only couldn't care less about the entire ecosystem being forced to chase an ever-changing API, they see no problem in rejecting an update because they suddenly realized that code that passed their review process on 3 previous occasions and has been on their platform for more than 5 years might run afoul of one of their vaguely-specified rules.
> 
> I really don't know how to move forward here anymore. I create open source software to provide value for others. The amount of disregard I have received from the GNOME platform in return for my efforts is absolutely disheartening (they have [broken Plotinus as well](https://github.com/p-e-w/plotinus/issues/35), with no meaningful recourse).

## 2021-12-10 07:00: comment

on #108 Future of argos discussion (co-maintainer, maintenance-only) ([on GitHub](https://github.com/p-e-w/argos/issues/108#issuecomment-990667359))

> Apologies for being slow to respond. The past few months have been a very difficult time in my personal life, and admittedly Argos (a project I don't use myself anymore) has been quite low on my list of priorities.
> 
> I just merged #127, the culmination of a combined effort by @mwilck, @jefferyto, @michel-slm, and @rammie. Since those four individuals clearly care about keeping Argos working, I would like to hereby offer each of them co-maintainership and write access to the Argos repository.
> 
> So, if you are either one of the individuals named above, or have otherwise contributed to Argos in the past, or have a proven track record maintaining other GNOME Shell extensions, and want to help ensure Argos has a future, **please clearly state in this thread that you would like to be a maintainer.** I intend to add 2-3 people as collaborators on this repo so the community can move Argos forward without relying on me. I will also look into how access to the extension listing on extensions.gnome.org can be shared, so co-maintainers can publish new releases through the channel that most people install Argos from.

## 2021-12-10 06:37: comment

on #127 Support for GNOME 3.26 - 3.38, and GNOME 40 ([on GitHub](https://github.com/p-e-w/argos/pull/127#issuecomment-990657727))

> **MERGED!!!**
> 
> I would like to thank @mwilck, @jefferyto, @michel-slm, and @rammie for their combined effort to finally bring Argos into GNOME's present. While I don't use Argos myself anymore, it feels great to see that others care about the project enough to invest time to keep it working.

## 2021-12-10 06:28: comment

on #111 Use registerClass to make plugin compatible with gnome 3.36. ([on GitHub](https://github.com/p-e-w/argos/pull/111#issuecomment-990653977))

> Superseded by #127.

## 2021-12-10 06:01: review comment

on #127 Support for GNOME 3.26 - 3.38, and GNOME 40, file argos@pew.worldwidemann.com/metadata.json ([on GitHub](https://github.com/p-e-w/argos/pull/127#discussion_r766358779))

> It's not clear what the best course of action is here. Should `version` be set in the `metadata.json` that is uploaded to extensions.gnome.org, or does extensions.gnome.org do so itself? It's reassuring to see that the extensions system remains an underdocumented mess.

## 2021-05-28 06:56: comment

on #127 Support for GNOME 3.26 - 3.38, and GNOME 40 ([on GitHub](https://github.com/p-e-w/argos/pull/127#issuecomment-850192932))

> The standard is "what the rest of the code looks like". I'm not going to write up formal requirements, sorry.
> 
> I don't understand what the problem is here. I'm asking that tabs be changed to spaces (which all of the existing code uses), single quotes be changed to double quotes (which all of the existing code uses), indentation matches the surrounding code, etc.. That has nothing to do with JavaScript per se. I'm not asking for any functional change, just that the style of the new code fits with the code that is already there so that the quality of the codebase doesn't degrade.

## 2021-05-23 07:34: review (changes_requested)

on #127 Support for GNOME 3.26 - 3.38, and GNOME 40 ([on GitHub](https://github.com/p-e-w/argos/pull/127#pullrequestreview-666234591))

> Thank you very, very much for this!
> 
> Style nits only, then this is ready to go.

## 2021-05-23 07:30: review comment

on #127 Support for GNOME 3.26 - 3.38, and GNOME 40, file argos@pew.worldwidemann.com/utilities.js ([on GitHub](https://github.com/p-e-w/argos/pull/127#discussion_r637501768))

> I'm guessing this is copied/adapted from the code that used to be in GNOME Shell? If so, this should be documented.
> 
> I also don't get why we fall back to `imports.ui.status.system.AltSwitcher` on older Shell versions. If the entire code must be copied anyway, we might as well use it always, no?

## 2021-05-23 07:21: review comment

on #127 Support for GNOME 3.26 - 3.38, and GNOME 40, file argos@pew.worldwidemann.com/utilities.js ([on GitHub](https://github.com/p-e-w/argos/pull/127#discussion_r637500727))

> Please use double quotes like elsewhere in the code.

## 2021-05-23 07:20: review comment

on #127 Support for GNOME 3.26 - 3.38, and GNOME 40, file argos@pew.worldwidemann.com/utilities.js ([on GitHub](https://github.com/p-e-w/argos/pull/127#discussion_r637500650))

> Indentation.

## 2021-05-23 07:20: review comment

on #127 Support for GNOME 3.26 - 3.38, and GNOME 40, file argos@pew.worldwidemann.com/utilities.js ([on GitHub](https://github.com/p-e-w/argos/pull/127#discussion_r637500587))

> Indentation doesn't match the `else` clause.

## 2021-05-23 07:19: review comment

on #127 Support for GNOME 3.26 - 3.38, and GNOME 40, file argos@pew.worldwidemann.com/utilities.js ([on GitHub](https://github.com/p-e-w/argos/pull/127#discussion_r637500541))

> Put this in a `{}` block, it's too big for inline.

## 2021-05-23 07:19: review comment

on #127 Support for GNOME 3.26 - 3.38, and GNOME 40, file argos@pew.worldwidemann.com/utilities.js ([on GitHub](https://github.com/p-e-w/argos/pull/127#discussion_r637500465))

> Indentation.

## 2021-05-23 07:17: review comment

on #127 Support for GNOME 3.26 - 3.38, and GNOME 40, file argos@pew.worldwidemann.com/utilities.js ([on GitHub](https://github.com/p-e-w/argos/pull/127#discussion_r637500317))

> Indentation.

## 2021-05-23 07:17: review comment

on #127 Support for GNOME 3.26 - 3.38, and GNOME 40, file argos@pew.worldwidemann.com/utilities.js ([on GitHub](https://github.com/p-e-w/argos/pull/127#discussion_r637500305))

> Indentation.

## 2021-05-23 07:17: review comment

on #127 Support for GNOME 3.26 - 3.38, and GNOME 40, file argos@pew.worldwidemann.com/utilities.js ([on GitHub](https://github.com/p-e-w/argos/pull/127#discussion_r637500257))

> Indentation.

## 2021-05-23 07:15: review comment

on #127 Support for GNOME 3.26 - 3.38, and GNOME 40, file argos@pew.worldwidemann.com/utilities.js ([on GitHub](https://github.com/p-e-w/argos/pull/127#discussion_r637500130))

> Remove this.

## 2021-05-23 07:14: review comment

on #127 Support for GNOME 3.26 - 3.38, and GNOME 40, file argos@pew.worldwidemann.com/utilities.js ([on GitHub](https://github.com/p-e-w/argos/pull/127#discussion_r637499988))

> Indentation.

## 2021-05-23 07:12: review comment

on #127 Support for GNOME 3.26 - 3.38, and GNOME 40, file argos@pew.worldwidemann.com/utilities.js ([on GitHub](https://github.com/p-e-w/argos/pull/127#discussion_r637499698))

> Delete this empty line.

## 2021-05-23 07:11: review comment

on #127 Support for GNOME 3.26 - 3.38, and GNOME 40, file argos@pew.worldwidemann.com/utilities.js ([on GitHub](https://github.com/p-e-w/argos/pull/127#discussion_r637499522))

> Please use verbose variable names that are self-documenting.

## 2021-05-23 07:09: review comment

on #127 Support for GNOME 3.26 - 3.38, and GNOME 40, file argos@pew.worldwidemann.com/utilities.js ([on GitHub](https://github.com/p-e-w/argos/pull/127#discussion_r637499333))

> Delete this empty line.

## 2021-05-23 07:08: review comment

on #127 Support for GNOME 3.26 - 3.38, and GNOME 40, file argos@pew.worldwidemann.com/utilities.js ([on GitHub](https://github.com/p-e-w/argos/pull/127#discussion_r637499211))

> No tabs please.

## 2021-05-23 07:01: review comment

on #127 Support for GNOME 3.26 - 3.38, and GNOME 40, file argos@pew.worldwidemann.com/metadata.json ([on GitHub](https://github.com/p-e-w/argos/pull/127#discussion_r637498520))

> Why was this removed?

## 2021-05-23 07:00: review comment

on #127 Support for GNOME 3.26 - 3.38, and GNOME 40, file argos@pew.worldwidemann.com/menuitem.js ([on GitHub](https://github.com/p-e-w/argos/pull/127#discussion_r637498373))

> Ughh... but I guess this is the reality if you want code to work across multiple GNOME Shell versions :frowning_face:

## 2021-05-23 06:56: review comment

on #127 Support for GNOME 3.26 - 3.38, and GNOME 40, file argos@pew.worldwidemann.com/menuitem.js ([on GitHub](https://github.com/p-e-w/argos/pull/127#discussion_r637497962))

> The `);` should be on a new line and outdented.

## 2021-05-23 06:53: review comment

on #127 Support for GNOME 3.26 - 3.38, and GNOME 40, file argos@pew.worldwidemann.com/button.js ([on GitHub](https://github.com/p-e-w/argos/pull/127#discussion_r637497581))

> Please use spaces, not tabs, for indentation.

## 2021-04-26 04:26: comment

on #111 Use registerClass to make plugin compatible with gnome 3.36. ([on GitHub](https://github.com/p-e-w/argos/pull/111#issuecomment-826491318))

> Ok folks, what do you want me to do here? There is this PR and there is also https://github.com/mwilck/argos/pull/1, which hasn't been opened as an upstream PR yet. Which of them works on which GNOME Shell versions? The information is all over the place ATM.
> 
> Please note that as stated previously, **I do not use GNOME Shell anymore.** Therefore, my motivation to keep Argos working is quite slim, especially since GNOME appears to be continuing its "policy" of breaking Shell extensions on every release every six months, so most maintenance work is just scrambling to keep up with the insane pace of upstream breakage.
> 
> I am also reiterating my offer to grant write access to this repo to someone interested in maintaining Argos going forward. If you can see yourself filling that role, **please announce yourself.**

## 2020-03-11 09:06: comment

on #108 Future of argos discussion (co-maintainer, maintenance-only) ([on GitHub](https://github.com/p-e-w/argos/issues/108#issuecomment-597519734))

> The statement quoted by @real-or-random is still true, but I'm simply at a loss for what to do right now. GNOME Shell 3.36 isn't even released yet, but people are already expecting Argos to support it. But the fix (#111) most likely breaks Argos on all previous versions of GNOME Shell! It's a complete disaster, once again.
> 
> What I will emphatically *not* do is turn this repository into a mess of Shell version-specific branches. That would be the definition of "unmaintainable" for me. Then fix "W" is supposed to go into branches "X" and "Y", but not into branch "Z". That's kernel-level maintenance complexity, which is simply ridiculous for a damn desktop plugin.
> 
> But as stated before, I am open to adding additional collaborators to this repository. If they feel up to the task of keeping Argos working across multiple Shell versions, they are welcome to try. By myself, my informal policy is to merge a fix when I believe that the majority of GNOME Shell users require it. For GNOME Shell 3.36, that is not yet the case.

## 2020-03-11 08:47: comment

on #111 Use registerClass to make plugin compatible with gnome 3.36. ([on GitHub](https://github.com/p-e-w/argos/pull/111#issuecomment-597512089))

> Thanks for the fix, but this will likely break Argos on all GNOME Shell versions before 3.36, which most people aren't using yet. Once that changes, I intend to merge this PR.

## 2020-02-12 07:51: comment

on #108 Future of argos discussion (co-maintainer, maintenance-only) ([on GitHub](https://github.com/p-e-w/argos/issues/108#issuecomment-585076628))

> Thank you for starting this discussion. The question is not only *who* will maintain Argos in the future, but whether it can be maintained at all in the long term. The GNOME developers have made it crystal clear through their actions over the past years that they
> 
> * are unwilling to provide *any* stability guarantees for the GNOME Shell API, even between minor releases.
> * consider it acceptable to break *every single GNOME Shell extension* on *every single GNOME Shell release* (this was in fact the default for the first few years of GNOME 3's existence, and has in practice continued because of massive API breaks in almost every release).
> * consider [less than two months from an initial pull request that introduces such an ecosystem break to its public release in GNOME Shell](https://github.com/p-e-w/argos/issues/75#issuecomment-475844513) to be sufficient, with no outreach or deprecation period whatsoever.
> * are willing to make not only breaking API changes, but changes that break the API so completely that it is not possible to write code that works both before and after (ES6 classes).
> * might occasionally let multiple months pass before approving extension updates submitted to the official extension repository (happened to Argos in 2018).
> 
> For all practical purposes, GNOME Shell development operates as if extensions, and the people who make them, do not exist. Argos calls itself a "GNOME Shell extension", but in reality there is no such thing. There are only "GNOME Shell 3.30 extensions", "GNOME Shell 3.32 extensions" and so on. An extension that works with one Shell version may or may not work with another, and there is no way to tell without trying to run it on the other version. I estimate that at least 80% of extensions in the official repository do not work with the current GNOME Shell release.
> 
> GNOME is probably the most polished desktop environment ever created, and the only one with a singular, coherent vision. Unfortunately, it has been obvious for a while now that extensions are no longer part of that vision, if indeed they ever were. After nearly a decade of GNOME Shell, you still can't even *update* an extension without using a crappy browser plugin. Shell extensions are dead, they just haven't noticed it yet. I sincerely wish it were different, but the facts permit no other conclusion.
> 
> That being said, if someone else believes that Argos would be a worthwhile experiment to continue, I am willing to lend them my (limited) support towards that endeavor. In particular, **I am willing to add (one or preferably multiple) collaborators to the Argos repository.** If you are interested, please announce yourself in this thread.
> 
> On a somewhat unrelated note, it appears that [BitBar](https://github.com/matryer/bitbar), the macOS application Argos was inspired by and is compatible with, is also unmaintained, with just 4 code commits since 2016. Of course, Apple understands that if you want people to develop for your platform, you can't break everything every six months, so BitBar nevertheless still works with the latest macOS version.

## 2020-01-11 04:05: comment

on #106 Improve image sizing ([on GitHub](https://github.com/p-e-w/argos/pull/106#issuecomment-573278743))

> > can you test this PR on "your" GNOME Shell version
> 
> I don't use GNOME Shell anymore. I switched to Sway a while ago and have not looked back since. Therefore, Argos is in maintenance mode as far as I'm concerned. It would be good if someone else could confirm this works so I don't have to spin up a VM just for this purpose.

## 2020-01-11 03:55: review comment

on #98 Fix errors about object.actor, file argos@pew.worldwidemann.com/button.js ([on GitHub](https://github.com/p-e-w/argos/pull/98#discussion_r365497318))

> Yes. There really is no other option AFAIK. There have been changes recently that made it impossible to write code that works both before and after, such as the switch to ES6 classes.

## 2020-01-11 03:47: comment

on #92 Fix Pango Markup link ([on GitHub](https://github.com/p-e-w/argos/pull/92#issuecomment-573277474))

> Superseded by #107.

## 2020-01-11 03:45: comment

on #107 Correct link to Pango markup documentation issue #93 ([on GitHub](https://github.com/p-e-w/argos/pull/107#issuecomment-573277314))

> Yup, that's more like it. Thank you!

## 2020-01-08 06:37: comment

on #106 Improve image sizing ([on GitHub](https://github.com/p-e-w/argos/pull/106#issuecomment-571912049))

> Thanks for the PR, but without a clear understanding of what is actually going on here I am reluctant to merge this. Obviously, I had tested these parameters, and they were working with a previous GNOME Shell version. Therefore, this appears to be yet another API break somehow.
> 
> At minimum, I would need someone else to confirm that this really fixes the bug, and does not introduce any new ones.

## 2020-01-08 06:26: comment

on #98 Fix errors about object.actor ([on GitHub](https://github.com/p-e-w/argos/pull/98#issuecomment-571909503))

> Thanks for the PR!

## 2020-01-08 06:21: review comment

on #98 Fix errors about object.actor, file argos@pew.worldwidemann.com/button.js ([on GitHub](https://github.com/p-e-w/argos/pull/98#discussion_r364078582))

> I appreciate the sentiment, but GNOME Shell breaks its API so frequently that trying to maintain backwards compatibility is mostly a futile exercise.

## 2020-01-08 06:17: comment

on #92 Fix Pango Markup link ([on GitHub](https://github.com/p-e-w/argos/pull/92#issuecomment-571907368))

> Thanks for identifying this issue, but that is not the correct link either. PyGTK has nothing to do with Pango. Just because the information happens to be there as well doesn't mean this is the official documentation.

## 2019-06-09 08:58: comment

on #82 Add GPLv3 license, per README ([on GitHub](https://github.com/p-e-w/argos/pull/82#issuecomment-500196926))

> Thanks for the PR, but I prefer not to clutter repositories with license files unless necessary, e.g. because of packaging guidelines.
> 
> The license (GPLv3) is clearly stated and linked to in the README and in every single source file. There is no ambiguity whatsoever and therefore having the full text in the repository itself adds no value (I couldn't care less about GitHub displaying that button or not).
> 
> To quote the GPL itself:
> 
> > You should have received a copy of the GNU General Public License along with this program.  **If not, see <https://www.gnu.org/licenses/>.**
> 
> It's 2019. The license is a click away.

## 2019-06-09 08:41: comment

on #49 Hide an indicator ([on GitHub](https://github.com/p-e-w/argos/issues/49#issuecomment-500196065))

> Implemented by @matthias-g in #54.

## 2019-06-09 08:31: comment

on #83 no way to refresh when command failed ([on GitHub](https://github.com/p-e-w/argos/issues/83#issuecomment-500195569))

> Argos re-runs scripts whenever they are modified (this is what makes the live-reload feature work). Therefore, to programmatically refresh a script, you only need to make any change to it on disk.
> 
> For example, you can try `touch`, or if that doesn't work, append a newline to the end of the script file or similar.

## 2019-06-09 08:23: comment

on #78 Shell crashes when writing to file in config directory ([on GitHub](https://github.com/p-e-w/argos/issues/78#issuecomment-500195083))

> As mentioned in the linked GNOME bug, this was caused by the incompatibility with GNOME Shell 3.32, which has since been fixed.

## 2019-06-09 08:10: comment

on #60 Update link to GJS documentation ([on GitHub](https://github.com/p-e-w/argos/issues/60#issuecomment-500194248))

> **Update for anyone who may stumble across this thread:**
> 
> As of today, the mystery URL recommended above (http://devdocs.baznga.org/) is now **domain parked**, the documentation is gone and instead the page shows, yes, "Sponsored Listings".
> 
> It's been just 8 months since this discussion took place, and already the "new documentation" has been replaced by ads, with no notice and no hint for where to look for the docs now.
> 
> Really it is difficult to top the steaming pile of excrements that is the GNOME developer experience. Note that the apparently impossible task that they keep failing at here is *hosting a static website visited by just a handful of people at a stable location.* My local bowling club has been doing that since the 90s with near-zero tech expertise and a shoestring budget.
> 
> I am at least trying to hold on to the belief that this is all just a series of accidents and mistakes, but it is becoming ever harder to do so. Any sufficiently advanced incompetence is indistinguishable from malice.

## 2019-04-21 06:23: comment

on #75 Gnome 3.32.0 Defunct? ([on GitHub](https://github.com/p-e-w/argos/issues/75#issuecomment-485228312))

> Fixed by @ccat3z in #76.

## 2019-04-21 06:20: comment

on #76 Support gnome 3.32 ([on GitHub](https://github.com/p-e-w/argos/pull/76#issuecomment-485228164))

> Indeed, this is what other extension authors seem to be doing as well, so this is good to go. I have merged the PR and submitted an update to extensions.gnome.org.
> 
> Thanks again to everyone who helped test this, and of course most of all to @ccat3z for submitting this PR!

## 2019-04-14 08:29: comment

on #76 Support gnome 3.32 ([on GitHub](https://github.com/p-e-w/argos/pull/76#issuecomment-482931094))

> To be clear, there will not be an "argos2" (or similar) secondary extension for 3.32, as that would create a maintenance nightmare and be bound to introduce confusion for users.
> 
> So there are two options:
> 
> 1. Have code that runs on 3.32 while maintaining backwards compatibility (preferred)
> 2. Have a way to deliver a different version of the extension for different GNOME Shell versions using the same extension name (as indicated by @cklosowski)
> 
> Nothing in the (sparse) documentation provided by GNOME clearly indicates that option 2 is possible, though I would love to be proven wrong here.
> 
> The main issue is that for now, the userbase of GNOME versions *other than* 3.32 still dwarfs that of 3.32 itself. Therefore, any change that degrades the experience of pre-3.32 users in any way is an automatic non-starter.

## 2019-04-07 03:07: comment

on #76 Support gnome 3.32 ([on GitHub](https://github.com/p-e-w/argos/pull/76#issuecomment-480554943))

> Thanks to everyone who has tested this and confirmed it works. Unfortunately, this PR breaks compatibility with all GNOME releases *except* 3.32, so it cannot be merged in its current form.
> 
> We need a solution that works for 3.32 while maintaining compatibility with a reasonable number of older versions. A year ago there were still quite a few people on GNOME 3.14, but supporting only 3.20 and newer would probably be fine.

## 2019-03-23 06:34: comment

on #75 Gnome 3.32.0 Defunct? ([on GitHub](https://github.com/p-e-w/argos/issues/75#issuecomment-475844513))

> So, here is the whole sad story (thanks to @ccat3z for linking to the key issue from #76):
> 
> On January 15, the GNOME developers [decided](https://gitlab.gnome.org/GNOME/gnome-shell/merge_requests/350) to move from `Lang.Class` to ES6 classes, even though this "has the potential to break extensions" (no shit!).
> 
> On January 23, this change [was indeed made](https://gitlab.gnome.org/GNOME/gnome-shell/merge_requests/361).
> 
> On March 13, [GNOME 3.32 was released](https://www.gnome.org/news/2019/03/gnome-3-32-released/) with the change, breaking Argos (and presumably 80% of all other Shell Extensions as well).
> 
> From first relevant pull request to ecosystem-shattering stable release (in a minor version!) in *less than two months.*
> 
> No deprecation period, no shims, no outreach (that I'm aware of).
> 
> As a third party trying to develop for the GNOME platform, I have taken a lot of poor treatment from GNOME over the years, including them [breaking my other project Plotinus](https://github.com/p-e-w/plotinus/issues/35), breaking *all* Shell Extensions on every single GNOME release for years, breaking themes again and again, and the complete absence of official, reliable documentation for large parts of the platform.
> 
> It appears that GNOME is either unwilling or unable to provide any sort of stability for the GNOME developer experience, even 8 years and 17 consecutive stable releases after the original GNOME 3.
> 
> As painful as this is, at some point, I have to draw a line. **I will no longer be developing for the GNOME platform, effective immediately.** This includes all development on the Argos extension.
> 
> This is not a decision I am making lightly. I have been pondering it ever since this issue was originally brought to my attention a week ago. But the simple truth is that I don't want to spend time building things for an ecosystem whose maintainers are willing to break my work on a whim, and unwilling to make any guarantees to the contrary.
> 
> I intend to move from GNOME to [sway](https://github.com/swaywm/sway) in the near future, a promising project that I have been following for a while and whose maintainers have demonstrated that they understand essential concepts like Semantic Versioning and the importance of platform stability. If ever I return to Desktop Linux development, it will most likely be within the sway ecosystem.
> 
> I am aware that many people use Argos and find it useful (I use it myself every day). Even though I will not be writing code for Argos anymore, **I will continue to review and merge pull requests, and occasionally release a new version on extensions.gnome.org.** Therefore, if there is enough community interest, Argos can live on. If someone were to show sufficient engagement, I might even be willing to grant them write access to this repository so things can move faster, as I won't be prioritizing Argos requests anymore.
> 
> It is encouraging to see that for this issue, there is already a community-provided fix in the works in the form of #76.

## 2019-03-23 05:41: comment

on #76 Support gnome 3.32 ([on GitHub](https://github.com/p-e-w/argos/pull/76#issuecomment-475841673))

> Thanks for looking into this! Two questions:
> 
> 1. What about the other uses of `Lang.Class`? Do they not have to be replaced as well?
> 2. Argos is currently compatible with all GNOME Shell versions since 3.14 (well, except the latest one :smirk:). Will it still work with 3.14 after this change?

## 2019-01-21 05:55: comment

on #67 Official extensions badge ([on GitHub](https://github.com/p-e-w/argos/issues/67#issuecomment-455956564))

> Reopening. This issue is *on hold*, not closed.
> 
> To be clear, the above was not directed at you. I don't know who exactly to direct it at because it's unclear whether any individual or the GNOME project as a whole is responsible for these repeated failures to communicate properly with developers. I would have posted this in the linked GitLab issue, but alas, I can't access it :(
> 
> I applaud your efforts to make this badge happen, something which should have been there from the very beginning of shell extensions. And I'm quite surprised that GNOME actually responded to it, given how many requests are rejected or flat out ignored. But this type of initiative needs project-level support to be taken seriously. If they can't even be bothered to update the shell extensions website with a link to the badge it's hard to tell whether this badge is an official effort to streamline the developer experience, or just a well-meant proposal from someone who happens to work for GNOME.
> 
> I mean, they don't even host Gjs documentation on their own domain. At some point, I wish they would just announce that shell extensions are deprecated already, and save extension developers the constant wondering about whether they care at all.

## 2019-01-19 06:10: comment

on #68 Adding a linked badge to the gnome extensions page ([on GitHub](https://github.com/p-e-w/argos/pull/68#issuecomment-455753302))

> On hold as per https://github.com/p-e-w/argos/issues/67#issuecomment-455752836.

## 2019-01-19 06:01: comment

on #67 Official extensions badge ([on GitHub](https://github.com/p-e-w/argos/issues/67#issuecomment-455752836))

> So the GitLab issue you link to first asks me to log in ("you do not have permission"), then after doing so I get a 404. Indeed, the entire "marketing-design" repository appears to have either restricted access, or been removed.
> 
> Thus there is now no public record of where this badge actually comes from, no source file, no license. The existence of the badge is also not mentioned anywhere on https://extensions.gnome.org AFAICT.
> 
> I am [so very tired](https://github.com/p-e-w/argos/issues/60#issuecomment-430487867) of the neverending "official-unofficial" messages coming from GNOME concerning shell extensions. If you want people to use a badge:
> 
> * Announce it on an official channel
> * Provide a stable link with source files, not a hidden/deleted GitLab issue
> * Clearly explain licensing and usage guidelines
> * Link to this info from the extensions website, to clearly demonstrate the official status of the effort
> 
> So far, this is half-baked at best. I don't do half-baked. Therefore, this issue is on hold until the above shortcomings are resolved.

## 2019-01-11 06:36: comment

on #71 Disable autogenerated last menu entry ([on GitHub](https://github.com/p-e-w/argos/issues/71#issuecomment-453394046))

> This has been requested many times (see #46 and #35 for some previous discussions) but I have decided not to implement it. Argos doesn't really have a "configuration". I consider this a strength in general, but it also means that not every knob can be tweaked.

## 2019-01-06 17:44: comment

on #68 Adding a linked badge to the gnome extensions page ([on GitHub](https://github.com/p-e-w/argos/pull/68#issuecomment-451760120))

> [Previewing the README with this change](https://github.com/p-e-w/argos/blob/66290d5cbaada634ca2a60e6ed25f806b24ff80c/README.md) currently shows a broken image :(
> 
> Also, I'd really prefer if the badge just took the place of the existing one, rather than being right-aligned and above the heading.

## 2019-01-06 17:29: review comment

on #70 Add custom button refresh time, file argos@pew.worldwidemann.com/button.js ([on GitHub](https://github.com/p-e-w/argos/pull/70#discussion_r245516002))

> So to summarize, each line has its own independent periodic timeout with interval equal to the total timeout of all lines, and each of those timeouts is offset by another timeout equal to the sum of timeouts of all lines before it.
> 
> That's a nice idea, but it doesn't quite work. The problem is that Desktop Linux is not a realtime operating system, and functions like `timeout_add_seconds` don't guarantee anything with respect to wall clock time (this is actually mentioned in the GLib documentation). So in the long run, the individual `_cycleTimeouts` can get out of sync, to the point where the *order* in which the lines are displayed is changed. This can't be allowed to happen.
> 
> See the `_update` function in the same file for an approach that solves this problem. At the end of each cycle, a timeout is set that recursively invokes the function. The length of the timeout can depend on the cycle, and thus on the line. This also means that only one timeout is active at any given time, which saves resources.

## 2019-01-06 17:07: comment

on #52 gnome-terminal -e is deprecated ([on GitHub](https://github.com/p-e-w/argos/issues/52#issuecomment-451757565))

> Fixed by @boppy in #69.

## 2019-01-06 17:03: comment

on #69 Remove deprecated terminal option "-e" ([on GitHub](https://github.com/p-e-w/argos/pull/69#issuecomment-451757250))

> Merged! Thank you for taking the time to test this properly.
> 
> I hope you don't mind that I squashed the 4 commits into one.

## 2018-12-30 15:37: review comment

on #70 Add custom button refresh time, file README.md ([on GitHub](https://github.com/p-e-w/argos/pull/70#discussion_r244538083))

> I very much appreciate that you thought of adding documentation. However, I must ask you to remove it again, because I don't plan to push another release to the GNOME Shell extensions website anytime soon, and if what is documented here doesn't match what the version available there can do, I will be spammed with repeated questions asking why feature X doesn't work.

## 2018-12-30 15:33: review comment

on #70 Add custom button refresh time, file argos@pew.worldwidemann.com/button.js ([on GitHub](https://github.com/p-e-w/argos/pull/70#discussion_r244537969))

> Why are there two nested timeouts here? I don't understand this part at all.

## 2018-12-30 15:26: review comment

on #70 Add custom button refresh time, file argos@pew.worldwidemann.com/button.js ([on GitHub](https://github.com/p-e-w/argos/pull/70#discussion_r244537778))

> Here also the `if` check is unnecessary.

## 2018-12-30 15:24: review comment

on #70 Add custom button refresh time, file argos@pew.worldwidemann.com/button.js ([on GitHub](https://github.com/p-e-w/argos/pull/70#discussion_r244537736))

> Both this line, and the `if` check, appear to be unnecessary.

## 2018-12-30 15:16: comment

on #68 Adding a linked badge to the gnome extensions page ([on GitHub](https://github.com/p-e-w/argos/pull/68#issuecomment-450567205))

> There is already [a section in the README](https://github.com/p-e-w/argos#from-the-gnome-shell-extensions-website-recommended) where this badge belongs and can replace the current one. I don't like how this messes up the header layout.

## 2018-12-30 15:04: review comment

on #69 Remove deprecated terminal option "-e", file argos@pew.worldwidemann.com/menuitem.js ([on GitHub](https://github.com/p-e-w/argos/pull/69#discussion_r244537075))

> ```suggestion
>              // Run shell immediately after executing the command to keep the terminal window open
> ```

## 2018-12-30 14:59: comment

on #69 Remove deprecated terminal option "-e" ([on GitHub](https://github.com/p-e-w/argos/pull/69#issuecomment-450566119))

> Thank you for the PR. Since when is this syntax for `gnome-terminal` available? I aim to maintain compatibility with GNOME 3.14.

## 2018-12-08 07:23: review comment

on #65 Allow Backslash Escaping of Pipes, file argos@pew.worldwidemann.com/utilities.js ([on GitHub](https://github.com/p-e-w/argos/pull/65#discussion_r239996768))

> Not sure what the particular problem is here, but I very much know this feeling of being stuck. Argos has less than 1000 lines of code in total, but some of those lines took many hours to write. As you mention, some things are just flat out undocumented, and the Gjs bindings also have bugs (including memory bugs; I managed many times to crash GNOME Shell from JavaScript).
> 
> To create Argos, I used a combination of [Valadoc](https://valadoc.org/), whatever outdated/incomplete Gjs documentation was available at that time, and the GNOME Shell source code. I tried to learn from other Shell extensions, but quickly found the overwhelming majority of them to be riddled with errors and just have abysmal code quality in general. At the end of the day, very little existing code was of any help at all, and most of the progress came from trial-and-error in Looking Glass.
> 
> So I'm afraid there is no silver bullet here, and lots of things that are ultimately beyond your control. If you can't work this out, no worries. I don't consider this feature to be that important and I believe BitBar doesn't have it either. It is up to you if you want to pursue this further. But I must be clear that I won't be merging any hacks, or any code whose behavior we don't completely understand.

## 2018-11-27 08:01: review comment

on #65 Allow Backslash Escaping of Pipes, file argos@pew.worldwidemann.com/utilities.js ([on GitHub](https://github.com/p-e-w/argos/pull/65#discussion_r236552870))

> Hmm, it works for me:
> 
> 1. Open Looking Glass
> 2. Type `a = GLib.Regex.new("a", 0, 0)`, press Enter
> 3. Type `a.split_full()`, press Enter
> 4. "Error: Too few arguments to method GLib.Regex.split_full: expected 4, got 0"

## 2018-11-25 11:23: review comment

on #65 Allow Backslash Escaping of Pipes, file argos@pew.worldwidemann.com/utilities.js ([on GitHub](https://github.com/p-e-w/argos/pull/65#discussion_r236069538))

> My mistake, seems like it's `GLib.Regex.new`. For the documentation to be any less clear it would have to be written in hieroglyphs... :disappointed:

## 2018-11-25 10:26: review comment

on #65 Allow Backslash Escaping of Pipes, file argos@pew.worldwidemann.com/utilities.js ([on GitHub](https://github.com/p-e-w/argos/pull/65#discussion_r236067872))

> `split_full` is available, it's just not a static function. You first need to create a Regex object with `regex_new`, then you should be able to call `split_full` on it.

## 2018-11-17 05:50: review comment

on #65 Allow Backslash Escaping of Pipes, file argos@pew.worldwidemann.com/utilities.js ([on GitHub](https://github.com/p-e-w/argos/pull/65#discussion_r234397891))

> I just realized there is a much cleaner solution that also covers all corner cases: Just replace `indexOf` in this line with a regular expression search using negative lookbehind, and you're done (it will have to be a GLib regex because JavaScript doesn't support lookbehind).

## 2018-11-11 06:05: review (changes_requested)

on #65 Allow Backslash Escaping of Pipes ([on GitHub](https://github.com/p-e-w/argos/pull/65#pullrequestreview-173685658))

> I like the overall idea here. Spacing and indentation don't match the rest of the code, please fix that.

## 2018-11-11 06:03: review comment

on #65 Allow Backslash Escaping of Pipes, file argos@pew.worldwidemann.com/utilities.js ([on GitHub](https://github.com/p-e-w/argos/pull/65#discussion_r232475360))

> This fails if `separatorIndex` is zero and `lineString` *ends* with `\`.
> 
> Also, please use double quotes like the rest of the code.

## 2018-11-11 05:51: comment

on #54 Make button invisible if plugin returns no output ([on GitHub](https://github.com/p-e-w/argos/pull/54#issuecomment-437645757))

> Merged. Thank you for seeing this through, @matthias-g. This is definitely an improvement!

## 2018-11-03 06:40: review (changes_requested)

on #54 Make button invisible if plugin returns no output ([on GitHub](https://github.com/p-e-w/argos/pull/54#pullrequestreview-171318382))

> After addressing the above comments, please also squash everything into a single commit. Alternatively, I can do a squash when merging.

## 2018-11-03 06:37: review comment

on #54 Make button invisible if plugin returns no output, file argos@pew.worldwidemann.com/button.js ([on GitHub](https://github.com/p-e-w/argos/pull/54#discussion_r230546719))

> This change is not necessary anymore.

## 2018-11-03 06:37: review comment

on #54 Make button invisible if plugin returns no output, file argos@pew.worldwidemann.com/button.js ([on GitHub](https://github.com/p-e-w/argos/pull/54#discussion_r230546711))

> Indentation does not match the rest of the code.

## 2018-10-26 05:18: review comment

on #54 Make button invisible if plugin returns no output, file argos@pew.worldwidemann.com/button.js ([on GitHub](https://github.com/p-e-w/argos/pull/54#discussion_r228407822))

> The logic here is flawless, but it would be better to just add
> 
> ```
> if (!this.actor.visible)
>   return;
> ```
> 
> after this line and get rid of the other changes. That way, if the button is hidden anyway, we won't waste CPU time doing things like adding the "Edit" menu item at the end of this function.

## 2018-10-21 04:59: comment

on #54 Make button invisible if plugin returns no output ([on GitHub](https://github.com/p-e-w/argos/pull/54#issuecomment-431639051))

> @matthias-g Hiding the button when there is no output is problematic for the reason mentioned by @aggsol, but I like the idea of hiding it if the first line is a separator. I would merge a PR that implements that.

## 2018-10-21 04:49: comment

on #42 Add Some Way to Donate to You ([on GitHub](https://github.com/p-e-w/argos/issues/42#issuecomment-431638727))

> @Chrismarsh The wiki is publicly editable. Just add your extension to the table on the main page.

## 2018-10-21 04:41: comment

on #63 Arbitrary icon ([on GitHub](https://github.com/p-e-w/argos/issues/63#issuecomment-431638444))

> Yes, using the `image` attribute, as documented in the README.
> 
> The "Simple launcher" example in the README shows how to use it.

## 2018-10-21 04:20: comment

on #60 Update link to GJS documentation ([on GitHub](https://github.com/p-e-w/argos/issues/60#issuecomment-431637746))

> I honestly don't see how I'm being "unfair". I'm not attacking anyone, nor am I demanding anything. It would be futile to do so. The GNOME project is well known for having a rocky relationship with third-party developers, and anyone who still expects this to ever change is probably fooling themselves. GNOME is what it is, and I have made my peace with that a long time ago.
> 
> But that doesn't mean I feel obliged to link to something I consider to be below par just because GNOME says it's "official" in some way. The Argos README is not a GNOME knowledge base. The only documentation that belongs there by right is that for Argos itself. Anything else I evaluate based not just on how helpful it might be, but also how easy it will be for me to maintain. And since I don't have a lot of confidence that it will remain stable, "baznga.org" is out. People looking for a direct link to the current official Gjs docs should just use the GNOME wiki.

## 2018-10-17 05:02: comment

on #54 Make button invisible if plugin returns no output ([on GitHub](https://github.com/p-e-w/argos/pull/54#issuecomment-430490413))

> Just a quick update: I haven't really made up my mind about this PR yet, but I won't be adding any more settings than there already are.

## 2018-10-17 04:45: comment

on #60 Update link to GJS documentation ([on GitHub](https://github.com/p-e-w/argos/issues/60#issuecomment-430487867))

> I did not forget but consciously avoided linking directly to that site, because frankly, I do not consider it worth linking to:
> 
> * The incomprehensible domain "baznga.org" is not in any obvious way affiliated with the GNOME project. Opening the TLD http://baznga.org/ in a browser gives a timeout. I have no way of knowing what that URL will point to a year from now.
> 
> * Likewise, on the page itself, there is no author information, just a hard-to-find link to [an obscure GitHub repository](https://github.com/ptomato/devdocs) that *again* doesn't mention GNOME anywhere in the README.
> 
> * Documentation search doesn't actually work when you load the page because all the GNOME packages (you know, the ones I actually came for) are *disabled* by default. This was reported in a comment on the original blog post *nearly 18 months ago* and still hasn't been resolved. The [issue tracker](https://github.com/ptomato/devdocs/issues) for the aforementioned repository shows several year-old open issues and not a single closed one.
> 
> I therefore feel forced to conclude that this new documentation, like the previous one, is again semi-official at best, and borderline unmaintained. I fully expect it to eventually be replaced by yet another well-meant effort hosted at whatever.org. I have no interest in keeping up with the latest link just because after 8 years, GNOME still can't be bothered to host documentation for their own product on their own domain.
> 
> But of course, I *am* interested in keeping the information in the Argos README relevant. As you have kindly pointed out, that particular paragraph in the "Acknowledgments" section, while perfectly accurate at the time of writing, had since become outdated. It is now once again perfectly accurate as of today. I chose to link to the blog post because it shows that indeed, the new documentation only appeared in May 2017, which is basically what that paragraph talks about.
> 
> As far as Argos is concerned, this settles the matter. Please feel free to open another issue if you think that the README still contains inaccurate or outdated information.

## 2018-10-13 10:26: comment

on #60 Update link to GJS documentation ([on GitHub](https://github.com/p-e-w/argos/issues/60#issuecomment-429529054))

> Thanks for the info, updated!

## 2018-09-08 12:19: comment

on #58 high cpu load (but only when running gnome-shell -r) ([on GitHub](https://github.com/p-e-w/argos/issues/58#issuecomment-419638088))

> I'm inclined to close this issue as it's almost certainly a bug in GNOME Shell rather than Argos.
> 
> Please let me know if you have reason to believe otherwise (of course, the problem disappearing when Argos is disabled does not by itself mean that the bug is in Argos).

## 2018-09-08 12:02: comment

on #55 Update after executing ([on GitHub](https://github.com/p-e-w/argos/issues/55#issuecomment-419636982))

> This already exists, in the form of the `refresh` action attribute :)

## 2018-06-23 04:05: comment

on #50 Dropbox example ([on GitHub](https://github.com/p-e-w/argos/issues/50#issuecomment-399628650))

> Cool! Feel free to add this to the Wiki.

## 2018-06-23 03:52: comment

on #48 ubuntu 18.04 argos is working great; but no emojis ([on GitHub](https://github.com/p-e-w/argos/issues/48#issuecomment-399628082))

> Do you see emojis in other applications?

## 2018-06-23 03:46: comment

on #47 can't seem to get scripts to run [ubuntu 18.04] ([on GitHub](https://github.com/p-e-w/argos/issues/47#issuecomment-399627838))

> > i tried the example in your helpful documentation
> 
> Which example? There are four of them...
> 
> Do you have the latest version of Argos?

## 2018-05-12 09:43: comment

on #44 [Feature Request] Ayatana Application IndicatorSupport ([on GitHub](https://github.com/p-e-w/argos/issues/44#issuecomment-388543474))

> I have no plans to implement support for other DEs. Argos is a GNOME Shell extension and works only on GNOME Shell. This is by design, because it allows Argos to focus on delivering the best possible experience for its platform.

## 2018-05-12 09:29: comment

on #46 Removing script name and file shortcut from bottom of menu. ([on GitHub](https://github.com/p-e-w/argos/issues/46#issuecomment-388542769))

> Duplicate of #35.

## 2018-05-12 09:21: comment

on #45 Unable to run "top" plugin ([on GitHub](https://github.com/p-e-w/argos/issues/45#issuecomment-388542362))

> As @garymoon said, the current `top` plugin requires the latest version of Argos in order to work.
> 
> I have submitted that version to extensions.gnome.org for review **four weeks ago,** but it has not been reviewed thus far. There are [*hundreds* of unreviewed extensions](https://extensions.gnome.org/review/) in the review queue, and it seems that not a single extension has been approved in several months.
> 
> Just another episode in the long history of GNOME maintainers' disregard for Shell Extensions, and those who make them.

## 2018-04-15 14:29: comment

on #41 Multiple mutt profiles ([on GitHub](https://github.com/p-e-w/argos/issues/41#issuecomment-381410803))

> While I know nothing about Mutt, it seems clear that whatever is going on here must be an issue with that program, the shell, or your environment. Argos does a simple process launch, that's all.
> 
> Please feel free to reopen this issue if you have reason to believe that the problem lies indeed with Argos itself, rather than another factor out of its control.

## 2018-04-15 14:19: comment

on #42 Add Some Way to Donate to You ([on GitHub](https://github.com/p-e-w/argos/issues/42#issuecomment-381410164))

> It's great to hear that you like this project!
> 
> I neither seek nor accept donations for my open source work. Knowing that what I build is of use to others is the only reward I care about. That being said, if you want to help Argos flourish, you can:
> 
> 1. Tell others about it!
> 2. Share your Argos plugins [on the Wiki](https://github.com/p-e-w/argos/wiki).
> 
> Cheers :)

## 2018-04-08 09:50: comment

on #19 Issue with top viewer ([on GitHub](https://github.com/p-e-w/argos/issues/19#issuecomment-379536920))

> I just published an updated version of the `top` viewer, but without the fix suggested above. The reason I'm not including this yet is that IMO the real problem here is that those "bar charts" containing the pipe character appear in the output in the first place.
> 
> On my system, `top` doesn't show these in the output. Does anyone know under what circumstances these bars are shown (and how to disable them)?

## 2018-04-08 09:39: comment

on #13 Repo For Argos modded scripts ([on GitHub](https://github.com/p-e-w/argos/issues/13#issuecomment-379536203))

> Dear friends of Argos,
> 
> in the past weeks I have fixed some long-standing issues and added new capabilities to Argos (see the commit log for details). I intend to submit an update to extensions.gnome.org soon, but would like some confirmation first that everything still works as expected, particularly on older versions of GNOME Shell.
> 
> If you have a few minutes to spare, you would help me greatly by [manually installing the latest Argos](https://github.com/p-e-w/argos#manually) from master and testing your plugins, then dropping a quick comment with the result in this thread, mentioning your GNOME Shell version.
> 
> Thanks!

## 2018-04-08 09:26: comment

on #24 Idea for less CPU load ([on GitHub](https://github.com/p-e-w/argos/issues/24#issuecomment-379535368))

> This is now possible! See the updated ["`top` viewer"](https://github.com/p-e-w/argos#top-viewer) for an example.

## 2018-04-08 09:18: comment

on #40 [Feauture Request] option for disable refresh menu when  is opened ([on GitHub](https://github.com/p-e-w/argos/issues/40#issuecomment-379534767))

> Duplicate of #29.

## 2018-04-08 09:09: comment

on #39 Fullscreen game stutters when extension refreshes ([on GitHub](https://github.com/p-e-w/argos/issues/39#issuecomment-379534180))

> Argos adds and removes panel menus using the official GNOME Shell APIs, that's all. It works the same way as all other GNOME Shell extensions that do that.
> 
> Thus any problem of this type is necessarily a bug in GNOME Shell, or the window manager, or another program.

## 2018-04-08 08:59: comment

on #38 Trigger action with click on panel icon? ([on GitHub](https://github.com/p-e-w/argos/issues/38#issuecomment-379533353))

> If a [`+` is placed in the filename](https://github.com/p-e-w/argos#filename-format), Argos will refresh the plugin when the button is clicked.
> 
> I have no plans to add any other actions since the button already has the "open menu" role by default.

## 2018-04-08 08:52: comment

on #32 custom from list commands as shortcut ([on GitHub](https://github.com/p-e-w/argos/issues/32#issuecomment-379532887))

> I still don't understand, and since @dmitry-saritasa's and @Hippyjake's interpretations differ, it seems I'm not the only one. Closing.

## 2018-03-04 09:33: comment

on #8 Add keyboard shortcuts ([on GitHub](https://github.com/p-e-w/argos/issues/8#issuecomment-370214790))

> Amazingly, someone seems to have found a way to get Mutter to bind keys directly: https://superuser.com/a/1182899
> 
> This might mean that adding this feature is now possible after all!

## 2018-03-04 09:21: comment

on #32 custom from list commands as shortcut ([on GitHub](https://github.com/p-e-w/argos/issues/32#issuecomment-370214169))

> Please explain your issue in more detail. I have no idea what is being asked here.

## 2018-03-04 09:15: comment

on #33 Limitation for sudo? ([on GitHub](https://github.com/p-e-w/argos/issues/33#issuecomment-370213836))

> Whatever the issue is here, it has nothing to do with Argos. Argos runs executable files, that's all. It doesn't care whether those files in turn invoke `sudo`, or `top`, or any other program.
> 
> The "Buggy client" warning shown above is a GTK+ bug that has been around forever, and has nothing to do with Argos either.

## 2018-03-04 09:04: comment

on #29 Refresh closes submenus ([on GitHub](https://github.com/p-e-w/argos/issues/29#issuecomment-370213223))

> I have come to the conclusion that this isn't a bug after all but the intended behavior. Argos doesn't really *update* the menu on refresh, it recreates it from scratch. The newly created menu can look similar to the previous one, or completely different, or anything in between. Thus there is no state to be preserved across updates, as in general, there is no meaningful way to say that an item or submenu is "the same" as it was before the update.

## 2018-03-04 08:54: comment

on #26 Taking actions on mouse scroll ([on GitHub](https://github.com/p-e-w/argos/issues/26#issuecomment-370212686))

> I have decided not to implement this as I actually consider scroll actions on a clickable button to be a UX anti-pattern (despite GNOME itself doing this for volume control).

## 2018-03-04 08:50: comment

on #17 Allow refresh from command line ([on GitHub](https://github.com/p-e-w/argos/issues/17#issuecomment-370212475))

> Closing since the underlying issue (#7) has been fixed.

## 2018-03-04 08:45: comment

on #13 Repo For Argos modded scripts ([on GitHub](https://github.com/p-e-w/argos/issues/13#issuecomment-370212186))

> I have opened up the Wiki for editing. The Wiki is now the official place for listing Argos plugins; please add your plugins there.

## 2018-03-04 08:39: comment

on #34 Where to find additional icon names? ([on GitHub](https://github.com/p-e-w/argos/issues/34#issuecomment-370211857))

> All icon names available on the system can be found by running `gtk3-icon-browser`. I have added this information to the README.
> 
> I have also opened the Wiki for editing as suggested.

## 2018-03-04 08:33: comment

on #7 refresh=true should run after bash=command finishes ([on GitHub](https://github.com/p-e-w/argos/issues/7#issuecomment-370211572))

> This is now fixed on master.

## 2018-02-25 09:57: comment

on #11 Not working in GNOME Shell 3.14 ([on GitHub](https://github.com/p-e-w/argos/issues/11#issuecomment-368296958))

> This is now fixed on master. Thanks again to @vaporup for identifying the source of the problem.

## 2018-02-17 09:04: comment

on #37 FYI: Argos is featured in German tech magazine ([on GitHub](https://github.com/p-e-w/argos/issues/37#issuecomment-366427976))

> Thanks for letting me know, I had no idea!

## 2018-02-17 09:00: comment

on #36 Do not start backup files as plugin ([on GitHub](https://github.com/p-e-w/argos/issues/36#issuecomment-366427791))

> Argos only runs executable files. If an editor makes a backup *with the executable bit set* I would consider this a serious bug in the editor with potential security implications.
> 
> Nevertheless, expanding the criteria for plugin file exclusion is something I might look into at some point.

## 2018-02-17 08:50: comment

on #35 Improvement? ([on GitHub](https://github.com/p-e-w/argos/issues/35#issuecomment-366427324))

> This has been requested before (can't seem to find the issue ATM). Argos' filename-based "configuration" limits the number of plugin-level options it can sensibly provide. I will therefore not implement this option.

## 2018-02-11 13:26: comment

on #11 Not working in GNOME Shell 3.14 ([on GitHub](https://github.com/p-e-w/argos/issues/11#issuecomment-364751523))

> I'm still a bit on the fence about actually merging @vaporup's fix. To be honest, including 3.14 in `metadata.json` was more of an oversight than anything else. I never had any real intention to support 3.14, which is now well over three years old and long precedes GNOME's extension API stability announcement.
> 
> So in a sense, the intended "fix" is to just remove 3.14 from the list of supported versions. Obviously, some people still use 3.14 and want Argos to work for them but then the patch introduces an ugly "version switch" that Argos has avoided until now. Fortunately, the patch is easy to apply locally so I don't feel much pressure to make it part of an official release.
> 
> As for project activity, I'm not a fan of the idea that a project is dead unless it sees regular updates. Argos is stable and feature complete, and I use it every single day without issues. I'm interested in adding some of the functionality BitBar is working on (stdout streaming) to Argos eventually, but likely not anytime soon and I don't consider any of the open bugs (including this one) nearly problematic enough to warrant a hotfix. But the only way this project will ever be abandoned is if I stop using Argos myself, which seems unlikely because it is very useful to me. Feel free to fork and experiment!

## 2018-02-03 06:31: comment

on #31 RangeError: invalid language tag: C ([on GitHub](https://github.com/p-e-w/argos/issues/31#issuecomment-362784739))

> This is not the issue tracker for the system-monitor extension.

## 2017-09-30 04:31: comment

on #28 Ability to use functions in bash ([on GitHub](https://github.com/p-e-w/argos/issues/28#issuecomment-333282583))

> This is impossible, because there are two entirely separate contexts here: The executable run by Argos (which can be anything, even a binary) and the command passed to a (separate) Bash shell. The fact that the executable happens to be written in Bash as well is purely coincidental.

## 2017-09-30 04:16: comment

on #27 Ability to change button name after adding context ([on GitHub](https://github.com/p-e-w/argos/issues/27#issuecomment-333282040))

> Update as part of the timed refresh cycle, or in reaction to the user clicking an item?

## 2017-09-30 04:03: comment

on #13 Repo For Argos modded scripts ([on GitHub](https://github.com/p-e-w/argos/issues/13#issuecomment-333281547))

> @fadeouter: That weather extension is... amazing. I am awed by your SVG wizardry!
> 
> A quick note to the "Argos community": Although there hasn't been an update in a while, Argos is most definitely *not* abandoned, and I am planning to make some small tweaks soon, as well as possibly add some new features later.
> 
> Also, in the future, Argos will be even more awesome than it is today, because **color emoji support has landed in the GNOME stack!!!!!** This means that any number of multicolor icons can be inlined in menu items by referencing their name and might allow scripts like the weather extension above to be dramatically simplified at some point.

## 2017-07-23 12:35: comment

on #27 Ability to change button name after adding context ([on GitHub](https://github.com/p-e-w/argos/issues/27#issuecomment-317250040))

> I'm afraid I don't understand what you mean. Can you give an example of what you are trying to achieve?

## 2017-07-23 12:31: comment

on #16 Allow to draw multiple images in one line and an option to disable image centering ([on GitHub](https://github.com/p-e-w/argos/issues/16#issuecomment-317249827))

> I have decided not to implement this because it would undoubtedly complicate the code a lot and I only see niche benefits so I don't believe it worth the additional complexity.

## 2017-07-23 12:25: comment

on #25 Cinnamon Desktop ([on GitHub](https://github.com/p-e-w/argos/issues/25#issuecomment-317249518))

> I have no experience with Cinnamon extensions so I am hoping someone else will answer this.

## 2017-06-25 14:28: comment

on #20 Speed concerns ([on GitHub](https://github.com/p-e-w/argos/issues/20#issuecomment-310905804))

> Closing because I'm unable to reproduce the problem.

## 2017-05-27 05:17: comment

on #23 Way to accept input from user ([on GitHub](https://github.com/p-e-w/argos/issues/23#issuecomment-304428628))

> Yes, it is possible, if slightly tricky:
> 
> 1. On click, run an external script (`bash` attribute)
> 2. That script prompts the user for input
> 3. In response to the input, the script *modifies the Argos plugin script*, e.g. by appending the line you want
> 4. Argos will detect the modification automatically and reload the plugin
> 
> I have no plans to add input handling to Argos itself.

## 2017-05-21 13:30: comment

on #21 How can I call a bash function? ([on GitHub](https://github.com/p-e-w/argos/issues/21#issuecomment-302936852))

> The problem is that you are declaring `myfunc` in your script and then launching a separate instance of Bash expecting the function to be defined there.
> 
> You can try adding
> 
> ```
> export -f myfunc
> ```
> 
> which is what you would do to make `myfunc` available to subshells, but even that is unlikely to work because the "subshell" is not hosted by your Bash instance but by a newly spawned terminal process.
> 
> The only way that is sure to work is to make the function declaration part of the `bash` parameter value. To avoid long lines in your script, you can put that part in a variable and expand it in the `echo` string.

## 2017-05-13 18:46: comment

on #11 Not working in GNOME Shell 3.14 ([on GitHub](https://github.com/p-e-w/argos/issues/11#issuecomment-301267123))

> > Are there any updates on this issue / will there be a fix for it?
> 
> Not from me most likely, as I don't run GNOME Shell 3.14 and have no idea what line of code is causing this problem. If this is still unresolved a few months from now I am probably just going to remove support for 3.14.

## 2017-05-13 18:39: comment

on #20 Speed concerns ([on GitHub](https://github.com/p-e-w/argos/issues/20#issuecomment-301266752))

> I can't reproduce this on GNOME Shell 3.22. Even if I place `sleep 60` in a script it doesn't block the shell at all although it takes a minute to execute.

## 2017-05-06 05:18: comment

on #20 Speed concerns ([on GitHub](https://github.com/p-e-w/argos/issues/20#issuecomment-299616708))

> I suspect this is an issue with either the script or some other system-specific problem. Argos doesn't block, it uses asynchronous calls everywhere. On every system I've tested, scripts load instantly. The menu widgets created by Argos are the same as used by any other extension.
> 
> What version of GNOME Shell are you on? What is the output of the script when run from the console?

## 2017-04-29 14:21: comment

on #18 Customize button refresh time ([on GitHub](https://github.com/p-e-w/argos/issues/18#issuecomment-298171897))

> Good idea!

## 2017-04-29 14:18: comment

on #19 Issue with top viewer ([on GitHub](https://github.com/p-e-w/argos/issues/19#issuecomment-298171735))

> @Jomik: You appear to be using a custom GNOME Shell theme. How does it look with the default theme?
> 
> Also, what is the output when running the script in a terminal?

## 2017-04-23 16:26: comment

on #13 Repo For Argos modded scripts ([on GitHub](https://github.com/p-e-w/argos/issues/13#issuecomment-296454866))

> Given the small user base Argos has at the moment, I'm not sure the overhead of a separate repository is warranted just yet.
> 
> If you have scripts to share, why don't you just post them in this issue for now? If a certain number of Argos-specific scripts accumulate this way, we can move them to a more suitable place eventually.

## 2017-04-23 16:20: comment

on #15 Not really an issue, but a plea for help ([on GitHub](https://github.com/p-e-w/argos/issues/15#issuecomment-296454466))

> Cool! Closing this issue then.

## 2017-04-16 15:22: comment

on #15 Not really an issue, but a plea for help ([on GitHub](https://github.com/p-e-w/argos/issues/15#issuecomment-294357216))

> @Hippyjake: `refresh=true` should definitely work. What is the output of your script, when run from the terminal?

## 2017-04-16 15:18: comment

on #16 Allow to draw multiple images in one line and an option to disable image centering ([on GitHub](https://github.com/p-e-w/argos/issues/16#issuecomment-294357039))

> Do you have a syntax in mind for multiple images in the same line?

## 2017-04-16 15:14: comment

on #14 Sub Menues not working ([on GitHub](https://github.com/p-e-w/argos/issues/14#issuecomment-294356805))

> > You say in your readme it is a problem with gnome 3.22, but i don't think so. on Gnome 3.24 its also not working 😉
> 
> Here's what the README actually says (emphasis added):
> 
> > While Argos supports nested submenus *in principle*, GNOME Shell does not render them correctly **as of version 3.22.**
> 
> What this means is that GNOME Shell 3.22 does not support nested submenus. Nowhere is it claimed that later versions do, and indeed as you have found they do not.
> 
> This is a bug/limitation in GNOME Shell and has nothing to do with how Argos renders menu items. As noted [here](https://github.com/p-e-w/argos/issues/6#issuecomment-287654940), it can be worked around with monkey patching, but I have no intention of doing that.

## 2017-04-09 16:31: comment

on #10 [request] Examples ([on GitHub](https://github.com/p-e-w/argos/issues/10#issuecomment-292796385))

> Sorry to have to disappoint you both... those scripts don't actually exist. They were simply Python two-liners that output random numbers for the purpose of making an interesting screencast. I implemented none of the suggested functionality (the email senders kind of give that away...).
> 
> That being said, it is definitely possible to create all these scripts for real. The [BitBar plugins repository](https://github.com/matryer/bitbar-plugins) has many similar scripts that actually work.

## 2017-04-09 16:21: comment

on #12 Add to AlternativeTo ([on GitHub](https://github.com/p-e-w/argos/issues/12#issuecomment-292795787))

> Thanks!

## 2017-04-09 16:17: comment

on #9 Global app menu ([on GitHub](https://github.com/p-e-w/argos/issues/9#issuecomment-292795558))

> That would be difficult to do with Argos because you would want to react when the foreground application changes, while Argos plugins are either static or refresh at a fixed time interval.
> 
> Incidentally, have you seen my project [Plotinus](https://github.com/p-e-w/plotinus)? It's something like a (searchable) global menu for GTK+ 3.

## 2017-04-09 16:11: comment

on #6 Possibly an easier way to load images async? ([on GitHub](https://github.com/p-e-w/argos/issues/6#issuecomment-292795194))

> > I don't see that as a bug. There just isn't any more room on the screen. Where is the menu suppose to open up to?
> 
> Ideally the menu would scroll vertically, like the Bookmarks menu in Firefox. At a minimum, it should indicate visually that there are additional menu items that can't be displayed, perhaps with an ellipsis somewhere.

## 2017-03-25 05:47: comment

on #6 Possibly an easier way to load images async? ([on GitHub](https://github.com/p-e-w/argos/issues/6#issuecomment-289191029))

> > Be aware though that nested menus totally messes up scrollbars.
> 
> Yeah, I noticed that too. There is also another bug: When the menu already fills the screen height, clicking submenu headers doesn't open the submenus.
> 
> I love GNOME because of its amazing visual design. IMO, GNOME Shell is the single most beautiful desktop available today. It looks better than macOS, better than Windows, better than Plasma, Unity, MATE, Cinnamon... the clean appearance of both desktop and windows is as close to perfection as I've ever seen, even with everything left to its default settings.
> 
> However, it's hard to overlook GNOME's colossal shortcomings as a platform for developers. Breaking every single extension every six months for five years is a slap in the face for everyone that invested time creating an extension. Fortunately, this nonsense ends with GNOME 3.24 at last. Of course, there is still no proper API documentation for Gjs, among other problems.

## 2017-03-25 05:24: issue

#11 Not working in GNOME Shell 3.14 ([on GitHub](https://github.com/p-e-w/argos/issues/11))

> Several people have reported that in GNOME Shell 3.14, this error is thrown:
> 
> ```
> Error: Expected type flags for Argument 'flags' but got type 'undefined'"
> ```

## 2017-03-25 05:17: comment

on #10 [request] Examples ([on GitHub](https://github.com/p-e-w/argos/issues/10#issuecomment-289189905))

> Have you seen the ["Examples" section in the README](https://github.com/p-e-w/argos#examples)? Every screenshot there is actually accompanied by the source code of the script.

## 2017-03-25 05:12: comment

on #9 Global app menu ([on GitHub](https://github.com/p-e-w/argos/issues/9#issuecomment-289189751))

> Not sure what you mean... can you give more details or an example/screenshot of what you want to create?

## 2017-03-25 05:06: comment

on #6 Possibly an easier way to load images async? ([on GitHub](https://github.com/p-e-w/argos/issues/6#issuecomment-289189546))

> Nice one, I was wondering whether someone had already implemented this themselves. 👍
> 
> I'm not going to add this though. This is a bug in GNOME Shell, not in Argos. It should be fixed in GNOME Shell. A one-liner workaround would probably be OK to add, but 120 lines of additional maintenance burden is another matter.
> 
> Have you considered upstreaming that code to GNOME Shell?

## 2017-03-25 04:56: comment

on #8 Add keyboard shortcuts ([on GitHub](https://github.com/p-e-w/argos/issues/8#issuecomment-289189182))

> That would probably work, but I'm not going to implement it that way. Two-level shortcuts break standard GNOME UX. No other shortcut in GNOME or any modern GNOME app works that way. It's clear that the correct UX is to be able to assign any shortcut to any item without prefix namespacing. Nobody really wants a shortcut like `Super+Alt+A Ctrl+S`.
> 
> Shortcut *conflicts*, on the other hand, are something that I'm not the least worried about. Given that the user sets up those shortcuts, conflicts are the user's responsibility to know about and avoid. GNOME already has configurable shortcuts for window management and such. They are not prefixed, and if modified can conflict with anything. If a conflict arises, the user just edits the script and that's it.
> 
> To be clear, I really want this feature, but only if it can be implemented cleanly without artificial restrictions like not being able to assign any shortcut you want. Unfortunately, an omission in the GNOME Shell API stands in the way. Argos is not the only extension hampered by this problem. The solution is to add the missing API to GNOME Shell and then use it in Argos.

## 2017-03-19 15:50: comment

on #8 Add keyboard shortcuts ([on GitHub](https://github.com/p-e-w/argos/issues/8#issuecomment-287625747))

> **Short answer:** This isn't possible in GNOME Shell.
> 
> **Long answer:** This *is* possible in GNOME Shell, but only with a hack that is so breathtakingly ugly that I just can't decide whether I want it in the code. See [this](https://github.com/rliang/gnome-shell-keybinder/issues/1) for details.

## 2017-03-19 15:44: comment

on #7 refresh=true should run after bash=command finishes ([on GitHub](https://github.com/p-e-w/argos/issues/7#issuecomment-287625362))

> Marking this as a bug as it deviates from the BitBar specification.

## 2017-03-19 15:40: comment

on #6 Possibly an easier way to load images async? ([on GitHub](https://github.com/p-e-w/argos/issues/6#issuecomment-287625082))

> `image` is a Base64-encoded image file, not an image URI. The code has really nothing to do with asynchronous loading, but thanks for the input 😄

## 2017-03-19 15:34: comment

on #5 Question about the bitbar stock ticker ([on GitHub](https://github.com/p-e-w/argos/issues/5#issuecomment-287624620))

> > I experimented with the .. a bit, but was unable to move the stock quotes to the left of the clock.
> Should that be stocks.5m..py?
> 
> No, `stocks.c..py` is correct, as documented in the README. If it isn't working for you, I suspect there might again be other extensions interfering. Unfortunately, there is no way to prevent this in general, as GNOME Shell extensions are essentially monkey-patches and not isolated from each other at all.

## 2017-03-12 17:54: comment

on #5 Question about the bitbar stock ticker ([on GitHub](https://github.com/p-e-w/argos/issues/5#issuecomment-285961619))

> Indeed something strange is going on here. Could you provide more details about your setup? I see what appear to be a nonstandard Shell theme and several other extensions.
> 
> It looks like there might simply not be enough horizontal space for the menu buttons to expand and show the title. You could test this by renaming `stocks.py` to `stocks.c..py` (note the two successive dots) to move the button to the left of the clock where it should have more breathing room, or by disabling some of the other extensions.
> 
> Note also that if the name of the script is `stocks.py`, it will not update at regular intervals. To have a practical stock ticker you probably want `stocks.5m.py` or something similar.

## 2017-03-12 17:34: comment

on #4 Submit to extensions.gnome.org ([on GitHub](https://github.com/p-e-w/argos/issues/4#issuecomment-285960181))

> @vanous:
> 
> > Is there a way to have refresh=true also on the top "icon/item", so when i click on actual item in the menu bar, the script is re-run?
> 
> No, for semantic reasons. The widget added to the panel is a menu button. Clicking that button opens the menu and having it do anything else in addition to that breaks a decades-old UX pattern.
> 
> However, in most cases, setting the script to auto-refresh should make this unnecessary anyway.
> 
> > Is there a way to have some kind of menu overflow/scroll?
> 
> AFAIK, GNOME Shell does not support that. Either way, this is the job of the toolkit. Argos just creates standard GNOME Shell menus and they do and should behave like all other menus on the system.
> 
> > What about plugins, where is the best to submit, to BitBar or are you planning to have your own plugin repo?
> 
> Any plugin that runs on macOS also should be submitted to BitBar because that's where most of the interested community is. If you have written a plugin that is specific to Linux, perhaps you would like to open an issue thread here where you and others can post such plugins for now. If there turn out to be many of them, perhaps moving them to an external location such as a separate repository might be considered.
> 
> > Lastly, where to ask for advice like this? IRC? Forum? Here?
> 
> I'm fine with questions simply being posted on this issue tracker.
> 
> Thank you for your interest! 👍

## 2017-03-05 03:51: issue

#4 Submit to extensions.gnome.org ([on GitHub](https://github.com/p-e-w/argos/issues/4))

> (empty)

## 2017-03-05 03:46: comment

on #3 Image instead of icon ([on GitHub](https://github.com/p-e-w/argos/issues/3#issuecomment-284203116))

> The `image` attribute expects not a path but a Base64-encoded image file (see the "Value" column [here](https://github.com/p-e-w/argos#display)).
> 
> This is first and foremost because that's what BitBar does (which Argos aims to be compatible with), but also has the advantage that it allows images to be embedded in the shell script, making scripts self-contained.
> 
> There is actually an example demonstrating use of the `image` attribute [in the README](https://github.com/p-e-w/argos#launchersh). When using the `base64` command line tool, be sure to always add `-w 0` as an argument to disable wrapping.

## 2017-03-02 02:53: comment

on #2 Questions ([on GitHub](https://github.com/p-e-w/argos/issues/2#issuecomment-283540929))

> > How does `dropdown` attribute work?
> 
> The same way it does in BitBar. If there are multiple "button lines" (lines before the first separator), *two* things happen: The button cycles between them every 3 seconds, and a dropdown menu item is created for each.
> 
> Setting the `dropdown` attribute to `false` on a line skips the second part and no dropdown item is created for the line. To do the reverse and create a dropdown item without cycling the line in the button, just place it after the first separator.
> 
> The widget added to the panel is a dropdown menu button, so disabling the menu entirely doesn't really make sense. The dropdown menu is hidden by default – if you don't want to see it, I guess the "fix" is to simply not click on the button.
> 
> > The name of the script is always visible in dropdown menu, can it be hidden?
> 
> Not currently, no. Clicking on the name brings up the script in a text editor, where it can be live-edited which is a very convenient feature. The problem with making this configurable is that it is an attribute of the entire plugin, not of any particular output line. The only way to add plugin-level configuration options is to put them in the filename, and the format is already complicated enough so I don't want to extend it without a very good reason.
> 
> BitBar actually has the same issue, except that it adds *five* additional items to each dropdown menu instead of just one. The way plugins work limits global configurability, which is the flip side of how easy they are to use.

## 2017-01-14 08:23: comment

on #1 README screenshots ([on GitHub](https://github.com/p-e-w/argos/issues/1#issuecomment-272610140))

> ![screencast](https://cloud.githubusercontent.com/assets/2702526/21953508/7463004c-da5f-11e6-99e1-b8db1167c071.gif)
> 
> ![shell_log](https://cloud.githubusercontent.com/assets/2702526/21953515/8d79c9b2-da5f-11e6-97eb-658a5e10854b.png)
> 
> ![launcher](https://cloud.githubusercontent.com/assets/2702526/21953517/9e5c08e4-da5f-11e6-8ae8-f9edc57aa83e.png)
> 
> ![launcher_python](https://cloud.githubusercontent.com/assets/2702526/21953520/b6112244-da5f-11e6-88b0-1d8cd61e5198.png)
> 
> ![top](https://cloud.githubusercontent.com/assets/2702526/21953525/e30d340e-da5f-11e6-9ed3-cc10a067d515.gif)
> 
> ![ping_argos](https://cloud.githubusercontent.com/assets/2702526/21953530/fe8ac58e-da5f-11e6-8571-f0bc722d30a1.png)
> 
> ![ping_bitbar](https://cloud.githubusercontent.com/assets/2702526/21953532/0b7956de-da60-11e6-9e73-067755cb326d.png)
> 
> ![stocks_argos](https://cloud.githubusercontent.com/assets/2702526/21953535/1b93fc0e-da60-11e6-8bb0-7eb349045230.png)
> 
> ![stocks_bitbar](https://cloud.githubusercontent.com/assets/2702526/21953537/29818494-da60-11e6-9df0-becf03a42553.png)
> 
> ![worldclock_argos](https://cloud.githubusercontent.com/assets/2702526/21953541/41388042-da60-11e6-99dc-770d0b6a668a.png)
> 
> ![worldclock_bitbar](https://cloud.githubusercontent.com/assets/2702526/21953545/4d946c3e-da60-11e6-863c-552ee2ab9282.png)
> 
> ![unicorn_argos](https://cloud.githubusercontent.com/assets/2702526/21953550/68297b98-da60-11e6-9823-c76340527330.png)
> 
> ![unicorn_bitbar](https://cloud.githubusercontent.com/assets/2702526/21953552/75dc46f8-da60-11e6-9f61-53464281876c.png)
> 
> ![ansi_argos](https://cloud.githubusercontent.com/assets/2702526/21953553/911d790a-da60-11e6-92a1-b6e20d423f72.png)
> 
> ![ansi_bitbar](https://cloud.githubusercontent.com/assets/2702526/21953559/a2c26b52-da60-11e6-9e0e-1be3550a2116.png)

## 2016-12-18 17:25: issue

#1 README screenshots ([on GitHub](https://github.com/p-e-w/argos/issues/1))

> ![header](https://cloud.githubusercontent.com/assets/2702526/21295125/68218a42-c574-11e6-98ba-6d8add0efb9e.png)
> 
> ![demo](https://cloud.githubusercontent.com/assets/2702526/21295128/82841be8-c574-11e6-8b7b-fd85da671e82.png)
> 
> ![ping_argos](https://cloud.githubusercontent.com/assets/2702526/21295133/985a0964-c574-11e6-9e43-f568b40e0904.png)
> 
> ![ping_bitbar](https://cloud.githubusercontent.com/assets/2702526/21295134/a3950144-c574-11e6-906c-4d440463c5cf.png)
> 
> ![stocks_argos](https://cloud.githubusercontent.com/assets/2702526/21295138/b57dcbb6-c574-11e6-8389-8fcf6179e7f0.png)
> 
> ![stocks_bitbar](https://cloud.githubusercontent.com/assets/2702526/21295146/d7786960-c574-11e6-9767-39f914f66fdc.png)
> 
> ![worldclock_argos](https://cloud.githubusercontent.com/assets/2702526/21295153/e8cc4d9e-c574-11e6-9f3f-d5e6d288b60b.png)
> 
> ![worldclock_bitbar](https://cloud.githubusercontent.com/assets/2702526/21295156/f62936b4-c574-11e6-8a18-19f06647f26e.png)

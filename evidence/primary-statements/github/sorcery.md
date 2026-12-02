# sorcery: his posts

51 posts by Weidmann, newest first. [All repositories](README.md)

## 2025-08-10 11:18: comment

on #9 Option to run script only when response is complete ([on GitHub](https://github.com/p-e-w/sorcery/issues/9#issuecomment-3172556175))

> No, that's a separate issue. I have no plans to add support for non-streaming setups at the moment.

## 2025-07-15 14:59: comment

on #12 Scripts don't seem to trigger ([on GitHub](https://github.com/p-e-w/sorcery/issues/12#issuecomment-3073979847))

> I find it impossible to believe that Gemini can't write numbers (the idea is absurd) and I don't understand what changes you made to the code.
> 
> More importantly, issues are not the place to dump hundreds of lines of source code. That's what pull requests are for. Feel free to open one, but there would have to be more explanation than what you provided here for me to consider merging it.

## 2025-05-24 09:47: comment

on #12 Scripts don't seem to trigger ([on GitHub](https://github.com/p-e-w/sorcery/issues/12#issuecomment-2906711546))

> I have confirmed that both text completion and chat completion are working with the latest ST version, 1.12.14, and the llama.cpp server.
> 
> Check the raw prompts that are being sent to the backend. Do they contain the Sorcery instructions (which start with "!!! IMPORTANT !!!")?

## 2025-05-24 09:32: comment

on #11 Basic implementation of STscript commands ([on GitHub](https://github.com/p-e-w/sorcery/pull/11#issuecomment-2906699171))

> @bolmin70 
> 
> I had to revert this PR as simply loading the changes into VSCode revealed several problems:
> 
> * The calls to `registerSlashCommand` don't match the signature. No idea what the last two parameters are intended to do.
> * `registerSlashCommand` is deprecated. This is documented in https://docs.sillytavern.app/for-contributors/writing-extensions/#registering-slash-commands-new-way
> * `toastr` isn't imported and no import appears to be available.
> 
> Sorry for this, but I don't have time to untangle all of that, and I can't accept code that litters my IDE with errors. There were also a ton of remaining whitespace issues, even after all the ones I had already pointed out.

## 2025-05-24 09:22: pull request

#13 Revert "Basic implementation of STscript commands" ([on GitHub](https://github.com/p-e-w/sorcery/pull/13))

> Reverts p-e-w/sorcery#11

## 2025-05-24 09:03: comment

on #11 Basic implementation of STscript commands ([on GitHub](https://github.com/p-e-w/sorcery/pull/11#issuecomment-2906650154))

> Ok, I found some time to work on Sorcery today, so I'm merging this. Thanks!

## 2025-03-24 04:58: comment

on #11 Basic implementation of STscript commands ([on GitHub](https://github.com/p-e-w/sorcery/pull/11#issuecomment-2746887095))

> Are you planning to make any more changes here, or should I just merge this and build on top of it?

## 2025-03-18 13:35: review comment

on #11 Basic implementation of STscript commands, file main.js ([on GitHub](https://github.com/p-e-w/sorcery/pull/11#discussion_r2001067870))

> (Ironically, I don't see the purpose of the `/sorcery-enable`/`disable` commands, especially since you have to look up the ID before using them, at which point you can just click the toggle.)

## 2025-03-18 13:34: review comment

on #11 Basic implementation of STscript commands, file script.html ([on GitHub](https://github.com/p-e-w/sorcery/pull/11#discussion_r2001062996))

> No, that's ugly. Probably better to fix the width of the element, something like (untested):
> 
> ```css
> #sorcery-button .sorcery-id {
>     width: 3em;
> }
> ```
> 
> BTW, I'm now realizing that the leading `#` in the UI might mislead users into thinking they should add a hash to the IDs when running the commands. Not sure how big of an issue that is.

## 2025-03-18 13:30: review comment

on #11 Basic implementation of STscript commands, file main.js ([on GitHub](https://github.com/p-e-w/sorcery/pull/11#discussion_r2001055352))

> It would turn Sorcery into a more powerful version of QR that can also execute JavaScript.

## 2025-03-18 12:07: review comment

on #11 Basic implementation of STscript commands, file main.js ([on GitHub](https://github.com/p-e-w/sorcery/pull/11#discussion_r2000902000))

> You probably want to change `changeScriptState` to `getScript` or something (don't like that name much because it's similar to `addScript` but has different semantics), which returns a script object that you can then manipulate and takes care of the validation and notifications.

## 2025-03-18 12:00: review comment

on #11 Basic implementation of STscript commands, file style.css ([on GitHub](https://github.com/p-e-w/sorcery/pull/11#discussion_r2000891648))

> Missing semicolon.

## 2025-03-18 11:58: review comment

on #11 Basic implementation of STscript commands, file script.html ([on GitHub](https://github.com/p-e-w/sorcery/pull/11#discussion_r2000888720))

> When there are more than 10 scripts, the left sides of the condition inputs for scripts `#9` and `#10` will be misaligned, because the width of the label differs.

## 2025-03-18 11:52: review comment

on #11 Basic implementation of STscript commands, file main.js ([on GitHub](https://github.com/p-e-w/sorcery/pull/11#discussion_r2000876602))

> That makes sense in principle, but where else would that function be used?
> 
> In fact, I anticipate that the whole thing will need to be completely refactored to add support for `/sorcery-run` in order to avoid duplicating all that code again. This is probably not the right abstraction ATM.

## 2025-03-18 11:50: review comment

on #11 Basic implementation of STscript commands, file script.html ([on GitHub](https://github.com/p-e-w/sorcery/pull/11#discussion_r2000869849))

> This element leads to inconsistent positioning of successive condition inputs when the number of digits in the ID changes (such as between 9 and 10). That looks really bad. Do you have any ideas for fixing this?

## 2025-03-17 03:38: review (changes_requested)

on #11 Basic implementation of STscript commands ([on GitHub](https://github.com/p-e-w/sorcery/pull/11#pullrequestreview-2689035891))

> > As for the separate command to change global state of sorcery, I just thought it'd make the syntax more user-friendly, but you are right there are no conventions or other upsides related to that.
> 
> I think it's very user-friendly to have
> 
> ```
> /sorcery-disable
> ```
> 
> to disable Sorcery, and
> 
> ```
> /sorcery-disable 5
> ```
> 
> to disable the script with ID 5.
> 
> > Also I've been thinking of adding a parameter to the commands that the qr-set-on/off ones have - "visible=true/false" which decide if the command should generate the "toast" notifications or not.
> 
> Yes, that sounds necessary. It should be possible to run scripts silently. The parameter name `visible` is really bad for this, but if other parts of ST use that it's probably best to use it anyway.
> 
> Also, what about `/sorcery-run [scriptId]`?

## 2025-03-17 03:30: review comment

on #11 Basic implementation of STscript commands, file style.css ([on GitHub](https://github.com/p-e-w/sorcery/pull/11#discussion_r1997881394))

> Scope these within `#sorcery-button` like the other style rules in order to prevent polluting the rest of the application.

## 2025-03-17 03:29: review comment

on #11 Basic implementation of STscript commands, file script.html ([on GitHub](https://github.com/p-e-w/sorcery/pull/11#discussion_r1997880765))

> Fix the EOF please.

## 2025-03-17 03:28: review comment

on #11 Basic implementation of STscript commands, file main.js ([on GitHub](https://github.com/p-e-w/sorcery/pull/11#discussion_r1997880490))

> What does this return statement do?

## 2025-03-16 14:13: review comment

on #11 Basic implementation of STscript commands, file main.js ([on GitHub](https://github.com/p-e-w/sorcery/pull/11#discussion_r1997627948))

> See above regarding comments.

## 2025-03-16 14:13: review comment

on #11 Basic implementation of STscript commands, file main.js ([on GitHub](https://github.com/p-e-w/sorcery/pull/11#discussion_r1997627919))

> Comments should explain what the code does, not repeat the code. "Register the slash commands" followed by `registerSlashCommand` is just noise.

## 2025-03-16 14:07: review (changes_requested)

on #11 Basic implementation of STscript commands ([on GitHub](https://github.com/p-e-w/sorcery/pull/11#pullrequestreview-2688704557))

> > I decided to make a separate enable and disable command to be inline with the /qr-set-on and /qr-set-off commands, which work on a similar basis and are part of the core package.
> 
> Ok, I didn't realize that's an established convention. This is fine then. I prefer the name `sorcery-enable` to `sorcery-script-on`, because it's shorter and matches the language in the UI.
> 
> > As for the the command to enable/disable sorcery globally, in my opinion it should be separate.
> 
> Is that also a convention established by core? Because that doesn't really make sense to me. What's the upside of having separate commands?

## 2025-03-16 14:05: review comment

on #11 Basic implementation of STscript commands, file style.css ([on GitHub](https://github.com/p-e-w/sorcery/pull/11#discussion_r1997626056))

> No hardcoded colors.

## 2025-03-16 14:02: review comment

on #11 Basic implementation of STscript commands, file style.css ([on GitHub](https://github.com/p-e-w/sorcery/pull/11#discussion_r1997625496))

> What is the purpose of using flexbox here? What happens without it?

## 2025-03-16 14:01: review comment

on #11 Basic implementation of STscript commands, file script.html ([on GitHub](https://github.com/p-e-w/sorcery/pull/11#discussion_r1997625194))

> No need to initialize the `data-script-id` attribute here.

## 2025-03-16 14:00: review comment

on #11 Basic implementation of STscript commands, file main.js ([on GitHub](https://github.com/p-e-w/sorcery/pull/11#discussion_r1997624941))

> :fire:

## 2025-03-16 13:59: review comment

on #11 Basic implementation of STscript commands, file main.js ([on GitHub](https://github.com/p-e-w/sorcery/pull/11#discussion_r1997624842))

> There's a huge amount of code duplication between `enableScript` and `disableScript`. Extract the common elements to a helper function.

## 2025-03-16 13:57: review comment

on #11 Basic implementation of STscript commands, file main.js ([on GitHub](https://github.com/p-e-w/sorcery/pull/11#discussion_r1997624551))

> single quotes -> double quotes, like in the rest of the file.

## 2025-03-16 13:54: review comment

on #11 Basic implementation of STscript commands, file main.js ([on GitHub](https://github.com/p-e-w/sorcery/pull/11#discussion_r1997623657))

> This will also be true if `scriptId` is 0, which shouldn't happen, but seems a bit brittle.

## 2025-03-16 04:31: review (changes_requested)

on #11 Basic implementation of STscript commands ([on GitHub](https://github.com/p-e-w/sorcery/pull/11#pullrequestreview-2688507369))

> Please watch out for code style (blank lines, indentation, quotes etc.). It needs to match the rest of the code.
> 
> I'm on the fence for what the right command syntax is. Perhaps having a single `sorcery` command with subcommands is better than having `sorcery-enable`, `sorcery-disable` etc.
> 
> I would expect the `enable`/`disable` commands to enable/disable Sorcery globally when run without an argument.

## 2025-03-16 04:30: review comment

on #11 Basic implementation of STscript commands, file style.css ([on GitHub](https://github.com/p-e-w/sorcery/pull/11#discussion_r1997479030))

> Must end with newline per Unix conventions.

## 2025-03-16 04:27: review comment

on #11 Basic implementation of STscript commands, file main.js ([on GitHub](https://github.com/p-e-w/sorcery/pull/11#discussion_r1997478738))

> :fire:

## 2025-03-16 04:25: review comment

on #11 Basic implementation of STscript commands, file main.js ([on GitHub](https://github.com/p-e-w/sorcery/pull/11#discussion_r1997478281))

> :fire:

## 2025-03-16 04:24: review comment

on #11 Basic implementation of STscript commands, file main.js ([on GitHub](https://github.com/p-e-w/sorcery/pull/11#discussion_r1997478209))

> Indentation.

## 2025-03-16 04:23: review comment

on #11 Basic implementation of STscript commands, file style.css ([on GitHub](https://github.com/p-e-w/sorcery/pull/11#discussion_r1997478098))

> Don't hardcode colors, this will look wrong with a different theme.

## 2025-03-16 04:22: review comment

on #11 Basic implementation of STscript commands, file script.html ([on GitHub](https://github.com/p-e-w/sorcery/pull/11#discussion_r1997477992))

> :fire:

## 2025-03-16 04:21: review comment

on #11 Basic implementation of STscript commands, file main.js ([on GitHub](https://github.com/p-e-w/sorcery/pull/11#discussion_r1997477897))

> Wrong quotes.

## 2025-03-16 04:21: review comment

on #11 Basic implementation of STscript commands, file main.js ([on GitHub](https://github.com/p-e-w/sorcery/pull/11#discussion_r1997477842))

> This is not a clean way to find the element. Use a data attribute.

## 2025-03-16 04:19: review comment

on #11 Basic implementation of STscript commands, file main.js ([on GitHub](https://github.com/p-e-w/sorcery/pull/11#discussion_r1997477683))

> Use `function` blocks like the rest of the code.

## 2025-03-16 04:19: review comment

on #11 Basic implementation of STscript commands, file main.js ([on GitHub](https://github.com/p-e-w/sorcery/pull/11#discussion_r1997477637))

> :fire:

## 2025-03-16 04:18: review comment

on #11 Basic implementation of STscript commands, file main.js ([on GitHub](https://github.com/p-e-w/sorcery/pull/11#discussion_r1997477564))

> Unused

## 2025-03-02 07:58: issue

#10 Multiple copies of instructions are inserted into the prompt under some circumstances ([on GitHub](https://github.com/p-e-w/sorcery/issues/10))

> This is very difficult to reproduce reliably, but appears to happen e.g. when the SillyTavern instance is simultaneously being accessed from multiple browser windows.

## 2025-02-24 11:00: issue

#9 Option to run script only when response is complete ([on GitHub](https://github.com/p-e-w/sorcery/issues/9))

> Useful for things like automatically adding responses as World Info entries if they meet certain criteria.

## 2025-02-24 10:55: issue

#8 Make SillyTavern APIs accessible from JavaScript ([on GitHub](https://github.com/p-e-w/sorcery/issues/8))

> (empty)

## 2025-02-24 10:52: issue

#7 Support chat completion backends ([on GitHub](https://github.com/p-e-w/sorcery/issues/7))

> (empty)

## 2025-02-24 10:51: issue

#6 Allow controlling Sorcery using STscript commands ([on GitHub](https://github.com/p-e-w/sorcery/issues/6))

> (empty)

## 2025-02-19 09:05: comment

on #5 not activatable ([on GitHub](https://github.com/p-e-w/sorcery/issues/5#issuecomment-2667984392))

> What view is this? I can't find anything like it in my ST installation. Are you using an old version?

## 2025-02-16 16:58: issue

#4 Make instructions and regexes configurable from the UI ([on GitHub](https://github.com/p-e-w/sorcery/issues/4))

> (empty)

## 2025-02-16 16:57: issue

#3 Buttons to run scripts manually for easier testing ([on GitHub](https://github.com/p-e-w/sorcery/issues/3))

> (empty)

## 2025-02-16 16:56: issue

#2 Per-character control ([on GitHub](https://github.com/p-e-w/sorcery/issues/2))

> Make it possible to enable/disable specific scripts for specific characters.

## 2025-02-16 13:30: issue

#1 README screenshot + video ([on GitHub](https://github.com/p-e-w/sorcery/issues/1))

> ![Screenshot](https://github.com/user-attachments/assets/71c0d9e5-6784-499e-8b67-26d531deb15f)
> 
> https://github.com/user-attachments/assets/49ff8f62-2674-4062-b378-bc272d1212e1

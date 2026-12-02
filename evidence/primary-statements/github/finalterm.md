# finalterm: his posts

852 posts by Weidmann, newest first. [All repositories](README.md)

## 2015-09-12 06:46: comment

on #415 So what's the most promising successor? ([on GitHub](https://github.com/p-e-w/finalterm/issues/415#issuecomment-139733662))

> https://github.com/black-screen/black-screen gained traction last week, fulfilling my prediction that an Electron-based terminal emulator would appear. Unfortunately, it seems that its VT100 emulation capabilities are at least as buggy as Final Term's – yes, implementing terminal emulation is _that_ hard.

## 2015-05-17 16:23: comment

on #409 Solution to issue #408 ([on GitHub](https://github.com/p-e-w/finalterm/pull/409#issuecomment-102820084))

> Will this still build with GTK+ <= 3.4?

## 2015-05-17 16:18: comment

on #407 The terminal window gets smaller when changing the preferences ([on GitHub](https://github.com/p-e-w/finalterm/issues/407#issuecomment-102819850))

> This looks like a duplicate of https://github.com/p-e-w/finalterm/issues/152; do you have the latest version of Final Term?

## 2015-03-02 18:34: comment

on #394 Overwriting text, drop down don't auto close, no auto scroll ([on GitHub](https://github.com/p-e-w/finalterm/issues/394#issuecomment-76772796))

> The first issue is a duplicate of https://github.com/p-e-w/finalterm/issues/52.

## 2015-03-02 18:31: comment

on #405 Quake Mode Full Screen ([on GitHub](https://github.com/p-e-w/finalterm/issues/405#issuecomment-76772012))

> As for the "Quake mode full screen" part: No, that is currently not possible.

## 2015-03-02 18:07: comment

on #404 libcogl12 conflicts with libclutter ([on GitHub](https://github.com/p-e-w/finalterm/issues/404#issuecomment-76764969))

> > Apparantly, clutter is a toolkit built on cogl and has Vala bindings, so maybe migrate?
> 
> Not possible, because Final Term heavily depends on Clutter-only features.

## 2015-03-02 18:04: comment

on #403 Compilation error, conflicting libgees ([on GitHub](https://github.com/p-e-w/finalterm/issues/403#issuecomment-76764369))

> BTW, the weird edit note above is actually caused by BountySource... :smile:

## 2015-03-02 17:55: comment

on #396 Crash on launch (Ubuntu 14.04) ([on GitHub](https://github.com/p-e-w/finalterm/issues/396#issuecomment-76762575))

> Could be a GPU driver issue. I'm afraid I do not have a better guess given the information available.

## 2014-12-07 11:34: review comment

on #389 [DO NOT PULL] Issue #7 Selection and Copy, file src/LineView.vala ([on GitHub](https://github.com/p-e-w/finalterm/pull/389#discussion_r21423736))

> `on_text_container_motion_event` should also make use of this utility method to avoid code duplication.

## 2014-12-07 11:28: review comment

on #389 [DO NOT PULL] Issue #7 Selection and Copy, file src/FinalTerm.vala ([on GitHub](https://github.com/p-e-w/finalterm/pull/389#discussion_r21423707))

> The problem here is that if any text is selected, clicking a "copy to clipboard" entry in a semantic text menu (e.g. for an IP address) will copy the selection rather than the text menu caption, which is not what the user expects. A separate `COPY_SELECTION_TO_CLIPBOARD` command is probably needed.

## 2014-12-07 11:24: review comment

on #389 [DO NOT PULL] Issue #7 Selection and Copy, file data/KeyBindings/default.ftkeys ([on GitHub](https://github.com/p-e-w/finalterm/pull/389#discussion_r21423688))

> Why do these lines have to be commented? The "Shift+Insert" shortcut works on my system even with these lines enabled – it's the "Ctrl+Shift+V" shortcut I can't get to work.

## 2014-12-07 11:09: comment

on #393 Executing shell commands on local host ([on GitHub](https://github.com/p-e-w/finalterm/issues/393#issuecomment-65933786))

> Not currently, but we might consider adding such a command in the future.

## 2014-12-07 11:06: comment

on #392 Some .bashrc issues ([on GitHub](https://github.com/p-e-w/finalterm/issues/392#issuecomment-65933720))

> That is because Final Term itself installs an `ls` alias in order to inject semantic text menu code. Unfortunately, with the current setup there is no way around this conflict (except using a different name such as simply `l` for your own alias).

## 2014-12-07 11:02: comment

on #391 Popup over window is cutted ([on GitHub](https://github.com/p-e-w/finalterm/issues/391#issuecomment-65933605))

> Closing as both issues reported here are duplicates.

## 2014-12-07 11:00: comment

on #390 Freeze on using commands like ,splitv ([on GitHub](https://github.com/p-e-w/finalterm/issues/390#issuecomment-65933549))

> This is a known issue (https://github.com/p-e-w/finalterm/issues/296). @onli made great progress on this in https://github.com/p-e-w/finalterm/pull/311, resulting in https://github.com/p-e-w/finalterm/commit/6ec39f8215b0732f52f74b0d96ed48abbffc1d9f, but some few hangs remain. I have absolutely no idea how to fix those, although I spent quite some time trying to isolate the problem already. Without fresh input, I doubt I'll be able to close this issue.

## 2014-11-15 13:10: comment

on #384 Fix #377 ([on GitHub](https://github.com/p-e-w/finalterm/pull/384#issuecomment-63171770))

> I found the issue underlying the bug and fixed it in https://github.com/p-e-w/finalterm/commit/39b078b2a96a5c3c9e74f92b1929f383d220ca8b (explanation in https://github.com/p-e-w/finalterm/issues/377#issuecomment-63171648). I'm closing this PR since it only masks the real problem which is now solved.

## 2014-11-15 13:09: comment

on #382 Issue #377 collapse button staying red ([on GitHub](https://github.com/p-e-w/finalterm/pull/382#issuecomment-63171761))

> I found the issue underlying the bug and fixed it in https://github.com/p-e-w/finalterm/commit/39b078b2a96a5c3c9e74f92b1929f383d220ca8b (explanation in https://github.com/p-e-w/finalterm/issues/377#issuecomment-63171648). I'm closing this PR since it only masks the real problem which is now solved.

## 2014-11-15 13:06: comment

on #377 [Minor] Toggle button remains red after errors followed by blank lines ([on GitHub](https://github.com/p-e-w/finalterm/issues/377#issuecomment-63171648))

> This was a much deeper issue than originally suspected. Here's the full story:
> 1. Newer versions of VTE install a `__vte_prompt_command` function in the `PROMPT_COMMAND` variable. Because the preexec script was appending to rather than overriding this variable, the built-in check for no-op lines did not work.
> 2. Once that was fixed, Final Term's prompt detection failed because now it was no longer getting notified of no-op commands. Adding a dummy invocation of the hook fixed that problem too.
> 
> Basically, one bug was hiding another bug. Now, both bugs are fixed.

## 2014-11-15 13:00: comment

on #377 [Minor] Toggle button remains red after errors followed by blank lines ([on GitHub](https://github.com/p-e-w/finalterm/issues/377#issuecomment-63171511))

> Fixed in https://github.com/p-e-w/finalterm/commit/39b078b2a96a5c3c9e74f92b1929f383d220ca8b.

## 2014-11-15 10:08: comment

on #386 Finalterm crashes at keypress ([on GitHub](https://github.com/p-e-w/finalterm/issues/386#issuecomment-63167155))

> Duplicate of https://github.com/p-e-w/finalterm/issues/364.

## 2014-11-15 09:51: comment

on #382 Issue #377 collapse button staying red ([on GitHub](https://github.com/p-e-w/finalterm/pull/382#issuecomment-63166712))

> This looks good now, but I actually just found that we shouldn't even have this problem in the first place as the "preexec" script [apparently has functionality to detect empty commands](https://github.com/p-e-w/finalterm/blob/master/data/Startup/preexec.bash#L93). For some reason, this is not working though (which is the _real_ bug); I'm currently investigating why.

## 2014-11-15 09:45: comment

on #387 [DO NOT PULL] Multiline selection and copy ([on GitHub](https://github.com/p-e-w/finalterm/pull/387#issuecomment-63166565))

> IMO, we can certainly do without column selection, at least in the beginning. Word selection by click is probably needed though.

## 2014-11-15 09:29: review comment

on #383 Issue #381 clickable autocomplete, file src/ScrollableListView.vala ([on GitHub](https://github.com/p-e-w/finalterm/pull/383#discussion_r20401366))

> There is still an extra space after the operator here

## 2014-11-15 09:24: review comment

on #383 Issue #381 clickable autocomplete, file src/Autocompletion.vala ([on GitHub](https://github.com/p-e-w/finalterm/pull/383#discussion_r20401356))

> This is the weirdest construct I have ever seen in Vala. I am completely unfamiliar with such syntax. How does this compile?!? Can you enlighten me?
> 
> It's not a method (no parentheses, unless the ones around `selected_text` are somehow counted), it's not a property (no get/set blocks), so what is it?

## 2014-11-15 09:19: review comment

on #383 Issue #381 clickable autocomplete, file src/FinalTerm.vala ([on GitHub](https://github.com/p-e-w/finalterm/pull/383#discussion_r20401328))

> I also agree with @arkocal's proposal: Single click should copy the command into the prompt, double click should run it, and right/middle/etc. clicks should do nothing.

## 2014-11-15 09:17: review comment

on #383 Issue #381 clickable autocomplete, file src/FinalTerm.vala ([on GitHub](https://github.com/p-e-w/finalterm/pull/383#discussion_r20401317))

> > I can't find any reference to double click event in Clutter. Is there one?
> 
> That's a very good question. I spent quite a while looking, and indeed I found that the `Clutter.ButtonEvent` object that you receive in the signal has a `click_count` property that counts the number of clicks in that "click sequence", so checking whether this is >= 2 should do the trick.
> 
> However, the docs have something weird to say about this: _"The clicks do not have to occur on the same actor: providing they occur within the double click distance and time, they are counted as part of the same click sequence."_
> 
> Still, this is obviously intended to provide double-click support so we should probably just use it.

## 2014-11-15 09:01: comment

on #384 Fix #377 ([on GitHub](https://github.com/p-e-w/finalterm/pull/384#issuecomment-63165634))

> Note that GitHub allows me to assign issues only to myself or to members of the "organization" (which we don't have), so this feature doesn't help us. IMO, the best way to avoid duplicate work is to drop a quick "I'm working on this" comment on the relevant issue thread.

## 2014-11-15 08:50: comment

on #386 Finalterm crashes at keypress ([on GitHub](https://github.com/p-e-w/finalterm/issues/386#issuecomment-63165395))

> I just found that https://github.com/p-e-w/finalterm/issues/364 looks very similar to this issue. Can you try if the fix described there works for you?

## 2014-11-15 08:49: comment

on #378 Crashing Always on Ubuntuu 14.10 ([on GitHub](https://github.com/p-e-w/finalterm/issues/378#issuecomment-63165368))

> @golimpio: Might be, and indeed also to https://github.com/p-e-w/finalterm/issues/386.

## 2014-11-15 08:46: comment

on #121 Support all of xterm's control sequences [$100] ([on GitHub](https://github.com/p-e-w/finalterm/issues/121#issuecomment-63165318))

> @IonicaBizau: VIM is not working in a usable manner yet.

## 2014-11-15 08:38: comment

on #386 Finalterm crashes at keypress ([on GitHub](https://github.com/p-e-w/finalterm/issues/386#issuecomment-63165163))

> Thank you for the detailed writeup. Obviously, I still cannot reproduce the issue, but the `gtk_im_context_filter_keypress` makes me wonder that it might have something to do with the input method. Are you using any enhanced input method like pinyin, accessibility helpers etc.?

## 2014-11-09 07:51: review comment

on #383 Issue #381 clickable autocomplete, file src/FinalTerm.vala ([on GitHub](https://github.com/p-e-w/finalterm/pull/383#discussion_r20057285))

> I'm not entirely sure what the expected behavior really is here. Maybe on a simple click, the system should actually just put the command in the prompt without executing it.

## 2014-11-09 07:49: review comment

on #383 Issue #381 clickable autocomplete, file src/Autocompletion.vala ([on GitHub](https://github.com/p-e-w/finalterm/pull/383#discussion_r20057274))

> Rather than running `get_selected_command` and relying on the hovering to select the item before we can click on it, this should retrieve the command to run based on `index`.
> 
> Actually, I don't think we should have hover-highlighting at all (most autocompletion systems don't).

## 2014-11-09 07:46: review comment

on #383 Issue #381 clickable autocomplete, file src/ScrollableListView.vala ([on GitHub](https://github.com/p-e-w/finalterm/pull/383#discussion_r20057263))

> Here also. In general, please use a space after `if`.

## 2014-11-09 07:46: review comment

on #383 Issue #381 clickable autocomplete, file src/ScrollableListView.vala ([on GitHub](https://github.com/p-e-w/finalterm/pull/383#discussion_r20057261))

> Spacing issues

## 2014-11-09 07:46: review comment

on #383 Issue #381 clickable autocomplete, file src/ScrollableListView.vala ([on GitHub](https://github.com/p-e-w/finalterm/pull/383#discussion_r20057260))

> Spacing issues

## 2014-11-09 07:46: review comment

on #383 Issue #381 clickable autocomplete, file src/ScrollableListView.vala ([on GitHub](https://github.com/p-e-w/finalterm/pull/383#discussion_r20057256))

> Doubled semicolons

## 2014-11-09 07:43: review comment

on #383 Issue #381 clickable autocomplete, file src/FinalTerm.vala ([on GitHub](https://github.com/p-e-w/finalterm/pull/383#discussion_r20057242))

> Unnecessary blank lines (there should be only one on top and none on bottom).

## 2014-11-09 07:23: review comment

on #382 Issue #377 collapse button staying red, file src/TerminalOutput.vala ([on GitHub](https://github.com/p-e-w/finalterm/pull/382#discussion_r20057156))

> I like this solution a lot! There are two changes I would like to see before I merge:
> 1. Please adapt the code style to what is used elsewhere (space after `if`, curly braces around blocks)
> 2. IMO, if `last_command` is `null`, `command_executed` should never be invoked, so the invocation should be moved into the first part of the `if` clause.

## 2014-11-09 07:07: comment

on #384 Fix #377 ([on GitHub](https://github.com/p-e-w/finalterm/pull/384#issuecomment-62294113))

> Have you seen @Eugene-msc's PR for the same issue [here](https://github.com/p-e-w/finalterm/pull/382)?

## 2014-11-09 06:59: comment

on #89 Make scrollbar always visible ([on GitHub](https://github.com/p-e-w/finalterm/issues/89#issuecomment-62293905))

> The problem with this idea is that we definitely do _not_ want the view to be scrollable if there is only a single line – we do want to show the scrollbars even in that case though.

## 2014-11-09 06:57: issue

#385 Show more information in prompt indicator tooltip (time to execute, ...) ([on GitHub](https://github.com/p-e-w/finalterm/issues/385))

> ## <bountysource-plugin>
> 
> Want to back this issue? **[Post a bounty on it!](https://www.bountysource.com/issues/5868773-show-more-information-in-prompt-indicator-tooltip-time-to-execute?utm_campaign=plugin&utm_content=tracker%2F281825&utm_medium=issues&utm_source=github)** We accept bounties via [Bountysource](https://www.bountysource.com/?utm_campaign=plugin&utm_content=tracker%2F281825&utm_medium=issues&utm_source=github).
> </bountysource-plugin>

## 2014-11-09 06:55: comment

on #381 Command completion dialog items should be clickable ([on GitHub](https://github.com/p-e-w/finalterm/issues/381#issuecomment-62293820))

> Agreed.

## 2014-11-08 09:53: comment

on #380 I made paste to work. Not sure if it's a good way though. ([on GitHub](https://github.com/p-e-w/finalterm/pull/380#issuecomment-62252189))

> There were good things in the commits from both of you, so I took the liberty of cherry-picking them into https://github.com/p-e-w/finalterm/commit/c379f160ac5b0b20cfb9107b60704857c1a99792.
> 
> In particular, there are now both keyboard shortcuts and context menu entries. For some reason though, I could not get the `Ctrl+Shift+V` shortcut to work yet.
> 
> @Eugene-msc: Since I took code from your PR, I have [credited you as an author in Final Term's about dialog](https://github.com/p-e-w/finalterm/commit/7471227b9aed7bc81b5fe92a963270b3d0fbfac2) (@nashley is already there).

## 2014-11-08 08:31: comment

on #218 Bug: there shouldn't be a arrow to collapse no output ([on GitHub](https://github.com/p-e-w/finalterm/issues/218#issuecomment-62250286))

> Fixed by @arkocal.

## 2014-11-08 08:29: comment

on #376 Close #Iss218 ([on GitHub](https://github.com/p-e-w/finalterm/pull/376#issuecomment-62250240))

> Merged! What a lovely improvement :) The UI looks so much better now!

## 2014-11-08 08:12: comment

on #377 [Minor] Toggle button remains red after errors followed by blank lines ([on GitHub](https://github.com/p-e-w/finalterm/issues/377#issuecomment-62249894))

> Yes, the problem is actually on the shell level, because bash itself does not reset the the value of `$?` until another command is executed.

## 2014-11-08 08:07: comment

on #378 Crashing Always on Ubuntuu 14.10 ([on GitHub](https://github.com/p-e-w/finalterm/issues/378#issuecomment-62249784))

> > Should the Ubuntu package be changed to depend on libcogl20 instead?
> 
> I have v16 on Fedora 20 and it works without problems. If requiring a newer version fixes the bug, then the answer is probably yes.

## 2014-11-06 06:09: review comment

on #376 Close #Iss218, file src/LineView.vala ([on GitHub](https://github.com/p-e-w/finalterm/pull/376#discussion_r19928047))

> This might set us up for a tiny chance of a null pointer error in the future as `output_line` is set on construction only through a pretty tangled path (`on_settings_changed`). It's probably better to use `original_output_line`.
> 
> Also, we don't need a default here (in fact, I'm surprised that even compiles).

## 2014-11-06 05:57: review comment

on #376 Close #Iss218, file src/LineView.vala ([on GitHub](https://github.com/p-e-w/finalterm/pull/376#discussion_r19927705))

> These two lines are now actually obsolete and should be removed as they simply set the defaults for a new `Mx.Button`.

## 2014-11-06 05:51: comment

on #378 Crashing Always on Ubuntuu 14.10 ([on GitHub](https://github.com/p-e-w/finalterm/issues/378#issuecomment-61930646))

> Which desktop environment and window manager do you use? In case it's just vanilla Ubuntu, do you have the proprietary or open source graphics drivers (note that Final Term uses hardware acceleration based on Clutter, so this matters quite a lot)?

## 2014-11-06 05:47: comment

on #373 Cursor shape in high resolution display ([on GitHub](https://github.com/p-e-w/finalterm/issues/373#issuecomment-61930391))

> Well, the window manager and desktop environment are probably the key parameters. AFAIK, no Linux DE (not even GNOME) has flawless HiDPI support yet, so I guess what we are seeing are just quirks in the various implementations.

## 2014-11-06 05:43: comment

on #326 Window doesn't display until it's updated after switching workspaces ([on GitHub](https://github.com/p-e-w/finalterm/issues/326#issuecomment-61930168))

> How is the behavior with other Clutter-based programs such as Ease (some of the newer GNOME games are also based on Clutter I believe)? Do they have the same problem?

## 2014-11-06 05:40: comment

on #377 [Minor] Toggle button remains red after errors followed by blank lines ([on GitHub](https://github.com/p-e-w/finalterm/issues/377#issuecomment-61929982))

> Confirmed.

## 2014-11-06 05:34: review comment

on #376 Close #Iss218, file src/LineView.vala ([on GitHub](https://github.com/p-e-w/finalterm/pull/376#discussion_r19927319))

> Agreed.

## 2014-11-05 07:05: review comment

on #376 Close #Iss218, file src/LineView.vala ([on GitHub](https://github.com/p-e-w/finalterm/pull/376#discussion_r19857736))

> Actually, I just realized there is no easy way to check whether we are converting or just updating... except perhaps through the label, but that is slightly ugly.

## 2014-11-05 07:04: review comment

on #376 Close #Iss218, file src/LineView.vala ([on GitHub](https://github.com/p-e-w/finalterm/pull/376#discussion_r19857729))

> Indeed, there should be no need to handle both cases here, because the conversion from circle to arrow button is one way only and should always result in an untoggled button, i.e. a "down" arrow.

## 2014-11-05 07:04: review comment

on #376 Close #Iss218, file src/LineView.vala ([on GitHub](https://github.com/p-e-w/finalterm/pull/376#discussion_r19857720))

> It seems problematic that the button is still created as a toggle in this case, as if the user toggles it, the code below (line 147) will show a "collapsed" arrow once the line turns into a prompt line. It should not be possible to toggle the "circle" button.

## 2014-11-05 07:03: review comment

on #376 Close #Iss218, file src/LineView.vala ([on GitHub](https://github.com/p-e-w/finalterm/pull/376#discussion_r19857685))

> "collaps<i>i</i>ble" is the preferred spelling according to Google and the rest of the code.

## 2014-11-05 06:54: comment

on #376 Close #Iss218 ([on GitHub](https://github.com/p-e-w/finalterm/pull/376#issuecomment-61767003))

> Actually, I believe we can simplify this and some other code here. I introduced `is_collapsible_start`/`is_collapsible_end` to have a flexible solution for deciding whether there should be an arrow or not but we now know that both of these variables [are really the same as `output_line.is_prompt_line`.](https://github.com/arkocal/finalterm/blob/35d04c3c1ceff9c3af89d5f680ec3a107bafef8d/src/LineView.vala#L124)
> 
> Therefore my suggestion is to get rid of those two variables entirely and replace them with checks for `is_prompt_line` like you are already doing [here](https://github.com/arkocal/finalterm/blob/35d04c3c1ceff9c3af89d5f680ec3a107bafef8d/src/LineView.vala#L240). Additionally, `is_collapsible` should include a check for the current line as well (i.e. whether it is a prompt line); that way, double checks like [here](https://github.com/arkocal/finalterm/blob/35d04c3c1ceff9c3af89d5f680ec3a107bafef8d/src/LineView.vala#L224) can be avoided.
> 
> I am personally OK with linking `LineView` and `LineContainer` in the way you proposed because there really seems to be no other method to achieve the desired effect. However, following the pattern used elsewhere in the code (such as `TerminalView` and `TerminalOutputView`), the `LineContainer` instance should be passed to the `LineView` [through the constructor](https://github.com/arkocal/finalterm/blob/35d04c3c1ceff9c3af89d5f680ec3a107bafef8d/src/TerminalView.vala#L250) rather than set afterwards. That way, there is no need to have any public variables at all :+1:

## 2014-11-05 06:20: comment

on #375 Blurred text in HiDPI display ([on GitHub](https://github.com/p-e-w/finalterm/issues/375#issuecomment-61764787))

> It looks like we have no less than **three** types of wrong behavior on HiDPI setups:
> 1. [Cursor huge, text small](https://github.com/p-e-w/finalterm/issues/373)
> 2. [Text huge, cursor small](https://github.com/p-e-w/finalterm/issues/368)
> 3. Text blurred
> 
> I wonder what the difference between the systems is on which the these problems occur.

## 2014-11-05 06:16: comment

on #150 Improve performance ([on GitHub](https://github.com/p-e-w/finalterm/issues/150#issuecomment-61764495))

> @arkocal: Yes, I noticed that, though only after I upgraded to GNOME Shell 3.10 earlier this year. Should be possible to make it a lot faster given that all autocomplete data is in memory (maybe by limiting the number of results).

## 2014-11-03 05:42: comment

on #367 Fix #187 by removing / readding menu_button on mouse_enter/leave events ([on GitHub](https://github.com/p-e-w/finalterm/pull/367#issuecomment-61442410))

> This time everything worked. **Merged!** [Your name is now in the about dialog credits.](https://github.com/p-e-w/finalterm/commit/49efafa21201c8a81f6ee00652e4db2b673a4d3d)
> 
> The original issue is definitely fixed. One thing I noticed is that when toggling and then un-toggling the button, I get
> 
> `Clutter-WARNING **: Attempting to remove actor of type 'MxButton' from group of class 'ClutterActor', but the container is not the actor's parent.`
> 
> Also, untoggling still doesn't work as expected (removes the button rather than untoggling it), but that was already an issue before of course.
> 
> Thank you for your contribution! :fireworks:

## 2014-11-03 05:36: comment

on #187 Pattern-matched text menu button remains hoverable even after pattern has disappeared ([on GitHub](https://github.com/p-e-w/finalterm/issues/187#issuecomment-61442245))

> Fixed by @arkocal.

## 2014-11-01 09:12: comment

on #367 Fix #187 by removing / readding menu_button on mouse_enter/leave events ([on GitHub](https://github.com/p-e-w/finalterm/pull/367#issuecomment-61362442))

> Sorry, but while squashing you seem to have undone your last commit :( I now see all the above mentioned issues again, such as the blank line, the superfluous line 322, and the problem in line 228.

## 2014-10-29 05:23: comment

on #367 Fix #187 by removing / readding menu_button on mouse_enter/leave events ([on GitHub](https://github.com/p-e-w/finalterm/pull/367#issuecomment-60875811))

> You can squash them "online" as well, no problem: Just squash locally and force-push to `arkocal:Iss187`, this pull request will then automatically update. Yes, GitHub is awesome :smiley:

## 2014-10-29 05:19: review comment

on #350 IND/RI/NEL control sequence implementations, file src/TerminalOutput.vala ([on GitHub](https://github.com/p-e-w/finalterm/pull/350#discussion_r19520635))

> I understand. Thank you anyway for your contribution and good luck in your new job!

## 2014-10-29 05:17: comment

on #373 Cursor shape in high resolution display ([on GitHub](https://github.com/p-e-w/finalterm/issues/373#issuecomment-60875471))

> The cursor logic is here:
> 
> https://github.com/p-e-w/finalterm/blob/master/src/TerminalView.vala#L159
> https://github.com/p-e-w/finalterm/blob/master/src/TerminalView.vala#L195
> https://github.com/p-e-w/finalterm/blob/master/src/TerminalView.vala#L344

## 2014-10-28 05:34: review comment

on #350 IND/RI/NEL control sequence implementations, file src/TerminalOutput.vala ([on GitHub](https://github.com/p-e-w/finalterm/pull/350#discussion_r19453989))

> Did you have the chance to revisit this? Meanwhile, I've made some changes to the way scrolling works, maybe that improved the situation already. Even if that should not be the case and those lines are indeed necessary, I'd probably still like to merge your PR since it fixes many problems with terminal programs.

## 2014-10-28 05:28: comment

on #367 Fix #187 by removing / readding menu_button on mouse_enter/leave events ([on GitHub](https://github.com/p-e-w/finalterm/pull/367#issuecomment-60711582))

> I'd really like to merge this PR since it fixes an annoying problem but your comments about the AutoComplete window make me think you still want to change something. If you want me to merge now please squash the commits into one and we can revisit that issue later. Otherwise, I'll wait of course.

## 2014-10-28 05:23: comment

on #373 Cursor shape in high resolution display ([on GitHub](https://github.com/p-e-w/finalterm/issues/373#issuecomment-60711254))

> Final Term's "cursor" is not a cursor in the GTK sense but rather just a rectangle, so I wouldn't expect it to.

## 2014-10-22 05:57: comment

on #141 (finalterm:4478): Gdk-WARNING **: The program 'finalterm' received an X Window System error. ([on GitHub](https://github.com/p-e-w/finalterm/issues/141#issuecomment-60040170))

> > libGL error: failed to load driver: swrast
> 
> So the software rasterizer could not be loaded... this smells like a Clutter hardware acceleration issue. Can you run other Clutter-based software, like GNOME Shell or Ease?

## 2014-10-22 05:54: comment

on #373 Cursor shape in high resolution display ([on GitHub](https://github.com/p-e-w/finalterm/issues/373#issuecomment-60039943))

> This seems related to https://github.com/p-e-w/finalterm/issues/368.

## 2014-10-22 05:52: review comment

on #367 Fix #187 by removing / readding menu_button on mouse_enter/leave events, file src/TerminalView.vala ([on GitHub](https://github.com/p-e-w/finalterm/pull/367#discussion_r19195508))

> Ah, now I understand, and agree completely: The button _should_ of course disappear when the pointer moves to the autocomplete window.

## 2014-10-20 05:20: review comment

on #367 Fix #187 by removing / readding menu_button on mouse_enter/leave events, file src/TerminalView.vala ([on GitHub](https://github.com/p-e-w/finalterm/pull/367#discussion_r19068407))

> Yep, that's what I meant.

## 2014-10-20 05:18: review comment

on #367 Fix #187 by removing / readding menu_button on mouse_enter/leave events, file src/TerminalView.vala ([on GitHub](https://github.com/p-e-w/finalterm/pull/367#discussion_r19068375))

> > There is also another case that should be handled separately, namely when the cursor leaves entering the auto complete window. In that case menu button remains regardless of the event, as the leave event is not triggered. Do you think enter event of the auto complete window would be a proper place to handle this?
> 
> What exactly needs to be handled in this case? Isn't the behavior already as expected (i.e. the button does _not_ disappear)?

## 2014-10-19 08:13: review comment

on #367 Fix #187 by removing / readding menu_button on mouse_enter/leave events, file src/TerminalView.vala ([on GitHub](https://github.com/p-e-w/finalterm/pull/367#discussion_r19058739))

> Note that I tried to solve a similar problem below (using `menu_button.has_pointer`) but found that hack to not work reliably when doing things like drag-click, click-drag, touch events etc.. Have you tested that it works in these situations?

## 2014-10-19 08:02: review comment

on #367 Fix #187 by removing / readding menu_button on mouse_enter/leave events, file src/TerminalView.vala ([on GitHub](https://github.com/p-e-w/finalterm/pull/367#discussion_r19058692))

> There should be no blank line here.

## 2014-10-19 08:01: review comment

on #367 Fix #187 by removing / readding menu_button on mouse_enter/leave events, file src/TerminalView.vala ([on GitHub](https://github.com/p-e-w/finalterm/pull/367#discussion_r19058690))

> This line is unnecessary if the above change is made and should be removed.

## 2014-10-19 08:01: review comment

on #367 Fix #187 by removing / readding menu_button on mouse_enter/leave events, file src/TerminalView.vala ([on GitHub](https://github.com/p-e-w/finalterm/pull/367#discussion_r19058688))

> This also should be `get_parent().remove(menu_button)` I believe.

## 2014-10-19 07:58: comment

on #368 Hidpi support ([on GitHub](https://github.com/p-e-w/finalterm/issues/368#issuecomment-59642520))

> > No, I'm referring to a menu bar present in the Final Term window. There was a 'File' button, essentially hovering in a menu-bar sized empty space between Final Term's black console area and its title bar.
> 
> Now I'm really stumped. Final Term creates no menu titled "File" – could this be how the GMenu is rendered in Cinnamon?

## 2014-10-19 07:54: comment

on #372 Clutter-WARNING / Clutter Text ([on GitHub](https://github.com/p-e-w/finalterm/issues/372#issuecomment-59642452))

> "Green Screen" is not the default color scheme. Did you manually set it and did the error occur only afterwards or was it even happening with a clean install, when the color scheme would have been "Default"?

## 2014-10-14 08:01: comment

on #370 Documentation? ([on GitHub](https://github.com/p-e-w/finalterm/issues/370#issuecomment-59003564))

> @nashley: There are two things that I expect would make fine-tuning easier:
> 1. Rather than `/usr/share`/`/usr/local/share`, Final Term should use the current user's dotfiles (e.g. `~/.config/finalterm`)
> 2. There should be menu items that directly open the various configuration files in a text editor (this idea is basically stolen from Sublime Text)
> 
> That way, each user can edit his own configuration without requiring root access, and every configuration file is just a click away.

## 2014-10-14 07:54: comment

on #354 Change Hotkeys to not intercept function keys ([on GitHub](https://github.com/p-e-w/finalterm/issues/354#issuecomment-59002762))

> @Shahrukh36: This is already possible; by editing https://github.com/p-e-w/finalterm/blob/master/data/KeyBindings/default.ftkeys, you can make keys do whatever you want.

## 2014-10-14 07:51: comment

on #7 Support output selection and copy & paste [$65] ([on GitHub](https://github.com/p-e-w/finalterm/issues/7#issuecomment-59002497))

> @arkocal: I agree, this is a really convenient idea. A simply right click menu item to copy the full line currently under the cursor would also make sense, and could be implemented with current technology as well.

## 2014-10-14 07:49: comment

on #367 Fix #187 by removing / readding menu_button on mouse_enter/leave events ([on GitHub](https://github.com/p-e-w/finalterm/pull/367#issuecomment-59002204))

> This looks good! Indeed, your solution should allow us to get rid of lots more boilerplate: For example, it seems to me that the following code parts are now all unnecessary and can be removed: https://github.com/arkocal/finalterm/blob/Iss187/src/TerminalView.vala#L189, https://github.com/arkocal/finalterm/blob/Iss187/src/TerminalView.vala#L199, https://github.com/arkocal/finalterm/blob/Iss187/src/TerminalView.vala#L179-L182, https://github.com/arkocal/finalterm/blob/Iss187/src/TerminalView.vala#L322.
> 
> https://github.com/arkocal/finalterm/blob/Iss187/src/TerminalView.vala#L229 probably needs to be adapted to the new visibility paradigm as well.
> 
> Also, could you please fix the indentation to be in line with the rest of the code? You can see the issues by switching to the "Files changed" tab in this PR. Just use tabs everywhere and you'll be fine :)

## 2014-10-14 07:31: comment

on #218 Bug: there shouldn't be a arrow to collapse no output ([on GitHub](https://github.com/p-e-w/finalterm/issues/218#issuecomment-59000540))

> Yes, that was my thought as well. A simple circle should do the trick I believe.

## 2014-10-14 07:20: comment

on #365 (Enhancement) Command completion: visual indicator while completing lookup ([on GitHub](https://github.com/p-e-w/finalterm/issues/365#issuecomment-58999682))

> The idea sounds great (this is a common annoyance!), but I doubt it is feasible. I have yet to see a way to hook into bash's extensible autocompletion for an external program (which would allow us to introspect, say, aptitude).

## 2014-10-14 07:17: comment

on #349 Using clear command has a different behaviour than using Ctrl+L ([on GitHub](https://github.com/p-e-w/finalterm/issues/349#issuecomment-58999392))

> I see. The reason why Final Term no longer has that restriction is that it doesn't work with GtkPaned, which would necessitate the implementation of a custom paning system (I believe that's what Terminator does).

## 2014-10-14 07:14: comment

on #361 Fix #338 ([on GitHub](https://github.com/p-e-w/finalterm/pull/361#issuecomment-58999150))

> I can definitely confirm that this fixes the problem on my systems.
> 
> Merged! [Credit](https://github.com/p-e-w/finalterm/commit/7e5ae53351286b12ed41f07e2e16ee9844e22ad6) to @Carnassial for the fix.

## 2014-10-14 07:10: comment

on #338 Hidden files not displaying with `ls -a` ([on GitHub](https://github.com/p-e-w/finalterm/issues/338#issuecomment-58998856))

> Fixed by @Carnassial.

## 2014-10-14 06:40: comment

on #258 Cannot use under Ubuntu 14.04 ([on GitHub](https://github.com/p-e-w/finalterm/issues/258#issuecomment-58996605))

> Note that `pwd` is _not_ a Final Term command. You have to use the `RUN_SHELL_COMMAND` command to execute a command in bash.

## 2014-10-14 06:37: comment

on #368 Hidpi support ([on GitHub](https://github.com/p-e-w/finalterm/issues/368#issuecomment-58996350))

> > Recompiling Cairo and GTK made the scaling slightly better
> 
> This sounds like a Cairo/GTK issue then. Which version(s) did you have before and which ones did you compile?
> 
> > Additionally, the top menu bar is rendered as transparent.
> 
> In case you are referring to the Cinnamon top bar (as shown in @mottoper's screenshot), that is completely outside of Final Term's control and thus likely a bug in Cinnamon, perhaps related to GPU issues as so often when Clutter is involved.

## 2014-10-14 06:32: comment

on #371 Bad HiDpi displaying. ([on GitHub](https://github.com/p-e-w/finalterm/issues/371#issuecomment-58996035))

> OK, I see it now: Duplicate of https://github.com/p-e-w/finalterm/issues/368.

## 2014-10-14 06:30: comment

on #371 Bad HiDpi displaying. ([on GitHub](https://github.com/p-e-w/finalterm/issues/371#issuecomment-58995917))

> Why was this closed? Were you able to fix the problem?

## 2014-09-23 17:42: comment

on #215 opening URL makes finalterm hanging ([on GitHub](https://github.com/p-e-w/finalterm/issues/215#issuecomment-56559665))

> Fixed by @jmittert.

## 2014-09-23 17:40: comment

on #363 Fixed a segfault when waitpid returned 0, should fix the url crash ([on GitHub](https://github.com/p-e-w/finalterm/pull/363#issuecomment-56559259))

> At last I was able to reproduce the issue on my system, and confirm that your PR fixes it.
> 
> Merged! Thank you for your contribution. I have [added your name to the about dialog credits](https://github.com/p-e-w/finalterm/commit/9f8c56d59a96e1b838e1dff3211f2f29b3f1b4f2).

## 2014-09-23 17:18: comment

on #355 [DO NOT MERGE} initial zsh support ([on GitHub](https://github.com/p-e-w/finalterm/pull/355#issuecomment-56556003))

> What exactly is the content of your prompt? Is it
> 
> ```
> ▶▶▶ 02:04.56 Wed Sep 17 2014 ◀◀◀                                                
> jdetiber@localhost:~➤
> ```
> 
> ?

## 2014-09-23 17:10: comment

on #360 Avoid a process spawn in trim function ([on GitHub](https://github.com/p-e-w/finalterm/pull/360#issuecomment-56554835))

> Yes it was: https://github.com/p-e-w/finalterm/pull/357/files#diff-adf4e100fdd82beec1acac666e9db93cL61.

## 2014-09-23 17:08: comment

on #361 Fix #338 ([on GitHub](https://github.com/p-e-w/finalterm/pull/361#issuecomment-56554467))

> Looks great, but three commits for one changed line... could you squash them into one, please? :smiley:

## 2014-09-23 17:01: comment

on #360 Avoid a process spawn in trim function ([on GitHub](https://github.com/p-e-w/finalterm/pull/360#issuecomment-56553500))

> It seems that this idea was also part of https://github.com/p-e-w/finalterm/pull/357, which I just merged.

## 2014-09-23 16:57: comment

on #357 bash script improvements ([on GitHub](https://github.com/p-e-w/finalterm/pull/357#issuecomment-56552859))

> Merged! Thank you for your work. I have [added your name to the about dialog credits](https://github.com/p-e-w/finalterm/commit/3238ac7016f5d5e44feb0eb3bc457abac0e520cb).

## 2014-09-23 16:41: comment

on #258 Cannot use under Ubuntu 14.04 ([on GitHub](https://github.com/p-e-w/finalterm/issues/258#issuecomment-56550521))

> @artmartz: There is no manual ATM, but I can give you some pointers:
> - https://github.com/p-e-w/finalterm/blob/master/src/FinalTerm.vala#L259 has the list of currently supported commands (feel free to add to them through a PR!)
> - https://github.com/p-e-w/finalterm/blob/master/data/TerminalCommands/default.ftcommands contains the _terminal commands_, which are bound by https://github.com/p-e-w/finalterm/blob/master/data/Startup/bash_startup.in#L68
> - basically, the escape sequence `\e[133;H;COMMAND;#;PARAMETERS\a` occurring anywhere in the shell output read by Final Term will execute the given command, and since any program can write to the shell through stdout, it can effectively control Final Term
> 
> More details can of course be found in the source code.

## 2014-09-23 16:31: comment

on #362 debian package for 14.04? ([on GitHub](https://github.com/p-e-w/finalterm/issues/362#issuecomment-56548744))

> https://github.com/p-e-w/finalterm/issues/258 should help you.

## 2014-09-14 07:44: review comment

on #355 [DO NOT MERGE} initial zsh support, file data/Termlets/wget ([on GitHub](https://github.com/p-e-w/finalterm/pull/355#discussion_r17517830))

> Note that `autoload` is not enabled by default in bash.

## 2014-09-14 07:40: review comment

on #355 [DO NOT MERGE} initial zsh support, file src/Terminal.vala ([on GitHub](https://github.com/p-e-w/finalterm/pull/355#discussion_r17517820))

> If `Settings.get_default().shell_path` returns an invalid shell, we will proceed with that invalid shell from this point anyway. Instead, this should somehow "hardcode" bash so we have a true fallback.

## 2014-09-14 07:32: comment

on #344 make clean deletes files that should not. ([on GitHub](https://github.com/p-e-w/finalterm/issues/344#issuecomment-55518074))

> I'm not sure whether this is an actual problem given that it only occurs if one doesn't follow the build instructions, but even if it were I don't quite know how to go about it. `org.gnome.finalterm.gschema.xml` for example is not referenced anywhere apart from https://github.com/p-e-w/finalterm/blob/master/CMakeLists.txt#L92, so the deletion seems to be "implicit" somehow.

## 2014-09-14 07:19: comment

on #359 APT progress bar doesn't work well with Final Term ([on GitHub](https://github.com/p-e-w/finalterm/issues/359#issuecomment-55517861))

> This seems to be because of incomplete xterm emulation, and as such is a subset of https://github.com/p-e-w/finalterm/issues/121.

## 2014-09-14 07:15: comment

on #358 dialog based scripts doesn't appear well ([on GitHub](https://github.com/p-e-w/finalterm/issues/358#issuecomment-55517786))

> Thank you for reporting this problem. The main issue is the current lack of support for line/box drawing characters.

## 2014-09-14 07:06: review comment

on #357 bash script improvements, file data/Startup/bash_startup.in ([on GitHub](https://github.com/p-e-w/finalterm/pull/357#discussion_r17517659))

> This is much cleaner than the previous solution; great stuff!

## 2014-09-14 07:03: review comment

on #357 bash script improvements, file data/Startup/bash_startup.in ([on GitHub](https://github.com/p-e-w/finalterm/pull/357#discussion_r17517648))

> Do not remove that blank line; two blank lines are used to separate sections

## 2014-09-14 07:02: review comment

on #357 bash script improvements, file data/Startup/bash_startup.in ([on GitHub](https://github.com/p-e-w/finalterm/pull/357#discussion_r17517642))

> This should be indented; also, `str` or `text` would be a more idiomatic identifier than `var` IMO

## 2014-09-10 17:36: comment

on #353 breaking UI Gnome3 ([on GitHub](https://github.com/p-e-w/finalterm/issues/353#issuecomment-55152170))

> The screenshots clearly show an issue with GNOME Shell (from the looks of it, a GPU texture issue), not with Final Term. That this issue is triggered by Final Term running does not mean that Final Term is where the bug is – no program should be able to break the shell like that if the shell is working properly. I've seen similar issues many times on GNOME Shell desktops and they always boiled down to problems with Clutter's GPU rendering.
> 
> So while I'd love to help you, I'm going to have to leave this one to the GNOME devs.

## 2014-09-10 17:28: comment

on #354 Change Hotkeys to not intercept function keys ([on GitHub](https://github.com/p-e-w/finalterm/issues/354#issuecomment-55151004))

> I like `F12` being the shortcut for "dropdown", as this is what guake and iTerm2 use as default as well. I thought for a long time about which key should bring up the window and really wanted it to be a function key for consistency with dropdown but you are probably right.

## 2014-09-10 17:13: comment

on #7 Support output selection and copy & paste [$65] ([on GitHub](https://github.com/p-e-w/finalterm/issues/7#issuecomment-55148751))

> Yes I did, just sent you a reply :)

## 2014-09-07 14:42: review comment

on #350 IND/RI/NEL control sequence implementations, file src/TerminalOutput.vala ([on GitHub](https://github.com/p-e-w/finalterm/pull/350#discussion_r17215069))

> Great! If you need any pointers, just drop me a line.

## 2014-09-07 14:39: comment

on #342 finalterm is stuck with "ps e" ([on GitHub](https://github.com/p-e-w/finalterm/issues/342#issuecomment-54748526))

> Fixed in https://github.com/p-e-w/finalterm/commit/a4227a42cb7bdf841b48357376af025b215843ab.
> 
> Quite amazingly, this turned out to be not an actual freeze but a **performance** issue (the output _does_ show up – if you have about 30 minutes patience, that is...). Final Term had huge performance deficits when rendering really long lines such as the ones produced by `ps e`, which are now gone.

## 2014-09-07 14:35: comment

on #338 Hidden files not displaying with `ls -a` ([on GitHub](https://github.com/p-e-w/finalterm/issues/338#issuecomment-54748420))

> @Carnassial: While this would explain why hidden files do not have semantic menus attached to their filenames, it does not explain why they aren't even shown.

## 2014-09-06 15:30: review comment

on #350 IND/RI/NEL control sequence implementations, file src/TerminalOutput.vala ([on GitHub](https://github.com/p-e-w/finalterm/pull/350#discussion_r17209252))

> While I cannot reproduce that problem, I occasionally see similar issues, which seem to be caused by https://github.com/p-e-w/finalterm/blob/master/src/Terminal.vala#L109, a piece of code that sometimes does not work the way it should according to the GLib API docs.
> 
> In any case, I'm afraid that calling `add_line_views`, or any other `TerminalView` method here is not what we want at all because it breaks the otherwise fairly clean MVC separation. We should fix the scrolling problem separately but this is not a viable workaround.
> 
> I'll try to dig a bit deeper and maybe fix it entirely so I can merge a clean version of this PR.

## 2014-09-06 15:21: comment

on #349 Using clear command has a different behaviour than using Ctrl+L ([on GitHub](https://github.com/p-e-w/finalterm/issues/349#issuecomment-54715166))

> As @Vreality said, Final Term only supports bash at the moment and will also likely only support bash in its first release.
> 
> In bash, I cannot find a difference between `Ctrl+L` and `clear`.

## 2014-09-06 15:18: comment

on #352 [Minor] Replace generic header ([on GitHub](https://github.com/p-e-w/finalterm/issues/352#issuecomment-54715079))

> Indeed. Thank you for pointing that out.

## 2014-09-03 17:28: review comment

on #350 IND/RI/NEL control sequence implementations, file src/TerminalOutput.vala ([on GitHub](https://github.com/p-e-w/finalterm/pull/350#discussion_r17065147))

> Same here. This should be taken care of automatically. If it isn't, there is a bug.

## 2014-09-03 17:26: review comment

on #350 IND/RI/NEL control sequence implementations, file src/TerminalOutput.vala ([on GitHub](https://github.com/p-e-w/finalterm/pull/350#discussion_r17065003))

> These two lines should not be necessary for the code to work (follow the `move_cursor -> line_added -> on_output_line_added` path). Did you encounter problems without them?

## 2014-09-03 17:24: review comment

on #350 IND/RI/NEL control sequence implementations, file src/TerminalOutput.vala ([on GitHub](https://github.com/p-e-w/finalterm/pull/350#discussion_r17064858))

> This should probably be commented again as it slows some large terminal programs to a crawl.

## 2014-09-03 17:20: comment

on #347 ([on GitHub](https://github.com/p-e-w/finalterm/pull/347#issuecomment-54332504))

> Thank you for your efforts to push packaging forward. I remember [your first PR](https://github.com/p-e-w/finalterm/pull/48) along the same lines and IMO the argument from back then still applies that packaging stuff is probably better left out of the main repo for now. [http://bazaar.launchpad.net/~versable/finalterm/deb-packaging/files/head:/debian/](http://bazaar.launchpad.net/~versable/finalterm/deb-packaging/files/head:/debian/) already has everything required to build `.deb`s for people interested and should be sufficient as a stop-gap. Once it is decided how packaging will be handled across the many distros this PR might become very relevant so I'm keeping it open for now. Thanks again!

## 2014-09-03 17:07: comment

on #344 make clean deletes files that should not. ([on GitHub](https://github.com/p-e-w/finalterm/issues/344#issuecomment-54330598))

> I cannot reproduce this on Fedora 20. `make; make clean; make` finishes without any problems at all on my system. This is very mysterious.

## 2014-09-03 17:03: comment

on #349 Using clear command has a different behaviour than using Ctrl+L ([on GitHub](https://github.com/p-e-w/finalterm/issues/349#issuecomment-54329872))

> I cannot reproduce this problem. On my system, both `clear` and `Ctrl+L` work as expected. Can you give more detailed instructions for reproducing?

## 2014-09-03 16:59: comment

on #351 Cursor places before end of prompt ([on GitHub](https://github.com/p-e-w/finalterm/issues/351#issuecomment-54329165))

> Final Term definitely does _not_ define its own prompt; rather, it respects the user's prompt as defined in `.bashrc`. The actual problem here is a subset of https://github.com/p-e-w/finalterm/issues/121.

## 2014-09-03 16:55: comment

on #348 ppa on Ubuntu 14.04 doesn't seem to work ([on GitHub](https://github.com/p-e-w/finalterm/issues/348#issuecomment-54328482))

> Duplicate of https://github.com/p-e-w/finalterm/issues/258.

## 2014-09-03 16:49: comment

on #345 opensuse 12.3 ([on GitHub](https://github.com/p-e-w/finalterm/issues/345#issuecomment-54327548))

> I am not the maintainer of that package so I'm afraid I cannot answer that question. Official packaging (maybe also for OpenSUSE) is going to come at a later date once Final Term is stable. For now, I am closing this issue.

## 2014-08-26 06:14: comment

on #258 Cannot use under Ubuntu 14.04 ([on GitHub](https://github.com/p-e-w/finalterm/issues/258#issuecomment-53379535))

> OK, just to clarify once again, because people keep mailing and messaging about this although I have already written it above:
> 
> ### Despite what it may say in some package file, I am _not_ the PPA's maintainer. I do not even have a Launchpad account. _Please stop writing me about it!_ If it were within my power to fix the PPA, I would have done so long ago.
> 
> This entire thread is a cacophony of the same things being repeated over and over again. If you scroll up, you will see that the questions of
> - Why there are no _trusty_ packages
> - Who the PPA maintainers are
> - How the issue can be worked around
> 
> have all been answered in detail long ago.
> 
> ---
> 
> That being said, I am glad @bashrc stepped up and created a separate "trusty" PPA so people at last can install Final Term on 14.04. "Official" packaging efforts from my side will not happen until an actual release has been made, for which there is currently no set date.

## 2014-08-24 06:55: comment

on #328 Semantic file menu not recognizing output correctly. ([on GitHub](https://github.com/p-e-w/finalterm/issues/328#issuecomment-53181367))

> This (the `ps` part) is presumably fixed as a side effect of https://github.com/p-e-w/finalterm/pull/340.

## 2014-08-24 06:53: comment

on #340 Optimize ps termlet. Runs in ~1.3sec instead of ~2sec on an AMD E-350. ([on GitHub](https://github.com/p-e-w/finalterm/pull/340#issuecomment-53181309))

> Thank you, this looks and works great.
> 
> **Merged!** I have [added your name to the about dialog credits](https://github.com/p-e-w/finalterm/commit/3d05f0e16aafc7b40b2fc07d638ca6f2eaede84b).

## 2014-08-24 06:29: comment

on #344 make clean deletes files that should not. ([on GitHub](https://github.com/p-e-w/finalterm/issues/344#issuecomment-53180733))

> True, but somehow, the files are regenerated with a simple `make`, not requiring another invocation of CMake, so this is not really a problem IMO, as `make clean` in the end only "cleans" files that `make` can recreate.

## 2014-08-24 06:24: comment

on #345 opensuse 12.3 ([on GitHub](https://github.com/p-e-w/finalterm/issues/345#issuecomment-53180624))

> You can always compile from source, which should be pretty straightforward given the instructions in the readme. Just ask if you encounter any specific problems when compiling.

## 2014-08-23 18:41: comment

on #335 Escape filenames for use with semantic menu commands ([on GitHub](https://github.com/p-e-w/finalterm/pull/335#issuecomment-53161639))

> Well, Nick, you've [just been immortalized](https://github.com/p-e-w/finalterm/commit/888de97fb224303611f41698daee8475345482e0) :smile_cat:!

## 2014-08-23 18:32: comment

on #334 Fix escaping of single quotes in file menu ([on GitHub](https://github.com/p-e-w/finalterm/pull/334#issuecomment-53161399))

> Thank you for your work. This definitely fixes the problem, but I decided to merge [another PR](https://github.com/p-e-w/finalterm/pull/335) instead which solves the same issue and is slightly simpler and cleaner IMO.
> 
> Therefore, I am closing this pull request.

## 2014-08-23 18:27: comment

on #266 File menu not escaping single quotes ([on GitHub](https://github.com/p-e-w/finalterm/issues/266#issuecomment-53161258))

> Fixed by @Vreality.

## 2014-08-23 18:26: comment

on #335 Escape filenames for use with semantic menu commands ([on GitHub](https://github.com/p-e-w/finalterm/pull/335#issuecomment-53161225))

> I ran a few more tests and found that indeed, I cannot seem to break this solution in practice, which is awesome and means it is definitely a step forward.
> 
> Therefore: **Merged!**
> 
> I would like to give you credit for your contribution in Final Term's About dialog, but I did not find your name anywhere. If you want to see your name listed there, just drop me a line and it will happen. Otherwise, no problem either; in any case your work is very much appreciated!

## 2014-08-23 13:56: comment

on #329 Semantic File menu should have the same Open and Open With entries as nautilus ([on GitHub](https://github.com/p-e-w/finalterm/issues/329#issuecomment-53153524))

> OK, I'm reopening this as a wishlist item but safe to say this is likely not coming anytime soon, especially the transparent sftp translation, as it just sounds too complex for now.

## 2014-08-23 13:53: comment

on #343 Failed to fetch ... ([on GitHub](https://github.com/p-e-w/finalterm/issues/343#issuecomment-53153439))

> Duplicate of https://github.com/p-e-w/finalterm/issues/258.

## 2014-08-23 13:51: comment

on #342 finalterm is stuck with "ps e" ([on GitHub](https://github.com/p-e-w/finalterm/issues/342#issuecomment-53153397))

> Confirmed.

## 2014-08-23 13:50: review comment

on #340 Optimize ps termlet. Runs in ~1.3sec instead of ~2sec on an AMD E-350., file data/Termlets/ps ([on GitHub](https://github.com/p-e-w/finalterm/pull/340#discussion_r16630696))

> I have tested this extensively and noticed a speedup of at least a factor of 20. Great stuff!

## 2014-08-23 13:48: review comment

on #340 Optimize ps termlet. Runs in ~1.3sec instead of ~2sec on an AMD E-350., file data/Termlets/ps ([on GitHub](https://github.com/p-e-w/finalterm/pull/340#discussion_r16630685))

> I believe bash will actually recognize `IFS='\n'` directly

## 2014-08-23 13:46: review comment

on #340 Optimize ps termlet. Runs in ~1.3sec instead of ~2sec on an AMD E-350., file data/Termlets/ps ([on GitHub](https://github.com/p-e-w/finalterm/pull/340#discussion_r16630678))

> Is it ever possible that "PID" stands at the beginning of the line, or is preceded by a tab rather than space? If yes, this could fail...

## 2014-08-23 13:45: review comment

on #340 Optimize ps termlet. Runs in ~1.3sec instead of ~2sec on an AMD E-350., file data/Termlets/ps ([on GitHub](https://github.com/p-e-w/finalterm/pull/340#discussion_r16630672))

> Interesting idea. I like it!

## 2014-08-23 13:45: review comment

on #340 Optimize ps termlet. Runs in ~1.3sec instead of ~2sec on an AMD E-350., file data/Termlets/ps ([on GitHub](https://github.com/p-e-w/finalterm/pull/340#discussion_r16630666))

> This line seems to do nothing.

## 2014-08-23 13:44: review comment

on #340 Optimize ps termlet. Runs in ~1.3sec instead of ~2sec on an AMD E-350., file data/Termlets/ls ([on GitHub](https://github.com/p-e-w/finalterm/pull/340#discussion_r16630664))

> This is a good optimization, with zero undesirable side effects. It seems to me that all the commented lines above are unrelated and unnecessary though. Could you please remove them?

## 2014-08-20 18:49: comment

on #329 Semantic File menu should have the same Open and Open With entries as nautilus ([on GitHub](https://github.com/p-e-w/finalterm/issues/329#issuecomment-52823759))

> Hmm... your last point in particular is definitely valid. But how should the SSH issue be handled in your opinion?

## 2014-08-20 18:46: comment

on #215 opening URL makes finalterm hanging ([on GitHub](https://github.com/p-e-w/finalterm/issues/215#issuecomment-52823294))

> Turns out that `launch_default_for_uri` throws `Error`. Maybe an uncaught error is occurring and blowing up on the stack?

## 2014-08-20 18:40: comment

on #335 Escape filenames for use with semantic menu commands ([on GitHub](https://github.com/p-e-w/finalterm/pull/335#issuecomment-52822480))

> I like the simplicity of this solution, but unfortunately, it breaks if the parameter contains single quotes that are already escaped :(

## 2014-08-20 18:36: review comment

on #340 Optimize ps termlet. Runs in ~1.3sec instead of ~2sec on an AMD E-350., file data/Termlets/ps ([on GitHub](https://github.com/p-e-w/finalterm/pull/340#discussion_r16495382))

> I prefer variable names that can be immediately understood without deciphering abbreviations. How about `first_line` instead, with the initial value being `true`?
> 
> Also, that being said, can't the two `if` blocks actually be **_merged_** to create a much more concise and elegant termlet? Currently, we're checking whether we are in the header line in two different places using two different methods.

## 2014-08-20 18:30: review comment

on #340 Optimize ps termlet. Runs in ~1.3sec instead of ~2sec on an AMD E-350., file data/Termlets/ps ([on GitHub](https://github.com/p-e-w/finalterm/pull/340#discussion_r16495013))

> It would be nice if this `if` block header followed the style of the one below. Also note http://stackoverflow.com/questions/669452/is-preferable-over-in-bash-scripts, though it shouldn't matter much here.

## 2014-08-20 18:28: comment

on #340 Optimize ps termlet. Runs in ~1.3sec instead of ~2sec on an AMD E-350. ([on GitHub](https://github.com/p-e-w/finalterm/pull/340#issuecomment-52820669))

> This works like a charm (around 40% speedup on my system), and as indicated by @ferki probably fixes #328. I have a few style quibbles I'm annotating in the code but besides that, this looks good to merge!

## 2014-08-20 18:24: comment

on #341 Get rid of a couple warning messages. ([on GitHub](https://github.com/p-e-w/finalterm/pull/341#issuecomment-52820085))

> To be honest, I have often considered removing most existing `try`/`catch` clauses to simplify the code at the cost of a few additional warning messages, which have never helped me in the past anyway.

## 2014-08-20 18:23: comment

on #341 Get rid of a couple warning messages. ([on GitHub](https://github.com/p-e-w/finalterm/pull/341#issuecomment-52819876))

> Thank you for your effort here. I have to admit I'm a bit undecided as to whether I actually want to merge this. As it stands, this adds 15 lines of code with no benefit at all (as indicated in the comments, this is _not_ "real" error handling) besides silencing the warnings, especially in the case of the regex which is almost guaranteed not to fail in practice. I merged such a PR before and have regretted it many times since as the `try`/`catch` clauses needlessly clutter up the code (and add indentation). The truth is that the `valac` (and `gcc`!) warnings are probably never going to disappear because Vala itself simply has too many bugs. What do you think, is the removal or a few warnings worth the clutter?
> 
> I'm not referring to the `add_child` fix here of course, that one makes perfect sense.
> 
> P.S.: For some reason your commit messages are doubled. Don't know what's going on here.

## 2014-08-20 18:15: comment

on #339 Remove last semicolon from control_sequence ([on GitHub](https://github.com/p-e-w/finalterm/pull/339#issuecomment-52818517))

> This breaks command autocompletion on my system, with "Unrecognized control sequence" error messages. Not sure yet what exactly the issue is. bash string manipulation is quite tricky...

## 2014-08-19 18:52: comment

on #215 opening URL makes finalterm hanging ([on GitHub](https://github.com/p-e-w/finalterm/issues/215#issuecomment-52681242))

> Hmm... I actually believe the parser is one of Final Term's strongest points from an architectural POV. Other approaches might be slightly more efficient, but Final Term's system is completely modular, making it possible to add new control sequences with ease. Compare this with other terminals' parsers, which usually are basically huge nested `switch` blocks trying desperately to implement an ill-defined state machine. But maybe you have other ideas, would love to hear them!

## 2014-08-19 18:47: comment

on #322 not reading bashrc on startup ([on GitHub](https://github.com/p-e-w/finalterm/issues/322#issuecomment-52680654))

> I think I see a fix that could satisfy all purposes: Include the user's `.bashrc` not at the beginning but at the end of `bash_startup`. That way, the user is free to override Final Term's defaults, in line with the way we do configuration for other purposes as well. What do you think?

## 2014-08-19 18:42: comment

on #324 Get rid of a couple warning messages. ([on GitHub](https://github.com/p-e-w/finalterm/pull/324#issuecomment-52679790))

> I love your work! Because you created this pull request from your _master_ branch and have since pushed other changes to that branch, several commits with different purposes are now part of this PR. Could you split your work into feature branches and submit them as separate PRs?

## 2014-08-19 18:38: comment

on #320 Finalterm does not highlight files and directories ([on GitHub](https://github.com/p-e-w/finalterm/issues/320#issuecomment-52679263))

> Final Term could set an environment variable (`IS_FINALTERM`), but indeed all `.bashrc` needs to do is examine `bash`'s parent process (and if that is `bash` again, its grandparent process and so on). This could be written as, say, a Python script with ease and probably even in bashscript directly.

## 2014-08-19 18:32: comment

on #338 Hidden files not displaying with `ls -a` ([on GitHub](https://github.com/p-e-w/finalterm/issues/338#issuecomment-52678293))

> Confirmed.

## 2014-08-19 18:29: comment

on #215 opening URL makes finalterm hanging ([on GitHub](https://github.com/p-e-w/finalterm/issues/215#issuecomment-52677787))

> Thank you for the additional information, I'll take a deeper look. Also, I'm **REALLY** excited about the things you are working on in your fork, especially the emulation stuff. Very few people have the guts to dig into that!
> 
> @github: Your autolinking system is severely broken. Please fix!

## 2014-08-19 18:24: comment

on #336 Cannot install according to your instructions for Ubuntu ([on GitHub](https://github.com/p-e-w/finalterm/issues/336#issuecomment-52677010))

> Duplicate of https://github.com/p-e-w/finalterm/issues/258. You can find a workaround there. Unfortunately, I'm not the owner of the PPA so I cannot fix this problem by myself.

## 2014-08-19 18:20: comment

on #322 not reading bashrc on startup ([on GitHub](https://github.com/p-e-w/finalterm/issues/322#issuecomment-52676463))

> I'm not sure I follow. In particular, what do you mean by
> 
> > Having defined a whatever var in .bashrc, whatever is defined in finalterm, thus .bashrc is correctly read. but bash_startup overrides ls, ps and wget due to the previously cited code.
> 
> Why would `bash_startup` setting termlet aliases cause `.bashrc` not to be read? Or is the only problem those aliases, and all your other settings are respected? In that case, I'm afraid that's a Final Term "feature" and fundamental part of its functionality.

## 2014-08-19 18:15: comment

on #330 Autocompletion menu displayed on unfocus or minimization ([on GitHub](https://github.com/p-e-w/finalterm/issues/330#issuecomment-52675710))

> This is a duplicate of https://github.com/p-e-w/finalterm/issues/193, and while it is high on my personal "biggest annoyances" list, I'm at a loss for how to fix it. I have tried many approaches, but there always seems to be at least one unsolvable problem remaining.

## 2014-08-19 18:12: comment

on #329 Semantic File menu should have the same Open and Open With entries as nautilus ([on GitHub](https://github.com/p-e-w/finalterm/issues/329#issuecomment-52675258))

> Nautilus typically offers mostly GUI programs, but Final Term's palette consists of terminal programs only. There is a good reason for that in the sense that it allows the user to stay within the terminal context. This becomes especially apparent when SSH is involved, where "Open with gedit..." or similar items simply don't make sense, while nano and vi are still perfectly applicable. I therefore do not think this would be a sensible enhancement in general.
> 
> However, if you wish to see this feature on your system, all you have to to is edit https://github.com/p-e-w/finalterm/blob/master/data/TextMenus/filename.ftmenu.

## 2014-08-19 18:05: comment

on #215 opening URL makes finalterm hanging ([on GitHub](https://github.com/p-e-w/finalterm/issues/215#issuecomment-52674363))

> I still cannot reproduce, and am not sure what could possibly go wrong here. Final Term simply [invokes](https://github.com/p-e-w/finalterm/blob/master/src/FinalTerm.vala#L379)
> 
> ```
> AppInfo.launch_default_for_uri((url.index_of("www.") == 0) ? "http://" + url : url, null);
> ```
> 
> which is a standard GLib call for this case. Ideas are welcome.

## 2014-08-19 17:59: comment

on #328 Semantic file menu not recognizing output correctly. ([on GitHub](https://github.com/p-e-w/finalterm/issues/328#issuecomment-52673370))

> The `ls` issue is known, and already marked as a TODO in https://github.com/p-e-w/finalterm/blob/master/data/Termlets/ls#L8. This should be possible to fix before the first stable release, and I have marked this bug as such.
> 
> I'm really intrigued about the `ps` problem, and cannot reproduce it on my system (admittedly, I have no four-digit PIDs though). I have always thought the [`ps` termlet](https://github.com/p-e-w/finalterm/blob/master/data/Termlets/ps) to be the most reliable one, due to its simple logic. Maybe you can look at the termlet's code and get an idea where it goes wrong in your case?

## 2014-08-19 17:52: comment

on #326 Window doesn't display until it's updated after switching workspaces ([on GitHub](https://github.com/p-e-w/finalterm/issues/326#issuecomment-52672326))

> Hmm... I don't know about you but this sure looks and sounds like a window manager bug to me. Workspace switching is completely out of control and context for Final Term, and works on GNOME without problems.
> 
> Also, the dropdown is _not_ animated – I wish it were... ;)

## 2014-08-19 17:43: comment

on #325 Problems with ncurses programs ([on GitHub](https://github.com/p-e-w/finalterm/issues/325#issuecomment-52671081))

> As for the other part of your question: I actually like having separate files for key bindings, themes etc.. I don't think this will be changed in the future, unless there is a lot of demand for it.

## 2014-08-19 17:42: comment

on #325 Problems with ncurses programs ([on GitHub](https://github.com/p-e-w/finalterm/issues/325#issuecomment-52670898))

> All currently existing issues with more complex graphical terminal programs have their root cause in https://github.com/p-e-w/finalterm/issues/121. Once xterm emulation is reasonably complete, these issues will go away automatically. Unfortunately, there is no easy fix for this and the poorly documented terminal magic will have to be hand-implemented step by step.
> 
> I'm happy to hear bidir support is better in Final Term than in other programs though!

## 2014-08-11 16:41: comment

on #311 Fix Ctrl+D Crashes and Freezes (#296) ([on GitHub](https://github.com/p-e-w/finalterm/pull/311#issuecomment-51805962))

> I closed #296 per the instructions on Bountysource and you should now be able to claim the bounty.

## 2014-08-11 16:37: comment

on #7 Support output selection and copy & paste [$65] ([on GitHub](https://github.com/p-e-w/finalterm/issues/7#issuecomment-51805376))

> @efouladi: I'm very excited to hear that you are undertaking to implement this important feature. As noted in https://github.com/p-e-w/finalterm/issues/301, deep changes to `TerminalView` and `TerminalOutputView` are planned and will significantly affect how copy & paste can work. Could you give an outline describing how you intend to go about this so we can make sure it is compatible with what is coming? Feel free to email me if you want.

## 2014-08-10 13:32: comment

on #311 Fix Ctrl+D Crashes and Freezes (#296) ([on GitHub](https://github.com/p-e-w/finalterm/pull/311#issuecomment-51714982))

> I did a bit more debugging work this weekend but it feels like trying to get a picture of a dark room by repeatedly poking a stick into it.
> 
> I can now produce a hang only by opening and closing at least 50 tabs. I have never seen another crash. So while a tiny issue remains, and remains mysterious, #296 has been reduced from a show-stopper to a minor nuisance.
> 
> I am not going to merge this PR because the "sleep" approach feels unclean and creates other issues as described above. However, your key insight that there is a GTK thread safety issue underneath all this was the foundation for the simple and effective fix https://github.com/p-e-w/finalterm/commit/6ec39f8215b0732f52f74b0d96ed48abbffc1d9f. I don't think I could have guessed this problem source even if I had spent a year working on the bug. I therefore would like to award you the bounty I placed on #296, and invite you to claim it on Bountysource so I can do just that. :smiley: :moneybag:

## 2014-08-10 13:18: comment

on #306 wait after kill, seems to fix one cause of UI hang (#296) ([on GitHub](https://github.com/p-e-w/finalterm/pull/306#issuecomment-51714678))

> Superseded by https://github.com/p-e-w/finalterm/pull/311.

## 2014-08-10 13:09: comment

on #10 Support characters entered using compose keys ([on GitHub](https://github.com/p-e-w/finalterm/issues/10#issuecomment-51714468))

> Fixed by @hamzadis.

## 2014-08-10 13:08: comment

on #317 Added proper Unicode input handling ([on GitHub](https://github.com/p-e-w/finalterm/pull/317#issuecomment-51714431))

> Merged at last! Thank you for your patience. I tested this thoroughly and it worked perfectly no matter what I tried. Therefore, I think it is fair to say that you fixed #10 :)

## 2014-08-10 12:46: comment

on #323 + and - buttons in preferences makes window smaller always ([on GitHub](https://github.com/p-e-w/finalterm/issues/323#issuecomment-51713937))

> This seems to be a duplicate of https://github.com/p-e-w/finalterm/issues/152, which I thought to be fixed long ago. I cannot reproduce this on any of my systems. Are you running the latest master?

## 2014-08-10 12:43: comment

on #322 not reading bashrc on startup ([on GitHub](https://github.com/p-e-w/finalterm/issues/322#issuecomment-51713866))

> Final Term's startup file [sources your .bashrc](https://github.com/p-e-w/finalterm/blob/master/data/Startup/bash_startup.in#L4), so if that does not get loaded there is a bug.
> 
> Output selection is being tracked in https://github.com/p-e-w/finalterm/issues/7.

## 2014-08-10 12:40: comment

on #318 Auto-complete Dropdown Extends off Edge of Screen ([on GitHub](https://github.com/p-e-w/finalterm/issues/318#issuecomment-51713781))

> Do you have the means to debug this on your machine (with [Nemiver](https://wiki.gnome.org/Apps/Nemiver) maybe?). The line I pointed out should limit `width` to 50 px + 40 characters. From your screenshot it is evident that on your system that does not work as intended. This seems to imply that either the character width is messed up, or that the width does not actually get set for some reason.

## 2014-08-10 12:34: comment

on #320 Finalterm does not highlight files and directories ([on GitHub](https://github.com/p-e-w/finalterm/issues/320#issuecomment-51713651))

> `sudo` spawns another instance of `bash` without Final Term being able to inject its logic into it. I see no way to fix this short of patching `bash`. You can, however, replace the user's `.bashrc` with Final Term's `bash_startup` as a workaround. That way, the hooks get executed whenever a `bash` shell is spawned from that user's account – unfortunately, also in other terminal emulators.

## 2014-08-05 20:09: comment

on #311 Fix Ctrl+D Crashes and Freezes (#296) ([on GitHub](https://github.com/p-e-w/finalterm/pull/311#issuecomment-51252286))

> > I am still irritated that my workaround seemed to work stable on my system but not on yours, maybe that says us something.
> 
> Indeed. All signs seem to point towards a race condition which might be affected by system speed and other external parameters.
> 
> To my shame I must confess that I did not find time to investigate during the past weekend as I had promised. I really do want to see this issue closed for good though so I will try my best to do it the upcoming weekend instead. :8ball:

## 2014-08-05 20:04: comment

on #317 Added proper Unicode input handling ([on GitHub](https://github.com/p-e-w/finalterm/pull/317#issuecomment-51251706))

> Sorry for the delay in merging; I'm a little busy at the moment but will try my best to get to it this weekend. :8ball:

## 2014-08-01 16:53: comment

on #314 'ls' Command: Strange Behavior in home directory (~) ([on GitHub](https://github.com/p-e-w/finalterm/issues/314#issuecomment-50908008))

> Happy to hear that :)

## 2014-08-01 16:51: comment

on #318 Auto-complete Dropdown Extends off Edge of Screen ([on GitHub](https://github.com/p-e-w/finalterm/issues/318#issuecomment-50907879))

> A curious problem which I believed to be fixed already. In fact, I don't quite see how this is even possible given that the width of the popup is [hard limited to 40 characters](https://github.com/p-e-w/finalterm/blob/master/src/Autocompletion.vala#L188). Are you running the latest master?

## 2014-08-01 16:44: comment

on #319 Trusty tahr ubuntu packages ([on GitHub](https://github.com/p-e-w/finalterm/issues/319#issuecomment-50906989))

> Duplicate of https://github.com/p-e-w/finalterm/issues/258.

## 2014-08-01 16:42: comment

on #321 Ubuntu 14.04 support ? ([on GitHub](https://github.com/p-e-w/finalterm/issues/321#issuecomment-50906838))

> Duplicate of https://github.com/p-e-w/finalterm/issues/258.

## 2014-07-26 06:18: comment

on #316 suggestion : hide the collapse triangle for single line command ([on GitHub](https://github.com/p-e-w/finalterm/issues/316#issuecomment-50224788))

> Duplicate of https://github.com/p-e-w/finalterm/issues/218.

## 2014-07-26 06:14: comment

on #317 Added proper Unicode input handling ([on GitHub](https://github.com/p-e-w/finalterm/pull/317#issuecomment-50224713))

> > The user configuration handling currently captures the enter key event making hex entry impossible if the IM filtering is placed after the keybind handling.
> 
> I see... the proper way would be to introduce another state for keybindings that lets them react to whether the input method is currently inside an input sequence or not, but that would be overkill IMO. Sadly, some relatively interesting keys, such as `^` on my German keyboard, can not be bound by the user configuration in the current state.
> 
> > but only after I created the pull request, and now I can't change it I think
> 
> ```
> git commit --amend -m "Added proper Unicode input handling"
> git push -f origin master
> ```
> 
> :)
> 
> <br>
> 
> Another idea, I believe
> 
> ```
> private bool on_key_release_event(Gdk.EventKey event) {
>     im_context.filter_keypress(event);
>     return true;
> }
> ```
> 
> should be changed to
> 
> ```
> private bool on_key_release_event(Gdk.EventKey event) {
>     return im_context.filter_keypress(event);
> }
> ```
> 
> so that other handlers can still capture `key_release_event` if necessary. What to you think?

## 2014-07-25 19:48: comment

on #317 Added proper Unicode input handling ([on GitHub](https://github.com/p-e-w/finalterm/pull/317#issuecomment-50196143))

> Minor quibble: There are two typos in the commit message ("propper" -> "proper", "handlind" -> "handling"). Not a big deal though.

## 2014-07-25 19:47: comment

on #317 Added proper Unicode input handling ([on GitHub](https://github.com/p-e-w/finalterm/pull/317#issuecomment-50195988))

> Thank you for solving that riddle. I would have never guessed it is necessary to manually define an input context; I had always assumed that would be built into the event mechanism already.
> 
> Two remarks:
> 1. The input method should definitely _not_ override user configuration; if the user wishes to make a key combination do a certain thing, we should not prevent him from doing that. Therefore, I believe the call to `filter_keypress` in `on_key_press_event` should be moved to line 233, where `send_text_to_shell` currently is.
> 2. In the same vein: Since `send_text_to_shell` is now invoked by the `IMContext`'s `commit` signal, shouldn't the call to `send_text_to_shell` in `on_key_press_event` be removed? Please correct me if I misunderstood something.

## 2014-07-23 17:59: comment

on #313 Changing opacity resizes the window ([on GitHub](https://github.com/p-e-w/finalterm/issues/313#issuecomment-49911102))

> Try commenting https://github.com/p-e-w/finalterm/blob/master/src/FinalTerm.vala#L59 and then recompiling, which will remove the application menu. Of course, then you also won't be able to open the preferences dialog, but you should be able to modify the opacity value nonetheless using _dconf-editor_ or a similar tool.

## 2014-07-23 17:56: comment

on #311 Fix Ctrl+D Crashes and Freezes (#296) ([on GitHub](https://github.com/p-e-w/finalterm/pull/311#issuecomment-49910652))

> I must admit I'm a bit out of my depth here. I see the stacktrace alright, but what does it really mean? The thread seems to be stuck in a mutex lock, eventually caused by `g_source_attach` (the culprit seems to be this line: https://github.com/GNOME/glib/blob/master/glib/gmain.c#L1142). I'm not sure how to proceed from there. Will investigate further on the weekend.

## 2014-07-23 17:48: comment

on #313 Changing opacity resizes the window ([on GitHub](https://github.com/p-e-w/finalterm/issues/313#issuecomment-49909512))

> Hmm... there is definitely a bug there. I still cannot reproduce it on Fedora, though. Maybe it has to do with Luna rendering the GApplicationMenu as a "bar" menu.

## 2014-07-23 17:45: comment

on #315 Dropdown when the leftmost monitor is no the primary one ([on GitHub](https://github.com/p-e-w/finalterm/pull/315#issuecomment-49909120))

> Merged. Thank you for your contribution! I have added your name to the about dialog credits.

## 2014-07-23 17:30: comment

on #269 Support NixOS/Nixpkgs ([on GitHub](https://github.com/p-e-w/finalterm/issues/269#issuecomment-49907164))

> Has anyone tested this on Mac? Does this mean that https://github.com/p-e-w/finalterm/issues/92 is fixed?

## 2014-07-23 17:28: comment

on #169 Add option to disable menubar ([on GitHub](https://github.com/p-e-w/finalterm/issues/169#issuecomment-49906935))

> If you comment https://github.com/p-e-w/finalterm/blob/master/src/FinalTerm.vala#L59, the menu will be gone.

## 2014-07-23 17:24: comment

on #314 'ls' Command: Strange Behavior in home directory (~) ([on GitHub](https://github.com/p-e-w/finalterm/issues/314#issuecomment-49906482))

> I cannot reproduce this on my system. It must have something to do with the filenames in your home directory.
> 
> Could you provide a list of file and folder names in that directory? Alternatively, if you are not comfortable giving out that information, maybe you can narrow the problem down to one or two files yourself. There should be at least one file that sticks out as having a somehow "different" name (probably the one just before the first file that is displayed).

## 2014-07-23 17:20: comment

on #313 Changing opacity resizes the window ([on GitHub](https://github.com/p-e-w/finalterm/issues/313#issuecomment-49905868))

> I cannot reproduce this. Could you provide more details?

## 2014-07-17 17:39: comment

on #311 Fix Ctrl+D Crashes and Freezes (#296) ([on GitHub](https://github.com/p-e-w/finalterm/pull/311#issuecomment-49339209))

> > And if there are really (small) new issues, or stuff to be improved like another way for the thread-communication, couldn't this be better done later (after more people could play with a more stable finalterm)?
> 
> As the crashes are already gone completely and the hangs are gone almost completely I don't think it's necessary to introduce any hacks at this point anymore. Let's fix this issue properly. The only task that remains after this change is to fix the hangs. I am now almost certain that these are caused by an entirely different problem. You had the crucial insight that the crashes were caused by GTK actions being performed from outside of the main thread. The mitigation for this is the `threads_add_idle` fix, which on my system works perfectly (I still have not produced a single crash with it). Indeed, any issue that is caused by GTK thread safety limitations should be completely eliminated by the use of `threads_add_idle` if the docs are to be believed, and I do believe them.
> 
> The fact that _hangs_ still occur indicates that they are not caused by GTK threading issues at all. The fact that (at least on my system), the number of hangs was significantly reduced after the `command_channel` fix further corroborates that idea.
> 
> I therefore believe that your pull request fixing not only the crashes, but the hangs as well has nothing to do with threading at all. Instead, I suspect it to be related to the 2000 ms timeout, which basically gives the shell time to terminate before further action can occur. The hangs must be caused by a deadlock, as the process does not consume CPU time when it hangs. The timeout probably allows the lock to be released by preventing a race condition.
> 
> Alas, all this is becoming very difficult to test on my system as the `command_channel` fix has almost eliminated hangs for me. My testing procedure is as follows:
> 1. Start Final Term
> 2. Open 4 additional tabs (`,tab 4`)
> 3. Press `Ctrl+D` to close them one by one
> 
> In the past 20 trials, closing 100 widgets in total, I have seen only a single hang (and no crashes). Do you know of a better way to reproduce hangs?
> 
> In any case, I don't believe it makes sense to pursue the "signal the main thread" angle any further – because we _are_ signalling the main thread now. If main thread race conditions somehow still were the issue, this would be a bug in GTK, and while there of course are bugs in GTK, I don't think this is one. Instead, we should try to find the cause of the hangs (lock?). I'm going to fire up Nemiver now and try to understand what causes the lock. You seem to have done some research in this direction on your blog already. When it freezes now, does it still get stuck in the same lock?

## 2014-07-17 16:58: review comment

on #311 Fix Ctrl+D Crashes and Freezes (#296), file src/Terminal.vala ([on GitHub](https://github.com/p-e-w/finalterm/pull/311#discussion_r15069626))

> Yes, I did see that issue, unfortunately (as well as other weirdnesses where tabs suddenly closed, or did not close, or the wrong tab was closed). I assume these issues are all triggered by this timing problem.

## 2014-07-16 18:46: comment

on #296 Segfaults, GTK errors and hangs with NestingContainer [$70 awarded] ([on GitHub](https://github.com/p-e-w/finalterm/issues/296#issuecomment-49209217))

> Partially fixed in https://github.com/p-e-w/finalterm/commit/6ec39f8215b0732f52f74b0d96ed48abbffc1d9f thanks to @onli's insights.

## 2014-07-16 18:44: comment

on #311 Fix Ctrl+D Crashes and Freezes (#296) ([on GitHub](https://github.com/p-e-w/finalterm/pull/311#issuecomment-49208994))

> I just pushed [a commit](https://github.com/p-e-w/finalterm/commit/6ec39f8215b0732f52f74b0d96ed48abbffc1d9f) to master making two changes:
> - The `close` signal is now wrapped in `Gdk.threads_add_idle`. **This fixes _all_ crashes on my system!** I have opened and closed hundreds of widgets without a single crash after this fix. This is a definite confirmation of your theory.
> - `command_channel` is now checked for readability. **This fixes _most_ hangs on my system.** I had this idea after seeing a related error message once (never saw it again before or since) during a crash.
> 
> Please try if you can reproduce crashes with these changes. If no, I guess we can consider the crash/segfault issues solved, leaving the (reduced) hangs.

## 2014-07-16 17:27: review comment

on #311 Fix Ctrl+D Crashes and Freezes (#296), file src/Terminal.vala ([on GitHub](https://github.com/p-e-w/finalterm/pull/311#discussion_r15013993))

> Of course, this timeout leaves the issue I described: Close a widget with the "X", then quickly press `Ctrl+D` on another one – the `SIGCHLD` from both will fall within the `close_in_progress` window, and the second widget will be left open :disappointed_relieved:. I don't think it will be possible to eliminate such issues while keeping timeouts anywhere.

## 2014-07-16 17:23: review comment

on #311 Fix Ctrl+D Crashes and Freezes (#296), file src/FinalTerm.vala ([on GitHub](https://github.com/p-e-w/finalterm/pull/311#discussion_r15013731))

> As small as the possibility may be: This _still_ does not guarantee that the right widget is closed (e.g. if the file sync is slow for some reason).

## 2014-07-16 17:21: review comment

on #311 Fix Ctrl+D Crashes and Freezes (#296), file src/FinalTerm.vala ([on GitHub](https://github.com/p-e-w/finalterm/pull/311#discussion_r15013587))

> Also note the possibility of multiple child processes terminating simultaneously with only one `SIGCHLD` being sent as explained in the comment in the original code, though I haven't gotten this to work either.

## 2014-07-16 17:19: review comment

on #311 Fix Ctrl+D Crashes and Freezes (#296), file src/FinalTerm.vala ([on GitHub](https://github.com/p-e-w/finalterm/pull/311#discussion_r15013519))

> `waitpid` needs to be called whenever a child process exists, not only if it was killed. You can see this by the fact that simply closing tabs with the "X" button creates zombies again.

## 2014-07-16 17:18: review comment

on #311 Fix Ctrl+D Crashes and Freezes (#296), file src/FinalTerm.vala ([on GitHub](https://github.com/p-e-w/finalterm/pull/311#discussion_r15013450))

> I agree. The tempfile definitely needs to go and be replaced with a completely in-memory solution (although it kindof already is on distros that mount `/tmp` as a tmpfs).

## 2014-07-16 17:17: review comment

on #311 Fix Ctrl+D Crashes and Freezes (#296), file src/FinalTerm.vala ([on GitHub](https://github.com/p-e-w/finalterm/pull/311#discussion_r15013383))

> Typo (p_r_ogress)

## 2014-07-16 17:17: review comment

on #311 Fix Ctrl+D Crashes and Freezes (#296), file src/FinalTerm.vala ([on GitHub](https://github.com/p-e-w/finalterm/pull/311#discussion_r15013358))

> This means that the `FinalTerm` class cannot safely be instantiated multiple times any more, which while not critical is definitely a disadvantage.

## 2014-07-13 17:07: comment

on #310 Color Emoji support/multi-color fonts (FreeType 2.5?) ([on GitHub](https://github.com/p-e-w/finalterm/issues/310#issuecomment-48846186))

> That's pretty cool actually :) If this is indeed in FreeType, it should probably work out of the box with the right version.
> 
> I'll definitely give this a try.

## 2014-07-13 17:03: comment

on #311 Fix Ctrl+D Crashes and Freezes (#296) ([on GitHub](https://github.com/p-e-w/finalterm/pull/311#issuecomment-48846096))

> Seeing the cleaned code, I have at last understood how your approach works (please correct me if I'm wrong): Every second, it checks whether `posixCloseEvent` is set, and if yes, closes the active pane. `posixCloseEvent`, on the other hand, is set when a shell process exits but we are not within the 2 second `closingProcessRunning` time window, the assumption being that in this case the shell must have exited directly.
> 
> Regrettably, now that I grasp the idea, I have been able to break it quite easily:
> - Split the terminal into two panes
> - Close the left pane (right click -> "Close")
> - _as fast as possible_ (well, you have 2 seconds) activate the other pane and press `Ctrl+D` to exit the shell
> - Since the shell exited while `closingProcessRunning` was still set, `posixCloseEvent` never gets set, and as a result the window remains open (but unusable, with the text "exit" displayed)
> 
> Clearly, lowering the loop timeout would not fix this, only lowering the `kill` timeout could – but this is likely to reintroduce crashes again :unamused:
> 
> Another issue, at least in theory, is that it is possible to terminate a shell, then quickly switch to another tab/pane so that the wrong TerminalWidget is active when the loop realizes the shell was closed, resulting in the wrong widget getting closed. This again could be mitigated by lowering the timeout, but that would get arbitrarily ugly while never being completely safe. More issues might exist, and by rapidly closing panes and switching around I have actually been able to produce all kinds of weird and unwanted behavior.
> 
> We should probably look at the threading/signalling angle again, and abandon timeouts altogether. The fact that, as you wrote, `threads_add_idle` causes crashes again seems to indicate that the actual cause might be a different one anyway.

## 2014-07-13 16:40: review comment

on #311 Fix Ctrl+D Crashes and Freezes (#296), file src/FinalTerm.vala ([on GitHub](https://github.com/p-e-w/finalterm/pull/311#discussion_r14859227))

> Thanks for cleaning up the code. This is the last instance left where there should be no space after the function name.

## 2014-07-13 16:39: review comment

on #311 Fix Ctrl+D Crashes and Freezes (#296), file src/FinalTerm.vala ([on GitHub](https://github.com/p-e-w/finalterm/pull/311#discussion_r14859220))

> Given that this loop breaks in the first iteration no matter what, the entire loop must be equivalent to
> 
> ```
> Posix.waitpid(-1, null, Posix.WNOHANG);
> ```
> 
> or am I missing something?

## 2014-07-13 16:34: comment

on #309 To swap 'split' labels ([on GitHub](https://github.com/p-e-w/finalterm/pull/309#issuecomment-48845306))

> I'm not sure about this. While it seems to be true that other terminals use these terms in the reverse connotation, Final Term's terminology aligns with that of GTK (see e.g. the screenshot on http://developer.gimp.org/api/2.0/gtk/GtkPaned.html).

## 2014-07-13 16:27: comment

on #310 Color Emoji support/multi-color fonts (FreeType 2.5?) ([on GitHub](https://github.com/p-e-w/finalterm/issues/310#issuecomment-48845095))

> What exactly would "emoji support" mean in the context of a terminal emulator? I can understand what this would entail in, say, an IRC client, but a virtual terminal? Since e.g `:)` might well have a symbolic meaning in shell output, I don't think we want this to be auto-substituted by a smiling face...

## 2014-07-13 16:23: comment

on #312 Tab-bar is transparent ([on GitHub](https://github.com/p-e-w/finalterm/issues/312#issuecomment-48844956))

> Do you actually have multiple tabs open? Because it looks like this is simply the GMenu shim.

## 2014-07-12 07:22: comment

on #306 wait after kill, seems to fix one cause of UI hang (#296) ([on GitHub](https://github.com/p-e-w/finalterm/pull/306#issuecomment-48804729))

> > Maybe there is a good way to instantly react on the change without polling explicitly?
> 
> Have a look at http://valadoc.org/#!api=gdk-3.0/Gdk.threads_add_idle: _"This variant of add_full calls function with the GDK lock held. It can be thought of a MT-safe version for GTK+ widgets for the following use case, where you have to worry about idle_callback running in thread A and accessing self after it has been finalized in thread B:"_
> 
> Maybe this is already the answer and makes polling obsolete. If your theory is true and the underlying cause is a threading problem, this should fix it. It's also not deprecated, unlike `threads_init`.
> 
> > The nice thing about this is that the waitpid-approach is not necessarily needed anymore, if I understand the architecture correctly. I will add a function to close the command_channel in Terminal, which was called using the waitpid-pid, called now from the close event in TerminalWidget.
> 
> The main purpose of `waitpid` is not to provide a callback supplying the PID but to prevent the process from turning defunct ("zombie"). The docs at http://linux.die.net/man/2/waitpid indicate that _"if a wait is not performed, then the terminated child remains in a "zombie" state"_, so there seems to be no alternative to it.
> 
> > How does that work properly - it is probably easiest to just send another, clean pull request?
> 
> Yep, this would be best. You can also rebase on your machine and then force-push into the existing branch which should update this pull request; I see this happening on GitHub a lot.

## 2014-07-11 16:47: comment

on #306 wait after kill, seems to fix one cause of UI hang (#296) ([on GitHub](https://github.com/p-e-w/finalterm/pull/306#issuecomment-48754408))

> The good news is that with your changes, I have thus far been unable to produce any crash :fireworks: 
> 
> The bad news is that this approach introduces a "wait time" between exiting a shell and the tab being closed, which is not really what we want from a UX perspective. Also, I have found that this leaves defunct shell processes around, which is not surprising since it removes the call to `waitpid`. On a side note, much of the changeset seems to be nonfunctional and should be removed; I have annotated the appropriate portions of the diff.
> 
> Overall, you are clearly on the right path as the crashes are gone, but given the new problems I'm afraid it's not quite there yet. Please don't give up though, I want to see a proper fix more than anything! My feeling is that without a full understanding of what really causes the problem, such a fix will be very hard to pull off. I agree with you that the cause might well lie in GTK+ (or Clutter, though I think that less likely). One hint could be that in older commits such as https://github.com/p-e-w/finalterm/commit/b34c51b739588bd0523b2f2379b1d96edf587038, the issue does not arise.
> 
> It's cool that you blogged about your efforts on https://www.onli-blogging.de/, BTW :smiley:

## 2014-07-11 16:34: review comment

on #306 wait after kill, seems to fix one cause of UI hang (#296), file src/TerminalWidget.vala ([on GitHub](https://github.com/p-e-w/finalterm/pull/306#discussion_r14830059))

> This change is unnecessary

## 2014-07-11 16:34: review comment

on #306 wait after kill, seems to fix one cause of UI hang (#296), file src/TerminalWidget.vala ([on GitHub](https://github.com/p-e-w/finalterm/pull/306#discussion_r14830047))

> There should be no indentation here

## 2014-07-11 16:33: review comment

on #306 wait after kill, seems to fix one cause of UI hang (#296), file src/TerminalWidget.vala ([on GitHub](https://github.com/p-e-w/finalterm/pull/306#discussion_r14830034))

> This change is unnecessary

## 2014-07-11 16:33: review comment

on #306 wait after kill, seems to fix one cause of UI hang (#296), file src/NestingContainer.vala ([on GitHub](https://github.com/p-e-w/finalterm/pull/306#discussion_r14830012))

> Apart from these two lines, all the changes in this file seem to be style changes (indentation, blocks) and are thus unnecessary.

## 2014-07-11 16:32: review comment

on #306 wait after kill, seems to fix one cause of UI hang (#296), file src/FinalTerm.vala ([on GitHub](https://github.com/p-e-w/finalterm/pull/306#discussion_r14829964))

> Same here

## 2014-07-11 16:32: review comment

on #306 wait after kill, seems to fix one cause of UI hang (#296), file src/FinalTerm.vala ([on GitHub](https://github.com/p-e-w/finalterm/pull/306#discussion_r14829957))

> There should be no space after the exclamation mark

## 2014-07-11 16:31: review comment

on #306 wait after kill, seems to fix one cause of UI hang (#296), file src/FinalTerm.vala ([on GitHub](https://github.com/p-e-w/finalterm/pull/306#discussion_r14829934))

> You seem to be using spaces for indentation. Please switch them to tabs.

## 2014-07-11 16:27: comment

on #308 tmux-like functionality ([on GitHub](https://github.com/p-e-w/finalterm/issues/308#issuecomment-48752169))

> Final Term's data structures should make implementing session persistence very easy in the future :)

## 2014-07-11 16:23: comment

on #307 Can't install on Ubuntu ([on GitHub](https://github.com/p-e-w/finalterm/issues/307#issuecomment-48751744))

> Duplicate of https://github.com/p-e-w/finalterm/issues/258.

## 2014-07-07 17:00: comment

on #306 wait after kill, seems to fix one cause of UI hang (#296) ([on GitHub](https://github.com/p-e-w/finalterm/pull/306#issuecomment-48206326))

> I think you might be on to something here, but I actually get crashes and hangs also (mostly, in fact) when exiting the shell directly, in which case `terminate_shell` is never called.
> 
> To reproduce, spawn a lot of tabs (`,tab 10`), then repeatedly press `Ctrl+D` to close them one by one. Observe that `terminate_shell` is never called, yet there is usually a crash or hang.
> 
> In total, I have observed three different behaviors in #296, all undesirable:
> - Hang with no relevant output at all
> - `Gdk-ERROR: BadDrawable (invalid Pixmap or Window parameter)` (+ crash)
> - Segmentation fault (+ crash)
> 
> At least the first two seem to occur independently from `terminate_shell`.

## 2014-07-07 16:49: comment

on #261 FreeBSD support ([on GitHub](https://github.com/p-e-w/finalterm/issues/261#issuecomment-48204931))

> Oh, I see. ~~Is there a shebang syntax that works on all platforms that have bash?~~
> 
> _Edit:_ I have found the answer [here](http://stackoverflow.com/a/17614713). Can you confirm that this works on your system?

## 2014-07-06 17:09: comment

on #304 Readme: "Instructions for Gentoo" contain broken URLs ([on GitHub](https://github.com/p-e-w/finalterm/issues/304#issuecomment-48117273))

> Fixed by @ferki.

## 2014-07-06 17:08: comment

on #305 Update links for Gentoo ebuild and usage instructions (fix #304) ([on GitHub](https://github.com/p-e-w/finalterm/pull/305#issuecomment-48117238))

> Merged, thanks :)

## 2014-07-06 17:00: comment

on #261 FreeBSD support ([on GitHub](https://github.com/p-e-w/finalterm/issues/261#issuecomment-48117035))

> Actually, the path to bash is not hardcoded, but configurable using dconf. We might want to have CMake locate bash in the future to spare the user from having to configure this manually.
> 
> The crash you are seeing is one of the symptoms of https://github.com/p-e-w/finalterm/issues/296 and thus far completely eludes me, which is why I placed a bounty on it in the hope that someone else might bring enlightenment.

## 2014-07-06 16:52: comment

on #303 (Enhancement) Command editing: place cursor using mouse ([on GitHub](https://github.com/p-e-w/finalterm/issues/303#issuecomment-48116802))

> That is a _really_ cool idea, and would be quite unique among terminal emulators I believe. It may well be possible to implement that.

## 2014-06-28 18:17: comment

on #248 Opacity is not working on fedora 20 ([on GitHub](https://github.com/p-e-w/finalterm/issues/248#issuecomment-47434600))

> Fixed in https://github.com/p-e-w/finalterm/commit/811a45ace0f5ef09cba850be27381be7e2e84665. Gotta love these undocumented API breaks...

## 2014-06-28 11:31: comment

on #301 Deep Integration With Bountysource ([on GitHub](https://github.com/p-e-w/finalterm/issues/301#issuecomment-47425086))

> I have set up Bountysource for Final Term.
> 
> Final Term now has an **official Bountysource project at https://www.bountysource.com/trackers/281825-final-term.** I have made a start by pledging $50 towards a fix for https://github.com/p-e-w/finalterm/issues/296, the last issue that prevents split and tabbed panes from working as intended.
> 
> <br>
> 
> To re-clarify my policy on financial contributions to the Final Term project:
> 1. **I _greatly encourage_ bounties for open issues! :+1: :+1: :+1:** Bountysource bounties are now an official and welcome way to help Final Term as they can encourage third-party contributions.
> 2. Everyone is invited to claim a bounty by fixing the issue in question. **However, if you are considering a fix for a complex issue requiring deep changes such as https://github.com/p-e-w/finalterm/issues/7, please contact me first so we can make sure that your ideas are in alignment with the upcoming architectural changes.**
> 3. **I myself might fix bountied issues occasionally but will _not_ claim the bounty in that case.** I see bounties as a way to attract _new_ contributors, rather than filling my purse in exchange for work I was going to do anyway. So if you put a bounty on an issue I fix eventually, not only will you get your fix, but your money back also :smile_cat:. Placing bounties will have _no effect_ on the rate of my own contributions to the project.
> 4. **The Final Term _project_ does _NOT_ accept donations at this time!** All bounties must go towards concrete issues. This is **not** a fundraiser.
> 
> <br>
> 
> ### Well, then, spread the word :speaker: and get those bounties going :moneybag:!
> 
> As a reminder, there are already 2 active bounties at this point:
> - [![Bountysource](https://www.bountysource.com/badge/issue?issue_id=1072102)](https://www.bountysource.com/issues/1072102-mac-os-x-port?utm_source=1072102&utm_medium=shield&utm_campaign=ISSUE_BADGE) for https://github.com/p-e-w/finalterm/issues/92 (Mac OS X port)
> - [![Bountysource](https://www.bountysource.com/badge/issue?issue_id=2764322)](https://www.bountysource.com/issues/2764322-segfaults-gtk-errors-and-hangs-with-nestingcontainer?utm_source=2764322&utm_medium=shield&utm_campaign=ISSUE_BADGE) for https://github.com/p-e-w/finalterm/issues/296 (Segfaults, GTK errors and hangs with NestingContainer)

## 2014-06-28 10:17: comment

on #302 Find Terminal Window (CTRL+P) ([on GitHub](https://github.com/p-e-w/finalterm/issues/302#issuecomment-47423733))

> Hi Wolf, nice to see you here :)
> 
> You mean to search through the open panes (split / tabs)?

## 2014-06-28 10:13: comment

on #282 Closing a tab / pane does not terminate the shell running inside of it ([on GitHub](https://github.com/p-e-w/finalterm/issues/282#issuecomment-47423672))

> Fixed in https://github.com/p-e-w/finalterm/commit/c182acca7a5d89c12981c6b4eaba29647a869926, though problems remain due to https://github.com/p-e-w/finalterm/issues/296.

## 2014-06-26 06:48: comment

on #301 Deep Integration With Bountysource ([on GitHub](https://github.com/p-e-w/finalterm/issues/301#issuecomment-47192939))

> You seem to be talking about http://blog.bountysource.com/post/48954271533/improved-github-integration-automatically-update, which is indeed pretty cool.
> 
> As I have stated before, **I myself have currently _no intention_ of accepting money in any form for my work on Final Term**, but if bounties were attached to certain open issues and someone else wants to try for them, they of course have my blessing. I shall look into Bountysource and integrate it if appropriate.
> 
> It is important, however, that people who work on bountied issues (or indeed any other major issues) maintain communication because some major architectural changes are coming up. In particular, I plan to replace [TerminalView](https://github.com/p-e-w/finalterm/blob/master/src/TerminalView.vala) with a new component, so it makes no sense to implement e.g. [Copy & Paste](https://github.com/p-e-w/finalterm/issues/7) on top of the existing one.

## 2014-06-25 18:18: comment

on #300 up arrow breaks things ([on GitHub](https://github.com/p-e-w/finalterm/issues/300#issuecomment-47138871))

> Could you provide a screenshot of this problem?

## 2014-06-25 18:16: comment

on #299 doesn't do command autocompletion from .bash_history ([on GitHub](https://github.com/p-e-w/finalterm/issues/299#issuecomment-47138658))

> Final Term's autocomplete is not fed by `.bash_history` but by a database of its own because it requires additional information such as command frequency etc.
> 
> This behavior is therefore expected.

## 2014-06-25 18:13: comment

on #298 once the command gets to the end of the screen the prompt goes away ([on GitHub](https://github.com/p-e-w/finalterm/issues/298#issuecomment-47138288))

> Sorry, not necessarily a duplicate. Sounds like you are describing a slightly different problem after all.
> 
> Reopening.

## 2014-06-25 18:09: comment

on #298 once the command gets to the end of the screen the prompt goes away ([on GitHub](https://github.com/p-e-w/finalterm/issues/298#issuecomment-47137759))

> Duplicate of https://github.com/p-e-w/finalterm/issues/52.

## 2014-06-21 21:41: issue

#297 Current directory is no longer displayed in the title bar ([on GitHub](https://github.com/p-e-w/finalterm/issues/297))

> In fact, the "Set Text Parameters" control sequence is no longer recognized. Possibly a regression caused by https://github.com/p-e-w/finalterm/commit/beb0322f9fb9a41c4d60a6c5ebed30926060c5a9.
> ## <bountysource-plugin>
> 
> Want to back this issue? **[Post a bounty on it!](https://www.bountysource.com/issues/2764336-current-directory-is-no-longer-displayed-in-the-title-bar?utm_campaign=plugin&utm_content=tracker%2F281825&utm_medium=issues&utm_source=github)** We accept bounties via [Bountysource](https://www.bountysource.com/?utm_campaign=plugin&utm_content=tracker%2F281825&utm_medium=issues&utm_source=github).
> </bountysource-plugin>

## 2014-06-21 21:39: issue

#296 Segfaults, GTK errors and hangs with NestingContainer [$70 awarded] ([on GitHub](https://github.com/p-e-w/finalterm/issues/296))

> Can be triggered by repeatedly creating and closing tabs and split panes. Difficult to reproduce reliably.
> ## <bountysource-plugin>
> 
> The **[$70 bounty](https://www.bountysource.com/issues/2764322-segfaults-gtk-errors-and-hangs-with-nestingcontainer?utm_campaign=plugin&utm_content=tracker%2F281825&utm_medium=issues&utm_source=github)** on this issue has been claimed at [Bountysource](https://www.bountysource.com/?utm_campaign=plugin&utm_content=tracker%2F281825&utm_medium=issues&utm_source=github).
> </bountysource-plugin>

## 2014-06-21 21:32: comment

on #280 Closing the focused pane in split mode does not focus the other ([on GitHub](https://github.com/p-e-w/finalterm/issues/280#issuecomment-46765390))

> Fixed in https://github.com/p-e-w/finalterm/commit/b35f4b88ff3ff420aec773c0adcb68e261baca2a.

## 2014-06-19 19:03: comment

on #99 Odd directory parsing in `ls -la` with symlinks ([on GitHub](https://github.com/p-e-w/finalterm/issues/99#issuecomment-46602837))

> https://github.com/p-e-w/finalterm/commit/2562b1887f52d2712e10d425837ad234726c5efa greatly improves file matching, fixing this and many other issues. Errors are now very rare, and the behavior is probably as good as it is going to get since `ls` output is by design unparsable.

## 2014-06-19 08:54: comment

on #64 guake mode sometimes fails to show ([on GitHub](https://github.com/p-e-w/finalterm/issues/64#issuecomment-46537499))

> Fixed in https://github.com/p-e-w/finalterm/pull/291.

## 2014-06-19 08:51: comment

on #294 [Feature Request] Copy and Paste ([on GitHub](https://github.com/p-e-w/finalterm/issues/294#issuecomment-46537177))

> Duplicate of https://github.com/p-e-w/finalterm/issues/7.

## 2014-06-19 08:48: comment

on #291 Set always on top on drop down ([on GitHub](https://github.com/p-e-w/finalterm/pull/291#issuecomment-46536915))

> Merged, as I found fixes for both issues:
> 1. `set_keep_above` should be called _after_ `show`
> 2. `present` should be used instead of `show`
> 
> The behavior of the dropdown is now almost perfect, except for the fact that it _still_ sometimes fails to focus the window (though much more rarely than before); I'm tracking this in https://github.com/p-e-w/finalterm/issues/295.
> 
> Thank you again for your contribution! I have [added your name to the About dialog credits](https://github.com/p-e-w/finalterm/commit/b479f362b7c01bde637bcb90fa9662cc2c6b6a5c).

## 2014-06-19 08:44: issue

#295 Dropdown hotkey sometimes fails to focus the window ([on GitHub](https://github.com/p-e-w/finalterm/issues/295))

> This is very hard to reproduce.
> ## <bountysource-plugin>
> 
> Want to back this issue? **[Post a bounty on it!](https://www.bountysource.com/issues/2726684-dropdown-hotkey-sometimes-fails-to-focus-the-window?utm_campaign=plugin&utm_content=tracker%2F281825&utm_medium=issues&utm_source=github)** We accept bounties via [Bountysource](https://www.bountysource.com/?utm_campaign=plugin&utm_content=tracker%2F281825&utm_medium=issues&utm_source=github).
> </bountysource-plugin>

## 2014-06-17 17:31: comment

on #287 Add Fedora Corp to README ([on GitHub](https://github.com/p-e-w/finalterm/pull/287#issuecomment-46339152))

> Merged! Thank you again for the pull request. Of course, thanks also to @mattdm for creating the Copr in the first place!
> 
> And to @ferki... I don't quite know what to tell you here, except that you seem to know me uncannily well :smile_cat: Believe it or not, I was almost about to insist that the _branch name_ be corrected as well. But, you know, "It's just a show; I should really just relax..." :tea:

## 2014-06-17 17:11: comment

on #293 Add the HVP control sequence, handle it identically as the CUP control sequence ([on GitHub](https://github.com/p-e-w/finalterm/pull/293#issuecomment-46336665))

> Merged!
> 
> In over one year of Final Term's public existence, this is the **first time** anyone has dared to contribute to the terminal emulation code. Thank you very much :+1:, if you have more knowledge on that subject I'd greatly appreciate further pull requests.
> 
> I hope you don't mind that [you are now credited in Final Term's About dialog](https://github.com/p-e-w/finalterm/commit/c081320c55dd547340d4830b9e2e9425b9d53195) :)

## 2014-06-17 16:55: comment

on #292 Update URL matching pattern (fix #204) ([on GitHub](https://github.com/p-e-w/finalterm/pull/292#issuecomment-46334638))

> I merged this because it fixes the two issues from #204, although I'm not sure how big of an improvement it really is.
> 
> For example, the new pattern allows single-letter domain endings, which is not supported by DNS. Also, while `http://example.com/-/test/` is properly highlighted now, `http://example.com/-/` is not.
> 
> But since URL matching is not an exact science anyway, the result is probably good enough.
> 
> Thank you for the fix!

## 2014-06-17 16:51: comment

on #204 Full URLs are not highlighted ([on GitHub](https://github.com/p-e-w/finalterm/issues/204#issuecomment-46334115))

> Fixed by @ferki.

## 2014-06-17 16:39: comment

on #291 Set always on top on drop down ([on GitHub](https://github.com/p-e-w/finalterm/pull/291#issuecomment-46332617))

> I just did a clean install of Fedora 20 in a VM, then cloned your repo directly, built and installed Final Term, and executed the steps described above.
> 
> Both problems persisted as described :( I really want this to work, but I just can't get it to. Note that in my trials, I pressed the hotkey directly after Final Term started, without hiding it beforehand.

## 2014-06-14 19:31: comment

on #7 Support output selection and copy & paste [$65] ([on GitHub](https://github.com/p-e-w/finalterm/issues/7#issuecomment-46097345))

> @JishnuChatterjee: I'm confused. What exactly do you find disappointing?
> 
> That the lack of copy and paste is already being tracked in this issue? That it is marked as part of the "Initial Stable Release" milestone so there will definitely be no Final Term release without copy and paste (note that this repository is **not** a release but an _in development_ project, as is clearly stated everywhere from the website to the readme)?
> 
> All these things are very positive IMO so I do not see why they would disappoint anyone...
> 
> However... in case you mean that you are **disappointed that copy and paste is not implemented yet**, fear not! There is a very simple fix: Just submit a pull request implementing it and I promise I will consider it for merging. In case you are unfamiliar with Vala (as I was before I started Final Term), the tutorial is here: https://wiki.gnome.org/Projects/Vala/Tutorial

## 2014-06-14 09:27: comment

on #291 Set always on top on drop down ([on GitHub](https://github.com/p-e-w/finalterm/pull/291#issuecomment-46083122))

> Thank you for your effort. This PR is exactly along the lines that I was hoping for to solve the Guake mode problems.
> 
> Unfortunately, it does not work, at least not on my system (Fedora 20, GNOME 3.10). The window is not reliably on top, and still shows the "Final Term is ready" notification.
> 
> To reproduce, I do the following:
> 1. Start Final Term
> 2. Press the "TOGGLE_DROPDOWN" hotkey (F10 in my case)
> 3. Final Term drops down, but _does not stay on top_
> 4. If I now press the hotkey twice more (hiding and showing the window) Final Term _does_ stay on top
> 5. When another window is focused and I press the hotkey, Final Term shows up, but is usually not focused, and triggers a "Final Term is ready" notification
> 
> In Guake, which I have running on the same system, all this works flawlessly.
> 
> It would be fantastic if these issues could be addressed and we could finally get proper dropdown functionality!

## 2014-06-14 08:56: comment

on #290 Guake mode : set windows always on top ([on GitHub](https://github.com/p-e-w/finalterm/issues/290#issuecomment-46082469))

> Duplicate of https://github.com/p-e-w/finalterm/issues/64

## 2014-06-14 08:53: comment

on #227 Ubuntu 13.x build fails with `Clutter.Matrix` could not be found ([on GitHub](https://github.com/p-e-w/finalterm/issues/227#issuecomment-46082405))

> You need Clutter 1.12 or later: https://developer.gnome.org/clutter/stable/clutter-Base-geometric-types.html#ClutterMatrix

## 2014-06-14 08:47: comment

on #266 File menu not escaping single quotes ([on GitHub](https://github.com/p-e-w/finalterm/issues/266#issuecomment-46082287))

> Command injection through terminal output... very interesting, but indeed something that must be addressed.

## 2014-06-14 08:44: comment

on #258 Cannot use under Ubuntu 14.04 ([on GitHub](https://github.com/p-e-w/finalterm/issues/258#issuecomment-46082223))

> It's good that another workaround was found, but of course what we really want is simply a _trusty_ channel. Unfortunately, I cannot set that up myself since I'm not the owner of the PPA :(

## 2014-06-14 08:39: comment

on #29 cake fails ([on GitHub](https://github.com/p-e-w/finalterm/issues/29#issuecomment-46082118))

> What is in `/home/colin/Source/finalterm/build/CMakeFiles/CMakeOutput.log`?

## 2014-06-14 08:34: comment

on #288 Ran tree command in home directory - hang ([on GitHub](https://github.com/p-e-w/finalterm/issues/288#issuecomment-46082030))

> I see. In that case, there is already such a general performance tracking bug: https://github.com/p-e-w/finalterm/issues/150. I'm closing this as a subset of that bug.

## 2014-06-04 17:01: comment

on #287 Add Fedora Corp to README ([on GitHub](https://github.com/p-e-w/finalterm/pull/287#issuecomment-45119203))

> Thank you for bringing this to my attention. Please update the PR to fix the typo :+1:

## 2014-06-04 16:55: comment

on #288 Ran tree command in home directory - hang ([on GitHub](https://github.com/p-e-w/finalterm/issues/288#issuecomment-45117835))

> Please clarify. There is currently no Termlet for the `tree` command, so Final Term definitely does _not_ try to generate menus for its output.

## 2014-06-04 16:52: comment

on #289 Add to Ubuntu 14.04 repository ([on GitHub](https://github.com/p-e-w/finalterm/issues/289#issuecomment-45117266))

> No. Final Term is not stable yet and no release has been made. Once stable status is reached I will indeed try to get Final Term into the repositories of all major Linux distributions.

## 2014-06-04 16:50: comment

on #286 Ubuntu repository seems to be down ([on GitHub](https://github.com/p-e-w/finalterm/issues/286#issuecomment-45116595))

> Duplicate of https://github.com/p-e-w/finalterm/issues/258.

## 2014-06-04 16:47: comment

on #271 Transparency don't work on Manjaro ([on GitHub](https://github.com/p-e-w/finalterm/issues/271#issuecomment-45116160))

> Duplicate of https://github.com/p-e-w/finalterm/issues/248.

## 2014-06-04 16:46: comment

on #248 Opacity is not working on fedora 20 ([on GitHub](https://github.com/p-e-w/finalterm/issues/248#issuecomment-45116018))

> It does not work with GNOME Shell.

## 2014-05-30 09:25: issue

#284 Implement proper package system ([on GitHub](https://github.com/p-e-w/finalterm/issues/284))

> Taking a page out of Sublime Text's great book, Final Term should have its own `Packages` directory in `.config` with the property that any Final Term extension file (`.ftcolors`, `.fttheme`, `.ftkeys`, `.ftcommands`, `.ftmenu`, ...) in a subfolder of that directory automatically gets recognized and loaded on startup.
> 
> This would allow people to package all customizations forming a plugin into, say, a GitHub repo, which can then be "installed" with a simple `git clone`, and pave the way for a built-in extension management system.
> ## <bountysource-plugin>
> 
> Want to back this issue? **[Post a bounty on it!](https://www.bountysource.com/issues/2416717-implement-proper-package-system?utm_campaign=plugin&utm_content=tracker%2F281825&utm_medium=issues&utm_source=github)** We accept bounties via [Bountysource](https://www.bountysource.com/?utm_campaign=plugin&utm_content=tracker%2F281825&utm_medium=issues&utm_source=github).
> </bountysource-plugin>

## 2014-05-30 09:16: comment

on #271 Transparency don't work on Manjaro ([on GitHub](https://github.com/p-e-w/finalterm/issues/271#issuecomment-44629945))

> On my system (Fedora 20) there is a very small rectangle in the top left corner of the window that is transparent as desired. Everything works as expected on Fedora 19; this smells like a library bug indeed.

## 2014-05-30 09:13: issue

#283 Make command names lower case(?) ([on GitHub](https://github.com/p-e-w/finalterm/issues/283))

> In any case (pun intended), command name parsing should not be case sensitive.
> ## <bountysource-plugin>
> 
> Want to back this issue? **[Post a bounty on it!](https://www.bountysource.com/issues/2416417-make-command-names-lower-case?utm_campaign=plugin&utm_content=tracker%2F281825&utm_medium=issues&utm_source=github)** We accept bounties via [Bountysource](https://www.bountysource.com/?utm_campaign=plugin&utm_content=tracker%2F281825&utm_medium=issues&utm_source=github).
> </bountysource-plugin>

## 2014-05-30 09:10: issue

#282 Closing a tab / pane does not terminate the shell running inside of it ([on GitHub](https://github.com/p-e-w/finalterm/issues/282))

> (empty)

## 2014-05-29 14:14: comment

on #281 Menu header goes out of screen ([on GitHub](https://github.com/p-e-w/finalterm/issues/281#issuecomment-44535913))

> Duplicate of https://github.com/p-e-w/finalterm/issues/112.

## 2014-05-29 14:09: comment

on #68 Support the F-Keys. ([on GitHub](https://github.com/p-e-w/finalterm/issues/68#issuecomment-44535325))

> Implemented in https://github.com/p-e-w/finalterm/commit/920f4b3d78625876efab1c598873d791fcc4bcff.

## 2014-05-29 14:07: comment

on #62 Added keybindings for Home and End keys. ([on GitHub](https://github.com/p-e-w/finalterm/pull/62#issuecomment-44535125))

> With https://github.com/p-e-w/finalterm/commit/920f4b3d78625876efab1c598873d791fcc4bcff, Final Term now has a full-fledged key bindings system, solving all of these problems and providing these and many other shortcuts.

## 2014-05-27 16:06: comment

on #64 guake mode sometimes fails to show ([on GitHub](https://github.com/p-e-w/finalterm/issues/64#issuecomment-44297085))

> Do either of you use the guake terminal itself? Does the hotkey work for you in guake?

## 2014-05-27 16:04: comment

on #55 Crash on keyboard input ([on GitHub](https://github.com/p-e-w/finalterm/issues/55#issuecomment-44296788))

> Does this still happen if you build from the latest master?

## 2014-05-27 16:00: comment

on #188 finalterm crash at init , ([on GitHub](https://github.com/p-e-w/finalterm/issues/188#issuecomment-44296290))

> Unfortunately, I cannot reproduce the problem and I do not see any information in the valgrind trace that tells me what is really going on. Therefore, I'm closing this issue.

## 2014-05-27 15:56: comment

on #10 Support characters entered using compose keys ([on GitHub](https://github.com/p-e-w/finalterm/issues/10#issuecomment-44295781))

> Tilde is working now, but `é` is not.

## 2014-05-27 15:53: issue

#280 Closing the focused pane in split mode does not focus the other ([on GitHub](https://github.com/p-e-w/finalterm/issues/280))

> Same with tabs.

## 2014-05-27 15:45: comment

on #279 Crash when closing tab by exiting the shell ([on GitHub](https://github.com/p-e-w/finalterm/issues/279#issuecomment-44294106))

> Fixed in https://github.com/p-e-w/finalterm/commit/d6d6bd612c9457ea67c6cd28a951271e320f1c75.

## 2014-05-27 12:59: issue

#279 Crash when closing tab by exiting the shell ([on GitHub](https://github.com/p-e-w/finalterm/issues/279))

> 1. Open a new tab (so there are two tabs in total)
> 2. Press Ctrl+D inside the first tab to exit bash
> 
> The result is a crash on Fedora 20.

## 2014-05-27 12:57: comment

on #278 Additional shell processes get spawned with tabs ([on GitHub](https://github.com/p-e-w/finalterm/issues/278#issuecomment-44271577))

> Fixed in https://github.com/p-e-w/finalterm/commit/70043c1dc1de01d3aeebd261536e968ad095c6f9.

## 2014-05-27 11:09: comment

on #34 Compiling issues under Turkish locale ([on GitHub](https://github.com/p-e-w/finalterm/issues/34#issuecomment-44261608))

> The underlying Vala bug has been fixed upstream and will not occur anymore once a new Vala release gets packaged so I'm closing this issue since we won't have a workaround implemented until then anyway.

## 2014-05-27 11:00: issue

#278 Additional shell processes get spawned with tabs ([on GitHub](https://github.com/p-e-w/finalterm/issues/278))

> To reproduce, start Final Term and create a new tab. There are now two tabs with a terminal each, and one would expect there to be two shell processes running. Actually, however, there are **three**.

## 2014-05-27 10:58: comment

on #8 Terminate shell process when application quits ([on GitHub](https://github.com/p-e-w/finalterm/issues/8#issuecomment-44260577))

> On Linux (which is the only supported platform ATM) all shells consistently exit along with Final Term, and other terminal emulators don't seem to take special care here either.
> 
> So for whatever deeper reason, this appears to be a non-issue.

## 2014-05-27 10:44: comment

on #277 How to Copy + Paste? ([on GitHub](https://github.com/p-e-w/finalterm/issues/277#issuecomment-44259599))

> Duplicate of https://github.com/p-e-w/finalterm/issues/7.

## 2014-05-27 10:42: comment

on #1 Ellipsize long entries in autocompletion dropdown ([on GitHub](https://github.com/p-e-w/finalterm/issues/1#issuecomment-44259420))

> Fixed in https://github.com/p-e-w/finalterm/commit/e5ac606606ef528cef7aa9ee872b911b16da4104; actually, a better solution was implemented: Line breaking of entries.

## 2014-05-24 05:51: comment

on #226 Cannot access data directory: Error creating directory: No such file or directory ([on GitHub](https://github.com/p-e-w/finalterm/issues/226#issuecomment-44078711))

> Fixed by @ferki.

## 2014-05-24 05:48: comment

on #276 Improve data directory handling ([on GitHub](https://github.com/p-e-w/finalterm/pull/276#issuecomment-44078662))

> Merged!
> 
> Thank you for the fix :)

## 2014-05-17 16:19: comment

on #275 Crash on Fedora 20 with bashdb ([on GitHub](https://github.com/p-e-w/finalterm/issues/275#issuecomment-43412167))

> What happens if you remove the `-i` parameter from Final Term's invocation of bash? What happens if you remove all parameters and simply call `/bin/bash`?

## 2014-05-17 08:05: comment

on #275 Crash on Fedora 20 with bashdb ([on GitHub](https://github.com/p-e-w/finalterm/issues/275#issuecomment-43400842))

> That's one mighty include file!
> 
> ~~The most telling lines in `.bashrc` are the first two:~~
> 
> ``` sh
> if [[ "$-" == *i* ]] ; then interactive_shell=1; fi
> 
> [ "$interactive_shell" ] && echo ":: Starting Bash ..."
> ```
> 
> ~~Since Final Term [always runs bash using the `-i` flag](https://github.com/p-e-w/finalterm/blob/master/src/Terminal.vala#L241-L242) and yet the ":: Starting Bash ..." text is nowhere to be seen in the output, I can only conclude that the flag does not get passed to the `.bashrc` correctly when it is simply sourced from https://github.com/p-e-w/finalterm/blob/master/data/Startup/bash_startup.in. Maybe that by itself already causes a bashdb session to be opened for some reason. The prompt definition from the include file seems to get loaded just fine.~~
> 
> **Edit:** Scratch that, I just realized that in bash, `1` is actually FALSE so the output would only be expected in _non_-interactive mode.
> 
> You could try adding the line
> 
> ``` sh
> echo "$@"
> ```
> 
> on top of your `.bashrc` to see which arguments get forwarded, then compare the output between Final Term and your regular terminal. The problem must surely be in the arguments somehow, as nothing else would allow bash(db) to differentiate between the two (unless there is some environment variable that needs to be set in order to make bashdb _not_ run in debugging mode, in which case you may want to add `printenv` as well).

## 2014-05-16 22:49: comment

on #265 Install finalterminal on Debian Wheezy ([on GitHub](https://github.com/p-e-w/finalterm/issues/265#issuecomment-43387534))

> OK, understood... you didn't even attempt to install the headers because of the version mismatch.

## 2014-05-16 22:45: comment

on #275 Crash on Fedora 20 with bashdb ([on GitHub](https://github.com/p-e-w/finalterm/issues/275#issuecomment-43387251))

> Very strange, it does not do that on my system (I also use Fedora 20).
> 
> Can you post your `.bashrc`?

## 2014-05-16 16:13: comment

on #274 only source ~/.bashrc if it exists ([on GitHub](https://github.com/p-e-w/finalterm/pull/274#issuecomment-43349986))

> Merged. Clean and elegant solution, thank you!

## 2014-05-16 13:30: comment

on #258 Cannot use under Ubuntu 14.04 ([on GitHub](https://github.com/p-e-w/finalterm/issues/258#issuecomment-43330892))

> :+1: I was wondering that too, looks absolutely beautiful!

## 2014-05-16 13:26: comment

on #273 ignores my user settings in /etc/passwd, and tmux support ([on GitHub](https://github.com/p-e-w/finalterm/issues/273#issuecomment-43330436))

> Thank you for your feedback! zsh support is being tracked in https://github.com/p-e-w/finalterm/issues/26; the tmux issue is a subset of https://github.com/p-e-w/finalterm/issues/121.

## 2014-05-16 13:22: comment

on #258 Cannot use under Ubuntu 14.04 ([on GitHub](https://github.com/p-e-w/finalterm/issues/258#issuecomment-43330021))

> From the above I understand that the only problem with the PPA under 14.04 is the list of dependencies.
> 
> @versable: I believe you are the owner of the PPA. Could you update the package based on the information in this thread and add a "trusty" distribution?

## 2014-05-16 13:13: comment

on #265 Install finalterminal on Debian Wheezy ([on GitHub](https://github.com/p-e-w/finalterm/issues/265#issuecomment-43329185))

> What I see in the CMake output is
> 
> ```
> --   package 'clutter-gtk-1.0' not found
> --   package 'mx-1.0' not found
> --   package 'keybinder-3.0' not found
> --   package 'gee-0.8' not found
> --   package 'libnotify' not found
> ```
> 
> So either there is a version mismatch on each of those libraries or indeed you don't have the headers as suggested by @ferki.

## 2014-05-16 13:09: comment

on #272 ubuntu 14.04 complier "G_TYPE_CHECK_INSTANCE_CAST" error ([on GitHub](https://github.com/p-e-w/finalterm/issues/272#issuecomment-43328809))

> Please take a look at https://github.com/p-e-w/finalterm/issues/258, where several people have apparently succeeded in building Final Term under 14.04.

## 2014-05-08 16:53: comment

on #271 Transparency don't work on Manjaro ([on GitHub](https://github.com/p-e-w/finalterm/issues/271#issuecomment-42574860))

> This is a known bug, you can easily find half a dozen duplicates by searching the issues ;)

## 2014-05-07 16:13: comment

on #271 Transparency don't work on Manjaro ([on GitHub](https://github.com/p-e-w/finalterm/issues/271#issuecomment-42447934))

> I have observed this problem also after upgrading to Fedora 20. Since a mere OS (and therefore library) upgrade triggers it, I strongly suspect a bug in Gtk+ or Clutter.

## 2014-05-07 16:04: comment

on #270 Shell highlight ([on GitHub](https://github.com/p-e-w/finalterm/pull/270#issuecomment-42446804))

> Sure, looks nice, thank you :)

## 2014-05-07 16:00: comment

on #269 Support NixOS/Nixpkgs ([on GitHub](https://github.com/p-e-w/finalterm/issues/269#issuecomment-42446238))

> Interesting! I'm looking forward to see what will come of this. And thanks for introducing me to NixOS, never heard of it before :)

## 2014-04-26 07:43: comment

on #268 Adding build instructions for Ubuntu/Debian ([on GitHub](https://github.com/p-e-w/finalterm/pull/268#issuecomment-41462507))

> While we have moved to the PPA as the recommended installation method on Ubuntu, more complete build instructions are still available from the Git history: https://github.com/p-e-w/finalterm/blob/4fe2f0157aa4ddf0ba48bbff8d48b9c253e55464/README.md#instructions-for-ubuntu

## 2014-04-26 07:35: comment

on #267 Missing application menu, right click options (copy paste) and key board shortcuts ([on GitHub](https://github.com/p-e-w/finalterm/issues/267#issuecomment-41462353))

> - **Application menu:** Already exists in the form of a GMenu, rendered as an application menu in GNOME Shell and as a regular menu in other DEs. Or do you mean something else?
> - **Right click options:** Those already exist too, though currently only for pane management. It would be easy to add more options however.
> - **Key board shortcuts:** Already exists as well :), see https://github.com/p-e-w/finalterm/blob/master/data/KeyBindings/default.ftkeys for how to configure key bindings.
> - **Ability to copy paste from primary X buffer:** Here you are correct, copy and paste is not implemented yet. Progress is tracked in https://github.com/p-e-w/finalterm/issues/7.
> 
> Any contributions are welcome!

## 2014-04-26 07:27: comment

on #265 Install finalterminal on Debian Wheezy ([on GitHub](https://github.com/p-e-w/finalterm/issues/265#issuecomment-41462241))

> clutter, mx, keybinder, libgee, libnotify, ... Seems like CMake is not finding anything! Any ideas why that happens despite you installing the libraries?

## 2014-04-26 07:23: comment

on #266 File menu not escaping single quotes ([on GitHub](https://github.com/p-e-w/finalterm/issues/266#issuecomment-41462185))

> Good catch!

## 2014-04-26 07:22: comment

on #262 after the install nvidia-331 dont run ([on GitHub](https://github.com/p-e-w/finalterm/issues/262#issuecomment-41462166))

> Closing per @CurtisLeeBolin, this is clearly not an issue in Final Term but in the graphics stack.

## 2014-03-25 16:56: comment

on #258 Cannot use under Ubuntu 14.04 ([on GitHub](https://github.com/p-e-w/finalterm/issues/258#issuecomment-38590674))

> I'm not sure; not using Ubuntu myself, I don't know whether this behavior is default for PPAs or a "trusty" directory needs to be added explicitly.
> 
> Do you have a PPA that works on Trusty without modifications?

## 2014-03-25 16:53: comment

on #257 vim problems ([on GitHub](https://github.com/p-e-w/finalterm/issues/257#issuecomment-38590395))

> Closing per @hanst99.

## 2014-03-25 16:52: comment

on #153 Guake-mode tab on window panel ([on GitHub](https://github.com/p-e-w/finalterm/issues/153#issuecomment-38590202))

> Instead of editing `default.ftkeys`, you can also add your own `.ftkeys` file to the `KeyBindings` folder. Final Term will pick up any file with that extension.

## 2014-03-25 16:50: comment

on #261 FreeBSD support ([on GitHub](https://github.com/p-e-w/finalterm/issues/261#issuecomment-38589991))

> What is the change you needed to make in order to build on FreeBSD?
> 
> I'm always open to supporting new platforms. If the change doesn't break compatibility with other platforms I would appreciate a pull request. Once Final Term reliably builds on FreeBSD we can see about the crash.

## 2014-03-25 16:47: comment

on #7 Support output selection and copy & paste [$65] ([on GitHub](https://github.com/p-e-w/finalterm/issues/7#issuecomment-38589518))

> Sorry, no.

## 2014-03-25 16:46: comment

on #259 "Guake" mode, where is it? ([on GitHub](https://github.com/p-e-w/finalterm/issues/259#issuecomment-38589450))

> I'm closing this question as it is answered now; please file a separate bug if dropdown doesn't actually work for you.

## 2014-03-25 16:44: comment

on #259 "Guake" mode, where is it? ([on GitHub](https://github.com/p-e-w/finalterm/issues/259#issuecomment-38589197))

> Dropdown is triggered using the F12 key by default (configurable in https://github.com/p-e-w/finalterm/blob/master/data/KeyBindings/default.ftkeys). If that doesn't work you have found a bug.

## 2014-03-25 16:42: comment

on #260 ncurses displaying ([on GitHub](https://github.com/p-e-w/finalterm/issues/260#issuecomment-38589003))

> Closing per @ajs124.

## 2014-03-25 16:40: comment

on #255 Install fails on Ubuntu 14.04 because libcogl12 is not available ([on GitHub](https://github.com/p-e-w/finalterm/issues/255#issuecomment-38588608))

> There are build issues on Ubuntu caused by libgee signature changes. Apparently, some of them are still not fixed. See https://github.com/p-e-w/finalterm/issues/208 for details.

## 2014-03-25 16:35: comment

on #258 Cannot use under Ubuntu 14.04 ([on GitHub](https://github.com/p-e-w/finalterm/issues/258#issuecomment-38588019))

> It appears that Trusty is currently managed under "devel": http://ppa.launchpad.net/finalterm/daily/ubuntu/dists/

## 2014-03-25 16:31: comment

on #121 Support all of xterm's control sequences [$100] ([on GitHub](https://github.com/p-e-w/finalterm/issues/121#issuecomment-38587539))

> @HerringtonDarkholme: Yes. All remaining xterm control sequences must be implemented.

## 2014-03-02 10:51: comment

on #84 Segmentation fault on RTL files ([on GitHub](https://github.com/p-e-w/finalterm/issues/84#issuecomment-36451211))

> I cannot reproduce this, so it was probably fixed along with https://github.com/p-e-w/finalterm/issues/47.

## 2014-03-02 10:46: comment

on #49 [Runtime]: segmentation fault if mouse moved on part of the wrapped line ([on GitHub](https://github.com/p-e-w/finalterm/issues/49#issuecomment-36451121))

> Closing as I am unable to reproduce this problem.

## 2014-03-02 10:44: comment

on #110 ArchLinux multiple bug list ([on GitHub](https://github.com/p-e-w/finalterm/issues/110#issuecomment-36451080))

> These problems are a subset of https://github.com/p-e-w/finalterm/issues/121.

## 2014-03-02 10:39: comment

on #27 Segmentation fault when using 'ls' -> 'cd Settings/' -> 'ls' ([on GitHub](https://github.com/p-e-w/finalterm/issues/27#issuecomment-36451005))

> Closing as I am unable to reproduce this problem.

## 2014-03-02 10:36: comment

on #199 Directory names are sometimes cut off in "ls -l" output ([on GitHub](https://github.com/p-e-w/finalterm/issues/199#issuecomment-36450961))

> Closing this as I'm powerless here – the bug is in Clutter or Pango as demonstrated in the upstream report.

## 2014-03-02 10:30: comment

on #107 Naming a file "1" causes colour escape sequence to show before "." and ".." when running `ls -al`. ([on GitHub](https://github.com/p-e-w/finalterm/issues/107#issuecomment-36450876))

> I'd really like to fix this problem, but I simply cannot reproduce it. Therefore, I'm closing this bug. If someone finds a reliable way to reproduce it on either Ubuntu or Fedora, please feel free to reopen or file a new issue.

## 2014-03-02 10:27: comment

on #231 Ctrl+a and ctrl+e shortcuts not fully working ([on GitHub](https://github.com/p-e-w/finalterm/issues/231#issuecomment-36450822))

> This bug is caused by some control sequences not being implemented and is thus a subset of https://github.com/p-e-w/finalterm/issues/121.

## 2014-03-02 10:23: comment

on #36 Bug "Segmentation fault (Memory Dump)" ([on GitHub](https://github.com/p-e-w/finalterm/issues/36#issuecomment-36450759))

> Closing as I am unable to reproduce this problem.

## 2014-03-02 10:18: comment

on #254 Strings for translations are not humanly understandable ([on GitHub](https://github.com/p-e-w/finalterm/issues/254#issuecomment-36450679))

> Indeed, those messages are intended for developers, not end users (still "humans" though...).
> 
> IMO, it is not necessary to translate debug messages since end users won't see them anyway (unless running Final Term from a terminal) and most developers speak English. Nevertheless, I made them translatable in principle so that people have the option to do it if they want to.

## 2014-02-23 15:55: comment

on #208 PPA daily builds no longer building ([on GitHub](https://github.com/p-e-w/finalterm/issues/208#issuecomment-35834566))

> Should be fixed per @guilhem.

## 2014-02-23 15:54: comment

on #252 Can't build from AUR (ArchLinux User Repository) ([on GitHub](https://github.com/p-e-w/finalterm/issues/252#issuecomment-35834549))

> Should be fixed per @guilhem.

## 2014-02-23 15:52: comment

on #253 Use gee-0.8 when unity ([on GitHub](https://github.com/p-e-w/finalterm/pull/253#issuecomment-35834497))

> Merged! Thank you for fixing this important problem. I've added your name to the about dialog credits.

## 2014-02-19 17:10: comment

on #208 PPA daily builds no longer building ([on GitHub](https://github.com/p-e-w/finalterm/issues/208#issuecomment-35522404))

> Awesome! Thank you for working on this.
> 
> Be aware that this might not be the only issue though. There is also a problem with a signature mismatch between the Mx VAPI file and what Final Term expects. Let's just hope we don't run into that as well...

## 2014-02-19 16:36: comment

on #208 PPA daily builds no longer building ([on GitHub](https://github.com/p-e-w/finalterm/issues/208#issuecomment-35518355))

> I am aware that the problem persists, but I'm at a bit of a loss for what do do here. Final Term definitely requires libgee 0.8. The situation is unfortunate indeed.

## 2014-02-19 16:33: comment

on #252 Can't build from AUR (ArchLinux User Repository) ([on GitHub](https://github.com/p-e-w/finalterm/issues/252#issuecomment-35518011))

> Yes, that's true (both that you need 0.8 and that the CMake file should do better here).

## 2014-02-19 16:32: comment

on #251 Paste,Copy? ([on GitHub](https://github.com/p-e-w/finalterm/issues/251#issuecomment-35517853))

> Duplicate of https://github.com/p-e-w/finalterm/issues/7.

## 2014-02-19 16:29: comment

on #250 text wrap overwrities current line (visually) ([on GitHub](https://github.com/p-e-w/finalterm/issues/250#issuecomment-35517549))

> This is a known problem, and a subset of https://github.com/p-e-w/finalterm/issues/121.

## 2014-02-19 16:27: comment

on #243 Preference buttons only substracting rows ([on GitHub](https://github.com/p-e-w/finalterm/issues/243#issuecomment-35517355))

> And you are correct of course, CMake should detect that. I'll look into it.

## 2014-02-19 16:26: comment

on #243 Preference buttons only substracting rows ([on GitHub](https://github.com/p-e-w/finalterm/issues/243#issuecomment-35517248))

> Final Term requires libgee >= 0.8. You have 0.6.4 only.

## 2014-02-19 16:25: comment

on #248 Opacity is not working on fedora 20 ([on GitHub](https://github.com/p-e-w/finalterm/issues/248#issuecomment-35517061))

> I'm confirming this bug, though I don't know its cause yet.

## 2014-01-19 08:53: comment

on #247 GNU Screen and clear on Elementary OS ([on GitHub](https://github.com/p-e-w/finalterm/issues/247#issuecomment-32703842))

> This problem is a subset of https://github.com/p-e-w/finalterm/issues/121.

## 2014-01-19 08:51: comment

on #26 Support for Z shell ([on GitHub](https://github.com/p-e-w/finalterm/issues/26#issuecomment-32703822))

> With the most recent changes, zsh support has become a much closer goal than it was before. Please see http://blog.finalterm.org/2014/01/the-marriage-of-terminal-and-shell.html for some details.

## 2014-01-19 08:48: comment

on #246 Add Chinese Simplified language translation ([on GitHub](https://github.com/p-e-w/finalterm/pull/246#issuecomment-32703770))

> Thank you for your contribution!
> 
> Please be advised that at this point, we have decided to manage translations through [Launchpad's Rosetta](https://translations.launchpad.net/finalterm/trunk/+pots/finalterm) rather than GitHub (see Readme). We currently have a Chinese Simplified translation already, but maybe you could help complete the Chinese Traditional one?

## 2014-01-19 08:45: comment

on #245 Wrong installation instructions ([on GitHub](https://github.com/p-e-w/finalterm/issues/245#issuecomment-32703735))

> OK, closing this then, since the instructions definitely _are_ correct, and completely standard.

## 2014-01-15 06:31: comment

on #245 Wrong installation instructions ([on GitHub](https://github.com/p-e-w/finalterm/issues/245#issuecomment-32338031))

> ```
> Build files have been written to: /home/carli/sources/finalterm
> ```
> 
> That is the problem. Those should be written to the `build` directory. This works correctly with the exact instructions provided for me and everyone else though. No idea what is going on here.

## 2014-01-11 12:59: comment

on #67 Use ERR trap to distinguish between command success and failure for notifications ([on GitHub](https://github.com/p-e-w/finalterm/issues/67#issuecomment-32095401))

> Implemented (using a different method) in https://github.com/p-e-w/finalterm/commit/02cb2330e2837f7198fc6ccb6ff13578cbadd79a.

## 2014-01-10 23:48: comment

on #146 Clear Terminal is buggy ([on GitHub](https://github.com/p-e-w/finalterm/issues/146#issuecomment-32078596))

> This problem has much improved but since https://github.com/p-e-w/finalterm/commit/0624dc9580fa87854fb0ef9567d31a5fe5dcf6ea there appears to be a different bug when using `Ctrl+L` (does not occur when typing `clear`) that causes invalid command detection (spanning two lines). As command history is now pulled directly from bash this might be a bug in bash though.

## 2014-01-10 23:46: comment

on #19 Only send command start control sequence if stdout is a terminal ([on GitHub](https://github.com/p-e-w/finalterm/issues/19#issuecomment-32078496))

> Silly me... this is actually a non-issue since those sequences are never piped no matter what :)

## 2014-01-10 23:43: comment

on #192 Command completion dialog does not show anything ([on GitHub](https://github.com/p-e-w/finalterm/issues/192#issuecomment-32078360))

> Fixed in https://github.com/p-e-w/finalterm/commit/0624dc9580fa87854fb0ef9567d31a5fe5dcf6ea (you will have to wipe your `~/.local/share/finalterm/commands.ftcompletion` though).

## 2014-01-10 23:42: comment

on #244 Killing with CTRL+C creates wrong suggestion ([on GitHub](https://github.com/p-e-w/finalterm/issues/244#issuecomment-32078287))

> Fixed in https://github.com/p-e-w/finalterm/commit/0624dc9580fa87854fb0ef9567d31a5fe5dcf6ea (you will have to wipe your `~/.local/share/finalterm/commands.ftcompletion` though).

## 2014-01-10 23:41: comment

on #43 Segmentation Fault when using history recall ([on GitHub](https://github.com/p-e-w/finalterm/issues/43#issuecomment-32078252))

> Closing this because I cannot reproduce it using the instructions provided.

## 2014-01-10 23:38: comment

on #66 Use Glyph Lefkowitz's preexec/precommand bash script to detect start / end of prompt rather than Final Term's home-cooked solution ([on GitHub](https://github.com/p-e-w/finalterm/issues/66#issuecomment-32078053))

> Done in https://github.com/p-e-w/finalterm/commit/0624dc9580fa87854fb0ef9567d31a5fe5dcf6ea.

## 2014-01-10 23:37: comment

on #193 Command completion dialog stays up when dialog loses focus ([on GitHub](https://github.com/p-e-w/finalterm/issues/193#issuecomment-32078000))

> Sorry, closed by accident. This is _not_ fixed yet.

## 2014-01-10 17:35: comment

on #243 Preference buttons only substracting rows ([on GitHub](https://github.com/p-e-w/finalterm/issues/243#issuecomment-32047982))

> Does compiling from source fix the problem?

## 2014-01-09 20:45: comment

on #243 Preference buttons only substracting rows ([on GitHub](https://github.com/p-e-w/finalterm/issues/243#issuecomment-31974222))

> Probably related to https://github.com/p-e-w/finalterm/issues/71.
> 
> Are you using Ubuntu? The PPA is outdated at the moment; I believe this issue was fixed in https://github.com/p-e-w/finalterm/commit/2a349712d670ef5378d4b607cd29b1e4e93aa4df. Please build from source if possible and try again.

## 2014-01-09 20:43: comment

on #242 Start FT in guake mode and hide at start ([on GitHub](https://github.com/p-e-w/finalterm/issues/242#issuecomment-31973996))

> Not yet, but this is a good idea :)

## 2014-01-09 20:42: comment

on #241 Incorrect rendering ([on GitHub](https://github.com/p-e-w/finalterm/issues/241#issuecomment-31973905))

> Yep, just another facet of https://github.com/p-e-w/finalterm/issues/121.

## 2014-01-09 20:38: comment

on #238 Changing Color Scheme Reduces Window Height ([on GitHub](https://github.com/p-e-w/finalterm/issues/238#issuecomment-31973521))

> Probably related to https://github.com/p-e-w/finalterm/issues/71.
> 
> Are you using Ubuntu? The PPA is outdated at the moment; I believe this issue was fixed in https://github.com/p-e-w/finalterm/commit/2a349712d670ef5378d4b607cd29b1e4e93aa4df. Please build from source if possible and try again.

## 2014-01-09 20:35: comment

on #239 case insensitive completion - like zsh ([on GitHub](https://github.com/p-e-w/finalterm/issues/239#issuecomment-31973240))

> In case you are talking about command autocompletion, that is already case insensitive by default (and can be made case sensitive again via a dconf setting).
> 
> As for filename (tab) completion, that is provided by the shell (bash), not by Final Term.

## 2014-01-09 20:32: comment

on #237 Error retrieving current directory ([on GitHub](https://github.com/p-e-w/finalterm/issues/237#issuecomment-31972928))

> I doubt that this issue has anything to do with there being a separate logical or physical drive, but it might be related to the problem fixed in https://github.com/p-e-w/finalterm/commit/a59382f860a524ba0030ce80f9c6721f26fdc671. Could you please try again (you're going to have to build from source though as the PPA is currently not building).

## 2014-01-09 20:29: comment

on #236 UTF-8 Issue ([on GitHub](https://github.com/p-e-w/finalterm/issues/236#issuecomment-31972681))

> Can you paste the actual unicode name here please?

## 2013-11-23 09:03: comment

on #236 UTF-8 Issue ([on GitHub](https://github.com/p-e-w/finalterm/issues/236#issuecomment-29128772))

> Is the file really called `Mom\253t___.ttf`? Or is `\253` a placeholder for some unicode character? If yes, it would be great if you could post the actual name of the file as a unicode string.

## 2013-11-23 08:59: comment

on #234 Option to turn off smooth movements ([on GitHub](https://github.com/p-e-w/finalterm/issues/234#issuecomment-29128724))

> The cursor animation can already be disabled by setting `cursor-motion-speed` to 0 at https://github.com/p-e-w/finalterm/blob/master/data/Themes/default/default.fttheme#L45.
> 
> As for the scrolling, I'm not sure whether that is possible using the Mx ScrollView, which is quite the black box in many ways.

## 2013-11-23 08:56: comment

on #233 Serial port access in finalterm ([on GitHub](https://github.com/p-e-w/finalterm/issues/233#issuecomment-29128678))

> I believe you must be using an outdated version of Final Term (please note that the PPA is currently outdated), as the current master does not have this issue any more.

## 2013-11-23 08:52: comment

on #232 Guake mode height is lost ([on GitHub](https://github.com/p-e-w/finalterm/issues/232#issuecomment-29128610))

> Thank you for reporting this issue.

## 2013-11-10 23:01: comment

on #92 Mac OS X port [$20] ([on GitHub](https://github.com/p-e-w/finalterm/issues/92#issuecomment-28163604))

> While I certainly appreciate your support and enthusiasm, please note that the bounty was not started by me, nor do I endorse (or criticize) it in any way. I would like to ask you to explicitly mention that on the bounty page, especially since the project title contains my name.

## 2013-11-10 08:09: comment

on #107 Naming a file "1" causes colour escape sequence to show before "." and ".." when running `ls -al`. ([on GitHub](https://github.com/p-e-w/finalterm/issues/107#issuecomment-28146188))

> I cannot reproduce this with current master.
> 
> I created three files named `311`, `331`, `1` in an empty folder as shown in the screenshot, ran `ls -al`, but everything seems fine (apart from more numbers being highlighted than they should be). In particular, I do not see the raw escape sequences as shown in the screenshot.

## 2013-11-10 08:01: comment

on #230 Hover action file path is invalid ([on GitHub](https://github.com/p-e-w/finalterm/issues/230#issuecomment-28146107))

> That is a good idea, and probably how we'll do it in the end. There is some rearchitecturing required for this to happen, though.

## 2013-11-10 07:59: comment

on #229 View should jump to cursor on typing ([on GitHub](https://github.com/p-e-w/finalterm/issues/229#issuecomment-28146090))

> Good catch.

## 2013-11-10 07:57: comment

on #227 Ubuntu 13.x build fails with `Clutter.Matrix` could not be found ([on GitHub](https://github.com/p-e-w/finalterm/issues/227#issuecomment-28146069))

> Duplicate of https://github.com/p-e-w/finalterm/issues/208.

## 2013-11-10 07:54: comment

on #228 Gets slower and slower ([on GitHub](https://github.com/p-e-w/finalterm/issues/228#issuecomment-28146038))

> This should have been fixed already. Are you running the latest version (note: the PPA currently does **not** have the latest version)?

## 2013-11-10 07:52: comment

on #172 Error upon cmake ([on GitHub](https://github.com/p-e-w/finalterm/issues/172#issuecomment-28146015))

> Vala and intltool are both listed as dependencies. After installing them, does it build now? If yes, can I consider this bug fixed?

## 2013-11-03 12:05: comment

on #167 Update instructions for Fedora ([on GitHub](https://github.com/p-e-w/finalterm/pull/167#issuecomment-27643375))

> Merged at last! The C++ compiler issue was fixed in https://github.com/p-e-w/finalterm/pull/224.
> 
> Thank you for your contribution!

## 2013-11-03 12:02: comment

on #224 Tell CMake this is a C project to prevent checks for a C++ compiler ([on GitHub](https://github.com/p-e-w/finalterm/pull/224#issuecomment-27643333))

> Merged! A single letter that makes a big difference :)
> 
> I have added your name to the about dialog credits: https://github.com/p-e-w/finalterm/commit/728072fd0c5753ef2d97e664aa27928ac65d9ccf. Thank you for your contribution!

## 2013-11-03 10:45: comment

on #208 PPA daily builds no longer building ([on GitHub](https://github.com/p-e-w/finalterm/issues/208#issuecomment-27642269))

> Indeed, that geary issue seems to be precisely the same problem.

## 2013-11-03 10:40: comment

on #225 Can't compile because of overriden method ([on GitHub](https://github.com/p-e-w/finalterm/issues/225#issuecomment-27642217))

> Duplicate of https://github.com/p-e-w/finalterm/issues/198.

## 2013-11-03 10:37: comment

on #121 Support all of xterm's control sequences [$100] ([on GitHub](https://github.com/p-e-w/finalterm/issues/121#issuecomment-27642168))

> @glittershark: I am aware of vttest but much of what vttest tests for is actually irrelevant in practice (such as double-height lines, which are not supported by most of the established terminals either), while many important features (e.g. related to GUI scrolling) are in turn not tested for.

## 2013-11-03 10:34: comment

on #223 FinalTerm for CentOS ([on GitHub](https://github.com/p-e-w/finalterm/issues/223#issuecomment-27642145))

> Closing per @TingPing.

## 2013-11-03 10:32: comment

on #221 Changing color scheme changes window size ([on GitHub](https://github.com/p-e-w/finalterm/issues/221#issuecomment-27642115))

> This is a duplicate of https://github.com/p-e-w/finalterm/issues/71, which has been fixed – but you need to run the latest version, which is currently **not** available from the PPA.

## 2013-11-03 10:30: comment

on #220 Pane command broadcasting ([on GitHub](https://github.com/p-e-w/finalterm/issues/220#issuecomment-27642083))

> Another good idea! Probably for a later version.

## 2013-11-03 10:29: comment

on #222 grouping of split views with keyboard broadcasting ([on GitHub](https://github.com/p-e-w/finalterm/issues/222#issuecomment-27642070))

> Duplicate of https://github.com/p-e-w/finalterm/issues/220.

## 2013-11-03 10:26: comment

on #105 Problem while running it on Ubuntu 13.04 as a guest OS in virtual Box. ([on GitHub](https://github.com/p-e-w/finalterm/issues/105#issuecomment-27642050))

> Closing this, since it is clearly Virtual Box that's at fault, not Final Term (no guest program should be able to crash a VM).

## 2013-11-03 10:25: comment

on #217 Suggestion: selecting a recently used command with enter ([on GitHub](https://github.com/p-e-w/finalterm/issues/217#issuecomment-27642021))

> Closing per @ferki.

## 2013-11-03 10:23: comment

on #218 Bug: there shouldn't be a arrow to collapse no output ([on GitHub](https://github.com/p-e-w/finalterm/issues/218#issuecomment-27642001))

> I agree.

## 2013-10-21 07:35: comment

on #216 VIM is very buggy ([on GitHub](https://github.com/p-e-w/finalterm/issues/216#issuecomment-26697458))

> In general, this is a subset of https://github.com/p-e-w/finalterm/issues/121.
> 
> In particular, @abhinav-upadhyay:
> 
> What's required is several things:
> 1. Remaining control sequences must be properly implemented (in https://github.com/p-e-w/finalterm/blob/master/src/TerminalOutput.vala). This is very difficult since the behavior of most of them is more or less undocumented.
> 2. The "keyboard model" issue needs to be fixed (see https://github.com/p-e-w/finalterm/pull/62).
> 3. Several Clutter and Pango bugs/limitations need to be overcome, such as https://github.com/p-e-w/finalterm/issues/199.

## 2013-10-19 15:22: comment

on #150 Improve performance ([on GitHub](https://github.com/p-e-w/finalterm/issues/150#issuecomment-26651825))

> @x2q: Are you using the latest master (note that the PPA is currently not building, and thus outdated)? Because on all my machines, `ps axu` now takes less than a single second.

## 2013-10-19 15:20: comment

on #215 opening URL makes finalterm hanging ([on GitHub](https://github.com/p-e-w/finalterm/issues/215#issuecomment-26651799))

> I cannot reproduce this. The link opens but Final Term stays perfectly responsive on my machine.

## 2013-10-19 15:19: comment

on #214 default size preference +/- buttons misbehaviour ([on GitHub](https://github.com/p-e-w/finalterm/issues/214#issuecomment-26651774))

> This issue has already been fixed (see https://github.com/p-e-w/finalterm/issues/152). I assume that you are using the PPA? Because that is currently not building, and therefore lagging behind master.

## 2013-10-19 15:17: comment

on #213 Tabs and panes scripting ([on GitHub](https://github.com/p-e-w/finalterm/issues/213#issuecomment-26651733))

> Good idea!

## 2013-10-19 15:16: comment

on #212 rendering issue on split ([on GitHub](https://github.com/p-e-w/finalterm/issues/212#issuecomment-26651712))

> The bottom pane sure looks like a GPU artifact to me. The warnings I see too, and don't have the problem.

## 2013-10-18 13:22: review comment

on #167 Update instructions for Fedora, file README.md ([on GitHub](https://github.com/p-e-w/finalterm/pull/167#discussion_r7061302))

> @TingPing: I don't see why it should either, but I can confirm that it does.

## 2013-10-18 13:20: comment

on #211 Instructions for Fedora in README outdated ([on GitHub](https://github.com/p-e-w/finalterm/issues/211#issuecomment-26594742))

> This is currently being addressed in https://github.com/p-e-w/finalterm/pull/167.

## 2013-10-17 19:51: comment

on #71 Switching the "Dark look" switch shrinks the window ([on GitHub](https://github.com/p-e-w/finalterm/issues/71#issuecomment-26544926))

> This should be a non-issue after https://github.com/p-e-w/finalterm/commit/2a349712d670ef5378d4b607cd29b1e4e93aa4df.

## 2013-10-17 19:50: comment

on #152 Default dimensions option changing ([on GitHub](https://github.com/p-e-w/finalterm/issues/152#issuecomment-26544790))

> This should be a non-issue after https://github.com/p-e-w/finalterm/commit/2a349712d670ef5378d4b607cd29b1e4e93aa4df.

## 2013-10-17 19:49: comment

on #13 Support multiple terminals in one window (tabs?) ([on GitHub](https://github.com/p-e-w/finalterm/issues/13#issuecomment-26544547))

> Implemented in https://github.com/p-e-w/finalterm/commit/2a349712d670ef5378d4b607cd29b1e4e93aa4df.

## 2013-10-17 19:46: comment

on #167 Update instructions for Fedora ([on GitHub](https://github.com/p-e-w/finalterm/pull/167#issuecomment-26543985))

> @keramidasceid: Did you use the precise instructions in the PR and can you confirm that they work as described?

## 2013-10-17 19:44: comment

on #209 Problem with gee ([on GitHub](https://github.com/p-e-w/finalterm/issues/209#issuecomment-26543695))

> Yep, duplicate of https://github.com/p-e-w/finalterm/issues/208.

## 2013-10-17 19:43: comment

on #210 Updating a row without selecting a table ([on GitHub](https://github.com/p-e-w/finalterm/issues/210#issuecomment-26543427))

> I assume that you posted this in the wrong issue tracker. This is Final Term, a terminal emulator. Your issue appears to concern an SQL editor of some kind :)

## 2013-10-15 21:55: comment

on #208 PPA daily builds no longer building ([on GitHub](https://github.com/p-e-w/finalterm/issues/208#issuecomment-26375941))

> Seems to be a libgee version issue:
> 
> ```
> /build/buildd/finalterm-0.1/src/TerminalView.vala:569.10-569.42: error: The type name `Gee.SortedMap' could not be found
>     private Gee.SortedMap<int, Clutter.Actor> y_index = new Gee.TreeMap<int, Clutter.Actor>();
> ```
> 
> `SortedMap` [is in 0.8 though](http://valadoc.org/#!api=gee-0.8/Gee.SortedMap), so the build must use an older version. The log shows some confusing info in this regard:
> 
> ```
> Selecting previously unselected package libgee-0.8-2:amd64.
> Unpacking libgee-0.8-2:amd64 (from .../libgee-0.8-2_0.10.5-1_amd64.deb) ...
> Selecting previously unselected package libgee2:amd64.
> Unpacking libgee2:amd64 (from .../libgee2_0.6.8-1_amd64.deb) ...
> ```
> 
> So, which version is it actually using? Presumably 0.6.8, since the build is failing, but why? Can anyone enlighten me here?

## 2013-10-15 21:50: comment

on #207 FinalTerm + Tmux = Display Bug ([on GitHub](https://github.com/p-e-w/finalterm/issues/207#issuecomment-26375585))

> @steveno has said it all.

## 2013-10-10 11:54: comment

on #205 Remove deprecated OnlyShowIn from desktop action ([on GitHub](https://github.com/p-e-w/finalterm/pull/205#issuecomment-26047189))

> Merged! Thank you.

## 2013-10-10 11:52: comment

on #206 Make error (link with mx i think) ([on GitHub](https://github.com/p-e-w/finalterm/issues/206#issuecomment-26047082))

> Duplicate of https://github.com/p-e-w/finalterm/issues/198. This is indeed an unfortunate issue.

## 2013-10-09 09:41: comment

on #203 crashes on input ([on GitHub](https://github.com/p-e-w/finalterm/issues/203#issuecomment-25958362))

> Could you please run Final Term in `gdb`? This should tell us where precisely the segfault occurs.

## 2013-10-09 09:38: comment

on #204 Full URLs are not highlighted ([on GitHub](https://github.com/p-e-w/finalterm/issues/204#issuecomment-25958171))

> This is an issue with the URL pattern at https://github.com/p-e-w/finalterm/blob/master/data/TextMenus/url.ftmenu#L6.
> 
> Note that URL matching is more of an art than a science, since the actual specification is so general that almost everything is technically an URL, which would lead to many false positives.
> 
> I have to say I am myself surprised that `-` is a valid URL path element name...

## 2013-10-06 09:32: comment

on #201 Don't record empty commands (fix #63) ([on GitHub](https://github.com/p-e-w/finalterm/pull/201#issuecomment-25765114))

> I fixed this as part of a larger refactoring in https://github.com/p-e-w/finalterm/commit/b4d27989612c4fd0bc49736c3d1ea83e3238cf65, so I'm closing this PR. Thank you anyway!

## 2013-10-06 09:30: comment

on #63 Do not store empty command in .ftcompletion file ([on GitHub](https://github.com/p-e-w/finalterm/issues/63#issuecomment-25765095))

> Fixed in https://github.com/p-e-w/finalterm/commit/b4d27989612c4fd0bc49736c3d1ea83e3238cf65.

## 2013-10-06 09:29: comment

on #202 Can't change the default shell ([on GitHub](https://github.com/p-e-w/finalterm/issues/202#issuecomment-25765075))

> I see your point. I might get back to this issue at a later time.

## 2013-10-05 09:10: comment

on #202 Can't change the default shell ([on GitHub](https://github.com/p-e-w/finalterm/issues/202#issuecomment-25744834))

> There are two issues here:
> 1. **Ability to change the shell:** This already exists, and is implemented through dconf (https://github.com/p-e-w/finalterm/blob/master/data/org.gnome.finalterm.gschema.xml#L47)
> 2. **(Semantic) support for shells other than bash:** This is a duplicate of https://github.com/p-e-w/finalterm/issues/26

## 2013-10-05 09:07: comment

on #200 htop doesn't work ([on GitHub](https://github.com/p-e-w/finalterm/issues/200#issuecomment-25744800))

> This bug is a subset of #121.

## 2013-09-21 10:39: comment

on #198 build error:  overriding method `LineContainer.get_adjustments' is incompatible with base method `Mx.Scrollable.get_adjustments' ([on GitHub](https://github.com/p-e-w/finalterm/issues/198#issuecomment-24860180))

> https://github.com/clutter-project/mx/releases currently lists 1.4.7 as the latest release. I assume 2.0 will come out of the current unstable master?
> 
> As far as that goes, **yes**, I plan to move to the Mx master as soon as it becomes a release, because https://github.com/clutter-project/mx/pull/88 will allow for a drastic simplification of TerminalView.vala.

## 2013-09-21 10:05: comment

on #199 Directory names are sometimes cut off in "ls -l" output ([on GitHub](https://github.com/p-e-w/finalterm/issues/199#issuecomment-24859749))

> This actually seems to be a bug in Clutter or Pango. I filed it upstream as https://bugzilla.gnome.org/show_bug.cgi?id=708523.

## 2013-09-21 10:02: comment

on #198 build error:  overriding method `LineContainer.get_adjustments' is incompatible with base method `Mx.Scrollable.get_adjustments' ([on GitHub](https://github.com/p-e-w/finalterm/issues/198#issuecomment-24859730))

> Yes, please!

## 2013-09-21 09:03: issue

#199 Directory names are sometimes cut off in "ls -l" output ([on GitHub](https://github.com/p-e-w/finalterm/issues/199))

> This is a peculiar bug, and quite difficult to reproduce. The minimum case I've found is as follows:
> 1. In an empty folder, create two folders named `Test` and `Test-aaaaaa-aaaaaa-aaaaaa-aaaaaa`
> 2. Run `ls -l` in Final Term on that folder
> 3. Both folders will be listed simply as `Test`

## 2013-09-21 08:23: comment

on #190 Fixed intltool in-source build support. ([on GitHub](https://github.com/p-e-w/finalterm/pull/190#issuecomment-24858434))

> Merged. Thank you for maintaining this!

## 2013-09-21 07:54: comment

on #198 build error:  overriding method `LineContainer.get_adjustments' is incompatible with base method `Mx.Scrollable.get_adjustments' ([on GitHub](https://github.com/p-e-w/finalterm/issues/198#issuecomment-24857954))

> Thank you for the bug report.
> 
> The first of the 3 arguments in https://github.com/clutter-project/mx/blob/master/mx/mx-scrollable.h#L61 is actually "this", so in vala that would transform into 2 arguments (because vala uses the syntax `this.method(arguments ...)`).
> 
> In the .vapi file on my machine (for Mx 1.4) the method signature looks as it does in TerminalView.vala, but sure enough, in the current valadoc [it doesn't](http://valadoc.org/#!api=mx-1.0/Mx.Scrollable.get_adjustments) (`unowned` has been removed).
> 
> This is an ugly problem, because if I change the signature the same error will show up on my and many other systems instead. I see only two ways to solve this problem:
> - Use conditional compilation for that line
> - Ship our own .vapi file for Mx

## 2013-09-20 09:08: comment

on #192 Command completion dialog does not show anything ([on GitHub](https://github.com/p-e-w/finalterm/issues/192#issuecomment-24798032))

> ``` json
> {  "text" : "^C",  "uses" : 2,  "last-used" : 1379604158}
> ```
> 
> is another bug.

## 2013-09-20 09:05: comment

on #192 Command completion dialog does not show anything ([on GitHub](https://github.com/p-e-w/finalterm/issues/192#issuecomment-24797902))

> Will look into these ASAP. Thank you for reporting this problem!

## 2013-09-20 09:04: comment

on #192 Command completion dialog does not show anything ([on GitHub](https://github.com/p-e-w/finalterm/issues/192#issuecomment-24797837))

> ``` json
> {  "text" : "cat ~/.\n./                    .gnome2_private/      .pulse-cookie\n../                   .gnome-desktop/       .purple/\n.adobe/               .gnupg/               .putty/\n.android/             .gphoto/              .screenlets/\n.aptitude/            .gstreamer-0.10/      .ssh/\n.arista/              .gtk-recordmydesktop  .steam/\n.bash_history         .gvfs/                .steampath\n.bash_logout          .ICEauthority         .steampid\n.bashrc               .java/                .synaptic/\n.cache/               .lesshst              .synergy.conf\n.config/              .lgames/              .thumbnails/\n.cups/                .local/               .tmux.conf\n.dbus/                .macromedia/          .vim/\n.dropbox/             .minirc.dfl           .vim-fuf-data/\n.dropbox-dist/        .mozilla/             .viminfo\n.ecryptfs/            .ncmpcpp/             .vimrc\n.emacs.d/             .netrc                .VirtualBox/\n.endlessm/            .netsurf/             .w3m/\n.epiphany             .nv/                  .windows-serial\n.gconf/               .nvidia-settings-rc   .wine/\n.gimp-2.8/            .pki/                 .wine-browser/\n.gitconfig            .PlayOnLinux/         .Xauthority\n.gitignore            .Private/             .xerox/\n.gitk                 .profile              .xscreensaver\n.gksu.lock            .projectM/            .xsession-errors\n.gnome2/              .pulse/               \nsg@feather:~$ cat ~/.xsession-errors",  "uses" : 1,  "last-used" : 1373333701}
> ```
> 
> Uuhhh... I wonder how this happened.
> 
> ``` json
> {  "text" : "",  "uses" : 4,  "last-used" : 1379197037}
> ```
> 
> is also a bug.

## 2013-09-20 09:01: comment

on #197 Terminal colors are not used in the GreenScreen theme ([on GitHub](https://github.com/p-e-w/finalterm/issues/197#issuecomment-24797713))

> You're looking at what I'm looking at: That is the Green Screen terminal color scheme. While it won't appeal to everyone with its super-limited palette, it's part of base16 in this form; there is no bug here.

## 2013-09-20 08:55: comment

on #150 Improve performance ([on GitHub](https://github.com/p-e-w/finalterm/issues/150#issuecomment-24797434))

> Another huge performance improvement comes with https://github.com/p-e-w/finalterm/commit/bc408a9b6e900a5433010801de4bd01fedca2949, which at last brings constant-time adding of LineViews.
> 
> Final Term's performance (i.e. _speed_) is now roughly 8 times slower than GNOME Terminal's, which I find sufficient for an initial release. The only issue left in this bug is the absurdly high CPU consumption.

## 2013-09-19 18:49: comment

on #193 Command completion dialog stays up when dialog loses focus ([on GitHub](https://github.com/p-e-w/finalterm/issues/193#issuecomment-24763816))

> Good catch. I don't believe there is any connection with #192 though.

## 2013-09-19 18:47: comment

on #192 Command completion dialog does not show anything ([on GitHub](https://github.com/p-e-w/finalterm/issues/192#issuecomment-24763650))

> I cannot reproduce this issue. Could you please post the contents of your `commands.ftcompletion` file?

## 2013-09-19 18:43: comment

on #195 Starting to type does not scroll to the bottom of terminal scrolled window ([on GitHub](https://github.com/p-e-w/finalterm/issues/195#issuecomment-24763334))

> Good point! This is certainly not as intended (though not as easy to fix as it may seem).

## 2013-09-19 18:41: comment

on #196 No ability to select text with mouse ([on GitHub](https://github.com/p-e-w/finalterm/issues/196#issuecomment-24763164))

> Duplicate of https://github.com/p-e-w/finalterm/issues/7.

## 2013-09-19 18:40: comment

on #197 Terminal colors are not used in the GreenScreen theme ([on GitHub](https://github.com/p-e-w/finalterm/issues/197#issuecomment-24763034))

> Interesting. Can you elaborate on what you mean here, maybe post a screenshot? While the Green Screen scheme is certainly a little more "monochromatic" than the others in the sense that it has fewer colors, it seems to behave normally for me.
> 
> The color scheme is taken from https://github.com/chriskempson/base16-builder/blob/master/schemes/greenscreen.yml, which certainly shows that the small color range of the palette is also present in the source.

## 2013-09-19 18:36: comment

on #191 Tmux makes finalterm unusable ([on GitHub](https://github.com/p-e-w/finalterm/issues/191#issuecomment-24762775))

> This bug is a subset of #121.

## 2013-09-19 14:13: comment

on #150 Improve performance ([on GitHub](https://github.com/p-e-w/finalterm/issues/150#issuecomment-24741456))

> See https://mail.gnome.org/archives/commits-list/2009-October/msg00814.html for a Clutter application that seems to have had a similar problem.
> 
> Their solution: Disable the animation. This is a massive problem with Clutter if disabling the animation is indeed the only way to lower CPU usage.

## 2013-09-17 08:19: comment

on #150 Improve performance ([on GitHub](https://github.com/p-e-w/finalterm/issues/150#issuecomment-24571197))

> Another piece in the CPU usage puzzle: Every animation cycle apparently forces a complete repaint of line_container, which is where the CPU usage actually occurs.

## 2013-09-15 08:31: comment

on #150 Improve performance ([on GitHub](https://github.com/p-e-w/finalterm/issues/150#issuecomment-24466559))

> Update on CPU usage: It turns out that disabling the cursor animation brings the idle CPU consumption close to zero, with the animation it's around 5-6% on a quadcore.
> 
> Who is to blame, then, and how can we fix it? Difficult to say IMO. The fact that the `gnome-shell` CPU consumption seems to be tied to Final Term's somehow suggests a bug in the rendering stack rather than FT.

## 2013-09-14 06:39: comment

on #190 Fixed intltool in-source build support. ([on GitHub](https://github.com/p-e-w/finalterm/pull/190#issuecomment-24438053))

> Hmm... what exactly is the problem being solved here ("in-source build")? Is it the fact that the .pot file contains the "build" directory as a hardcoded reference?

## 2013-09-14 06:33: comment

on #13 Support multiple terminals in one window (tabs?) ([on GitHub](https://github.com/p-e-w/finalterm/issues/13#issuecomment-24437974))

> @snitko: I expect this to be one of the last features to be implemented before the initial release, maybe even afterwards. To my current best knowledge, this translates to something like early 2014.
> 
> But as I have said many times, tabbed terminals are _definitely_ coming.

## 2013-09-13 13:30: comment

on #113 Autocompletion with regex and optional case-sensitivity ([on GitHub](https://github.com/p-e-w/finalterm/pull/113#issuecomment-24394360))

> Merged! Thank you, what an amazing improvement to FT's usability!

## 2013-09-13 13:29: comment

on #2 Make autocompletion case insensitive ([on GitHub](https://github.com/p-e-w/finalterm/issues/2#issuecomment-24394293))

> Implemented in https://github.com/p-e-w/finalterm/commit/330e9ed422cb5c5b10a1ab8f6a97e65271af8111.

## 2013-09-13 12:56: comment

on #121 Support all of xterm's control sequences [$100] ([on GitHub](https://github.com/p-e-w/finalterm/issues/121#issuecomment-24392359))

> Thank you again, pangoterm looks awesome! [It even supports double-height and width lines](http://leonerds-code.blogspot.de/search/label/pangoterm) :open_mouth:, which cannot be said for many terminal emulators (I certainly hadn't planned to support it in Final Term, but if the competition has it... :smile_cat:).
> 
> Fascinatingly, [this blog post by LeoNerd](http://leonerds-code.blogspot.de/2012/08/libvterm-pangoterm-performance.html) also describes optimizations he made to his terminal infrastructure that so closely mirror some of the performance improvements I pushed in the past week that it's almost uncanny... I'd love to hear LeoNerd's thoughts and input on Final Term, I'm sure there's a lot I could learn from both him and his code.
> 
> Will contact him...

## 2013-09-13 07:04: comment

on #121 Support all of xterm's control sequences [$100] ([on GitHub](https://github.com/p-e-w/finalterm/issues/121#issuecomment-24376848))

> @godeater: That is a very interesting library which I did not know about at all until now. Were I starting to write Final Term now, I would definitely give it a try.
> 
> Two comments on the current state:
> - The part that libvterm handles (terminal output _parsing_) is already fully complete in Final Term (https://github.com/p-e-w/finalterm/blob/master/src/TerminalStream.vala) and, I believe, solved in a very nice manner 100% conformant to the [xterm specification](http://invisible-island.net/xterm/ctlseqs/ctlseqs.html). libvterm actually seems to parse only a subset of that specification according to http://bazaar.launchpad.net/~leonerd/libvterm/trunk/view/head:/doc/seqs.txt. Notably, it's apparently lacking support for 24-bit color SGR sequences, which Final Term already has.
> - The difficult part is not parsing, but _interpreting_ the resulting sequences, i.e. translating them into screen actions (difficult mostly because there is little to no documentation for it). libvterm seems to offer that too, with its own TTY model, but since Final Term needs some non-standard actions to provide its semantic features, that part most likely has to be coded from scratch.
> 
> One trivial example where xterm-style interpretation is definitely _not_ what I want in Final Term is line wrapping (otherwise "terminal reflow" would be impossible to achieve).
> 
> Nevertheless, I shall have a closer look at libvterm!

## 2013-09-13 06:54: comment

on #113 Autocompletion with regex and optional case-sensitivity ([on GitHub](https://github.com/p-e-w/finalterm/pull/113#issuecomment-24376526))

> Sorry, closed by accident ;)

## 2013-09-13 06:52: comment

on #113 Autocompletion with regex and optional case-sensitivity ([on GitHub](https://github.com/p-e-w/finalterm/pull/113#issuecomment-24376479))

> Tested, works like a charm :)
> 
> I feel ready to merge now, could you please squash the commits into one?
> 
> Two more small comments:
> 1. In https://github.com/ferki/finalterm/commit/a4b3d16bb8f924b6f46fc138945d05693f7ab7d3#L0R274 you went back to the "markers" idea rather than using the regex to replace the string directly. I assume that has performance reasons?
> 2. Could you bring the error blocks [here](https://github.com/ferki/finalterm/commit/a4b3d16bb8f924b6f46fc138945d05693f7ab7d3#L0R173) and [here](https://github.com/ferki/finalterm/commit/a4b3d16bb8f924b6f46fc138945d05693f7ab7d3#L0R278) into the inline format seen e.g. at https://github.com/ferki/finalterm/blob/master/src/FinalTerm.vala#L369? They are mostly ugly baggage required for `valac` to remain quiet during compilation, so we prefer them to be as tiny as possible.

## 2013-09-13 06:11: comment

on #189 No support for .zshrc ([on GitHub](https://github.com/p-e-w/finalterm/issues/189#issuecomment-24375193))

> Duplicate of #26.

## 2013-09-12 11:45: comment

on #113 Autocompletion with regex and optional case-sensitivity ([on GitHub](https://github.com/p-e-w/finalterm/pull/113#issuecomment-24312029))

> Looks great and simple! I'll try it out as soon as I'm on my dev machine.

## 2013-09-11 07:19: comment

on #188 finalterm crash at init , ([on GitHub](https://github.com/p-e-w/finalterm/issues/188#issuecomment-24217738))

> Thanks for the detailed report, I'll look into it.
> 
> @steveno: Good idea in general, though IMO GitHub is at fault here. It sucks of course that the first 28 issues are now linked to this one for no reason (and even more that apparently there is no way to unlink them!) but the "hash + number" format is simply too common in all kinds of output to make issue linking the default. I bet it is happening all over GH all the time...

## 2013-09-11 07:12: comment

on #150 Improve performance ([on GitHub](https://github.com/p-e-w/finalterm/issues/150#issuecomment-24217524))

> As for the CPU usage mentioned by @bl8: This appears to be a Clutter/GNOME Shell problem. I see the same behavior on one of my systems and while Final Term does always use 10% CPU there as well, so does `gnome-shell` (and sometimes `xorg` as well).

## 2013-09-11 07:10: comment

on #150 Improve performance ([on GitHub](https://github.com/p-e-w/finalterm/issues/150#issuecomment-24217432))

> The story continues in https://github.com/p-e-w/finalterm/commit/90399eb2319d4ecdbcb74a34590993471f3d0a33.

## 2013-09-10 12:21: issue

#187 Pattern-matched text menu button remains hoverable even after pattern has disappeared ([on GitHub](https://github.com/p-e-w/finalterm/issues/187))

> To reproduce, type the following on a prompt in Final Term:
> 
> ```
> 1.1.1.111
> ```
> 
> Final Term will dutifully highlight the IP address and on hover, the button will appear.
> 
> Now type another "1", making the text
> 
> ```
> 1.1.1.1111
> ```
> 
> The underline indicating a text menu element will disappear, yet the button is still hoverable.

## 2013-09-10 12:17: comment

on #113 Autocompletion with regex and optional case-sensitivity ([on GitHub](https://github.com/p-e-w/finalterm/pull/113#issuecomment-24154994))

> Awesome to see you back! A lot has happened in the past 2 months :)
> 
> I'd love to see your ideas (which make perfect sense) implemented. You can test the performance by batch-generating a large autocompletion file whose entries all contain a certain substring and then typing. I also recommend you check out Metrics.vala if you want to do serious code block benchmarking (see https://github.com/p-e-w/finalterm/commit/409cc6c012a0b69a79297f10fa3c26bb24a8d3f7 for how the block timing feature is to be used, then uncomment https://github.com/p-e-w/finalterm/blob/master/data/KeyBindings/default.ftkeys#L25, run the code and press F5 to see results).

## 2013-09-10 12:11: comment

on #150 Improve performance ([on GitHub](https://github.com/p-e-w/finalterm/issues/150#issuecomment-24154720))

> And https://github.com/p-e-w/finalterm/commit/392e630b9966b5f49b790718ba2ccfeca0ad1011 is yet another one.

## 2013-09-10 09:49: comment

on #150 Improve performance ([on GitHub](https://github.com/p-e-w/finalterm/issues/150#issuecomment-24147873))

> https://github.com/p-e-w/finalterm/commit/6c29e45ae835056da265af416787df4ff2a9ec83 is yet another step towards better performance.

## 2013-09-10 05:34: comment

on #185 Tilde-character not visible ([on GitHub](https://github.com/p-e-w/finalterm/issues/185#issuecomment-24134941))

> I'm not sure I understand "work" correctly here – could this possibly be a duplicate of https://github.com/p-e-w/finalterm/issues/10?

## 2013-09-10 05:32: comment

on #186 Problems Displaying htop ([on GitHub](https://github.com/p-e-w/finalterm/issues/186#issuecomment-24134875))

> As a search for "htop" (https://github.com/p-e-w/finalterm/issues/181) or "vim" (https://github.com/p-e-w/finalterm/issues/170, https://github.com/p-e-w/finalterm/issues/98) shows, this is a known bug with a simple explanation, currently summarized under https://github.com/p-e-w/finalterm/issues/121.
> 
> Closing as a duplicate.

## 2013-09-09 06:02: comment

on #150 Improve performance ([on GitHub](https://github.com/p-e-w/finalterm/issues/150#issuecomment-24044727))

> https://github.com/p-e-w/finalterm/commit/30ad38119f14c9e72421979efad3c1b02231a235 brings another substantial speedup.

## 2013-09-08 11:59: comment

on #183 Crashes when there is a lot of output ([on GitHub](https://github.com/p-e-w/finalterm/issues/183#issuecomment-24019716))

> Duplicate of https://github.com/p-e-w/finalterm/issues/72.

## 2013-09-08 11:57: comment

on #184 Cursor is confused when running nano ([on GitHub](https://github.com/p-e-w/finalterm/issues/184#issuecomment-24019676))

> This bug is a subset of #121.

## 2013-09-06 14:19: comment

on #150 Improve performance ([on GitHub](https://github.com/p-e-w/finalterm/issues/150#issuecomment-23942931))

> Partially addressed by https://github.com/p-e-w/finalterm/commit/409cc6c012a0b69a79297f10fa3c26bb24a8d3f7.
> 
> I measured a rendering speedup factor of 3-10 with this commit depending on the shell program being run.

## 2013-09-06 14:18: comment

on #7 Support output selection and copy & paste [$65] ([on GitHub](https://github.com/p-e-w/finalterm/issues/7#issuecomment-23942847))

> > IMHO, this bug is so urgent and important to solve it as soon as possible.
> 
> I respect your opinion, but I disagree. Full support for terminal emulation is much more important, both for usability reasons and because the implementation details will determine how copy & paste can be executed.
> 
> _Both_ bugs will of course be fixed before Final Term is officially released.

## 2013-09-05 16:12: comment

on #182 French Translation ([on GitHub](https://github.com/p-e-w/finalterm/issues/182#issuecomment-23879774))

> Please see the note on top of the [readme](https://github.com/p-e-w/finalterm/blob/master/README.md) for an answer.
> 
> As it stands, there is already a partial French translation on https://translations.launchpad.net/finalterm/trunk/+pots/finalterm. Maybe you could fill in the blanks?

## 2013-09-04 15:21: comment

on #179 Add Spanish translation ([on GitHub](https://github.com/p-e-w/finalterm/pull/179#issuecomment-23797999))

> Closing per https://github.com/p-e-w/finalterm/commit/46f3b9b78ad0639b5f5beffe94b3e26b6b0e2c5b.
> 
> I apologize for the inconvenience, but LP is simply superior for translation management IMO. For example, it allows one to see at a glance that there is already a partial Spanish translation available, and who performed it. Your translation seems to be complete, so I'd appreciate if you could merge it with Jorge Luis Granda's translation.

## 2013-09-04 15:16: comment

on #138 Add new window action for Ubuntu (unity) ([on GitHub](https://github.com/p-e-w/finalterm/pull/138#issuecomment-23797616))

> I have at last had the opportunity to verify that this works as expected and have now merged.
> 
> Thank you for your contribution! I have added your name to the about dialog credits: https://github.com/p-e-w/finalterm/commit/7db967c3c45951c2fb1db8caa000247d58d846ca

## 2013-09-04 14:02: comment

on #181 htop doesn't working ([on GitHub](https://github.com/p-e-w/finalterm/issues/181#issuecomment-23791196))

> This bug is a subset of https://github.com/p-e-w/finalterm/issues/121.

## 2013-09-04 06:45: comment

on #124 Added support for home and end keys ([on GitHub](https://github.com/p-e-w/finalterm/pull/124#issuecomment-23769123))

> Closing this as a duplicate of https://github.com/p-e-w/finalterm/pull/62.

## 2013-09-04 06:39: comment

on #173 Brazilian Portuguese Translation ([on GitHub](https://github.com/p-e-w/finalterm/pull/173#issuecomment-23768932))

> I see you have indeed uploaded the translation on Launchpad. Thank you!

## 2013-09-04 06:34: comment

on #180 Panes on the screen ([on GitHub](https://github.com/p-e-w/finalterm/issues/180#issuecomment-23768795))

> Thank you for your input. This issue is a duplicate of the discussion going on in https://github.com/p-e-w/finalterm/issues/13.

## 2013-09-04 06:31: comment

on #178 Allow history completion input without execution ([on GitHub](https://github.com/p-e-w/finalterm/issues/178#issuecomment-23768696))

> Implemented in https://github.com/p-e-w/finalterm/commit/8cb1f75d47d4aa017b12e979d45ad39ede2899ed.
> 
> Great idea and a significant enhancement to autocompletion usability indeed!

## 2013-09-04 06:12: comment

on #177 Cursor stuck after "Invalid UTF-8 encoded text in name" ([on GitHub](https://github.com/p-e-w/finalterm/issues/177#issuecomment-23768056))

> This is an interesting bug. Does it occur on your system whenever Final Term encounters `ä` or only when you are using SSH?
> 
> Try `echo "AAAäAAA"`. Does that create problems for you?

## 2013-08-27 18:59: comment

on #30 Dropdowns don't work reliably ([on GitHub](https://github.com/p-e-w/finalterm/issues/30#issuecomment-23361711))

> @abderrahim: Thank you for fixing this! I can't test it myself because it works for me anyway but I'll just take your word for it.
> 
> I have added your name to the about dialog credits: https://github.com/p-e-w/finalterm/commit/20e4bd2c3e1127ec86d58e125f967a7eaa7c46aa

## 2013-08-27 18:58: comment

on #175 Make the menu button transparent instead of hiding it (Fixes #30) ([on GitHub](https://github.com/p-e-w/finalterm/pull/175#issuecomment-23361606))

> Merged! Thank you for your contribution!

## 2013-08-27 18:57: comment

on #176 Quote arguments in termlets, fixing #165 ([on GitHub](https://github.com/p-e-w/finalterm/pull/176#issuecomment-23361570))

> Merged! Thank you.

## 2013-08-27 18:57: comment

on #165 "ls" bug with folder with spaces ([on GitHub](https://github.com/p-e-w/finalterm/issues/165#issuecomment-23361497))

> Fixed in https://github.com/p-e-w/finalterm/commit/cc63fe9cbc969ddd61ae2006f9dec08ccc86431c.

## 2013-08-27 17:46: comment

on #173 Brazilian Portuguese Translation ([on GitHub](https://github.com/p-e-w/finalterm/pull/173#issuecomment-23356110))

> Good idea.

## 2013-08-24 16:05: comment

on #30 Dropdowns don't work reliably ([on GitHub](https://github.com/p-e-w/finalterm/issues/30#issuecomment-23211356))

> That sounds like an interesting approach indeed. Pull requests are definitely the preferred channel for code contributions.
> 
> Would this also fix the second problem you are describing:
> 
> > (exept that the menu doesn't appear immediately after I click the button, I have to move the mouse for it to appear)
> 
> ?

## 2013-08-24 15:16: comment

on #30 Dropdowns don't work reliably ([on GitHub](https://github.com/p-e-w/finalterm/issues/30#issuecomment-23210418))

> I like the creativity of that workaround idea but not its usability :)
> 
> The real problem behind all this is that the order of events seems to vary between systems. I've looked at how the new Menu Button widget in Gtk+ 3.6 (e.g. seen in Nautlus) does it but found that they have almost exactly the same approach as Final Term without the hack, which seems to work for them but not for us (maybe because of Clutter).

## 2013-08-24 07:01: comment

on #167 Update instructions for Fedora ([on GitHub](https://github.com/p-e-w/finalterm/pull/167#issuecomment-23204266))

> I "tried to try" Fedora 19 (running in Boxes on 18) but Boxes froze every time (worked with 18 though). Very strange.

## 2013-08-24 06:47: comment

on #173 Brazilian Portuguese Translation ([on GitHub](https://github.com/p-e-w/finalterm/pull/173#issuecomment-23204140))

> Thank you for your contribution!
> 
> Because of the still fluctuating nature of Final Term's localizable strings, I have decided not to merge any more localizations into master at this point. Instead, we track them at https://translations.launchpad.net/finalterm/trunk/+pots/finalterm.
> 
> I'd appreciate if you could upload your translation there. When an actual release is packaged, there will be a final call for translations and all existing translations will be merged.

## 2013-08-24 06:42: comment

on #174 Typing causes text to overwrite ([on GitHub](https://github.com/p-e-w/finalterm/issues/174#issuecomment-23204098))

> Indeed!

## 2013-08-24 06:40: comment

on #171 Elements dislocation in Elementary OS Luna ([on GitHub](https://github.com/p-e-w/finalterm/issues/171#issuecomment-23204079))

> Actually, the button is placed exactly where it should be: The text aligns with the text underneath.
> 
> The fact that this causes the label to be cut off is another matter, and currently being addressed in https://github.com/p-e-w/finalterm/pull/119.

## 2013-08-24 06:37: comment

on #30 Dropdowns don't work reliably ([on GitHub](https://github.com/p-e-w/finalterm/issues/30#issuecomment-23204063))

> @abderrahim: That line hides the button when the mouse leaves it, unless it is pressed already.

## 2013-08-18 17:24: comment

on #167 Update instructions for Fedora ([on GitHub](https://github.com/p-e-w/finalterm/pull/167#issuecomment-22834850))

> You probably had the required stuff already present then, because the current instructions don't work on a vanilla system as described.

## 2013-08-18 17:23: comment

on #150 Improve performance ([on GitHub](https://github.com/p-e-w/finalterm/issues/150#issuecomment-22834827))

> @bl8: Do you have hardware acceleration on your system?

## 2013-08-18 06:33: comment

on #167 Update instructions for Fedora ([on GitHub](https://github.com/p-e-w/finalterm/pull/167#issuecomment-22825621))

> Did you start from a new installation or an existing one?

## 2013-08-17 10:00: comment

on #167 Update instructions for Fedora ([on GitHub](https://github.com/p-e-w/finalterm/pull/167#issuecomment-22808949))

> I tested this on a new Fedora 18 VM now but unfortunately, it doesn't work (due to some other changes presumably; the keybinder part works fine).
> 
> I ran into the following problems:
> - yum conflict with the `audit` package when trying to install the packages, fixed by `yum update audit` (this should be considered a Fedora bug as something like it should never happen)
> - The package `gcc-c++` is also required by cmake now (why???)
> - `libGL` linking error. I'm still looking into it

## 2013-08-15 05:24: comment

on #170 Vim support ([on GitHub](https://github.com/p-e-w/finalterm/issues/170#issuecomment-22685828))

> Indeed!

## 2013-08-13 16:42: comment

on #169 Add option to disable menubar ([on GitHub](https://github.com/p-e-w/finalterm/issues/169#issuecomment-22578927))

> I would love nothing more than seeing Final Term become part of a distro. From a quick web search I take it that you are an elementary maintainer/team member and can actually make this happen (correct me if I'm wrong). That would be amazing! :tropical_fish: 
> 
> At the moment, I anticipate a stable release of Final Term some time in 2014. With Luna having been released just recently, it might be possible to get FT+elementary married for an upcoming release, depending on elementary's envisioned release cycle (which I know nothing about).
> 
> As far as the technical part goes: I don't know Granite, so I can't estimate how many changes would be needed in order to move from GMenu to a cog menu etc. If the number of changes is not too high, it could be solved by conditional compilation, otherwise a separate branch would be better, though the question of maintainability arises. If you are willing to give it a shot, please feel free to branch off; I'll do my best to help.
> 
> P.S.: Any problems anticipated with the HIGs?
> 
> P.P.S.: It is my understanding that elementary is currently developing [its own (VTE-based) terminal](https://launchpad.net/pantheon-terminal). How does Final Term fit in here?

## 2013-08-13 16:23: comment

on #168 First line overlaps mint-fortune ([on GitHub](https://github.com/p-e-w/finalterm/issues/168#issuecomment-22577467))

> Although I'm not sure what precisely the issue is here, it is almost certainly a subset of https://github.com/p-e-w/finalterm/issues/121.

## 2013-08-13 16:22: comment

on #166 Some programs assume the text does not reflow on resize ([on GitHub](https://github.com/p-e-w/finalterm/issues/166#issuecomment-22577365))

> Apologies, I was not aware of this. In this case, such a feature might indeed be useful. I'll keep it in mind!

## 2013-08-11 12:43: comment

on #166 Some programs assume the text does not reflow on resize ([on GitHub](https://github.com/p-e-w/finalterm/issues/166#issuecomment-22457133))

> I see what you mean now... observe, though, that programs like `ponysay` will have their output wrapped by existing terminals if the terminal size is already smaller than the program's output width when the program is run. Other terminals will therefore distort the output as well, _without_ the possibility to reflow to the expected output form. I therefore don't think this is actually a problem.
> 
> I also don't think getting a custom escape sequence included in every such program just for Final Term is a realistic option.

## 2013-08-11 12:34: comment

on #161 Set range for config values. ([on GitHub](https://github.com/p-e-w/finalterm/pull/161#issuecomment-22457050))

> Merged!
> 
> I wasn't aware of this feature, and like it quite a bit. Of course the current ranges are quite conservative (we're not going to allow 2 billion terminal rows) but for now it's a good start that can be tweaked later.

## 2013-08-11 12:33: comment

on #160 Add manpage. ([on GitHub](https://github.com/p-e-w/finalterm/pull/160#issuecomment-22457037))

> Merged! Thanks :)

## 2013-08-11 06:57: comment

on #162 Use gtk templates. ([on GitHub](https://github.com/p-e-w/finalterm/pull/162#issuecomment-22453500))

> I know and love this new Vala feature, but as you suggested yourself depending on `0.21` would mean breaking the majority of our currently supported platforms (including Fedora < 19, Ubuntu < 13.04 etc.).
> 
> Let's wait some 6-12 months more and then merge this.

## 2013-08-11 06:53: comment

on #167 Update instructions for Fedora ([on GitHub](https://github.com/p-e-w/finalterm/pull/167#issuecomment-22453471))

> This means all of Final Term's dependencies are now packaged for Fedora, which should make an eventual inclusion in the Fedora repos much easier.

## 2013-08-11 06:51: comment

on #167 Update instructions for Fedora ([on GitHub](https://github.com/p-e-w/finalterm/pull/167#issuecomment-22453454))

> Awesome! You caught this [on the day it was published](https://bugzilla.redhat.com/show_bug.cgi?id=866312#c16). I'll merge this once I get to test it.

## 2013-08-11 06:47: comment

on #166 Some programs assume the text does not reflow on resize ([on GitHub](https://github.com/p-e-w/finalterm/issues/166#issuecomment-22453420))

> Interesting... could you name a program which makes that assumption?

## 2013-08-08 15:14: comment

on #163 Support your favorite shell ( fish in my case ) ([on GitHub](https://github.com/p-e-w/finalterm/issues/163#issuecomment-22330497))

> Duplicate of https://github.com/p-e-w/finalterm/issues/44.

## 2013-08-07 05:35: comment

on #159 cursor placement in zsh is off ([on GitHub](https://github.com/p-e-w/finalterm/issues/159#issuecomment-22230666))

> This is a duplicate/subset of https://github.com/p-e-w/finalterm/issues/26.

## 2013-08-07 05:33: comment

on #158 Mosh compatibility? ([on GitHub](https://github.com/p-e-w/finalterm/issues/158#issuecomment-22230637))

> It should be able to run once terminal emulation is complete (see https://github.com/p-e-w/finalterm/issues/121). Support for Final Term's semantic features is another matter though and would require an injection mechanism along the lines of https://github.com/p-e-w/finalterm/blob/master/data/Startup/bash_startup.in.

## 2013-08-05 05:25: comment

on #157 vi(m) is absolutely unusable (and other interactive programs) ([on GitHub](https://github.com/p-e-w/finalterm/issues/157#issuecomment-22087731))

> This bug is a subset of #121.

## 2013-08-05 05:25: comment

on #156 Missing command line editing interface: "set -o emacs" ([on GitHub](https://github.com/p-e-w/finalterm/issues/156#issuecomment-22087716))

> This bug is a subset of https://github.com/p-e-w/finalterm/issues/121.

## 2013-07-31 15:59: comment

on #30 Dropdowns don't work reliably ([on GitHub](https://github.com/p-e-w/finalterm/issues/30#issuecomment-21873849))

> But the common denominator seems to be window managers other than GWM...

## 2013-07-30 15:38: comment

on #148 Drop-down list in ps or ls not working ([on GitHub](https://github.com/p-e-w/finalterm/issues/148#issuecomment-21799940))

> What do XFCE, LXDE and pekwm have in common that differentiates them from GNOME?

## 2013-07-30 15:38: comment

on #153 Guake-mode tab on window panel ([on GitHub](https://github.com/p-e-w/finalterm/issues/153#issuecomment-21799885))

> OK, I'll look into it.

## 2013-07-30 15:37: comment

on #155 Finalterm doesn't start / exit before gui is shown ([on GitHub](https://github.com/p-e-w/finalterm/issues/155#issuecomment-21799827))

> Hmm... don't quite know what to say here. Looks more like a GLib bug than anything else, since the error message is in obvious conflict with reality.

## 2013-07-29 16:09: comment

on #152 Default dimensions option changing ([on GitHub](https://github.com/p-e-w/finalterm/issues/152#issuecomment-21730431))

> This is likely a duplicate of https://github.com/p-e-w/finalterm/issues/71.

## 2013-07-29 16:08: comment

on #155 Finalterm doesn't start / exit before gui is shown ([on GitHub](https://github.com/p-e-w/finalterm/issues/155#issuecomment-21730343))

> Please try to run Final Term in GDB. This might tell you which line in the Vala code causes the crash (if the problem is a segfault or similar).
> 
> Final Term is compiled with debugging symbols by default, and can easily be debugged in Nemiver.

## 2013-07-29 16:06: comment

on #154 when root auto completion doesn't works ([on GitHub](https://github.com/p-e-w/finalterm/issues/154#issuecomment-21730190))

> That's because `su` starts another shell into which Final Term can't inject (yet).

## 2013-07-29 16:05: comment

on #153 Guake-mode tab on window panel ([on GitHub](https://github.com/p-e-w/finalterm/issues/153#issuecomment-21730138))

> The shortcut _can_ be changed (see https://github.com/p-e-w/finalterm/blob/master/data/KeyBindings/default.ftkeys).
> 
> As for the other issue: Do you mean the window should not be shown in the overview when in Guake mode?

## 2013-07-29 16:03: comment

on #148 Drop-down list in ps or ls not working ([on GitHub](https://github.com/p-e-w/finalterm/issues/148#issuecomment-21730016))

> Might be a Compiz problem...

## 2013-07-29 16:03: comment

on #7 Support output selection and copy & paste [$65] ([on GitHub](https://github.com/p-e-w/finalterm/issues/7#issuecomment-21729972))

> @pyluyten: I'm afraid I don't understand what you mean.

## 2013-07-29 16:02: comment

on #151 ZSH support ([on GitHub](https://github.com/p-e-w/finalterm/issues/151#issuecomment-21729906))

> Duplicate of https://github.com/p-e-w/finalterm/issues/26.

## 2013-07-28 14:42: comment

on #148 Drop-down list in ps or ls not working ([on GitHub](https://github.com/p-e-w/finalterm/issues/148#issuecomment-21684490))

> I'm not sure what you mean by "debugging mode" (by default, `make` will generate GDB debug symbols). The strange thing is that I run Fedora 18 also and do not experience this problem.

## 2013-07-28 05:35: comment

on #148 Drop-down list in ps or ls not working ([on GitHub](https://github.com/p-e-w/finalterm/issues/148#issuecomment-21677567))

> That's the problem... it's working on my system.
> 
> Does anyone else have this issue on Xubuntu?

## 2013-07-26 16:21: comment

on #11 Improve performance / CPU utilization ([on GitHub](https://github.com/p-e-w/finalterm/issues/11#issuecomment-21631462))

> Subset of #150.

## 2013-07-26 16:20: comment

on #91 Freezes when issuing command ps axf ([on GitHub](https://github.com/p-e-w/finalterm/issues/91#issuecomment-21631393))

> Subset of #150.

## 2013-07-26 16:20: comment

on #72 Freezes when displaying scrolling data in Ruby Console ([on GitHub](https://github.com/p-e-w/finalterm/issues/72#issuecomment-21631351))

> Subset of #150.

## 2013-07-26 16:19: comment

on #143 Worse rendering performance ([on GitHub](https://github.com/p-e-w/finalterm/issues/143#issuecomment-21631286))

> Subset of #150.

## 2013-07-26 16:18: comment

on #149 The performane of Finalterm is not good! ([on GitHub](https://github.com/p-e-w/finalterm/issues/149#issuecomment-21631223))

> Subset of https://github.com/p-e-w/finalterm/issues/150.

## 2013-07-26 16:16: issue

#150 Improve performance ([on GitHub](https://github.com/p-e-w/finalterm/issues/150))

> Final Term's performance is currently very poor due to several issues:
> - Lack of settings caching
> - Unoptimized rendering pipeline
> - ...
> 
> Related issues will be linked to this one and closed as duplicates.
> ## <bountysource-plugin>
> 
> Want to back this issue? **[Post a bounty on it!](https://www.bountysource.com/issues/1092283-improve-performance?utm_campaign=plugin&utm_content=tracker%2F281825&utm_medium=issues&utm_source=github)** We accept bounties via [Bountysource](https://www.bountysource.com/?utm_campaign=plugin&utm_content=tracker%2F281825&utm_medium=issues&utm_source=github).
> </bountysource-plugin>

## 2013-07-26 16:14: comment

on #148 Drop-down list in ps or ls not working ([on GitHub](https://github.com/p-e-w/finalterm/issues/148#issuecomment-21630983))

> Can you provide some more details please, like steps to reproduce (because I can't reproduce it)?

## 2013-07-25 15:11: comment

on #83 Can't start finalterm ([on GitHub](https://github.com/p-e-w/finalterm/issues/83#issuecomment-21560792))

> I'm considering this fixed then, as once people install from PPA only this should not be a problem anymore.

## 2013-07-25 15:10: comment

on #148 Drop-down list in ps or ls not working ([on GitHub](https://github.com/p-e-w/finalterm/issues/148#issuecomment-21560721))

> I'm not sure I understand... are you saying the text menus don't work?

## 2013-07-24 16:25: comment

on #142 How to uninstall final term ([on GitHub](https://github.com/p-e-w/finalterm/issues/142#issuecomment-21497173))

> Fixed in https://github.com/p-e-w/finalterm/commit/88df76e971aacd37f9f2e3268d425bcea94a32f3.

## 2013-07-24 16:24: comment

on #147 CMake: Vala compile rule improvments ([on GitHub](https://github.com/p-e-w/finalterm/pull/147#issuecomment-21497111))

> Merged! Thanks again.

## 2013-07-24 16:24: comment

on #144 CMake: Add uninstall target fixing #142 ([on GitHub](https://github.com/p-e-w/finalterm/pull/144#issuecomment-21497100))

> Merged! Thank you for taking care of this important issue.

## 2013-07-23 15:15: comment

on #145 in zsh RPROMPT is not desplayed on the right ([on GitHub](https://github.com/p-e-w/finalterm/issues/145#issuecomment-21421289))

> Subset of https://github.com/p-e-w/finalterm/issues/26.

## 2013-07-23 15:14: comment

on #146 Clear Terminal is buggy ([on GitHub](https://github.com/p-e-w/finalterm/issues/146#issuecomment-21421221))

> I am aware of this bug, but there appears to be no straightforward solution. The obvious approach would be to clear the markers if a line is cleared, but unfortunately that breaks arrows altogether, as bash by default (for whatever reason) first draws the command prompt (with the injected marker sequence), _then erases it and draws it again_ (don't ask my why, it's abysmally stupid IMO).

## 2013-07-22 16:58: comment

on #142 How to uninstall final term ([on GitHub](https://github.com/p-e-w/finalterm/issues/142#issuecomment-21358786))

> Good question... from what I see we don't have a `make uninstall` target ATM. As a workaround, `make install` gives you a protocol of all it does, so to uninstall it should suffice to delete the relevant files (and the dconf key).
> 
> This should definitely be added, though. http://www.cmake.org/Wiki/CMake_FAQ#Can_I_do_.22make_uninstall.22_with_CMake.3F provides a blueprint for doing it.

## 2013-07-22 16:54: comment

on #143 Worse rendering performance ([on GitHub](https://github.com/p-e-w/finalterm/issues/143#issuecomment-21358534))

> Thanks for reporting, but the cause is pretty much known already: It's the lack of GSettings caching and the fact that some settings are literally pulled from dconf for each character rendered.
> 
> I'll fix this soon.

## 2013-07-22 16:51: comment

on #62 Added keybindings for Home and End keys. ([on GitHub](https://github.com/p-e-w/finalterm/pull/62#issuecomment-21358334))

> A very nice reference table for all the standard keybindings and the states which they are tied to can be found in the source of [st](http://st.suckless.org/): http://git.suckless.org/st/tree/config.def.h.
> 
> As for parsing the CSI sequence: Don't bother, that part is all done already (see https://github.com/p-e-w/finalterm/blob/master/src/TerminalStream.vala for the complex details). You can directly add DECSET handling to https://github.com/p-e-w/finalterm/blob/master/src/TerminalOutput.vala.

## 2013-07-22 16:44: comment

on #118 Add installation instructions for Gentoo ([on GitHub](https://github.com/p-e-w/finalterm/pull/118#issuecomment-21357856))

> Merged! Thank you for doing this, Ferenc!

## 2013-07-21 14:30: comment

on #139 Use user's shell ([on GitHub](https://github.com/p-e-w/finalterm/issues/139#issuecomment-21310855))

> BTW did I mention that only bash is officially supported ATM? :)

## 2013-07-21 14:30: comment

on #139 Use user's shell ([on GitHub](https://github.com/p-e-w/finalterm/issues/139#issuecomment-21310848))

> Good, that's settled then.

## 2013-07-20 12:56: comment

on #131 Add new window action for Ubuntu (unity) ([on GitHub](https://github.com/p-e-w/finalterm/pull/131#issuecomment-21293109))

> Can you please squash the two commits into one?

## 2013-07-19 06:30: comment

on #132 CMake: configure_file use @ONLY ([on GitHub](https://github.com/p-e-w/finalterm/pull/132#issuecomment-21233651))

> Merged!

## 2013-07-19 06:30: comment

on #127 Support command line options. ([on GitHub](https://github.com/p-e-w/finalterm/pull/127#issuecomment-21233644))

> Merged!

## 2013-07-19 06:30: comment

on #137 CMake: Don't generate C files each time (touch them). ([on GitHub](https://github.com/p-e-w/finalterm/pull/137#issuecomment-21233641))

> Merged!

## 2013-07-19 06:29: comment

on #128 Use vapi for Config namespace. ([on GitHub](https://github.com/p-e-w/finalterm/pull/128#issuecomment-21233632))

> Merged!

## 2013-07-19 05:43: comment

on #113 Autocompletion with regex and optional case-sensitivity ([on GitHub](https://github.com/p-e-w/finalterm/pull/113#issuecomment-21232444))

> I was just about to push this but then decided to try with my (old and large) local autocompletion database. I then discovered two problems:
> - The new highlighting system (regex) makes the popup unbearably slow if there are many autocompletion entries (say, 500)
> - `new Regex(highlight_text, RegexCompileFlags.CASELESS);` fails if `highlight_text` contains regex reserved characters

## 2013-07-18 19:47: comment

on #136 oh-my-zsh support ([on GitHub](https://github.com/p-e-w/finalterm/issues/136#issuecomment-21209579))

> Actually, it's a duplicate/subset of https://github.com/p-e-w/finalterm/issues/121.
> 
> oh-my-zsh uses control sequences to achieve its output formatting that are not fully supported yet. This has nothing to do with zsh per se.
> 
> The truth is that zsh is actually supported by Final Term already, as is every other standard shell. The only thing is that all of FT's semantic features (autocompletion, text menus) don't work with shells other than bash ATM.

## 2013-07-18 19:43: comment

on #29 cake fails ([on GitHub](https://github.com/p-e-w/finalterm/issues/29#issuecomment-21209290))

> True, if there's no answer we can't do anything here.

## 2013-07-18 19:41: comment

on #34 Compiling issues under Turkish locale ([on GitHub](https://github.com/p-e-w/finalterm/issues/34#issuecomment-21209172))

> Thanks. I'll still keep this bug open because it seems we can implement a workaround.

## 2013-07-18 19:39: comment

on #82 arch linux mx-1.0 ([on GitHub](https://github.com/p-e-w/finalterm/issues/82#issuecomment-21209058))

> @Lasall: Makes sense.

## 2013-07-17 04:30: comment

on #134 Terminal panel ([on GitHub](https://github.com/p-e-w/finalterm/issues/134#issuecomment-21091633))

> Please clarify.

## 2013-07-17 04:29: comment

on #129 Runtime error: Debian testing ([on GitHub](https://github.com/p-e-w/finalterm/issues/129#issuecomment-21091622))

> So you tried to run the compiled FT in the `build` directory without installing it first? Yeah, that won't work. I'm closing this then since the official instructions still suffice to make everything run.

## 2013-07-16 16:26: comment

on #129 Runtime error: Debian testing ([on GitHub](https://github.com/p-e-w/finalterm/issues/129#issuecomment-21054238))

> Not even a segfault? Strange indeed.
> 
> Can anyone confirm this bug?

## 2013-07-15 17:29: comment

on #133 Hardware Acceleration Problems, Ubuntu 13.04 ([on GitHub](https://github.com/p-e-w/finalterm/issues/133#issuecomment-20986987))

> If it is indeed the hardware acceleration (which from your description I'm not sure about) I'm afraid you're out of luck:
> 
> Final Term is built on top of [Clutter](https://wiki.gnome.org/Clutter), a user interface library that _requires_ hardware acceleration.

## 2013-07-15 15:54: comment

on #129 Runtime error: Debian testing ([on GitHub](https://github.com/p-e-w/finalterm/issues/129#issuecomment-20979337))

> BTW, I see only a warning which is no big deal by itself. Is there an actual error / wrong behavior?

## 2013-07-15 15:53: comment

on #129 Runtime error: Debian testing ([on GitHub](https://github.com/p-e-w/finalterm/issues/129#issuecomment-20979255))

> Looks like the problem is https://github.com/p-e-w/finalterm/blob/master/src/TerminalView.vala#L535

## 2013-07-15 15:46: comment

on #128 Use vapi for Config namespace. ([on GitHub](https://github.com/p-e-w/finalterm/pull/128#issuecomment-20978735))

> That looks like magic to me. How does CMake know how to set Vala constants? Or does it all happen at the C level through the line `[CCode (cprefix = "", lower_case_cprefix = "")]`?
> 
> I'll merge it, of course.

## 2013-07-14 17:28: comment

on #115 fix #109; Added ```ls``` option to directory menu. ([on GitHub](https://github.com/p-e-w/finalterm/pull/115#issuecomment-20939983))

> Merged! Thank you for your contribution. I'd love to credit you for it, but I found no name anywhere. If you want to be immortalized as an author in Final Term's About dialog just send me your name and it will happen!

## 2013-07-14 17:14: comment

on #127 Support command line options. ([on GitHub](https://github.com/p-e-w/finalterm/pull/127#issuecomment-20939728))

> See https://github.com/p-e-w/finalterm/issues/96 for example

## 2013-07-14 17:13: comment

on #127 Support command line options. ([on GitHub](https://github.com/p-e-w/finalterm/pull/127#issuecomment-20939716))

> I wish that were true but there have been bug reports where the initialization actually failed (GPU issues apparently).

## 2013-07-14 16:53: comment

on #127 Support command line options. ([on GitHub](https://github.com/p-e-w/finalterm/pull/127#issuecomment-20939421))

> Looks good once again. I'll examine it more closely soon.

## 2013-07-14 07:12: comment

on #94 Compilation problems ([on GitHub](https://github.com/p-e-w/finalterm/issues/94#issuecomment-20932739))

> Since the latter problem is fixed along with #38 and the first one has been answered by @toofarapart, I'm closing this issue.

## 2013-07-14 07:10: comment

on #38 Complile error ([on GitHub](https://github.com/p-e-w/finalterm/issues/38#issuecomment-20932715))

> Pushed to master. Thank you for the workaround, @tomb95!

## 2013-07-14 06:50: comment

on #94 Compilation problems ([on GitHub](https://github.com/p-e-w/finalterm/issues/94#issuecomment-20932562))

> See also https://github.com/p-e-w/finalterm/issues/38, which the last question is a duplicate of.

## 2013-07-14 05:41: comment

on #115 fix #109; Added ```ls``` option to directory menu. ([on GitHub](https://github.com/p-e-w/finalterm/pull/115#issuecomment-20932034))

> Sorry, but the commit's description still has the text
> 
> > Changed `ls` text from "View contents" to "List contents" as per the ls man page, and passed `-lh` to `ls`.

## 2013-07-14 05:38: comment

on #126 Allow folding from the bottom/middle (not only start of command output) ([on GitHub](https://github.com/p-e-w/finalterm/issues/126#issuecomment-20932016))

> Good idea, Eclipse has that too.

## 2013-07-14 05:37: comment

on #125 Syntax highlighting for cat command ([on GitHub](https://github.com/p-e-w/finalterm/issues/125#issuecomment-20932009))

> Much better yet seems to be [GNU Source-highlight](http://www.gnu.org/software/src-highlite/source-highlight.html) which supports dozens of languages and 256 terminal colors.

## 2013-07-14 05:35: comment

on #125 Syntax highlighting for cat command ([on GitHub](https://github.com/p-e-w/finalterm/issues/125#issuecomment-20931995))

> Of course it's nice to have syntax highlighting, but that is not within the scope of a Terminal – the shell program should take care of that, it's much cleaner that way.
> 
> And it's already available, e.g. in [pygments](http://pygments.org/) and [supercat](http://supercat.nosredna.net/).

## 2013-07-13 18:25: comment

on #123 Stop cursor from blinking? ([on GitHub](https://github.com/p-e-w/finalterm/issues/123#issuecomment-20924175))

> Intentional, as they are both animation durations indeed.

## 2013-07-13 17:58: comment

on #124 Added support for home and end keys ([on GitHub](https://github.com/p-e-w/finalterm/pull/124#issuecomment-20923724))

> Funnily enough, up to the blank line this PR seems to be an exact duplicate of https://github.com/p-e-w/finalterm/pull/62 :) Please see my comment on that PR for a deeper understanding of the actual problem here and why I'm hesitant to merge this..

## 2013-07-13 16:12: comment

on #123 Stop cursor from blinking? ([on GitHub](https://github.com/p-e-w/finalterm/issues/123#issuecomment-20922168))

> Yes, there is (indirectly): In https://github.com/p-e-w/finalterm/blob/master/data/Themes/default/default.fttheme, set `cursor-minimum-opacity` and `cursor-maximum-opacity` to the same value. There will be no visible blinking then.

## 2013-07-13 16:10: comment

on #94 Compilation problems ([on GitHub](https://github.com/p-e-w/finalterm/issues/94#issuecomment-20922146))

> It's the same issue: You have either an outdated Clutter version or outdated Vala bindings for Clutter.

## 2013-07-13 16:09: comment

on #71 Switching the "Dark look" switch shrinks the window ([on GitHub](https://github.com/p-e-w/finalterm/issues/71#issuecomment-20922120))

> Checking again, it probably is (4 hours in between). I believe you might be having a different issue than I do, though. I can't reproduce the bug anymore.

## 2013-07-13 16:07: comment

on #71 Switching the "Dark look" switch shrinks the window ([on GitHub](https://github.com/p-e-w/finalterm/issues/71#issuecomment-20922090))

> I tried to look but couldn't find whether the change is in the PPA yet. The timing seems pretty close.

## 2013-07-13 07:47: comment

on #122 fix typo ([on GitHub](https://github.com/p-e-w/finalterm/pull/122#issuecomment-20916269))

> I of course agree that this is a typo, but the fact is that this file is directly taken from the keybinder repos (https://github.com/engla/keybinder/blob/keybinder-3.0/examples/keybinder.vapi) which has the same typo, so I'd prefer if this was fixed upstream first so we stay in sync with them.

## 2013-07-13 05:47: comment

on #76 Terminal does not wrap input line ([on GitHub](https://github.com/p-e-w/finalterm/issues/76#issuecomment-20915242))

> Duplicate of https://github.com/p-e-w/finalterm/issues/52.

## 2013-07-13 05:36: comment

on #18 problems with clear and screen commands ([on GitHub](https://github.com/p-e-w/finalterm/issues/18#issuecomment-20915155))

> This bug is a subset of https://github.com/p-e-w/finalterm/issues/121.

## 2013-07-13 05:35: comment

on #46 Doesn't work with Emacs ([on GitHub](https://github.com/p-e-w/finalterm/issues/46#issuecomment-20915143))

> This bug is a subset of https://github.com/p-e-w/finalterm/issues/121.

## 2013-07-13 05:34: comment

on #74 Ncurses does not work ([on GitHub](https://github.com/p-e-w/finalterm/issues/74#issuecomment-20915140))

> This bug is a subset of https://github.com/p-e-w/finalterm/issues/121.

## 2013-07-13 05:34: comment

on #75 Midnight Commander works very bad ([on GitHub](https://github.com/p-e-w/finalterm/issues/75#issuecomment-20915134))

> This bug is a subset of https://github.com/p-e-w/finalterm/issues/121.

## 2013-07-13 05:34: comment

on #98 Cannot use Vim with ([on GitHub](https://github.com/p-e-w/finalterm/issues/98#issuecomment-20915129))

> This bug is a subset of https://github.com/p-e-w/finalterm/issues/121.

## 2013-07-13 05:33: comment

on #101 Nano ([on GitHub](https://github.com/p-e-w/finalterm/issues/101#issuecomment-20915121))

> This bug is a subset of https://github.com/p-e-w/finalterm/issues/121.

## 2013-07-13 05:32: comment

on #104 Some packages not working. (mocp & sl ) ([on GitHub](https://github.com/p-e-w/finalterm/issues/104#issuecomment-20915117))

> This bug is a subset of https://github.com/p-e-w/finalterm/issues/121.

## 2013-07-13 05:30: issue

#121 Support all of xterm's control sequences [$100] ([on GitHub](https://github.com/p-e-w/finalterm/issues/121))

> **This is a meta-bug that summarizes the fact that Final Term does not yet have full support for all control sequences defined in the xterm specification (http://invisible-island.net/xterm/ctlseqs/ctlseqs.html)** which causes a number of complex shell programs to display their output incorrectly.
> 
> Since these errors are in fact unrelated to the programs in question and all caused by the lack of control sequence support, the related issues will be linked to this one and closed as duplicates.
> ## <bountysource-plugin>
> 
> There is a **[$100 open bounty](https://www.bountysource.com/issues/1092427-support-all-of-xterm-s-control-sequences-100?utm_campaign=plugin&utm_content=tracker%2F281825&utm_medium=issues&utm_source=github)** on this issue. Add to the bounty at [Bountysource](https://www.bountysource.com/?utm_campaign=plugin&utm_content=tracker%2F281825&utm_medium=issues&utm_source=github).
> </bountysource-plugin>

## 2013-07-13 05:19: comment

on #115 fix #109; Added ```ls``` option to directory menu. ([on GitHub](https://github.com/p-e-w/finalterm/pull/115#issuecomment-20915011))

> I've got two more small requests before merging:
> - Please make the equal signs align between "Information" and "List contents", as they do in the section below
> - Please squash the two commits into one and rebase on top of the current master branch

## 2013-07-13 05:12: comment

on #30 Dropdowns don't work reliably ([on GitHub](https://github.com/p-e-w/finalterm/issues/30#issuecomment-20914943))

> That would worsen the experience on other platforms where it works now though... I really don't know what to do here.

## 2013-07-13 05:10: comment

on #120 Auto-complete popup menu very wide - full width of workspace ([on GitHub](https://github.com/p-e-w/finalterm/issues/120#issuecomment-20914918))

> This is essentially a duplicate of https://github.com/p-e-w/finalterm/issues/1.

## 2013-07-12 15:22: comment

on #119 Move the popup description when too close to edge ([on GitHub](https://github.com/p-e-w/finalterm/pull/119#issuecomment-20883335))

> Good idea. It's probably best to use the color `#000000cc` or similar (i.e. black with alpha) to make sure it works with all button colors (gutter works in a similar way). And, of course, the color should be part of the theme, and thus user-editable.

## 2013-07-12 15:19: comment

on #117 X window system error on ubuntu 12.10 ([on GitHub](https://github.com/p-e-w/finalterm/issues/117#issuecomment-20883117))

> @dhasenan: I've taken the liberty of editing your comment above because the numbers `#XX` were creating references to the first 20 issues (GitHub does that). Unfortunately, this did not remove those links :(

## 2013-07-11 18:32: comment

on #100 Not possible to run shell as if it were a login shell ([on GitHub](https://github.com/p-e-w/finalterm/pull/100#issuecomment-20832208))

> Merged! Thank you for your contribution. I've taken the liberty of adding your name to the about dialog credits.

## 2013-07-11 17:56: comment

on #112 Hover line can clip off the side of the window ([on GitHub](https://github.com/p-e-w/finalterm/issues/112#issuecomment-20829704))

> I imagine that wrapping the popup will be quite difficult as well.

## 2013-07-11 17:55: comment

on #117 X window system error on ubuntu 12.10 ([on GitHub](https://github.com/p-e-w/finalterm/issues/117#issuecomment-20829658))

> That's weird. Everything works for me in 12.10...

## 2013-07-11 15:29: comment

on #116 Give a menu to the cwd in the prompt ([on GitHub](https://github.com/p-e-w/finalterm/issues/116#issuecomment-20819831))

> Good idea, and actually possible already:
> 
> Simply change your `$PS1` variable to include the control sequences around the directory name (see https://github.com/p-e-w/finalterm/blob/master/data/Startup/bash_startup). Since not every command prompt includes the directory, though, and I don't really think Final Term touching the user's `$PS1` is a good idea, I'm going to close this as a feature request and leave it as a question for future reference.

## 2013-07-11 15:25: comment

on #77 Installation on Gentoo-Linux ([on GitHub](https://github.com/p-e-w/finalterm/issues/77#issuecomment-20819432))

> @ferki: Sure, if you can.
> 
> Great work BTW! :)

## 2013-07-11 15:23: comment

on #114 Use $i instead of $$$i$$$ for command parameters ([on GitHub](https://github.com/p-e-w/finalterm/issues/114#issuecomment-20819326))

> > In addition, quotes should automatically be placed around parameters during parsing, because parameters will always be surrounded by quotes. This will further reduce the bloat of '$$$i$$$' to simply $i.
> 
> With this part I don't agree. The idea is that the parameter `$$$i$$$` is a placeholder for the text in _any_ function, not necessarily only for shell commands.
> 
> The rest of the idea sounds good.

## 2013-07-11 04:50: comment

on #112 Hover line can clip off the side of the window ([on GitHub](https://github.com/p-e-w/finalterm/issues/112#issuecomment-20790240))

> Well, the negative impact is that the same thing will happen now if the item is on the right of the screen (such as with `ls -l`) :)
> 
> A solution would be to detect this and move the description to either left or right depending on the position of the item. However, another, bigger, issue remains: When long filenames get wrapped across lines (if FT is resized for example), the button will get cut off nontheless.
> 
> The best solution, solving all of these problems, would be to make the button independent of the window and have it extend beyond it if necessary, such as the autocompletion popup does already. However, that would be considerably more difficult than the current method.

## 2013-07-11 04:45: comment

on #109 Directory context menu doesn't give ls option ([on GitHub](https://github.com/p-e-w/finalterm/issues/109#issuecomment-20790132))

> You'll be the judge! If you do it, make a pull request and we can discuss merging then.

## 2013-07-11 04:43: comment

on #26 Support for Z shell ([on GitHub](https://github.com/p-e-w/finalterm/issues/26#issuecomment-20790086))

> @tsdh: What's needed to make another shell work with Final Term is a startup script along the lines of https://github.com/p-e-w/finalterm/blob/master/data/Startup/bash_startup that injects the custom control sequences that tell Final Term what is going on inside the shell.

## 2013-07-10 15:09: comment

on #111 Could not copy or paste text ([on GitHub](https://github.com/p-e-w/finalterm/issues/111#issuecomment-20748857))

> Duplicate of https://github.com/p-e-w/finalterm/issues/7

## 2013-07-10 15:09: comment

on #100 Not possible to run shell as if it were a login shell ([on GitHub](https://github.com/p-e-w/finalterm/pull/100#issuecomment-20748788))

> Yes, please do that (squash). Changes look good :)

## 2013-07-10 04:49: comment

on #110 ArchLinux multiple bug list ([on GitHub](https://github.com/p-e-w/finalterm/issues/110#issuecomment-20721490))

> Most of these are probably terminal emulation issues, not Arch specific. And yes, they will be fixed in time :)

## 2013-07-10 04:48: comment

on #109 Directory context menu doesn't give ls option ([on GitHub](https://github.com/p-e-w/finalterm/issues/109#issuecomment-20721447))

> Good idea. You can implement this yourself with ease: Just have a look at https://github.com/p-e-w/finalterm/blob/master/data/TextMenus/dirname.ftmenu. No compilation required :)

## 2013-07-10 04:46: comment

on #92 Mac OS X port [$20] ([on GitHub](https://github.com/p-e-w/finalterm/issues/92#issuecomment-20721414))

> I'd really love to keep this dangling, because it attracts so much hope and thus attention to the project, but I don't want people to hope in vain so I'll just be frank here:
> 
> I'm not familiar with Mac OS application development, don't own a Mac, and have probably a year's worth of planned features for Final Term that I want to implement first. I have a day job and write Final Term in my free time only, so the project proceeds at an uneven pace. Overall, a Mac OS port is unlikely to happen in the foreseeable future, unless of course someone else wants to try.
> 
> Trust me, I know how frustrating this can be! I'm in the same position regularly, when I see stuff like the GitHub client, iTerm2, TextMate, Brackets etc. that is only available for Mac and not for Linux :(

## 2013-07-10 04:37: comment

on #108 Text wrap indicator ([on GitHub](https://github.com/p-e-w/finalterm/issues/108#issuecomment-20721248))

> Good idea!

## 2013-07-10 04:36: comment

on #88 Scrollbar remains when console window is cleared. ([on GitHub](https://github.com/p-e-w/finalterm/issues/88#issuecomment-20721231))

> The folding markers are an even more difficult issue I'm afraid. It is tempting to clear the markers when a line is cleared, but unfortunately this leads to the first command line not being recognized properly because bash writes the command prompt _twice_, clearing it once in the process...
> 
> Those are just some of the oddities I'm currently working on :)

## 2013-07-10 04:34: comment

on #107 Naming a file "1" causes colour escape sequence to show before "." and ".." when running `ls -al`. ([on GitHub](https://github.com/p-e-w/finalterm/issues/107#issuecomment-20721183))

> Thank you for posting this. This could help track down some hard-to-reproduce errors in escape sequence handling.

## 2013-07-10 04:33: comment

on #106 Metadata displayed by `ls -l` is given menus if text contains dir/filename ([on GitHub](https://github.com/p-e-w/finalterm/issues/106#issuecomment-20721145))

> This is a duplicate of https://github.com/p-e-w/finalterm/issues/99

## 2013-07-10 04:31: comment

on #100 Not possible to run shell as if it were a login shell ([on GitHub](https://github.com/p-e-w/finalterm/pull/100#issuecomment-20721110))

> Overall, looks very good! Thank you for your contribution!

## 2013-07-10 04:11: comment

on #72 Freezes when displaying scrolling data in Ruby Console ([on GitHub](https://github.com/p-e-w/finalterm/issues/72#issuecomment-20720664))

> Yup, definitely performance. Please hang on a few more weeks, it should get better soon.

## 2013-07-09 16:37: comment

on #96 Failed to initialize Clutter ([on GitHub](https://github.com/p-e-w/finalterm/issues/96#issuecomment-20687395))

> @excieve: Thank you for clearing this up. I'm glad it isn't Final Term that's causing such a fundamental issue :)

## 2013-07-09 16:31: comment

on #101 Nano ([on GitHub](https://github.com/p-e-w/finalterm/issues/101#issuecomment-20686988))

> > I'll probably code a little bit each Saturday.
> 
> Looking forward to it! :)

## 2013-07-09 16:29: comment

on #104 Some packages not working. (mocp & sl ) ([on GitHub](https://github.com/p-e-w/finalterm/issues/104#issuecomment-20686797))

> This is one of a wide variety of problems caused by currently limited support for xterm control sequences. It will be fixed as support is improved.

## 2013-07-09 16:27: comment

on #99 Odd directory parsing in `ls -la` with symlinks ([on GitHub](https://github.com/p-e-w/finalterm/issues/99#issuecomment-20686681))

> No, it's because the `ls` Termlet does dumb text replacement ATM, and "bin" _is_ contained in ".../bin32/...".

## 2013-07-09 04:26: comment

on #102  The name `x_expand' does not exist in the context of `Clutter.Text'? ([on GitHub](https://github.com/p-e-w/finalterm/issues/102#issuecomment-20652780))

> Duplicate of https://github.com/p-e-w/finalterm/issues/38

## 2013-07-09 04:24: comment

on #101 Nano ([on GitHub](https://github.com/p-e-w/finalterm/issues/101#issuecomment-20652742))

> This is one of a wide variety of problems caused by currently limited support for xterm control sequences. It will be fixed as support is improved. See also #98.
> 
> As for the "Do you want help developing" part: **Yes!** I appreciate all kinds of contributions, but code the most :) If you need pointers for where to start and what the architecture is like, just ask and I'll gladly give them.

## 2013-07-09 04:18: comment

on #38 Complile error ([on GitHub](https://github.com/p-e-w/finalterm/issues/38#issuecomment-20652600))

> o_o

## 2013-07-09 04:17: comment

on #100 Not possible to run shell as if it were a login shell ([on GitHub](https://github.com/p-e-w/finalterm/pull/100#issuecomment-20652566))

> Good idea, I'll consider it.

## 2013-07-09 04:15: comment

on #96 Failed to initialize Clutter ([on GitHub](https://github.com/p-e-w/finalterm/issues/96#issuecomment-20652525))

> Can you run other Clutter apps? "Ease" (presentation tool) for example?

## 2013-07-09 04:15: comment

on #99 Odd directory parsing in `ls -la` with symlinks ([on GitHub](https://github.com/p-e-w/finalterm/issues/99#issuecomment-20652511))

> This is the fault of https://github.com/p-e-w/finalterm/blob/master/data/Termlets/ls, which simply does full text search & replace for any file name in the current directory. I've been thinking about how to fix this for a while.

## 2013-07-09 04:12: comment

on #98 Cannot use Vim with ([on GitHub](https://github.com/p-e-w/finalterm/issues/98#issuecomment-20652439))

> See also https://github.com/p-e-w/finalterm/issues/46

## 2013-07-09 04:11: comment

on #98 Cannot use Vim with ([on GitHub](https://github.com/p-e-w/finalterm/issues/98#issuecomment-20652427))

> See also the message on top of http://finalterm.org

## 2013-07-09 04:11: comment

on #98 Cannot use Vim with ([on GitHub](https://github.com/p-e-w/finalterm/issues/98#issuecomment-20652423))

> This is one of a wide variety of problems caused by currently limited support for xterm control sequences. It will be fixed as support is improved.

## 2013-07-09 04:09: comment

on #97 Guakenitation ([on GitHub](https://github.com/p-e-w/finalterm/issues/97#issuecomment-20652387))

> I assume by that you mean Guake's dropdown feature. This exists already (try pressing F12) though some issues remain.

## 2013-07-08 19:27: comment

on #91 Freezes when issuing command ps axf ([on GitHub](https://github.com/p-e-w/finalterm/issues/91#issuecomment-20629779))

> @kseistrup: This likely means this is simply a performance issue. Final Term's performance is bad ATM and has gotten worse recently because of some terminal emulation changes. I'll revisit performance soon though.

## 2013-07-08 19:25: comment

on #95 Debugging script php ( echo ) no display output ( FinalTerm + ZSH ) ([on GitHub](https://github.com/p-e-w/finalterm/issues/95#issuecomment-20629681))

> Unfortunately, Final Term supports bash only at the moment :(
> 
> This is a duplicate of https://github.com/p-e-w/finalterm/issues/26

## 2013-07-08 19:24: comment

on #26 Support for Z shell ([on GitHub](https://github.com/p-e-w/finalterm/issues/26#issuecomment-20629629))

> @Alyxr: It does, to me at least :)
> 
> See https://github.com/p-e-w/finalterm/issues/44

## 2013-07-08 15:56: comment

on #71 Switching the "Dark look" switch shrinks the window ([on GitHub](https://github.com/p-e-w/finalterm/issues/71#issuecomment-20615543))

> **I am happy to say that I have fixed this bug on my machine. The fix is part of a larger restructuring though so it'll only get pushed later this week.**

## 2013-07-08 15:46: comment

on #94 Compilation problems ([on GitHub](https://github.com/p-e-w/finalterm/issues/94#issuecomment-20614820))

> According to https://developer.gnome.org/clutter/1.11/ClutterPropertyTransition.html#ClutterPropertyTransition.synopsis, ClutterPropertyTransition is available since Clutter 1.10. If you have that installed, you probably have outdated Vala bindings.

## 2013-07-08 15:42: comment

on #93 Doesn't work when compiled to a user directory... ([on GitHub](https://github.com/p-e-w/finalterm/issues/93#issuecomment-20614536))

> I'll add it in the next push (later this week, I'm currently away). Thanks for the input :)

## 2013-07-08 15:37: comment

on #93 Doesn't work when compiled to a user directory... ([on GitHub](https://github.com/p-e-w/finalterm/issues/93#issuecomment-20614202))

> @Lasall's instructions work for me.

## 2013-07-08 15:36: comment

on #91 Freezes when issuing command ps axf ([on GitHub](https://github.com/p-e-w/finalterm/issues/91#issuecomment-20614150))

> OS? Version?

## 2013-07-08 15:35: comment

on #92 Mac OS X port [$20] ([on GitHub](https://github.com/p-e-w/finalterm/issues/92#issuecomment-20614064))

> I don't have a Mac myself, but if you buy me one, I might consider it :)
> 
> Joking aside though: I haven't considered that possibility at all yet, mainly because Mac OS is the only platform that has a modern terminal emulator already (iTerm2), albeit without the "semantic" part. Final Term is highly unstable still; I'll consider ports to other platforms once the dust settles and an initial release has been made (probably later this year).
> 
> If you want to have a shot at it yourself, feel free though... ;)

## 2013-07-07 10:23: comment

on #83 Can't start finalterm ([on GitHub](https://github.com/p-e-w/finalterm/issues/83#issuecomment-20568711))

> Glad that the workaround worked for you, though.

## 2013-07-07 10:23: comment

on #83 Can't start finalterm ([on GitHub](https://github.com/p-e-w/finalterm/issues/83#issuecomment-20568705))

> I'm reopening this, because of course the actual issue is not fixed ;)

## 2013-07-07 09:41: comment

on #83 Can't start finalterm ([on GitHub](https://github.com/p-e-w/finalterm/issues/83#issuecomment-20568286))

> This might be a unicode issue. Can you post your prompt (bash's `PS1` variable)? Does your directory name contain non-ANSI characters?

## 2013-07-07 09:01: issue

#90 Ensure scroll distance is a multiple of character height ([on GitHub](https://github.com/p-e-w/finalterm/issues/90))

> It does not make sense to scroll partial lines.
> ## <bountysource-plugin>
> 
> Want to back this issue? **[Post a bounty on it!](https://www.bountysource.com/issues/1092577-ensure-scroll-distance-is-a-multiple-of-character-height?utm_campaign=plugin&utm_content=tracker%2F281825&utm_medium=issues&utm_source=github)** We accept bounties via [Bountysource](https://www.bountysource.com/?utm_campaign=plugin&utm_content=tracker%2F281825&utm_medium=issues&utm_source=github).
> </bountysource-plugin>

## 2013-07-07 07:21: issue

#89 Make scrollbar always visible ([on GitHub](https://github.com/p-e-w/finalterm/issues/89))

> This will make many things easier, especially proper terminal sizing. Unfortunately, it is anything but straightforwards since Mx does not provide a mechanism to show/hide the scrollbar programmatically.
> ## <bountysource-plugin>
> 
> Want to back this issue? **[Post a bounty on it!](https://www.bountysource.com/issues/1092588-make-scrollbar-always-visible?utm_campaign=plugin&utm_content=tracker%2F281825&utm_medium=issues&utm_source=github)** We accept bounties via [Bountysource](https://www.bountysource.com/?utm_campaign=plugin&utm_content=tracker%2F281825&utm_medium=issues&utm_source=github).
> </bountysource-plugin>

## 2013-07-06 16:34: comment

on #83 Can't start finalterm ([on GitHub](https://github.com/p-e-w/finalterm/issues/83#issuecomment-20556931))

> I can't even guess what is causing this unfortunately :(

## 2013-07-06 13:00: comment

on #51 Remaped ctrl key to capslock key doesn't work ([on GitHub](https://github.com/p-e-w/finalterm/issues/51#issuecomment-20554052))

> Ctrl+C and Ctrl+D now work as expected.

## 2013-07-06 12:49: comment

on #83 Can't start finalterm ([on GitHub](https://github.com/p-e-w/finalterm/issues/83#issuecomment-20553928))

> @TransposableBeuss: Anything new here? Did it work on Unity?

## 2013-07-06 12:47: comment

on #88 Scrollbar remains when console window is cleared. ([on GitHub](https://github.com/p-e-w/finalterm/issues/88#issuecomment-20553894))

> There is more to this than may meet the eye, as the xterm specification (http://invisible-island.net/xterm/ctlseqs/ctlseqs.html) does not provide for complete deleting of lines.
> 
> GNOME Terminal gets this right though. We can probably find a hack that makes it work as expected.

## 2013-07-06 12:43: comment

on #87 Dragging scrollbar in KDE causes window to move instead of scrollbar. ([on GitHub](https://github.com/p-e-w/finalterm/issues/87#issuecomment-20553845))

> The scrollbar is part of the ClutterEmbed though, not of an "unused" area in the window. The scrolling is handled by Mx and the event is not processed directly by Final Term.
> 
> This is a very important bug as I obviously want Final Term to work on KDE, but fixing it could get ugly. We'll probably have to intercept the drag event manually, then pipe it into the ScrollView, then return true (event handled) to stop it from propagating. Will investigate this again once we're a bit more stable.

## 2013-07-06 11:39: issue

#86 Move cursor without animation (i.e. instantly) when scrolling ([on GitHub](https://github.com/p-e-w/finalterm/issues/86))

> (empty)

## 2013-07-06 06:03: comment

on #85 Add MINIMAL_FLAGS option ([on GitHub](https://github.com/p-e-w/finalterm/pull/85#issuecomment-20549647))

> Builds without problems on both platforms, with and without the flag. Merged!

## 2013-07-05 15:43: comment

on #85 Add MINIMAL_FLAGS option ([on GitHub](https://github.com/p-e-w/finalterm/pull/85#issuecomment-20525301))

> @ferki: Sorry, not yet, I'm very low on time ATM unfortunately :(
> 
> I'll try to squeeze it in tomorrow. Will post here as soon as it's done.

## 2013-07-04 15:41: comment

on #7 Support output selection and copy & paste [$65] ([on GitHub](https://github.com/p-e-w/finalterm/issues/7#issuecomment-20483333))

> @sajithdilshan: That's why this bug is here.

## 2013-07-03 15:59: comment

on #13 Support multiple terminals in one window (tabs?) ([on GitHub](https://github.com/p-e-w/finalterm/issues/13#issuecomment-20425521))

> Tabs are coming :)
> 
> Though probably not too soon...

## 2013-06-29 08:24: comment

on #85 Add MINIMAL_FLAGS option ([on GitHub](https://github.com/p-e-w/finalterm/pull/85#issuecomment-20226417))

> I see.
> 
> I'll test this on the systems that I "officially" support at this time (i.e. Fedora and Ubuntu) and if everything still works, I'll merge.
> 
> Could you kindly rebase on top of current master?

## 2013-06-29 08:21: comment

on #85 Add MINIMAL_FLAGS option ([on GitHub](https://github.com/p-e-w/finalterm/pull/85#issuecomment-20226376))

> Hmm... doesn't this mean that if the system has, say, the `-Werror` flag set (which I admit would be strange) Final Term will not compile when before it did?

## 2013-06-29 08:14: comment

on #84 Segmentation fault on RTL files ([on GitHub](https://github.com/p-e-w/finalterm/issues/84#issuecomment-20226314))

> This might be fixed in https://github.com/p-e-w/finalterm/commit/0ca303c65c8bbe1f3f8541e81e71dc4f8b33b246, please check.

## 2013-06-29 08:13: comment

on #31 File with russian name ([on GitHub](https://github.com/p-e-w/finalterm/issues/31#issuecomment-20226308))

> Fixed in https://github.com/p-e-w/finalterm/commit/0ca303c65c8bbe1f3f8541e81e71dc4f8b33b246

## 2013-06-29 08:12: comment

on #47 [Runtime]: finalterm crashes if mouse moved on non English text ([on GitHub](https://github.com/p-e-w/finalterm/issues/47#issuecomment-20226299))

> Fixed in https://github.com/p-e-w/finalterm/commit/0ca303c65c8bbe1f3f8541e81e71dc4f8b33b246

## 2013-06-29 06:59: comment

on #47 [Runtime]: finalterm crashes if mouse moved on non English text ([on GitHub](https://github.com/p-e-w/finalterm/issues/47#issuecomment-20225646))

> The problem is that `Pango.Layout.xy_to_index` returns the **byte** index of the character at the position, but `get_text_element_from_index` expects a character index.

## 2013-06-29 04:29: comment

on #47 [Runtime]: finalterm crashes if mouse moved on non English text ([on GitHub](https://github.com/p-e-w/finalterm/issues/47#issuecomment-20224266))

> Yes! `mkdir русский` creates a directory that reproduces the bug for me always, irrespective of locale.
> 
> Hopefully, that means I'll be able to find the problem soon :)

## 2013-06-29 04:27: comment

on #77 Installation on Gentoo-Linux ([on GitHub](https://github.com/p-e-w/finalterm/issues/77#issuecomment-20224250))

> I haven't had the chance to test this yet as I'm working on a rather big conceptual change but once the dust settles I'll include it in the installation instructions.

## 2013-06-26 15:46: comment

on #83 Can't start finalterm ([on GitHub](https://github.com/p-e-w/finalterm/issues/83#issuecomment-20057627))

> Looks like an issue with your system. I have both built from source and installed from the PPA on 13.04 with zero problems.

## 2013-06-26 15:44: comment

on #47 [Runtime]: finalterm crashes if mouse moved on non English text ([on GitHub](https://github.com/p-e-w/finalterm/issues/47#issuecomment-20057423))

> @aglarendil: Can you give a concrete directory name that produces that bug? I'm not able to reproduce it reliably yet.

## 2013-06-26 15:43: comment

on #84 Segmentation fault on RTL files ([on GitHub](https://github.com/p-e-w/finalterm/issues/84#issuecomment-20057219))

> Probably a duplicate of https://github.com/p-e-w/finalterm/issues/47#issuecomment-20042953

## 2013-06-25 15:33: comment

on #82 arch linux mx-1.0 ([on GitHub](https://github.com/p-e-w/finalterm/issues/82#issuecomment-19984863))

> Maybe mx is installed in a path that pkgconfig can't find (such as `/usr/local/lib`)? In this case, add that path to the `PKG_CONFIG_PATH` environment variable.

## 2013-06-25 15:32: comment

on #83 Can't start finalterm ([on GitHub](https://github.com/p-e-w/finalterm/issues/83#issuecomment-19984770))

> Can't reproduce this. The schema definitely includes the key, see https://github.com/p-e-w/finalterm/blob/master/data/org.gnome.finalterm.gschema.xml.
> 
> Anyone have the same issue?

## 2013-06-23 18:54: comment

on #80 Merge Launchpad translations ([on GitHub](https://github.com/p-e-w/finalterm/issues/80#issuecomment-19879017))

> @versable: Thanks, this will make it easier indeed. I'm not too worried about translations yet since we're not really approaching a release at this time. Once that gets a bit closer and the strings stabilize I'll call for translations and incorporate them into the initial version.

## 2013-06-23 18:52: comment

on #41 Script in /usr/bin is gone ([on GitHub](https://github.com/p-e-w/finalterm/issues/41#issuecomment-19878989))

> @Richard-W's answer makes sense to me. I'm closing this one.

## 2013-06-22 10:58: comment

on #79 Initial Hungarian translation ([on GitHub](https://github.com/p-e-w/finalterm/pull/79#issuecomment-19854902))

> Merged!
> 
> I've added your name to the about box credits. Thank you very much for your contribution!
> 
> P.S.: Hungarian is a very interesting language indeed. I tried to match strings just by looking at them, but there appear to be no connections with any Romance or Germanic language I know... :)

## 2013-06-22 07:33: comment

on #78 No copy & paste options? ([on GitHub](https://github.com/p-e-w/finalterm/issues/78#issuecomment-19852724))

> Duplicate of https://github.com/p-e-w/finalterm/issues/7

## 2013-06-22 07:30: comment

on #76 Terminal does not wrap input line ([on GitHub](https://github.com/p-e-w/finalterm/issues/76#issuecomment-19852693))

> This is actually a bash issue, readline tries to wrap lines itself, conflicting with Final Term's built-in wrapping. I'm still evaluating how to best fix this.

## 2013-06-18 17:17: comment

on #75 Midnight Commander works very bad ([on GitHub](https://github.com/p-e-w/finalterm/issues/75#issuecomment-19626185))

> This is one of a long list of bugs that will be fixed over time as support for xterm control sequences improves.

## 2013-06-18 17:17: comment

on #74 Ncurses does not work ([on GitHub](https://github.com/p-e-w/finalterm/issues/74#issuecomment-19626148))

> This is one of a long list of bugs that will be fixed over time as support for xterm control sequences improves.

## 2013-06-18 17:16: comment

on #73 Copy-paste doesn't work? ([on GitHub](https://github.com/p-e-w/finalterm/issues/73#issuecomment-19626087))

> Duplicate of https://github.com/p-e-w/finalterm/issues/7. Thanks for reporting though :)

## 2013-06-18 05:01: comment

on #72 Freezes when displaying scrolling data in Ruby Console ([on GitHub](https://github.com/p-e-w/finalterm/issues/72#issuecomment-19591038))

> This is likely simply a performance issue. Since https://github.com/p-e-w/finalterm/commit/127df52cfe86a3784e62819a85c7c2281a96be33, performance is at an all-time low, but will soon be optimized again, (hopefully) fixing this problem.

## 2013-06-17 18:03: comment

on #71 Switching the "Dark look" switch shrinks the window ([on GitHub](https://github.com/p-e-w/finalterm/issues/71#issuecomment-19562845))

> I've seen this bug once, but have not been able to reproduce it since. Do you know a reliable way to reproduce?

## 2013-06-17 15:27: comment

on #70 Progress bar should also work with mplayer ([on GitHub](https://github.com/p-e-w/finalterm/issues/70#issuecomment-19552547))

> Good idea. What is required here is a Termlet for mplayer.
> 
> If you'd like to have a go at making it yourself: https://github.com/p-e-w/finalterm/blob/master/data/Termlets/wget is what makes the progress bar in wget work.

## 2013-06-17 15:25: comment

on #69 If a download with wget gets cancelled with CTRL+C the progress bar won't disappear ([on GitHub](https://github.com/p-e-w/finalterm/issues/69#issuecomment-19552458))

> Good catch!

## 2013-06-17 15:25: comment

on #55 Crash on keyboard input ([on GitHub](https://github.com/p-e-w/finalterm/issues/55#issuecomment-19552431))

> Thank you for the report. I'll look into it.

## 2013-06-17 15:24: comment

on #68 Support the F-Keys. ([on GitHub](https://github.com/p-e-w/finalterm/issues/68#issuecomment-19552365))

> This is related to https://github.com/p-e-w/finalterm/pull/62, and as explained there is not as straightforward as it may seem :)

## 2013-06-16 15:13: issue

#67 Use ERR trap to distinguish between command success and failure for notifications ([on GitHub](https://github.com/p-e-w/finalterm/issues/67))

> See http://tldp.org/LDP/Bash-Beginners-Guide/html/sect_12_02.html.

## 2013-06-16 14:55: issue

#66 Use Glyph Lefkowitz's preexec/precommand bash script to detect start / end of prompt rather than Final Term's home-cooked solution ([on GitHub](https://github.com/p-e-w/finalterm/issues/66))

> http://glyf.livejournal.com/63106.html, see also http://superuser.com/questions/175799/does-bash-have-a-hook-that-is-run-before-executing-a-command and http://superuser.com/questions/167283/is-there-a-way-to-preprocess-input-to-bash?lq=1.

## 2013-06-16 06:04: comment

on #65 set size in guake mode ([on GitHub](https://github.com/p-e-w/finalterm/issues/65#issuecomment-19508396))

> Good idea!

## 2013-06-15 09:24: comment

on #48 ([on GitHub](https://github.com/p-e-w/finalterm/pull/48#issuecomment-19493731))

> PPA added to installation instructions: https://github.com/p-e-w/finalterm/commit/4793545a8e8e0b8d407ff2785cb74d1fd23d8853

## 2013-06-10 17:56: comment

on #48 ([on GitHub](https://github.com/p-e-w/finalterm/pull/48#issuecomment-19215423))

> For the credits: The branch http://bazaar.launchpad.net/~versable/finalterm/deb-packaging/files/head:/debian/ looks like @fuzzgun's original pull request (with the exception of the manpage stuff). Is it OK for you both if I give you shared credit for the creation of the PPA?

## 2013-06-10 17:50: comment

on #48 ([on GitHub](https://github.com/p-e-w/finalterm/pull/48#issuecomment-19215169))

> (On a brand new Raring system ...)
> 
> ```
> sudo add-apt-repository ppa:versable/finalterm-daily
> sudo apt-get update
> sudo apt-get install finalterm
> finalterm
> ```
> 
> Done!
> 
> **This is awesome :)))))))) Thank you!**
> 
> I'm a bit short on time ATM, but I'll wrap this up as soon as I can, add this to the installation instructions and blog about it. This PPA makes Ubuntu by far the easiest platform to install Final Term on.

## 2013-06-09 08:51: issue

#63 Do not store empty command in .ftcompletion file ([on GitHub](https://github.com/p-e-w/finalterm/issues/63))

> This currently happens.

## 2013-06-09 08:25: comment

on #62 Added keybindings for Home and End keys. ([on GitHub](https://github.com/p-e-w/finalterm/pull/62#issuecomment-19162579))

> Thank you for your contribution. I am hesitant to add more keybindings though because there is a fundamental issue:
> 
> The xterm specification has multiple "keyboard modes" set using the DECSET control sequence (see http://invisible-island.net/xterm/ctlseqs/ctlseqs.html). The control sequence to be sent actually does not only depend on the key pressed but on the terminal's internal mode as well.
> 
> For example, while it is true that pressing `Home` should send `\\033[1~` as in your commit "normally" (i.e. when application cursor mode is on), it should send `\\033[H` when cursor mode is off. I need to implement a mechanism that will allow us to specify which control sequence to send in which situation. This could be as simple as creating a new command ("SEND_CONTROL_SEQUENCE") with multiple parameters, one for each mode. Any input on how to achieve this is welcome.

## 2013-06-09 06:49: comment

on #48 ([on GitHub](https://github.com/p-e-w/finalterm/pull/48#issuecomment-19161782))

> Categories updated: https://github.com/p-e-w/finalterm/commit/911944bdf458bba5dc1583882d823892dcd94b0f

## 2013-06-09 06:34: comment

on #48 ([on GitHub](https://github.com/p-e-w/finalterm/pull/48#issuecomment-19161667))

> @versable: That sounds great. I'd really appreciate if a PPA was available but at the moment I am lacking the time to maintain it myself. So go right ahead! :)
> 
> Maybe you can still find something useful in fuzzgun's work, though. It went through a lot of iterations; unfortunately, I haven't heard from him in a while now.

## 2013-06-09 06:27: comment

on #36 Bug "Segmentation fault (Memory Dump)" ([on GitHub](https://github.com/p-e-w/finalterm/issues/36#issuecomment-19161612))

> Any more details? I can't reproduce this on any of my machines.

## 2013-06-04 20:04: comment

on #61 Localization support for .desktop and .gschema.xml files ([on GitHub](https://github.com/p-e-w/finalterm/pull/61#issuecomment-18935246))

> Pushed to master.
> 
> Thank you for another valuable contribution :)

## 2013-06-04 18:19: comment

on #61 Localization support for .desktop and .gschema.xml files ([on GitHub](https://github.com/p-e-w/finalterm/pull/61#issuecomment-18928648))

> I see that now; indeed, when I change the system language in my Ubuntu VM, translations _do_ work for the gschema file also. Apologies for not trying it like that :)

## 2013-06-03 15:52: comment

on #61 Localization support for .desktop and .gschema.xml files ([on GitHub](https://github.com/p-e-w/finalterm/pull/61#issuecomment-18850878))

> It appears that localization of `.gschema.xml` doesn't actually work.
> 
> I translated some gschema and desktop file strings to German, changed `LANG` to `de_DE.utf8` and did a clean build and install.
> 
> The desktop file gets translated alright (through GKeyFile), but the gschema file does not.

## 2013-06-02 15:31: comment

on #61 Localization support for .desktop and .gschema.xml files ([on GitHub](https://github.com/p-e-w/finalterm/pull/61#issuecomment-18808000))

> `make` runs without errors now, everything seems to be fine. `make translations` produces weird results trying to merge the new strings into `de.po`; basically, it prefills "translations" for the new strings that don't make sense at all. But I suppose that can be corrected manually.
> 
> Could intltool also be used to make the `.ftmenu` files translatable?

## 2013-06-01 16:07: comment

on #35 Make standard terminal shortcuts work ([on GitHub](https://github.com/p-e-w/finalterm/issues/35#issuecomment-18791741))

> @HexNutRacing: While I appreciate your willingness to become a _very_ early adopter of Final Term, I do advise you to be careful. Most complex terminal applications will still not work reliably, and some crashes have been reported.
> 
> That being said, good luck! :)

## 2013-06-01 15:28: comment

on #61 Localization support for .desktop and .gschema.xml files ([on GitHub](https://github.com/p-e-w/finalterm/pull/61#issuecomment-18791114))

> I did, and it produced
> 
> `can't open /home/pew/Programming/Final: No such file or directory at /usr/bin/intltool-merge line 317.`
> 
> The directory's name is "Final Term". Looks like somewhere, it is not being quoted properly and broken on the space.

## 2013-06-01 06:42: comment

on #61 Localization support for .desktop and .gschema.xml files ([on GitHub](https://github.com/p-e-w/finalterm/pull/61#issuecomment-18784623))

> Merging this into current master and running a clean build (after a fresh `cmake`) fails for me on Fedora:
> 
> ```
> > make
> ...
> [ 80%] Building C object CMakeFiles/finalterm.dir/build/src/Config.c.o
> Linking C executable finalterm
> [ 80%] Built target finalterm
> Scanning dependencies of target translations
> [ 84%] Generating ../data/finalterm.desktop.in
> [ 88%] Generating ../data/finalterm.desktop
> Died at /usr/bin/intltool-merge line 317.
> make[2]: *** [data/finalterm.desktop] Error 2
> make[1]: *** [po/CMakeFiles/translations.dir/all] Error 2
> make: *** [all] Error 2
> ```
> 
> I have intltool 0.50.2, as detected by cmake.
> 
> Thank you for the update! :)

## 2013-05-30 15:16: comment

on #60 ssh + vi = render bug ([on GitHub](https://github.com/p-e-w/finalterm/issues/60#issuecomment-18686996))

> Hello,
> 
> `vi`/`vim` is not supported yet at all, and this fact is explicitly mentioned on http://finalterm.org.

## 2013-05-30 10:18: comment

on #35 Make standard terminal shortcuts work ([on GitHub](https://github.com/p-e-w/finalterm/issues/35#issuecomment-18672114))

> Fixed in https://github.com/p-e-w/finalterm/commit/630d72dc87877f09bc4c0afc4466720f3b06cda6 along the lines of **Option C**.

## 2013-05-30 07:15: comment

on #10 Support characters entered using compose keys ([on GitHub](https://github.com/p-e-w/finalterm/issues/10#issuecomment-18665109))

> Maybe this is actually the same issue as #35.

## 2013-05-29 21:45: comment

on #35 Make standard terminal shortcuts work ([on GitHub](https://github.com/p-e-w/finalterm/issues/35#issuecomment-18648395))

> @Almehdi: Yes, I've seen this feature in GNOME Terminal and found it pretty thoughtful. However, it is one thing to handle this single common exception in a user-friendly way, and quite another to make manual mapping the default. I am inclined to believe that remapping maybe isn't as valuable as it may seem.

## 2013-05-29 18:54: comment

on #35 Make standard terminal shortcuts work ([on GitHub](https://github.com/p-e-w/finalterm/issues/35#issuecomment-18638144))

> Come to think of it, there is actually also
> 
> ## Option C
> 
> Perform composition by default, but make it overridable using key bindings.

## 2013-05-29 18:20: comment

on #35 Make standard terminal shortcuts work ([on GitHub](https://github.com/p-e-w/finalterm/issues/35#issuecomment-18635910))

> # An important decision has to be made here, I welcome your input!
> 
> There are two options:
> 
> ## Option A
> 
> Final Term will perform compound character translation just like most other terminals (see above). That way, `Ctrl+C` will always raise SIGINT because shortcuts are effectively interpreted by the input method and the shell (unless the input method is configured not to translate `Ctrl+C` to ETX, or the shell is configured not to raise SIGINT on receiving ETX).
> 
> ## Option B
> 
> Final Term will NOT perform automatic translation. Instead, `Ctrl+C` will be mapped to send `\x03` using standard Final Term key bindings. This will be more cumbersome (and potentially have side effects that I cannot foresee at this moment), but will give the user the option to **remap** standard terminal key bindings (e.g. freeing up `Ctrl+C` for copying text).
> 
> **Is remapping worth the hassle? What issues could option B bring?** Please let me know your thoughts on this.

## 2013-05-29 18:14: comment

on #35 Make standard terminal shortcuts work ([on GitHub](https://github.com/p-e-w/finalterm/issues/35#issuecomment-18635559))

> **I can happily announce that I've just discovered how to make (probably all of) these shortcuts work. Here is the recipe for posterity (or all those that are searching for it like I was):**
> 1. The entire keypress (i.e. `Ctrl+C` etc.) has to be translated to a compound character (e.g. using [xmblookupstring](http://linux.die.net/man/3/xmblookupstring)), which for `Ctrl+C` turns out to be `\x03` (ETX). See also http://en.wikipedia.org/wiki/End-of-text_character.
> 2. This character is then sent to the shell, which does the rest, like sending SIGINT to the executing program.
> 
> _This will therefore be fixed in Final Term soon, I'll announce it on the development blog (http://blog.finalterm.org) when it's ready._ Hang on just a little longer :)

## 2013-05-29 15:28: comment

on #59  package 'mx-1.0' not found ([on GitHub](https://github.com/p-e-w/finalterm/issues/59#issuecomment-18624398))

> @otyugh: That's wonderful to hear. I'm closing this bug, then :)

## 2013-05-29 15:26: comment

on #35 Make standard terminal shortcuts work ([on GitHub](https://github.com/p-e-w/finalterm/issues/35#issuecomment-18624282))

> @nerzhul: That's true (actually, I believe it's SIGINT), but the exact mechanism eludes me. I don't see other terminal emulators registering the Ctrl+C shortcut and then sending SIGINT when it is captured. The same applies to Ctrl+D etc.
> 
> There even seem to be some differences between terminal emulators. In GNOME Terminal, when pressing Ctrl+D, you can see for a split second that "exit" actually gets typed and then executed. That is not true in xterm AFAICS.

## 2013-05-28 17:06: comment

on #48 ([on GitHub](https://github.com/p-e-w/finalterm/pull/48#issuecomment-18564852))

> Just tested your master branch on Ubuntu and it compiled the package with no problems. Installation from the .deb also worked. Wonderful :)
> 
> Will examine this in more detail later and then merge (please get rid of the binary manpage archive first though; the archive should be generated on build). I hope it's alright for you if I squash the ~20 commits into one.
> 
> Also, could you kindly rebase on top of the current master?

## 2013-05-28 15:51: comment

on #59  package 'mx-1.0' not found ([on GitHub](https://github.com/p-e-w/finalterm/issues/59#issuecomment-18559797))

> Distro? Version?

## 2013-05-28 15:49: comment

on #58 gtk+ 2 ([on GitHub](https://github.com/p-e-w/finalterm/issues/58#issuecomment-18559677))

> Sorry, this is not on my roadmap at the moment. If – after Final Term has stabilized! – you chose to backport the program (with lots of conditional compilation features, probably), I would consider merging, though.

## 2013-05-27 15:26: comment

on #35 Make standard terminal shortcuts work ([on GitHub](https://github.com/p-e-w/finalterm/issues/35#issuecomment-18503730))

> I know :)
> 
> Any information on what kind of characters bash expects to receive when these shortcuts are pressed is greatly appreciated!

## 2013-05-27 15:25: comment

on #2 Make autocompletion case insensitive ([on GitHub](https://github.com/p-e-w/finalterm/issues/2#issuecomment-18503701))

> Good idea :)

## 2013-05-26 10:42: comment

on #54 Localization support ([on GitHub](https://github.com/p-e-w/finalterm/pull/54#issuecomment-18461212))

> @Lasall: This is now merged into master. I have added your name to the about box credits. Thank you for your contribution!
> 
> I made some minor changes:
> - Removed "Final Term" from the list of translatable strings (for the same reason author names are not translatable either, this just didn't feel right to me).
> - Moved the mnemonic prefix back into the translatable part of the strings. Otherwise, mnemonics could potentially collide; this also appears to be the GNOME standard.
> - Translated everything to German.

## 2013-05-26 10:38: comment

on #6 Internationalization ([on GitHub](https://github.com/p-e-w/finalterm/issues/6#issuecomment-18461175))

> Fixed in https://github.com/p-e-w/finalterm/commit/c6e26c446f9031a433372101d2b5eea2b28e2cd5.

## 2013-05-25 19:00: comment

on #54 Localization support ([on GitHub](https://github.com/p-e-w/finalterm/pull/54#issuecomment-18452239))

> Thanks, that would be nice. I didn't know GSettings could be localized too.

## 2013-05-25 17:20: review comment

on #48 , file debian.sh ([on GitHub](https://github.com/p-e-w/finalterm/pull/48#discussion_r4392877))

> I'm not using any tags ATM because I'm not actually versioning yet. I consider Final Term to be in an unstable, pre-alpha state where everything can change at any time and I do not want to worry about [semantic implications](http://semver.org/) of version numbers at the moment.
> 
> Once basic, everyday functionality is ready, versioning will start and I'll switch from a "push at will" model to an actual release cycle.
> 
> At that point, pulling the version from tags would indeed be very cool :)

## 2013-05-25 17:08: comment

on #54 Localization support ([on GitHub](https://github.com/p-e-w/finalterm/pull/54#issuecomment-18450498))

> Seems to work :)
> 
> I'll translate the program into German myself now and use that as an exercise to see whether something is missing (or too much).

## 2013-05-25 16:52: comment

on #54 Localization support ([on GitHub](https://github.com/p-e-w/finalterm/pull/54#issuecomment-18450232))

> OK, everything merges and compiles like a charm now (although there is still no .po file; what did you change?).
> 
> I'll test this now and if it works, expect to see it in master tomorrow! :)

## 2013-05-25 16:35: comment

on #48 ([on GitHub](https://github.com/p-e-w/finalterm/pull/48#issuecomment-18449965))

> Also, `debian.sh` should rename the parent directory to what it requires it to be, because cloning from GitHub always produces a directory named "finalterm" only (and putting everything in a wrapper directory just to satisfy the Debian convention is ugly).

## 2013-05-25 16:33: comment

on #48 ([on GitHub](https://github.com/p-e-w/finalterm/pull/48#issuecomment-18449940))

> My mistake :)
> 
> This got me quite a bit further, the compilation works now but at the end of all there is another error:
> 
> ```
> gzip: man/finalterm.1.gz: No such file or directory
> gzip: man/finalterm.1.gz: No such file or directory
> dh_installman: zcat man\/finalterm\.1\.gz > debian\/finalterm\/usr\/share\/man\/man1\/finalterm\.1 returned exit code 1
> make: *** [binary] Error 2
> dpkg-buildpackage: error: debian/rules binary gave error exit status 2
> ```
> 
> Looks like it is expecting a manpage and doesn't find one which is fine (because there isn't one ATM), but it prevents a package from being generated.

## 2013-05-25 15:40: comment

on #48 ([on GitHub](https://github.com/p-e-w/finalterm/pull/48#issuecomment-18449069))

> I would really like the parent directory **not** to _have_ to be called "finalterm_x.xx" as mandated by https://github.com/fuzzgun/finalterm/blob/c625030882e7a63cb8ec471198953be19e6b3de7/debian.sh. Any directory name should work without requiring configuration changes.

## 2013-05-25 15:37: comment

on #48 ([on GitHub](https://github.com/p-e-w/finalterm/pull/48#issuecomment-18449027))

> @fuzzgun: Sorry for the delay; I'm still getting errors:
> 1. 16x16 icon is missing from `include-binaries`. That error disappears when I add it.
> 2. `tar: ../finalterm-0.10: Cannot stat: No such file or directory`
> 3. `dpkg-source: error: Aborting due to unexpected upstream changes, see /tmp/finalterm_0.10.1.diff.hPN_YP`

## 2013-05-25 14:14: comment

on #54 Localization support ([on GitHub](https://github.com/p-e-w/finalterm/pull/54#issuecomment-18447793))

> @Lasall:
> 
> I tried this today, merged from your branch but on invoking cmake (as per the instructions in Final Term's `README.md` got:
> 
> ```
> -- checking for a minimum Vala version of 0.16.0
> --   found Vala, version 0.18.1
> -- Found Gettext: /usr/bin/xgettext (found version "0.18.1") 
> /usr/bin/xgettext --language;C -o /home/pew/Programming/Final Term/GitHub/finalterm/build/po/_ftmenu.pot ../data/TextMenus/*.ftmenu
> CMake Error at cmake/Gettext.cmake:432 (list):
>   list sub-command REMOVE_DUPLICATES requires list to be present.
> Call Stack (most recent call first):
>   po/CMakeLists.txt:14 (gettext_create_translations)
> ```
> 
> This is the last road block preventing your changes from being merged into master. Any ideas?
> 
> (There are quite a few Google hits for that error, but there appears to be no general pattern to the solutions.)

## 2013-05-24 15:31: comment

on #32 undefined reference to `clutter_actor_set_x_expand' ([on GitHub](https://github.com/p-e-w/finalterm/issues/32#issuecomment-18412006))

> You might be missing the Vala bindings for Clutter 1.12, even though Clutter itself is installed.

## 2013-05-23 18:43: comment

on #54 Localization support ([on GitHub](https://github.com/p-e-w/finalterm/pull/54#issuecomment-18363478))

> @Lasall: Well, no objections then! I'm also really keen on seeing the absolute paths gone, those are ugly ;)

## 2013-05-23 16:14: comment

on #57 confirmation when close window with active processus ([on GitHub](https://github.com/p-e-w/finalterm/issues/57#issuecomment-18354002))

> Good idea. Will look into it!

## 2013-05-23 16:13: comment

on #54 Localization support ([on GitHub](https://github.com/p-e-w/finalterm/pull/54#issuecomment-18353935))

> ```
> Btw.: There are absolute paths in the pot file. To avoid some work I'd like to use my own Gettext.cmake (and perhaps change the target names (pot_file -> pot; translations -> i18n)). Are there any concerns about this?
> ```
> 
> I don't know CMake well enough to be able to judge this; @tomb95: What do you think?

## 2013-05-22 15:15: comment

on #54 Localization support ([on GitHub](https://github.com/p-e-w/finalterm/pull/54#issuecomment-18285437))

> Interesting idea. I assume this still gets extracted to the pot file then? If yes that'll be the way to go most likely.
> 
> I'll revisit this on the weekend hopefully.

## 2013-05-22 15:13: comment

on #26 Support for Z shell ([on GitHub](https://github.com/p-e-w/finalterm/issues/26#issuecomment-18285322))

> Please be patient, folks :)
> 
> I'll revisit zsh once Final Term works properly with bash.

## 2013-05-22 15:12: comment

on #49 [Runtime]: segmentation fault if mouse moved on part of the wrapped line ([on GitHub](https://github.com/p-e-w/finalterm/issues/49#issuecomment-18285267))

> I have tested on Fedora 18 and Ubuntu 13.04 (installed by following instructions as on GitHub).

## 2013-05-21 17:41: comment

on #48 ([on GitHub](https://github.com/p-e-w/finalterm/pull/48#issuecomment-18224533))

> Can you fix it? Did it work on your system?

## 2013-05-21 16:56: comment

on #53 Install application icon. ([on GitHub](https://github.com/p-e-w/finalterm/pull/53#issuecomment-18221866))

> Thanks, this makes sense.

## 2013-05-21 16:54: comment

on #48 ([on GitHub](https://github.com/p-e-w/finalterm/pull/48#issuecomment-18221782))

> I've set up an Ubuntu box now and tried running debian.sh, but I get multiple errors:
> 
> ```
> dpkg-source: error: add data/Themes/default/button.png in debian/source/include-binaries if you want to store the modified binary in the debian tarball
> ...
> dpkg-source: error: unrepresentable changes to source
> ```

## 2013-05-21 16:46: comment

on #53 Install application icon. ([on GitHub](https://github.com/p-e-w/finalterm/pull/53#issuecomment-18221300))

> OK... so what do we do here?

## 2013-05-21 16:18: comment

on #54 Localization support ([on GitHub](https://github.com/p-e-w/finalterm/pull/54#issuecomment-18219523))

> 'Perhaps you can separate identifier and the actual displayed string as "label" e.g..'
> 
> That would work, but makes creating text menus more cumbersome, which I am not really willing to do just for the sake of localization. Is there any other way?

## 2013-05-21 15:42: comment

on #54 Localization support ([on GitHub](https://github.com/p-e-w/finalterm/pull/54#issuecomment-18217544))

> I wonder, how will we handle localization of text menus, e.g. https://github.com/p-e-w/finalterm/blob/master/data/TextMenus/filename.ftmenu?

## 2013-05-21 15:37: comment

on #53 Install application icon. ([on GitHub](https://github.com/p-e-w/finalterm/pull/53#issuecomment-18217197))

> The icon is already installed and works, at least on Fedora, Ubuntu and Arch. I've never heard of the pixmaps dir before now; can anyone shed more light on this? Is it really deprecated? Because it seems to be listed in http://standards.freedesktop.org/icon-theme-spec/icon-theme-spec-latest.html.

## 2013-05-21 15:34: comment

on #56 Some version numbers are treated like IP adresses. ([on GitHub](https://github.com/p-e-w/finalterm/issues/56#issuecomment-18216967))

> Well, those are IP addresses also :) I'm afraid Final Term cannot distinguish between the two (even a human can't, without context). I'm therefore going to close this as WONTFIX.

## 2013-05-21 15:31: comment

on #43 Segmentation Fault when using history recall ([on GitHub](https://github.com/p-e-w/finalterm/issues/43#issuecomment-18216753))

> BTW I strongly advise against running Final Term as sudo. It's simply not stable enough for that.

## 2013-05-21 15:30: comment

on #43 Segmentation Fault when using history recall ([on GitHub](https://github.com/p-e-w/finalterm/issues/43#issuecomment-18216715))

> `I always have to launch final term from the bash shell using the sudo command otherwise final term doesn't work at all.`
> 
> That's the first time I hear of this. Which distro are you on? How did you install?

## 2013-05-21 15:29: comment

on #49 [Runtime]: segmentation fault if mouse moved on part of the wrapped line ([on GitHub](https://github.com/p-e-w/finalterm/issues/49#issuecomment-18216641))

> I really want to fix these bugs, but I cannot reproduce any of them :(

## 2013-05-20 20:48: comment

on #48 ([on GitHub](https://github.com/p-e-w/finalterm/pull/48#issuecomment-18172366))

> I don't have a LP account yet but of course I can create one. This week I intend to spend my Final Term dev time exclusively on infrastructure and stabilizing, but afterwards I'm going to look into the PPA thing. If you already know how to make a daily build PPA linked to GitHub and feel like doing it yourself, I won't stop you, though... :)

## 2013-05-20 20:43: comment

on #48 ([on GitHub](https://github.com/p-e-w/finalterm/pull/48#issuecomment-18172109))

> @fuzzgun: You are absolutely right, we're still in the early stages here. I estimate it will take at least another 3 months until usable functionality and stability is reached.

## 2013-05-20 20:42: comment

on #48 ([on GitHub](https://github.com/p-e-w/finalterm/pull/48#issuecomment-18171939))

> Where are such unstable development .deb files best hosted?

## 2013-05-20 20:41: comment

on #47 [Runtime]: finalterm crashes if mouse moved on non English text ([on GitHub](https://github.com/p-e-w/finalterm/issues/47#issuecomment-18171728))

> Thank you. I'll look into it.

## 2013-05-20 20:40: comment

on #48 ([on GitHub](https://github.com/p-e-w/finalterm/pull/48#issuecomment-18171694))

> BTW libunity is an _optional_ dependency for Final Term. Maybe it could be made into an optional dependency for the build script also.

## 2013-05-20 20:38: comment

on #48 ([on GitHub](https://github.com/p-e-w/finalterm/pull/48#issuecomment-18171581))

> I see. Maybe a PPA for Ubuntu would also make sense, I hear that Launchpad supports automatic daily builds from GitHub...

## 2013-05-20 20:24: comment

on #48 ([on GitHub](https://github.com/p-e-w/finalterm/pull/48#issuecomment-18170299))

> @fuzzgun: Thank you very much for your contribution. Being a complete stranger to packaging, I'll probably need some time to try this out myself, but I definitely intend to merge if there are no grave issues.
> 
> Will this generate a .deb that is compatible with Ubuntu also? Are you a Debian/Ubuntu maintainer with upload access?

## 2013-05-20 20:12: comment

on #49 [Runtime]: segmentation fault if mouse moved on part of the wrapped line ([on GitHub](https://github.com/p-e-w/finalterm/issues/49#issuecomment-18169605))

> OK, thanks for clarifying. Will look into it.

## 2013-05-20 20:10: comment

on #52 [Runtime]: incorrect line wrapping ([on GitHub](https://github.com/p-e-w/finalterm/issues/52#issuecomment-18169510))

> Thank you for the report. This bug is actually caused by bash trying to be too smart and taking over line wrapping when Final Term can already do that itself. I'm still evaluating how to best fix this.

## 2013-05-20 20:03: comment

on #51 Remaped ctrl key to capslock key doesn't work ([on GitHub](https://github.com/p-e-w/finalterm/issues/51#issuecomment-18169128))

> I'm working on making standard shortcuts work in Final Term. Hold on a few weeks longer, it'll happen :)

## 2013-05-20 20:02: comment

on #49 [Runtime]: segmentation fault if mouse moved on part of the wrapped line ([on GitHub](https://github.com/p-e-w/finalterm/issues/49#issuecomment-18169075))

> Is the file name non-english here also or is it literally "veryveryveryveryveryveryveryveryveryveryvery_long_filename"?

## 2013-05-20 20:01: comment

on #47 [Runtime]: finalterm crashes if mouse moved on non English text ([on GitHub](https://github.com/p-e-w/finalterm/issues/47#issuecomment-18169018))

> Closing because of duplicate. Thank you for the report, though. If you can shed any more light on this (e.g. the exact file name) I would be glad to hear it.

## 2013-05-20 20:00: comment

on #50 Add a way to customize font appearance ([on GitHub](https://github.com/p-e-w/finalterm/issues/50#issuecomment-18168931))

> This ability already exists, through themes. Just open the .fttheme file and you'll see.
> 
> Fonts will probably be moved to general settings soon, though.

## 2013-05-20 17:59: comment

on #40 Settings ui ([on GitHub](https://github.com/p-e-w/finalterm/pull/40#issuecomment-18162267))

> I'm glad :)

## 2013-05-20 17:24: comment

on #40 Settings ui ([on GitHub](https://github.com/p-e-w/finalterm/pull/40#issuecomment-18160145))

> I just installed Final Term from scratch on a brand new Ubuntu 13.04 system and everything worked; could it be Pantheon somehow?!?

## 2013-05-20 16:41: comment

on #40 Settings ui ([on GitHub](https://github.com/p-e-w/finalterm/pull/40#issuecomment-18157784))

> Hmm... works for me, both on Fedora and Ubuntu.
> 
> Looks like Final Term does not properly receive FTCS_PROMPT_START and FTCS_COMMAND_START. I wonder if it could be a bash problem. Are you on elementary?

## 2013-05-20 13:56: comment

on #40 Settings ui ([on GitHub](https://github.com/p-e-w/finalterm/pull/40#issuecomment-18148437))

> This is now merged, I actually learned how to rebase and squashed it down into https://github.com/p-e-w/finalterm/commit/53c95a19dffb7401ac803a6e2ee5c97234433fc4. I guess that's how I'll be doing merges in the future, it looks much cleaner in the history.
> 
> I also pushed https://github.com/p-e-w/finalterm/commit/127df52cfe86a3784e62819a85c7c2281a96be33, a refactoring of the settings concept, removing ColorSchemable and Themable and making everything synchronized with a global Settings singleton. Everything works, although it is currently a bit slower than before (because just about everything reacts to every single settings change), but that could easily be optimized by taking `key` into account.
> 
> I'd appreciate if you could take a quick look at that commit, since it's a rather large change and I might have overlooked something.

## 2013-05-20 11:25: comment

on #13 Support multiple terminals in one window (tabs?) ([on GitHub](https://github.com/p-e-w/finalterm/issues/13#issuecomment-18142798))

> Split terminals are definitely also under consideration.

## 2013-05-20 11:25: comment

on #46 Doesn't work with Emacs ([on GitHub](https://github.com/p-e-w/finalterm/issues/46#issuecomment-18142783))

> This is one of a wide variety of problems caused by currently limited support for xterm control sequences. It will be fixed as support is improved.

## 2013-05-20 08:52: comment

on #45 Only works with Bash ([on GitHub](https://github.com/p-e-w/finalterm/issues/45#issuecomment-18137759))

> This is a duplicate of https://github.com/p-e-w/finalterm/issues/44.
> 
> I love fish as much as you do, though :)

## 2013-05-19 22:14: comment

on #44 Consider fishshell ([on GitHub](https://github.com/p-e-w/finalterm/issues/44#issuecomment-18125732))

> Actually, fish is what I use myself ;) However, fish already has some of the benefits that Final Term is going to bring to other shells built in. As such, bash is going to remain default, while other shells, including fish, might be supported at some point in the future.

## 2013-05-19 20:50: comment

on #41 Script in /usr/bin is gone ([on GitHub](https://github.com/p-e-w/finalterm/issues/41#issuecomment-18124516))

> I have no qualms about putting a symlink into /usr/bin as well. Will take care of it soon (have to untangle some other things first).

## 2013-05-19 20:45: comment

on #43 Segmentation Fault when using history recall ([on GitHub](https://github.com/p-e-w/finalterm/issues/43#issuecomment-18124444))

> The clear issue is a duplicate (https://github.com/p-e-w/finalterm/issues/18). About the other issue: How can I reproduce?

## 2013-05-19 14:31: comment

on #40 Settings ui ([on GitHub](https://github.com/p-e-w/finalterm/pull/40#issuecomment-18118506))

> No, nothing left for you to do (here).
> 
> Granite thing is nice, I'll use that pattern.

## 2013-05-19 12:26: comment

on #40 Settings ui ([on GitHub](https://github.com/p-e-w/finalterm/pull/40#issuecomment-18116833))

> On second thought, don't make the libgranite-style change now. I'll probably need to touch everything again for the refactoring anyway.

## 2013-05-19 12:16: comment

on #40 Settings ui ([on GitHub](https://github.com/p-e-w/finalterm/pull/40#issuecomment-18116738))

> I also feel like I should move the fonts out of Theme and into the settings as well. These should be possible to change without needing to edit the theme.

## 2013-05-19 12:15: comment

on #40 Settings ui ([on GitHub](https://github.com/p-e-w/finalterm/pull/40#issuecomment-18116706))

> OK. I'll move everything into Settings. I guess we also don't need to separate "set_color_scheme" and "set_theme" either then, everything will just connect to a "settings_changed" signal from Settings and take the appropriate action.
> 
> Also, I guess that all the fields and methods in Settings can be static. There is really no need to instance that, ever.
> 
> So my suggestion is, you ~~make the libgranite-style change~~ or whatever else is needed to wrap up stuff in your branch and push, I'll merge and then do the refactoring.

## 2013-05-19 09:49: comment

on #40 Settings ui ([on GitHub](https://github.com/p-e-w/finalterm/pull/40#issuecomment-18115092))

> `Not sure if the rebase was successful, it asked me to merge my own branch when pushing.`
> 
> Hmm... that's weird indeed. I'm not enough of a Git whiz to understand what's going on here. Now it looks even more ugly than before ;) I'll try to fix it locally on my branch after merging before pushing.

## 2013-05-19 06:14: comment

on #40 Settings ui ([on GitHub](https://github.com/p-e-w/finalterm/pull/40#issuecomment-18112990))

> Could you please rebase https://github.com/tomb95/finalterm/commit/ce2df9c3ab1bf8bd691fc3675ea5f43918eb82b7 on top of the current master branch (see http://learn.github.com/p/rebasing.html for how)? Otherwise the huge merge will essentially occur in the history twice.
> 
> Besides that, looks pretty good :) Will be back with more comments shortly.

## 2013-05-18 13:48: issue

#39 Multiple errors when switching from light to dark theme ([on GitHub](https://github.com/p-e-w/finalterm/issues/39))

> ```
> (finalterm:23241): GLib-CRITICAL **: g_markup_escape_text: assertion `text != NULL' failed
> 
> ** (finalterm:23241): CRITICAL **: string_replace: assertion `self != NULL' failed
> 
> ** (finalterm:23241): CRITICAL **: string_replace: assertion `self != NULL' failed
> 
> ** (finalterm:23241): CRITICAL **: string_replace: assertion `old != NULL' failed
> ```
> 
> This might be a regression introduced by https://github.com/p-e-w/finalterm/commit/59f05e97f53e73a2e0cf881cc6391c335932e31b; I don't remember seeing it before.

## 2013-05-17 05:14: comment

on #38 Complile error ([on GitHub](https://github.com/p-e-w/finalterm/issues/38#issuecomment-18044165))

> @stiks: Could you kindly try whether @tomb95's idea fixes the problem for you? If it does, I'll change that line.

## 2013-05-16 19:26: comment

on #38 Complile error ([on GitHub](https://github.com/p-e-w/finalterm/issues/38#issuecomment-18023463))

> And I have 1.12 on my system, and it works for me.

## 2013-05-16 19:25: comment

on #38 Complile error ([on GitHub](https://github.com/p-e-w/finalterm/issues/38#issuecomment-18023409))

> Not according to the docs: https://developer.gnome.org/clutter/1.12/ClutterActor.html#ClutterActor--x-expand says 1.12.

## 2013-05-16 16:55: comment

on #34 Compiling issues under Turkish locale ([on GitHub](https://github.com/p-e-w/finalterm/issues/34#issuecomment-18013937))

> I'll give it a try as soon as I can.

## 2013-05-16 16:51: comment

on #37 Add support for notifications and libunity progress bars ([on GitHub](https://github.com/p-e-w/finalterm/pull/37#issuecomment-18013726))

> Removing the build dir did the trick!
> 
> I just pushed https://github.com/p-e-w/finalterm/commit/a1f75cd5038e938b4530b5d7ceef77505253c123, which adds the command to the notifications. It also fixes a bug where the notification is shown immediately if the window isn't focused when the program starts.

## 2013-05-16 15:28: comment

on #37 Add support for notifications and libunity progress bars ([on GitHub](https://github.com/p-e-w/finalterm/pull/37#issuecomment-18008508))

> @tomb95: I tested this on a vanilla Raring system today but there's a compilation error.
> 
> libunity-dev and libnotify-dev are installed, CMake is OK, but I get on `make`:
> 
> `unity.h: No such file or directory`

## 2013-05-16 15:04: comment

on #38 Complile error ([on GitHub](https://github.com/p-e-w/finalterm/issues/38#issuecomment-18006891))

> Looks like a duplicate of https://github.com/p-e-w/finalterm/issues/32. Please verify that you have Clutter 1.12.

## 2013-05-15 20:22: comment

on #37 Add support for notifications and libunity progress bars ([on GitHub](https://github.com/p-e-w/finalterm/pull/37#issuecomment-17963698))

> Everything is merged now. Notifications work on Fedora, I was missing the development files for libnotify.
> 
> Thank you for another valuable contribution!

## 2013-05-15 20:21: comment

on #37 Add support for notifications and libunity progress bars ([on GitHub](https://github.com/p-e-w/finalterm/pull/37#issuecomment-17963634))

> See https://github.com/p-e-w/finalterm/commit/0d70ec531255eeb532bb0ec33282325ef72833f5.

## 2013-05-15 20:04: comment

on #37 Add support for notifications and libunity progress bars ([on GitHub](https://github.com/p-e-w/finalterm/pull/37#issuecomment-17962708))

> I fixed the libgee problem, but libnotify is not found even though it is present on my system.

## 2013-05-15 19:46: comment

on #37 Add support for notifications and libunity progress bars ([on GitHub](https://github.com/p-e-w/finalterm/pull/37#issuecomment-17961556))

> OK, I tried to build and it turns out my version of libgee indeed does not pass as gee-1.0. So that bump has to be made conditional on libunity's presence.

## 2013-05-15 16:38: comment

on #10 Support characters entered using compose keys ([on GitHub](https://github.com/p-e-w/finalterm/issues/10#issuecomment-17950465))

> Turns out those keys are called "dead keys" (http://en.wikipedia.org/wiki/Dead_key, https://help.ubuntu.com/community/GtkDeadKeyTable).
> 
> How do Gtk applications handle them by default?

## 2013-05-15 15:54: comment

on #10 Support characters entered using compose keys ([on GitHub](https://github.com/p-e-w/finalterm/issues/10#issuecomment-17947720))

> Actually, Alt Gr+E will produce "€", but Alt Gr+~ will not produce the tilde character.

## 2013-05-15 15:40: comment

on #30 Dropdowns don't work reliably ([on GitHub](https://github.com/p-e-w/finalterm/issues/30#issuecomment-17946761))

> Sorry, I really can't think of anything :(

## 2013-05-15 15:29: comment

on #30 Dropdowns don't work reliably ([on GitHub](https://github.com/p-e-w/finalterm/issues/30#issuecomment-17945979))

> That is exactly what I was thinking.

## 2013-05-15 15:23: comment

on #36 Bug "Segmentation fault (Memory Dump)" ([on GitHub](https://github.com/p-e-w/finalterm/issues/36#issuecomment-17945525))

> This might have been fixed by https://github.com/p-e-w/finalterm/commit/427bd77bf17d02c99c0df84415a0870b0fe78916, please try again.
> 
> If not, the problem is likely to be the locale again. Are there files containing Cyrillic characters in that directory?

## 2013-05-15 15:20: comment

on #30 Dropdowns don't work reliably ([on GitHub](https://github.com/p-e-w/finalterm/issues/30#issuecomment-17945312))

> My guess would be that Xfce, rather than the drivers, are to blame. I still find it difficult to imagine what is going on though.

## 2013-05-15 15:00: comment

on #31 File with russian name ([on GitHub](https://github.com/p-e-w/finalterm/issues/31#issuecomment-17943994))

> The "ls -lh" bug has been fixed, I suggest you update.
> 
> The segfault here is still a mystery though.

## 2013-05-15 14:59: comment

on #36 Bug "Segmentation fault (Memory Dump)" ([on GitHub](https://github.com/p-e-w/finalterm/issues/36#issuecomment-17943928))

> My Russian is a bit rusty, but Google Translate's is not: "Error segmentation (made ​​memory dump)"

## 2013-05-15 04:33: issue

#35 Make standard terminal shortcuts work ([on GitHub](https://github.com/p-e-w/finalterm/issues/35))

> Ctrl+C should send SIGINT by default, Ctrl+L should clear the screen, Ctrl+D should exit the current session etc.

## 2013-05-14 21:17: comment

on #27 Segmentation fault when using 'ls' -> 'cd Settings/' -> 'ls' ([on GitHub](https://github.com/p-e-w/finalterm/issues/27#issuecomment-17905963))

> Have you pulled tha latest changes? https://github.com/p-e-w/finalterm/commit/f643fd58bb194b7a4855277dab03f3bb5a0965ee adds quite a bit of additional error logging...

## 2013-05-14 21:13: comment

on #34 Compiling issues under Turkish locale ([on GitHub](https://github.com/p-e-w/finalterm/issues/34#issuecomment-17905703))

> So you are saying that setting the LC_ALL environment variable to "C" will fix the problem because it overrides the locale?
> 
> If yes that should happen by default. Any idea how to integrate this into the CMake build process?

## 2013-05-14 21:08: comment

on #31 File with russian name ([on GitHub](https://github.com/p-e-w/finalterm/issues/31#issuecomment-17905417))

> The exact name of the file, maybe?

## 2013-05-14 21:07: comment

on #30 Dropdowns don't work reliably ([on GitHub](https://github.com/p-e-w/finalterm/issues/30#issuecomment-17905356))

> The magic is happening here: https://github.com/p-e-w/finalterm/blob/master/src/TerminalView.vala#L221.
> 
> The comment explains what the problem is and how Final Term solves it. Maybe this causes another problem somewhere else.

## 2013-05-14 21:04: comment

on #34 Compiling issues under Turkish locale ([on GitHub](https://github.com/p-e-w/finalterm/issues/34#issuecomment-17905180))

> The problem seems to be that under the Turkish locale, capitalizing "i" does not produce the same result as capitalizing the same Unicode character under another locale.
> 
> ```
> There ara lots of erros like that so I ran compiling steps as:
> 
> LC_ALL=C cmake ..
> LC_ALL=C make
> ```
> 
> I don't quite get what you mean here... please elaborate.

## 2013-05-14 19:01: issue

#33 "Command updated: ..." happens excessively when resizing ([on GitHub](https://github.com/p-e-w/finalterm/issues/33))

> Not sure what's going on here, will have to do something with bash's line editing features (bash insists on doing the wrapping in the command line by itself rather than leaving it to the terminal).
> ## <bountysource-plugin>
> 
> Want to back this issue? **[Post a bounty on it!](https://www.bountysource.com/issues/1092842-command-updated-happens-excessively-when-resizing?utm_campaign=plugin&utm_content=tracker%2F281825&utm_medium=issues&utm_source=github)** We accept bounties via [Bountysource](https://www.bountysource.com/?utm_campaign=plugin&utm_content=tracker%2F281825&utm_medium=issues&utm_source=github).
> </bountysource-plugin>

## 2013-05-14 18:57: comment

on #27 Segmentation fault when using 'ls' -> 'cd Settings/' -> 'ls' ([on GitHub](https://github.com/p-e-w/finalterm/issues/27#issuecomment-17897371))

> @Almehdi: I cannot reproduce this, but I see the following line in your output:
> 
> `zsh: segmentation fault (core dumped) finalterm`
> 
> Are you attempting to use Final Term with zsh? I'm afraid to say that currently, only bash is supported as mentioned in the docs.
> 
> In case, however, that this line is just _shown_ in zsh (i.e. you're running Final Term _from_ zsh), there is a real bug. Please post as many details about your setup as you can.

## 2013-05-14 18:47: comment

on #32 undefined reference to `clutter_actor_set_x_expand' ([on GitHub](https://github.com/p-e-w/finalterm/issues/32#issuecomment-17896697))

> 1.0 is, according to your log, the version of clutter-gtk, not clutter.
> 
> The minimum clutter version supported right now is 1.12, which is required by the function in question: https://developer.gnome.org/clutter/1.12/ClutterActor.html#clutter-actor-set-x-expand
> 
> I'm sorry, but I can't think of a workaround at the moment. x_expand is vital to layouting in Final Term.
> 
> I suggest you upgrade your clutter, either from a PPA or by building from source.

## 2013-05-14 17:42: comment

on #28 No warnings ([on GitHub](https://github.com/p-e-w/finalterm/pull/28#issuecomment-17892484))

> I first fixed it without thinking by means of https://github.com/p-e-w/finalterm/commit/6c4774fc088c17586269874e142921b933455650, but then I realized why I had had that pattern in my mind in the first place and pushed https://github.com/p-e-w/finalterm/commit/dd772d0478e6c53418044a1a33c2295b51872a9d.
> 
> Now the right margin, as every other aspect of the theme, can be updated for existing LineViews.

## 2013-05-14 17:25: comment

on #28 No warnings ([on GitHub](https://github.com/p-e-w/finalterm/pull/28#issuecomment-17891460))

> @tomb95: _blush_ I see. This was a reflex because I had the pattern in my mind that I always want the registrations at the end of the constructor of any class.

## 2013-05-14 17:24: comment

on #32 undefined reference to `clutter_actor_set_x_expand' ([on GitHub](https://github.com/p-e-w/finalterm/issues/32#issuecomment-17891370))

> This smells as if there is a wrong version of Clutter installed.
> 
> Could you post the system you're on and the Clutter version?

## 2013-05-14 17:23: comment

on #31 File with russian name ([on GitHub](https://github.com/p-e-w/finalterm/issues/31#issuecomment-17891271))

> Unicode issue probably. Can you post steps to reproduce?

## 2013-05-14 05:36: comment

on #28 No warnings ([on GitHub](https://github.com/p-e-w/finalterm/pull/28#issuecomment-17857684))

> **Done.**
> 
> I am now getting a runtime error though:
> 
> ```
> ** (finalterm:4854): CRITICAL **: theme_get_margin_right: assertion `self != NULL' failed
> ```

## 2013-05-14 04:37: comment

on #25 "ls -l" bash syntax error ([on GitHub](https://github.com/p-e-w/finalterm/issues/25#issuecomment-17856378))

> It appears that this regression was introduced in https://github.com/p-e-w/finalterm/commit/ac170eea2d49d277bfe1982442c34812d34af038.
> 
> The alias does not work because the shell arguments get passed to it after the if construct rather than after the commands in it.

## 2013-05-14 04:19: comment

on #30 Dropdowns don't work reliably ([on GitHub](https://github.com/p-e-w/finalterm/issues/30#issuecomment-17855959))

> Hmm... that might have to do with a hack designed to allow toggling at all, because on Fedora certain events always get fired in a certain order. I'll look into it.

## 2013-05-14 04:17: comment

on #29 cake fails ([on GitHub](https://github.com/p-e-w/finalterm/issues/29#issuecomment-17855931))

> What are the errors that occured?

## 2013-05-13 20:49: comment

on #28 No warnings ([on GitHub](https://github.com/p-e-w/finalterm/pull/28#issuecomment-17839676))

> BTW, I've added your name to the about dialog credits.

## 2013-05-13 20:48: comment

on #28 No warnings ([on GitHub](https://github.com/p-e-w/finalterm/pull/28#issuecomment-17839620))

> Thanks, I'm a code quality freak :)
> 
> Got an appointment IRL now, will be back tomorrow and merge this.

## 2013-05-13 19:33: comment

on #28 No warnings ([on GitHub](https://github.com/p-e-w/finalterm/pull/28#issuecomment-17834965))

> Looks good overall. I wish there was a better way to get rid of the warnings than handling every single case where an error might be thrown (RegexError?!?), it would make the code much more readable. There should be a flag to suppress "unhandled error" warnings as they clutter up the build output in a large project.

## 2013-05-13 18:45: comment

on #23 Documenting Themes ([on GitHub](https://github.com/p-e-w/finalterm/issues/23#issuecomment-17832092))

> Please also observe that https://github.com/p-e-w/finalterm/blob/master/data/Themes/default/style.css#L49 is tied to hardcoded stuff in TerminalView.vala to work around an ugly Mx limitation. This should thus be included unchanged in any theme.

## 2013-05-13 18:42: comment

on #23 Documenting Themes ([on GitHub](https://github.com/p-e-w/finalterm/issues/23#issuecomment-17831918))

> @varemenos: BTW if you are also interested in making color schemes, you can use https://github.com/p-e-w/finalterm/blob/master/data/ColorSchemes/ftcolors.erb with https://github.com/chriskempson/base16-builder to make a Final Term-compatible LIGHT/DARK color scheme with the colors of your choice :)

## 2013-05-13 18:39: comment

on #23 Documenting Themes ([on GitHub](https://github.com/p-e-w/finalterm/issues/23#issuecomment-17831730))

> This is the default style for Mx: https://github.com/clutter-project/mx/tree/master/data/style
> 
> I learned most of what I needed from there, good luck looking for any documentation anywhere on the web, or even examples(!) – which is a shame, because Mx is awesome.
> 
> If you make a theme, be sure to let me know. Please observe that the gutter and scrollbar colors and transparency of the default theme are carefully chosen to match both light and dark color schemes.
> 
> I am looking forward to seeing what you come up with :)

## 2013-05-13 18:34: comment

on #17 Gtk-ERROR on Ubuntu Gnome 13.04 ([on GitHub](https://github.com/p-e-w/finalterm/issues/17#issuecomment-17831222))

> Should be fixed by move to CMake.

## 2013-05-13 18:33: comment

on #21 make exits with '/usr/bin/ld: cannot find -lkeybinder-3.0' ([on GitHub](https://github.com/p-e-w/finalterm/issues/21#issuecomment-17831142))

> Should be fixed by move to CMake.

## 2013-05-13 18:29: comment

on #25 "ls -l" bash syntax error ([on GitHub](https://github.com/p-e-w/finalterm/issues/25#issuecomment-17830881))

> The problem is this:
> 
> ```
> > which ls
> alias ls="if [ -t 1 ]; then '\''/usr/local/share/finalterm/Termlets/ls'\''; else '\''ls'\''; fi"
> ```

## 2013-05-13 18:13: comment

on #20 Cmake port ([on GitHub](https://github.com/p-e-w/finalterm/pull/20#issuecomment-17829800))

> **Done!**

## 2013-05-13 18:09: comment

on #25 "ls -l" bash syntax error ([on GitHub](https://github.com/p-e-w/finalterm/issues/25#issuecomment-17829565))

> @tomb95: I can confirm it also happens with the latest commit on branch `cmake`.

## 2013-05-13 16:50: comment

on #25 "ls -l" bash syntax error ([on GitHub](https://github.com/p-e-w/finalterm/issues/25#issuecomment-17824591))

> @tomb95: It seems to be a bug caused by this line https://github.com/tomb95/finalterm/commit/2b7b42445612dc3bc1066d2613c0f1aafaf71c67#L4R185

## 2013-05-13 16:48: comment

on #25 "ls -l" bash syntax error ([on GitHub](https://github.com/p-e-w/finalterm/issues/25#issuecomment-17824470))

> I can reproduce it on Fedora, too, but only when I build with this pull request: https://github.com/p-e-w/finalterm/pull/20. It wasn't there before.

## 2013-05-13 15:52: comment

on #20 Cmake port ([on GitHub](https://github.com/p-e-w/finalterm/pull/20#issuecomment-17820874))

> @tomb95: I'm doing the merge right now, no need for you to fiddle. Will let you know when it's done.

## 2013-05-13 15:38: comment

on #20 Cmake port ([on GitHub](https://github.com/p-e-w/finalterm/pull/20#issuecomment-17819854))

> @tomb95:
> 
> Found it:
> 
> ```
> PKG_CONFIG_PATH=/usr/local/lib/pkgconfig/
> export PKG_CONFIG_PATH
> cmake ..
> make
> sudo make install
> ```
> 
> And WOW, does it work! And how many issues it solves. **Turns out that the entire library copying hack can be done away with if the pkg-config search path is pointed to the (unusual) location where the libkeybinder `make install` puts it.**
> 
> Let's get this merged!

## 2013-05-13 15:11: comment

on #20 Cmake port ([on GitHub](https://github.com/p-e-w/finalterm/pull/20#issuecomment-17818001))

> @varemenos: See https://github.com/p-e-w/finalterm/pull/20#issuecomment-17779694

## 2013-05-13 15:10: comment

on #21 make exits with '/usr/bin/ld: cannot find -lkeybinder-3.0' ([on GitHub](https://github.com/p-e-w/finalterm/issues/21#issuecomment-17817921))

> Hmm... let's get back to all this once everything is on CMake.

## 2013-05-13 15:08: comment

on #24 right side prompt ([on GitHub](https://github.com/p-e-w/finalterm/issues/24#issuecomment-17817819))

> Wow. I did not know that. Will look into it once support for the standard cases is a bit better.

## 2013-05-13 15:07: comment

on #23 Documenting Themes ([on GitHub](https://github.com/p-e-w/finalterm/issues/23#issuecomment-17817729))

> The .fttheme file is actually fully commented: https://github.com/p-e-w/finalterm/blob/master/data/Themes/default/default.fttheme and should require no further explanation (correct me if I'm wrong).
> 
> The styles.css is parsed using Mx, and the selectors relevant to Mx apply. Unfortunately, Mx itself is barely documented at all. I found out the names of the selectors and what they can do through trial and error only, so I'm afraid you are going to have to do the same :(

## 2013-05-13 15:04: comment

on #26 Support for Z shell ([on GitHub](https://github.com/p-e-w/finalterm/issues/26#issuecomment-17817529))

> I agree, though that will probably only happen after Final Term (with bash) is fully stable. But I definitely intend to support all major shells in the future.

## 2013-05-13 05:24: comment

on #20 Cmake port ([on GitHub](https://github.com/p-e-w/finalterm/pull/20#issuecomment-17793349))

> I'll be going out now myself and be back in about 10 hours too. I guess we live in the same part of the world :)
> 
> Will be trying that out then.

## 2013-05-12 21:11: comment

on #20 Cmake port ([on GitHub](https://github.com/p-e-w/finalterm/pull/20#issuecomment-17785438))

> Now here's the ugly part: On Fedora, trying to build with cmake, I am getting 
> 
> ```
> -- checking for modules 'clutter-gtk-1.0;mx-1.0;gee-0.8;keybinder-3.0'
> --   package 'keybinder-3.0' not found
> CMake Error at /usr/share/cmake/Modules/FindPkgConfig.cmake:279 (message):
>   A required package was not found
> Call Stack (most recent call first):
>   /usr/share/cmake/Modules/FindPkgConfig.cmake:333 (_pkg_check_modules_internal)
>   CMakeLists.txt:21 (pkg_check_modules)
> ```
> 
> If I change "keybinder-3.0" to "keybinder" as in the Makefile I get the same error:
> 
> ```
> -- checking for modules 'clutter-gtk-1.0;mx-1.0;gee-0.8;keybinder'
> --   package 'keybinder' not found
> CMake Error at /usr/share/cmake/Modules/FindPkgConfig.cmake:279 (message):
>   A required package was not found
> Call Stack (most recent call first):
>   /usr/share/cmake/Modules/FindPkgConfig.cmake:333 (_pkg_check_modules_internal)
>   CMakeLists.txt:21 (pkg_check_modules)
> ```
> 
> Although keybinder can be found when I run the makefile. Me knowing nothing about CMake, do you have an idea what is going on?

## 2013-05-12 20:49: comment

on #20 Cmake port ([on GitHub](https://github.com/p-e-w/finalterm/pull/20#issuecomment-17785060))

> @tomb95: I looked through the entire pull request and feel confident to merge now, problem is, it doesn't apply to the current master branch. If you can fix that I'll merge immediately, otherwise I'll try manually tomorrow.
> 
> BTW I noticed https://github.com/tomb95/finalterm/commit/89154e26c2b2083cf4a30de5ae3a14dc8f3a6b3c, if that is necessary for the pull request to work properly feel free to add it.

## 2013-05-12 20:25: comment

on #22 prompt is outside of the visible area ([on GitHub](https://github.com/p-e-w/finalterm/issues/22#issuecomment-17784695))

> Looks like a duplicate of https://github.com/p-e-w/finalterm/pull/14 and will be fixed once that is merged.

## 2013-05-12 19:43: comment

on #20 Cmake port ([on GitHub](https://github.com/p-e-w/finalterm/pull/20#issuecomment-17784039))

> @tomb95: The queuing bug? REALLY? That one's been bugging me for ages, but I never quite felt like going too deep trying to find the cause. Wonderful!
> 
> As for getting rid of all compile time warnings, good luck. While most of the Vala ones are simply unhandled errors, Vala has numerous bugs that let problems slip through to GCC without it noticing (both warnings and errors, many of them documented in Final Term's source code, which I imagine might become a treasure trove of test cases for the Vala makers). I doubt it is possible to eliminate all warnings.
> 
> As for all this magic going into this branch... I somehow would prefer if those were separate pull requests made afterwards – which now makes merging the CMake stuff my number one priority, and I'll try hard to get that done tomorrow.
> 
> Keep going :)

## 2013-05-12 16:59: comment

on #17 Gtk-ERROR on Ubuntu Gnome 13.04 ([on GitHub](https://github.com/p-e-w/finalterm/issues/17#issuecomment-17781087))

> Yup, this is a known issue, see the discussion at https://github.com/p-e-w/finalterm/pull/20.

## 2013-05-12 15:55: comment

on #16 Compilation problems on Arch Linux ([on GitHub](https://github.com/p-e-w/finalterm/issues/16#issuecomment-17780044))

> Awesome! The pull request will definitely be merged in the next days.

## 2013-05-12 15:47: comment

on #16 Compilation problems on Arch Linux ([on GitHub](https://github.com/p-e-w/finalterm/issues/16#issuecomment-17779896))

> So adding '-Xcc=-lmx-2.0' was all that was required? If yes that would be wonderful.

## 2013-05-12 15:46: comment

on #20 Cmake port ([on GitHub](https://github.com/p-e-w/finalterm/pull/20#issuecomment-17779886))

> You could try to pull again from master (`git pull origin master` in my repo), but I doubt Git will be able to auto merge since you have moved just about everything. The task is basically to integrate the changes from my branch with yours, which should not be too difficult even manually. We'll see once I'm ready to merge.

## 2013-05-12 15:22: comment

on #16 Compilation problems on Arch Linux ([on GitHub](https://github.com/p-e-w/finalterm/issues/16#issuecomment-17779511))

> @paneu: Have you managed to build on Arch?

## 2013-05-12 14:47: comment

on #20 Cmake port ([on GitHub](https://github.com/p-e-w/finalterm/pull/20#issuecomment-17779016))

> **o_o This is awesome!**
> 
> You'll forgive me if I'll need some time to digest all of it before actually merging, which from what I have seen so far I fully intend to do. I'll be nitpicking around the code a bit about style and minor stuff; ideally, I'll want to merge your pull request unchanged.
> 
> A few points:
> - The reason why I didn't have `make install` yet is because I like the fast dev iterations of change -> compile -> launch. Will that still be possible somehow?
> - I'm not sure I like the move to GSettings for one of the config files separately. I have been really impressed by the way Sublime Text 2 handles configurations, everything is a text file (though JSON in that case), everything is in one folder, can be shared, copied, deleted... Also, there is no dependency on GSettings, which might matter for portability reasons.
> - Which platforms have you already compiled this on? I'll try on Fedora and Quantal ASAP, over the next days probably some others as well once I have more time.
> - Any ideas why it is necessary to manually copy the keybinder shared libraries after compilation? I would really like to get rid of that requirement.
> 
> I greatly value your contribution. Tonight, I hope to start a development blog for Final Term to coordinate the combined efforts where I will outline a plan towards an initial, "somewhat-stable" release. I will mention your efforts there.
> 
> P.S.: The pull request currently doesn't apply to master. I've pushed a few fixes this morning.

## 2013-05-12 14:44: comment

on #21 make exits with '/usr/bin/ld: cannot find -lkeybinder-3.0' ([on GitHub](https://github.com/p-e-w/finalterm/issues/21#issuecomment-17778969))

> Not yet... @tomb95 has ported the build system to Cmake (https://github.com/p-e-w/finalterm/pull/20). You could try if that solves your problem. This will most likely get merged into master some time over the next few days.

## 2013-05-12 08:27: comment

on #8 Terminate shell process when application quits ([on GitHub](https://github.com/p-e-w/finalterm/issues/8#issuecomment-17774555))

> Hmm... it appears that the shell already gets terminated on application exit. I do not see why this should be so, however (AFAIK, the child process should be orphaned and then adopted by init), so I do not want to rely on it.
> 
> Any insight?

## 2013-05-12 08:19: comment

on #3 Quit application on shell exit ([on GitHub](https://github.com/p-e-w/finalterm/issues/3#issuecomment-17774507))

> Fixed in https://github.com/p-e-w/finalterm/commit/67d874d5bff188a62fdc1784e02d447db4fe62fa

## 2013-05-12 05:55: comment

on #12 Unable to run on Fedora 18 ([on GitHub](https://github.com/p-e-w/finalterm/issues/12#issuecomment-17773124))

> Symlink is a good idea, but I hope to be able to do away with the "copying hack" altogether as soon as possible. Do you understand why this is even necessary in the first place?

## 2013-05-12 05:44: comment

on #12 Unable to run on Fedora 18 ([on GitHub](https://github.com/p-e-w/finalterm/issues/12#issuecomment-17773028))

> Works for me with https://github.com/p-e-w/finalterm/commit/e663daebd7c1c00dace7084aaa009a6dc5ebe2a9

## 2013-05-12 05:38: issue

#19 Only send command start control sequence if stdout is a terminal ([on GitHub](https://github.com/p-e-w/finalterm/issues/19))

> See https://github.com/p-e-w/finalterm/commit/ac170eea2d49d277bfe1982442c34812d34af038#L0L55

## 2013-05-11 22:14: comment

on #14 Use the clutter embed instead of the window as size reference ([on GitHub](https://github.com/p-e-w/finalterm/pull/14#issuecomment-17768462))

> @tomb95: I have no experience using cmake, but it sounds like a wonderful idea. I would greatly appreciate if you could help me porting the build system to cmake!
> 
> On a side note, I am also a big fan of simplicity, and, above all, clarity (as you will see throughout the source code). I hope that moving to cmake will not require a makefile as bloated as that of many other projects.

## 2013-05-11 22:11: comment

on #18 problems with clear and screen commands ([on GitHub](https://github.com/p-e-w/finalterm/issues/18#issuecomment-17768417))

> @ajaypanyala: Thank you for your report. This is one of many issues that will get fixed as additional xterm control sequences get implemented. Final Term currently supports only a fairly small subset of them as noted on the website.

## 2013-05-11 21:27: comment

on #17 Gtk-ERROR on Ubuntu Gnome 13.04 ([on GitHub](https://github.com/p-e-w/finalterm/issues/17#issuecomment-17767767))

> Thank you for your feedback. Unfortunately, I cannot simply make this the default (yet) because it breaks compilation on Fedora.

## 2013-05-11 21:26: comment

on #14 Use the clutter embed instead of the window as size reference ([on GitHub](https://github.com/p-e-w/finalterm/pull/14#issuecomment-17767754))

> @tomb95: I have found that unfortunately, changing "keybinder" to "keybinder-3.0" results in the package not being found on Fedora, while on Ubuntu Raring the reverse seems to be the case.
> 
> This is an ugly problem. Any idea how to fix it?

## 2013-05-11 21:05: comment

on #17 Gtk-ERROR on Ubuntu Gnome 13.04 ([on GitHub](https://github.com/p-e-w/finalterm/issues/17#issuecomment-17767482))

> There seems to have been a change in Raring causing this because I did not encounter it on 12.10.

## 2013-05-11 21:04: comment

on #17 Gtk-ERROR on Ubuntu Gnome 13.04 ([on GitHub](https://github.com/p-e-w/finalterm/issues/17#issuecomment-17767460))

> @ajaypanyala: Maybe this pull request can help you: https://github.com/p-e-w/finalterm/pull/14
> 
> I'll merge it as soon as I have confirmed that this does not screw things up on other distros.

## 2013-05-11 20:52: comment

on #12 Unable to run on Fedora 18 ([on GitHub](https://github.com/p-e-w/finalterm/issues/12#issuecomment-17767249))

> @gaveen: Running `sudo ldconfig` fixed the problem for me. I'll add this to the instructions ASAP.

## 2013-05-11 20:37: comment

on #16 Compilation problems on Arch Linux ([on GitHub](https://github.com/p-e-w/finalterm/issues/16#issuecomment-17766987))

> @vivaeltopo: Linking issue it is... I'll look into it. Help is greatly appreciated! If you can figure out what the problem is please tell me, I will gladly merge any pull request fixing it (or add Arch instructions).

## 2013-05-11 20:35: comment

on #12 Unable to run on Fedora 18 ([on GitHub](https://github.com/p-e-w/finalterm/issues/12#issuecomment-17766948))

> I have confirmed the problem on a F18 running inside a VM and am working on it.

## 2013-05-11 19:08: issue

#15 Text menu items do not get highlighted on hover ([on GitHub](https://github.com/p-e-w/finalterm/issues/15))

> This might actually be a GTK+ bug, I do not see a reason why this should not work by default.

## 2013-05-11 18:58: comment

on #14 Use the clutter embed instead of the window as size reference ([on GitHub](https://github.com/p-e-w/finalterm/pull/14#issuecomment-17765431))

> @tomb95: This looks good. I'll examine it in detail tomorrow (especially the keybinder reference issue, which has always been a problem) and merge it if everything is OK. Thank you very much for your effort :)

## 2013-05-11 18:35: issue

#13 Support multiple terminals in one window (tabs?) ([on GitHub](https://github.com/p-e-w/finalterm/issues/13))

> Tabs are the obvious solution here, but a space metaphor along the lines of GNOME Shell's workspace switcher could also be considered.

## 2013-05-11 18:31: comment

on #12 Unable to run on Fedora 18 ([on GitHub](https://github.com/p-e-w/finalterm/issues/12#issuecomment-17764950))

> Hmm... I have tested the instructions on the HEAD revision with a vanilla F18 and had no problems. The libkeybinder "make install" really sucks, if it behaved normally the whole copying hack would not even be neccessary.
> 
> Anything unusual about your setup? I'll investigate further and post results.

## 2013-05-08 16:33: issue

#11 Improve performance / CPU utilization ([on GitHub](https://github.com/p-e-w/finalterm/issues/11))

> Overall performance is currently abysmal and CPU utilization can go as high as 15% when running top.

## 2013-05-08 16:32: issue

#10 Support characters entered using compose keys ([on GitHub](https://github.com/p-e-w/finalterm/issues/10))

> It is currently not possible to enter characters that require the use of modifier keys such as Alt Gr. This has to be fixed.

## 2013-05-08 16:30: issue

#9 Visual bell ([on GitHub](https://github.com/p-e-w/finalterm/issues/9))

> Final Term should (optionally) display a visual notification when the BEL sequence is received to enhance user experience if sound is disabled.
> ## <bountysource-plugin>
> 
> Want to back this issue? **[Post a bounty on it!](https://www.bountysource.com/issues/1092935-visual-bell?utm_campaign=plugin&utm_content=tracker%2F281825&utm_medium=issues&utm_source=github)** We accept bounties via [Bountysource](https://www.bountysource.com/?utm_campaign=plugin&utm_content=tracker%2F281825&utm_medium=issues&utm_source=github).
> </bountysource-plugin>

## 2013-05-08 16:29: issue

#8 Terminate shell process when application quits ([on GitHub](https://github.com/p-e-w/finalterm/issues/8))

> Currently, the shell process is left running. It should be terminated when Final Term is.

## 2013-04-17 16:22: issue

#7 Support output selection and copy & paste [$65] ([on GitHub](https://github.com/p-e-w/finalterm/issues/7))

> It should be possible to select, copy and paste terminal output.
> ## <bountysource-plugin>
> 
> There is a **[$65 open bounty](https://www.bountysource.com/issues/1092954-support-output-selection-and-copy-paste-65?utm_campaign=plugin&utm_content=tracker%2F281825&utm_medium=issues&utm_source=github)** on this issue. Add to the bounty at [Bountysource](https://www.bountysource.com/?utm_campaign=plugin&utm_content=tracker%2F281825&utm_medium=issues&utm_source=github).
> </bountysource-plugin>

## 2013-04-17 16:21: issue

#6 Internationalization ([on GitHub](https://github.com/p-e-w/finalterm/issues/6))

> Currently, Final Term's UI strings are not set up to be translated / internationalized. This should be fixed.

## 2013-04-17 16:19: issue

#5 Bypass termlet logic if output is piped ([on GitHub](https://github.com/p-e-w/finalterm/issues/5))

> Termlets should not inject control codes into output if that output is being piped to another program because that can potentially interfere with processing inside the other program.

## 2013-04-17 16:16: issue

#4 Cursor overlaps progress bar ([on GitHub](https://github.com/p-e-w/finalterm/issues/4))

> If the cursor is scrolled down while the progress bar is shown (e.g. by running <tt>wget</tt>), it can be seen hovering above the progress bar. This should not be the case.
> ## <bountysource-plugin>
> 
> Want to back this issue? **[Post a bounty on it!](https://www.bountysource.com/issues/1092979-cursor-overlaps-progress-bar?utm_campaign=plugin&utm_content=tracker%2F281825&utm_medium=issues&utm_source=github)** We accept bounties via [Bountysource](https://www.bountysource.com/?utm_campaign=plugin&utm_content=tracker%2F281825&utm_medium=issues&utm_source=github).
> </bountysource-plugin>

## 2013-04-17 16:12: issue

#3 Quit application on shell exit ([on GitHub](https://github.com/p-e-w/finalterm/issues/3))

> When the shell process exits, so should Final Term.

## 2013-04-17 16:11: issue

#2 Make autocompletion case insensitive ([on GitHub](https://github.com/p-e-w/finalterm/issues/2))

> Command autocompletion is currently case sensitive. It probably makes more sense to ignore case for greater ease of use.

## 2013-04-17 16:09: issue

#1 Ellipsize long entries in autocompletion dropdown ([on GitHub](https://github.com/p-e-w/finalterm/issues/1))

> The autocompletion dropdown adjusts its width depending on the length of the longest item it contains.
> 
> For very long commands, this can lead to a ridiculously wide dropdown. Entries should therefore be ellipsized if they exceed a certain length.

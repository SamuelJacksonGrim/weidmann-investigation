# shin: his posts

29 posts by Weidmann, newest first. [All repositories](README.md)

## 2023-04-06 10:03: comment

on #13 Add support for configuring arbitrary command prefixes via environment variables ([on GitHub](https://github.com/p-e-w/shin/pull/13#issuecomment-1498805254))

> Thanks for the PR!
> 
> Making the command interpreter configurable would indeed be a nice feature (see #7). Unfortunately, this PR isn't quite the right approach for several reasons:
> 
> * All commands are still written to the same history database, which doesn't make sense if the interpreter can be changed between invocations. Using the history would mix commands for different interpreters which may not even be valid, or worse, which may be dangerous, in the currently selected one. A separate history is needed for each interpreter.
> * This implementation breaks in a variety of ways when the text contains sequences like `&&` or quotes, because those will be dumped unescaped into the Bash command.
> * Not every interpreter conforms to the simple command line interface where any text that is appended to the interpreter command is executed.
> 
> In summary, a more sophisticated implementation is needed, probably in the form of a configuration file where multiple interpreters can be specified, and a UI to switch between them. But this would introduce *a lot* of complexity, and I'm honestly not convinced that would actually be worth it, to cover the relatively niche use cases I've seen so far.

## 2022-11-13 06:39: comment

on #11 Support for Immutable OSes like Fedora Silverblue? ([on GitHub](https://github.com/p-e-w/shin/issues/11#issuecomment-1312651506))

> I have no experience with Silverblue; how does package installation work normally, if the base directories are read-only? Where is IBus installed?
> 
> If the only problem is that this particular directory (`/usr/share`) is read-only, then it can be changed by passing the `IBUS_INSTALL_DIR` variable to Make, as described in the README. However, note that `IBUS_INSTALL_DIR` **must** be the same directory where the IBus component XMLs are located, and that directory **must** be writable, else Shin cannot be installed.

## 2022-11-13 06:26: comment

on #10 Prebuilt binaries ([on GitHub](https://github.com/p-e-w/shin/issues/10#issuecomment-1312650060))

> That doesn't make much sense IMO. Shin isn't a standalone program, it requires installation, so the binaries would need to be accompanied by various other files, and users would still need other programs (such as Make) to install Shin.
> 
> The proper solution is distro-specific binary packages, which contain both the executable and the component XML. But that's for distributions to do.

## 2022-11-01 05:09: comment

on #9 Works on Chrome & Pycharm, but not Gnome tooling ([on GitHub](https://github.com/p-e-w/shin/issues/9#issuecomment-1298036590))

> I just merged a PR from @Zachu that solves a similar problem (#5) they were having. Could you test whether this fixes it for you as well?
> 
> If not, the discussions in #5 and #6 contain steps that might help you figure out what's going on.

## 2022-11-01 05:02: comment

on #7 Change to zsh possible? ([on GitHub](https://github.com/p-e-w/shin/issues/7#issuecomment-1298031471))

> > Ideally it would be configurable as an argument (not sure if this is possible?) so I could bind separate hotkeys with ibus engine shin --shell 'bash -c' or ibus engine shin --shell 'python -c'
> 
> That is unfortunately not possible. `ibus engine` takes an engine name, which is cross-referenced with the engine definition from the component XML. It doesn't accept arbitrary commands. Switching between interpreters would need to be handled within Shin itself.

## 2022-11-01 04:57: comment

on #8 Skip FocusOut exit if focus was lost quickly after start ([on GitHub](https://github.com/p-e-w/shin/pull/8#issuecomment-1298028130))

> Merged. Thank you for this valuable contribution!

## 2022-10-31 04:29: comment

on #5 Shin doesn't exit when losing focus while the cursor remains within the text input ([on GitHub](https://github.com/p-e-w/shin/issues/5#issuecomment-1296526483))

> Does switching to a Wayland session and running the affected applications under Wayland (rather than XWayland) fix the problem?

## 2022-10-31 04:26: comment

on #6 Set global engine failed: Timeout was reached ([on GitHub](https://github.com/p-e-w/shin/issues/6#issuecomment-1296524467))

> Sorry it did not work for you :disappointed:

## 2022-10-31 04:20: review comment

on #8 Skip FocusOut exit if focus was lost quickly after start, file main.go ([on GitHub](https://github.com/p-e-w/shin/pull/8#discussion_r1009017728))

> I think this TODO can be removed. This is an implementation detail, not a user-facing option. If the timeout turns out to be insufficient, that's a bug and it should be increased or another solution should be found. But the user shouldn't have to fiddle with configurations just to get Shin to work.

## 2022-10-31 04:17: review comment

on #8 Skip FocusOut exit if focus was lost quickly after start, file main.go ([on GitHub](https://github.com/p-e-w/shin/pull/8#discussion_r1009016549))

> Insert blank line before this statement, in line with the style of the other methods.

## 2022-10-31 04:15: review comment

on #8 Skip FocusOut exit if focus was lost quickly after start, file main.go ([on GitHub](https://github.com/p-e-w/shin/pull/8#discussion_r1009016007))

> Instead of manually working with milliseconds, store the `Time` object itself in `engine`, then compare with
> 
> ```go
> time.Since(e.startTime) < 250 * time.Millisecond
> ```
> 
> Not only is this cleaner and more idiomatic, it also uses the monotonic clock rather than the wall clock, which avoids (rare) complications when the system clock is adjusted.

## 2022-10-30 05:13: comment

on #6 Set global engine failed: Timeout was reached ([on GitHub](https://github.com/p-e-w/shin/issues/6#issuecomment-1296113564))

> > After launching the Ibus deamon and before running shin
> 
> The log already shows Shin entries before running Shin? Something is very wrong here. Clearly, Shin has already been started without your doing somehow.
> 
> Did you add Shin to the desktop's input method switcher? Is it listed as an input method in the IBus panel? If so, you should remove it.
> 
> I'm running out of ideas here. Nothing that's happening in your setup matches my understanding of how IBus works, and I've successfully set up Shin on KDE without any problems. I don't know what else to try.

## 2022-10-30 05:03: comment

on #7 Change to zsh possible? ([on GitHub](https://github.com/p-e-w/shin/issues/7#issuecomment-1296110955))

> Making the command interpreter configurable is something I'm considering.
> 
> Could you describe your use case? This would help me decide whether adding this feature makes sense. Zsh and Bash differ mostly in the interactive shell, which is irrelevant for Shin. What would you be able to do differently if Shin ran Zsh instead of Bash?

## 2022-10-29 06:45: comment

on #6 Set global engine failed: Timeout was reached ([on GitHub](https://github.com/p-e-w/shin/issues/6#issuecomment-1295752021))

> So IBus starts Shin, *and* creates an engine, *and* calls multiple methods on the engine interface, but then still complains it's timing out?!?
> 
> That's extremely weird. I can only speculate that something must be wrong with your IBus setup (or perhaps with DBus). Please install another IBus engine (such as Typing Booster or Pinyin) and check whether `ibus engine [name]` works with those (you can find the engine names using `ibus list-engine`).

## 2022-10-29 06:35: comment

on #5 Shin doesn't exit when losing focus while the cursor remains within the text input ([on GitHub](https://github.com/p-e-w/shin/issues/5#issuecomment-1295750379))

> Checking how much time has passed since the engine was activated is actually a really good idea. And yes, I would accept a PR implementing that. Obviously, it would be better if such hacks weren't necessary, but the Linux desktop is complex and if we expect Shin to work in a variety of situations such compromises are unavoidable. Every widely used piece of software is filled with this type of hack, because reality trumps concept every time.
> 
> I would want the time threshold to be as tight as possible, though. A quarter second seems quite high, unless that's actually how long it takes typically. I just pushed a commit that adds microsecond timestamps to the log. You can use that to determine what a reasonable delay looks like (something like 3-5 times the maximum delay you observe should be fine I think).
> 
> Incidentally, are you using X11 or Wayland? And if Wayland, are those particular apps running natively or on XWayland? I vaguely remember that global shortcuts on X11 are implemented using a dummy window, so perhaps that window is stealing the focus.
> 
> Also, have you tried changing the shortcut to another key combination? Perhaps the particular shortcut you use is also bound to something else, and that other action is the problem.

## 2022-10-28 06:12: comment

on #5 Shin doesn't exit when losing focus while the cursor remains within the text input ([on GitHub](https://github.com/p-e-w/shin/issues/5#issuecomment-1294509811))

> > Like setting some timeout where if "Exiting" is still happening and focus comes back in the exit would be canceled, or something of that sorts.
> 
> That sounds good in theory, but AFAIK, IBus engines cannot tell which application/window the focus is in. So there's no discernible difference between the focus going out and back in, and the focus shifting to another window.
> 
> This always struck me as a weird design choice. I would have expected IBus to create one engine instance per input widget so that editing contexts are kept separate, but most of the time, it creates only one instance *globally*, which is why "reset on focus out" is what all IBus engines seem to do.
> 
> One very interesting thing from your logs is that you are receiving `SetCursorLocation` events. I have never seen one of those myself.

## 2022-10-28 05:53: comment

on #6 Set global engine failed: Timeout was reached ([on GitHub](https://github.com/p-e-w/shin/issues/6#issuecomment-1294496156))

> So Shin does start normally, yet `ibus engine shin` times out. Sounds like the IBus daemon cannot reach the engine over DBus or something.
> 
> OK, let's try a few more things:
> 
> First, please reinstall Shin from source as described in the README. This will give you much more detailed logging, and also eliminate the AUR package as a potential cause of the problem.
> 
> Then run the above procedure again and check the output. There should be additional events in the log.
> 
> Also, run `ps auxw | grep ibus` and `ps auxw | grep shin`. Perhaps there is something fishy with the arguments used to start the various IBus processes.
> 
> Do you have other IBus engines active/shown in the KDE input method switcher? Do these work? Try Typing Booster or Pinyin for example.

## 2022-10-28 05:40: comment

on #5 Shin doesn't exit when losing focus while the cursor remains within the text input ([on GitHub](https://github.com/p-e-w/shin/issues/5#issuecomment-1294485825))

> @Zachu I cannot reproduce the problem you describe, but I have fixed the original issue and have also added more detailed logging, so if you try again with the latest master you may get more insight into what's going on (run `ibus-daemon --replace --verbose` in a terminal to see the log output).
> 
> BTW, I very much appreciate your highly detailed reports!

## 2022-10-27 13:00: comment

on #3 Filter out the escape sequences ([on GitHub](https://github.com/p-e-w/shin/issues/3#issuecomment-1293492249))

> So they are using cursor movement escape sequences too.
> 
> As explained above, I won't be removing those in Shin. Even if I did, the output would still look broken because they are using cursor movement to align the text. This is precisely why stripping out such sequences makes no sense. They are *required* for the output to work.
> 
> To quote from the Neofetch issue linked above (emphasis added):
> 
> > Neofetch currently doesn't have an option to do this and I'm not sure if I'll add this feature **since Neofetch wasn't intended to be piped into other commands.**
> 
> You can try the `--stdout` flag described in the linked issue, but apparently people are still having problems with that. At the end of the day, if a program is exclusively designed for the terminal and refuses to cater to the possibility that people want to pipe its output elsewhere, there's only so much we can do.

## 2022-10-27 12:43: comment

on #6 Set global engine failed: Timeout was reached ([on GitHub](https://github.com/p-e-w/shin/issues/6#issuecomment-1293471030))

> Please run `ibus-daemon --replace --verbose` in a terminal, then run `ibus engine shin` in another terminal, then copy and paste the output from the first terminal.
> 
> This should tell us what's happening during startup. Shin has fairly detailed logging, so I expect to see an error message.

## 2022-10-27 05:41: comment

on #4 Dead keys not working after activating shin ([on GitHub](https://github.com/p-e-w/shin/issues/4#issuecomment-1293022314))

> > Would shin even have this information out of box since you start it by enabling engine shin? Then if shin would check the active engine, it would get shin as a result :)
> 
> I actually tested this a few weeks ago! Believe it or not, when Shin starts, IBus still reports the previous engine over DBus. My original plan was to do exactly that, switch back to the previously active engine. But then I discovered that just quitting Shin has the same effect, and is much simpler.
> 
> Except it now turns out that it's not *quite* the same effect after all. So I'll probably revisit this idea, and tell people to manually set their input engine before using Shin for the first time.
> 
> Still, this sucks a little. I'd prefer if people didn't have to do this manually. On the bright side, this will make Shin work properly if you actually do use other input methods like Pinyin, which it currently doesn't.

## 2022-10-27 05:25: issue

#5 Shin doesn't exit when losing focus while the cursor remains within the text input ([on GitHub](https://github.com/p-e-w/shin/issues/5))

> 1. Open a text editor
> 2. Activate Shin
> 3. Type a command but don't press Enter
> 4. Click with the mouse somewhere else in the editor to move the cursor
> 5. The pre-edit text disappears and it seems as if Shin has exited
> 6. Press Enter
> 7. The command is executed and its output inserted at the new cursor position

## 2022-10-27 05:13: comment

on #3 Filter out the escape sequences ([on GitHub](https://github.com/p-e-w/shin/issues/3#issuecomment-1293006741))

> Done. Kindly test whether this fixes the problem with the programs you're using.
> 
> Note that only SGR escape sequences are removed. This is deliberate. If a program emits other kinds of escape sequences outside of a TTY, there are likely bigger issues than escapes littering the output, and I'd rather not mask those.

## 2022-10-27 03:28: comment

on #4 Dead keys not working after activating shin ([on GitHub](https://github.com/p-e-w/shin/issues/4#issuecomment-1292924305))

> This is pretty strange. Already before activating Shin, `ibus engine` reports a US layout, but that layout is not really active. I guess this constitutes a bug in IBus.
> 
> My hypothesis is that actually, *no* engine is active initially, which for some reason is misreported as a US layout. Explicitly setting that layout *does* activate it, with the result as reported by @Zachu.
> 
> Of course, Shin could just switch IBus to the correct engine when quitting, but the problem is, how to determine the "correct" engine? Checking which engine was active before would lead to the US layout being selected, as demonstrated above.

## 2022-10-27 03:19: comment

on #3 Filter out the escape sequences ([on GitHub](https://github.com/p-e-w/shin/issues/3#issuecomment-1292918637))

> I couldn't believe a tool as popular as Neofetch would have this problem. Don't people ever pipe Neofetch output to a file?!?
> 
> But indeed, here it is: https://github.com/dylanaraps/neofetch/issues/753
> 
> And what's even worse, they "fixed" it by adding an "`--stdout`" flag, instead of checking whether they're running in a TTY!
> 
> This sucks so bad. Everything is broken.
> 
> But reality is real. You've changed my mind. I will implement the workaround of removing SGR escapes in Shin.

## 2022-10-26 10:58: comment

on #4 Dead keys not working after activating shin ([on GitHub](https://github.com/p-e-w/shin/issues/4#issuecomment-1291855925))

> I can partially reproduce this. For me, dead keys still work after Shin exits, but unlike before, I don't see composition previews for them anymore.
> 
> One confusing aspect of IBus is that it considers regular XKB keyboard layouts to be "input engines" in some sense, even though input engines *themselves* also use a keyboard layout.
> 
> What is the output of `ibus engine` on your system before activating Shin for the first time?

## 2022-10-26 04:18: comment

on #3 Filter out the escape sequences ([on GitHub](https://github.com/p-e-w/shin/issues/3#issuecomment-1291475135))

> This is a bug in your version of `tldr`, which you might want to report upstream. Programs are supposed to check whether stdout is a TTY before emitting escape sequences. If they don't check that, other operations such as redirecting output to a file or piping it to a pager will also fail.
> 
> Almost all programs do this correctly. Try `ls` or `man`, they won't display colors or render a pager when run from Shin. The implementation of TLDR I use, Tealdeer, also does the right thing. Every terminal handling library does this automatically. Blindly printing raw escape sequences is very bad practice.
> 
> While Shin *could* strip escapes from the output and it would happen to work in the simple case you posted, in other cases it would fail spectacularly. Not all escape sequences are basic SGR codes controlling formatting attributes. Cursor movement, terminal modes etc., when ignored and stripped out, will lead to corrupt output if the program mistakenly assumes it's running in a TTY.
> 
> In summary, I'm leaning towards "won't fix" here. This is without question a problem with the program you're running, and it also affects scenarios other than Shin.

## 2022-10-24 06:22: issue

#2 GTK applications on GNOME crash/freeze when length of command output exceeds 4083 bytes ([on GitHub](https://github.com/p-e-w/shin/issues/2))

> This can be verified by running the commands
> 
> ```
> printf %4083s
> ```
> 
> which works, versus
> 
> ```
> printf %4084s
> ```
> 
> which crashes and sometimes freezes, when run from a Shin input inside a GTK application on GNOME. When a crash occurs, stdout contains the message
> 
> ```
> Error reading events from display: Broken pipe
> ```
> 
> **This does not happen on KDE or Sway, even on the same base system and with the same GTK applications.**
> 
> My guess is that the number 4083 is 4096 minus the size of the DBus header or something. There appears to be a GNOME-specific limit at work here. The other DEs can handle much larger outputs without any problems.

## 2022-10-21 05:43: issue

#1 README screencast ([on GitHub](https://github.com/p-e-w/shin/issues/1))

> ![Screencast](https://user-images.githubusercontent.com/2702526/197121193-1ec1956b-06d4-45bd-b145-b4c4aa82cf67.gif)

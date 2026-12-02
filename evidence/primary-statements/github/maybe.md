# maybe: his posts

72 posts by Weidmann, newest first. [All repositories](README.md)

## 2018-06-23 05:08: comment

on #45 Feature: more permissive licensing ([on GitHub](https://github.com/p-e-w/maybe/issues/45#issuecomment-399632050))

> Nope.
> 
> I share code with the world for free because I believe that sharing code is beneficial. It is therefore logical for me to choose a license that encourages others to share as well.
> 
> This idea was actually widely understood once, before Open Source became yet another tool for Big Business. Your link is quite hilarious, in a sad way – Google does **not** get to define what constitutes a "restrictive" license.
> 
> I realize that copyleft is less popular today, mostly thanks to corporations that love to take the work public contributors give freely in good faith, then benefit from it without giving back their extensions to the community. There isn't much I can do about that, but I am more than happy to ignore this trend for my own projects, and choose the license I philosophically believe is best.

## 2017-01-21 16:41: comment

on #38 bash script stuck when run with maybe ([on GitHub](https://github.com/p-e-w/maybe/issues/38#issuecomment-274272614))

> Sounds like a bug then.
> 
> As a side note, I just want to re-iterate that as stated in the README `maybe` is **not** security software. When doing things like `curl | sudo maybe bash`, it's a good idea to ask yourself if you would be comfortable running the command without `maybe` in there.

## 2016-12-11 05:52: comment

on #36 issue#34 ([on GitHub](https://github.com/p-e-w/maybe/pull/36#issuecomment-266265018))

> In principle, that's exactly what we want. Unfortunately, it doesn't actually work (see https://github.com/p-e-w/maybe/issues/34).
> 
> I believe the culprit is the wrapper created by `pip install`. No matter what value is returned by `main`, it doesn't reach the shell.

## 2016-12-11 05:44: comment

on #35 easy to bypass in linux 64 bit ([on GitHub](https://github.com/p-e-w/maybe/issues/35#issuecomment-266264789))

> That's odd indeed... I was under the impression that `syscall` was just an alias for `int 0x80`. If that technique worked in general, all `ptrace` sandboxes would be ineffective, so the fault must lie either with `maybe` or with `python-ptrace`.

## 2016-12-11 05:36: comment

on #37 Seems *maybe* don't support OSX 10.12 ([on GitHub](https://github.com/p-e-w/maybe/issues/37#issuecomment-266264561))

> As documented in the README, `maybe` is Linux-only.

## 2016-12-11 05:31: comment

on #38 bash script stuck when run with maybe ([on GitHub](https://github.com/p-e-w/maybe/issues/38#issuecomment-266264431))

> Are you sure it actually stopped completely, rather than just slowed down? `maybe`/`ptrace` unfortunately has a very high overhead in some cases.

## 2016-05-29 17:58: comment

on #16 Block all syscalls that might permanently modify the system ([on GitHub](https://github.com/p-e-w/maybe/issues/16#issuecomment-222373725))

> @swapnilsm: Not yet, I'm still searching for a reliable way to identify those syscalls among the hundreds that Linux has in total.

## 2016-05-29 17:54: issue

#34 Return value from main() does not reach shell ([on GitHub](https://github.com/p-e-w/maybe/issues/34))

> The shell always sees zero even if an error occurred.

## 2016-05-29 17:52: issue

#33 Single-source program version ([on GitHub](https://github.com/p-e-w/maybe/issues/33))

> (empty)

## 2016-05-29 17:50: issue

#32 Error with dig ([on GitHub](https://github.com/p-e-w/maybe/issues/32))

> ```
> maybe dig google.com
> ```
> 
> produces "Error 514L". This is an upstream (python-ptrace) bug.

## 2016-05-15 15:44: comment

on #10 Path output errors due to chdir ([on GitHub](https://github.com/p-e-w/maybe/issues/10#issuecomment-219293115))

> I am happy to report that with the latest set of commits, this issue is now fully resolved! :tada:
> 
> There are two types of relative paths that `maybe` needs to be aware of: The working directory (which can be changed with `chdir`) and the directory pointed to by the file descriptor in the many `*at` syscalls. Fortunately, the `/proc` directory exposes all information required to properly resolve both types of paths within another process, which `maybe` now does.
> 
> The downside of this approach is that it isn't portable, so I have decided to drop BSD support and make `maybe` Linux-only. This was not a very hard decision though, as support for Free/OpenBSD was shaky at best already (no tracing of subprocesses) and Linux will be the platform of choice for the vast majority of the target audience anyway.

## 2016-05-15 15:33: comment

on #13 Consider Frida ([on GitHub](https://github.com/p-e-w/maybe/issues/13#issuecomment-219292508))

> Closing, as `maybe` is too heavily invested in python-ptrace by now to seriously consider switching to another system.

## 2016-05-15 15:29: comment

on #3 Support OS X ([on GitHub](https://github.com/p-e-w/maybe/issues/3#issuecomment-219292302))

> Looks as if OS X support isn't going to happen in the end. python-ptrace is unmaintained upstream and is therefore unlikely to support OS X, ever. :disappointed:

## 2016-04-23 13:27: comment

on #23 Upstream syscall signatures to python-ptrace ([on GitHub](https://github.com/p-e-w/maybe/issues/23#issuecomment-213742815))

> Over the past two months, I have worked with Victor Stinner, the creator of python-ptrace, to add **all** Linux syscall signatures to python-ptrace. Today, version 0.9 of python-ptrace was released on PyPI with this and other improvements. As a result, `maybe` has lost over 100 lines of code :fireworks:

## 2016-04-17 16:12: comment

on #26 Modularize syscall filters ([on GitHub](https://github.com/p-e-w/maybe/issues/26#issuecomment-211050620))

> This is now fully implemented.

## 2016-04-17 16:08: comment

on #31 Improved the security warning ([on GitHub](https://github.com/p-e-w/maybe/pull/31#issuecomment-211049959))

> The wording in this PR has several spelling and grammar issues; however, I agree that this information should be in the README so I have added it in https://github.com/p-e-w/maybe/commit/de0a380420831e1306b8f56c0b254fa785d6a077.
> 
> Thank you for pointing this out :+1:

## 2016-04-15 16:56: comment

on #30 Add shell completion files ([on GitHub](https://github.com/p-e-w/maybe/issues/30#issuecomment-210545817))

> Two potential issues:
> 1. Installing to `/etc/bash_completion.d/` requires root privileges. This means it won't work with `pip install --user` or virtualenv installs, which is quite a pity.
> 2. If we don't use argcomplete, we have to manually write and maintain completers for all command line options. I favor the automatic approach.

## 2016-04-14 16:59: comment

on #30 Add shell completion files ([on GitHub](https://github.com/p-e-w/maybe/issues/30#issuecomment-210048762))

> I found `sudo`'s completion file: https://github.com/scop/bash-completion/blob/master/completions/sudo. Also, `complete -p` gives
> 
> ```
> complete -F _root_command sudo
> ```
> 
> similar to what you discovered. I have searched the web in vain for more details on parameters like `_command` and `_root_command`, however. As usual, advanced bash stuff is totally arcane. The output of `help complete` is ridiculously lacking. But even so, your insight already gets us 90% of what we want. :+1:
> 
> There is just one problem: It does not seem to be possible to specify the simple command `complete -F _command maybe` from argcomplete! A hybrid completion file that invokes both argcomplete and complete might be needed.
> 
> ---
> 
> Had a look at Click too (which was also new to me). It has some nice ideas, but also a big red flag:
> 
> > Click is internally based on optparse instead of argparse. This however is an implementation detail that a user does not have to be concerned with.
> 
> No offense to the author, but I strongly disagree. optparse has been deprecated since Python 2.7. It might very well be removed in a future Python version. If that happens, and Click does not get fixed, `maybe` will stop working. I much prefer argparse + argcomplete.

## 2016-04-12 18:38: comment

on #30 Add shell completion files ([on GitHub](https://github.com/p-e-w/maybe/issues/30#issuecomment-209046642))

> argcomplete looks fantastic – I had no idea something like this existed! From the documentation, it seems that it will take care of option completion automatically, which leaves only completion of the command to be implemented. I'm still unsure how to best approach this, as argcomplete's `FilesCompleter` is not the right tool for the job. I tried to locate `sudo`'s bash completion file, but no luck so far.
> 
> In any case, argcomplete definitely looks like the way to go. :+1:

## 2016-04-11 17:59: comment

on #30 Add shell completion files ([on GitHub](https://github.com/p-e-w/maybe/issues/30#issuecomment-208476968))

> No, and in fact I have no clue how to achieve it yet :wink:
> 
> I'd be very happy to accept a pull request for this issue. Looking at `sudo` is probably a good place to start, since it's the exact same use case: Running a command with different privileges. Eventually, we probably want completion for `maybe`'s command line arguments as well (like `--list-only`, more to come), but for now, making `sudo`-like command completion work would be a big step forward already.
> 
> Or we can just wait for everyone to migrate to fish instead... :fish: :smile:

## 2016-04-10 12:16: comment

on #30 Add shell completion files ([on GitHub](https://github.com/p-e-w/maybe/issues/30#issuecomment-207975844))

> @sanketplus: Here is the basic problem (bash):
> 
> ```
> $ sudo reb    --> PRESS TAB KEY
> $ sudo reboot
> $ maybe reb   --> PRESS TAB KEY
> $ maybe reb
> ```
> 
> bash supports programmable completion. A completion script needs to be added so bash knows that `maybe` expects another command as its argument, and can complete accordingly.
> 
> Other shells handle completion differently. Notably, fish appears to draw from `PATH` everywhere so the above works as expected already.

## 2016-04-10 12:09: comment

on #29 Enforce PEP8 compliance via CI ([on GitHub](https://github.com/p-e-w/maybe/issues/29#issuecomment-207972890))

> Implemented.

## 2016-04-04 17:35: issue

#30 Add shell completion files ([on GitHub](https://github.com/p-e-w/maybe/issues/30))

> (empty)

## 2016-04-04 17:32: issue

#29 Enforce PEP8 compliance via CI ([on GitHub](https://github.com/p-e-w/maybe/issues/29))

> Requires fixing indentation problems in `syscall_filters.py` first.

## 2016-04-04 17:29: comment

on #22 Add tests and CI ([on GitHub](https://github.com/p-e-w/maybe/issues/22#issuecomment-205406543))

> CI has been set up and some basic tests added. More to come.

## 2016-04-04 17:26: comment

on #20 Support for --help and --version arguments ([on GitHub](https://github.com/p-e-w/maybe/issues/20#issuecomment-205405214))

> Simple command line parsing has now been added, supporting both `--help` and `--version`.

## 2016-04-04 17:16: comment

on #28 ([on GitHub](https://github.com/p-e-w/maybe/pull/28#issuecomment-205400147))

> I appreciate you taking the time to make these changes. Alas, I don't think I actually want localization at this point, and likely not in the future either. Localization adds enormous overhead and clutter to the repo, because we would have to ship translation files for each language and keep them updated. There are many changes coming up that would obsolete the translation immediately, and I for one prefer a program with English language output to one with incomplete and inconsistent translations.
> 
> `maybe` is a system tool, which often are not localized. I want to keep things as small, clean and clutter-free as possible, because the focus needs to be on _correctness_ of the core functionality, not additional features.
> 
> As for the other points raised by your PR:
> - `maybe` uses py.test + tox for testing. I dislike Python's `unittest` builtin because it adds needless boilerplate. Just run `tox` to run the tests with coverage.
> - Modularizing `syscall_filters.py` is a good idea and something that I am already working on (https://github.com/p-e-w/maybe/issues/26). I will keep filters and formatting together, though, and create a separate module for each concern (such as "delete" etc.). This will make it possible to allow some operations to pass via command line switches.
> - I would be thrilled to see `maybe` packaged natively for some distros, but packaging files do not belong in the repo IMO. Distros typically maintain packaging metadata on their own servers and pull in the sources from a git tag as part of the build process. As with translation files, having packaging data in the core repo would just add noise to the directory and commit log that I am doing everything to avoid.
> 
> Thanks again for your efforts. Sorry this cannot be merged.

## 2016-03-05 13:12: comment

on #14 Error tracing process: ptrace(cmd=1, pid=31271, 140728292737024L, 0) error #5: Input/output error ([on GitHub](https://github.com/p-e-w/maybe/issues/14#issuecomment-192640569))

> So the problem is in formatting an argument. It's calling `readCString` so we might be reading out of bounds here.
> 
> Unfortunately, I cannot tell which syscall is the problem from the trace alone. To get closer to fixing this, could you add
> 
> ``` python
> print(syscall.name)
> print(syscall.format())
> ```
> 
> right after https://github.com/p-e-w/maybe/blob/master/maybe/maybe.py#L107 and then post the full output? Note that while `syscall.format()` includes the name, it will also try to format the arguments so will likely fail on the crucial final syscall.

## 2016-03-05 12:58: comment

on #27 What about looking into network operations as well? ([on GitHub](https://github.com/p-e-w/maybe/issues/27#issuecomment-192639346))

> My goal is for `maybe` to block all operations that can make permanent modifications to the system. Socket calls do not fall under that category. However, I am looking into options for implementing https://github.com/p-e-w/maybe/issues/26 using a plugin architecture, which would enable network blocking via filter plugins.

## 2016-02-28 19:27: issue

#26 Modularize syscall filters ([on GitHub](https://github.com/p-e-w/maybe/issues/26))

> It should be possible to selectively enable/disable groups of syscall filters, e.g. to permit a program to move files, but not to delete them.

## 2016-02-28 19:23: comment

on #14 Error tracing process: ptrace(cmd=1, pid=31271, 140728292737024L, 0) error #5: Input/output error ([on GitHub](https://github.com/p-e-w/maybe/issues/14#issuecomment-189927275))

> Could you comment the exception handling around https://github.com/p-e-w/maybe/blob/master/maybe/maybe.py#L157 and then rerun so we can get the full stacktrace?
> 
> Be warned that this might allow blocked syscalls to execute (unless you keep the `finally` clause), so only do it if you are OK with the command running without `maybe`.

## 2016-02-28 19:14: comment

on #24 terminfo database problem ([on GitHub](https://github.com/p-e-w/maybe/issues/24#issuecomment-189924254))

> A quick web search shows this to be a common issue, and the "fix" apparently consists of setting your `TERM` environment variable to `xterm-256color`.
> 
> I use Fedora myself so the root cause is likely Anaconda or your terminal. Perhaps Anaconda clears the `TERM` variable for some reason? Many terminal emulators (including GNOME Terminal, but _not_ Guake) set `xterm-256color` already, so this should not be necessary unless something overwrites the terminal default.

## 2016-02-28 18:59: comment

on #25 can this work in cygwin? ([on GitHub](https://github.com/p-e-w/maybe/issues/25#issuecomment-189922675))

> Cygwin actually contains an [`strace` implementation](http://cygwin.com/cygwin-ug-net/strace.html). Since `maybe`, like `strace`, relies on ptrace, at least in theory `maybe` could work under Cygwin.
> 
> I have no way to test this though, because I do not have access to a Windows machine.

## 2016-02-20 09:19: comment

on #5 tracing errors in various programs ([on GitHub](https://github.com/p-e-w/maybe/issues/5#issuecomment-186548331))

> Second error is a duplicate of https://github.com/p-e-w/maybe/issues/14.

## 2016-02-20 09:15: comment

on #20 Support for --help and --version arguments ([on GitHub](https://github.com/p-e-w/maybe/issues/20#issuecomment-186547262))

> Reopening.
> 
> I did not say I won't add `--version` and `--help`. What I said is that supporting these two arguments alone does not justify adding command line parsing. Currently, command line interface standards don't apply to `maybe` because `maybe` does not have a command line interface. If it ever gets one, these two arguments will surely be supported.

## 2016-02-19 19:42: comment

on #23 Upstream syscall signatures to python-ptrace ([on GitHub](https://github.com/p-e-w/maybe/issues/23#issuecomment-186373107))

> The utility functions `get_syscall_register` and `get_return_value_register` should also be upstreamed.

## 2016-02-19 19:41: issue

#23 Upstream syscall signatures to python-ptrace ([on GitHub](https://github.com/p-e-w/maybe/issues/23))

> Moving signatures to upstream where they belong could dramatically reduce clutter in `syscall_filters.py`.

## 2016-02-19 19:36: issue

#22 Add tests and CI ([on GitHub](https://github.com/p-e-w/maybe/issues/22))

> Tests could be as simple as coreutils covering all file system operations and comparing `maybe`'s output with a sample file.

## 2016-02-19 19:33: comment

on #20 Support for --help and --version arguments ([on GitHub](https://github.com/p-e-w/maybe/issues/20#issuecomment-186370554))

> Simplicity is a virtue, and parsing command line arguments just to support `--version` is definitely overkill. "Help" can be found by running `maybe` without arguments. `maybe` is "verbose" by default.
> 
> If `maybe` ever needs command line arguments that actually do something (I hope not), I will surely add `--version` and `--help` as well. Until then, no.

## 2016-02-19 19:23: comment

on #21 Fix p-e-w/maybe#10 : Path output error due to chdir ([on GitHub](https://github.com/p-e-w/maybe/pull/21#issuecomment-186367986))

> Thank you for giving this a try. Issue #10 is certainly very important as it leads to wrong information being displayed. However, I do not feel that the approach in this PR is viable.
> 
> It is easy to construct cases where `currentPath` will not actually be the current path. `unlinkat` can be called with _any_ value for `dirfd`, which might come from anywhere, e.g. a call to `openat` made long ago, with many other `openat` calls in between. As such, while your algorithm gives the correct result for the trivial example where `openat` on the directory immediately precedes `unlinkat` on the file, it is not a general solution.
> 
> `chdir`, another source of relative path changes, is also not handled. `getcwd` will give you `maybe`'s working directory, not that of the subprocess. Note also that `operation` is purely for display purposes and should not be parsed, as doing so will break if the output format changes.
> 
> You may now wonder what I think is the _correct_ way to handle relative paths :8ball:... I'm already working on that and my idea involves handling `chdir` to keep track of working dir changes (so all calls without `dirfd` can be processed correctly) and resolving `dirfd` for calls where it is present. Should be finished this weekend I hope :four_leaf_clover:
> 
> ---
> 
> P.S.: I again see many formatting problems in your code. I strongly recommend a modern code editor like Atom with the [linter-flake8](https://atom.io/packages/linter-flake8) plugin, which will take care of those for you as you type.

## 2016-02-14 12:50: comment

on #19 Thank you! ([on GitHub](https://github.com/p-e-w/maybe/issues/19#issuecomment-183882871))

> :smile:

## 2016-02-14 12:46: comment

on #15 detection for mknod pipes ([on GitHub](https://github.com/p-e-w/maybe/pull/15#issuecomment-183882714))

> Merged! :fireworks: Thank you very much for this! :elephant:
> 
> You seem to know quite a bit about syscalls. My goal with `maybe` is to block everything that could make permanent changes to the system. Are there any other calls we are currently letting through that fall into that category?
> 
> Another thing: Where did you find the signatures for `mknod` and `mknodat`? Some Linux online manpages list another parameter, `dev_t dev`.

## 2016-02-14 07:45: comment

on #15 detection for mknod pipes ([on GitHub](https://github.com/p-e-w/maybe/pull/15#issuecomment-183843896))

> The easiest way to squash is usually doing a **soft** reset to the base commit (last commit before yours)
> 
> ```
> git reset --soft HASH_OF_BASE_COMMIT
> ```
> 
> Then you are free to simply write a single new commit as you choose.

## 2016-02-14 07:33: review comment

on #15 detection for mknod pipes, file maybe/syscall_filters.py ([on GitHub](https://github.com/p-e-w/maybe/pull/15#discussion_r52838997))

> What about `S_IFSOCK`?

## 2016-02-14 07:32: review comment

on #15 detection for mknod pipes, file maybe/syscall_filters.py ([on GitHub](https://github.com/p-e-w/maybe/pull/15#discussion_r52838983))

> Typo (`charcter`)

## 2016-02-13 15:00: comment

on #15 detection for mknod pipes ([on GitHub](https://github.com/p-e-w/maybe/pull/15#issuecomment-183683634))

> Apart from my last two remarks this seems ready to merge. :+1: When those are fixed, please squash the commits and rebase on top of current master.

## 2016-02-13 14:57: review comment

on #15 detection for mknod pipes, file maybe/syscall_filters.py ([on GitHub](https://github.com/p-e-w/maybe/pull/15#discussion_r52828849))

> Could you add these too? The last remaining case, Unix domain sockets, seem to leave a persistent inode also.

## 2016-02-13 14:53: review comment

on #15 detection for mknod pipes, file maybe/syscall_filters.py ([on GitHub](https://github.com/p-e-w/maybe/pull/15#discussion_r52828797))

> It seems that this entire function can be reduced to
> 
> ``` python
> return None if (format_mknod(path, type) is None) else 0
> ```
> 
> which has the added benefit that if support for other types is added to `format_mknod` nothing has to be changed here.

## 2016-02-13 14:44: comment

on #18 remove 'remove' call filter ([on GitHub](https://github.com/p-e-w/maybe/pull/18#issuecomment-183679273))

> Merged! I love reducing the line count while maintaining functionality :+1:

## 2016-02-13 08:09: comment

on #15 detection for mknod pipes ([on GitHub](https://github.com/p-e-w/maybe/pull/15#issuecomment-183624122))

> Your point about some Linux stdlib calls being syscalls on BSD is very interesting. I was not aware of this and simply chose to err on the side of caution, adding all relevant calls from the `(2)` and `(3)` manpages. It seems now that at least `remove` needs not be blocked at all, as it is a higher-level library function in both Linux and FreeBSD.

## 2016-02-13 08:00: review comment

on #15 detection for mknod pipes, file maybe/syscall_filters.py ([on GitHub](https://github.com/p-e-w/maybe/pull/15#discussion_r52824991))

> When we return a value other than `None`, the syscall will be suppressed. This should only happen if we log the call, which we don't in all cases (compare `format`/`substitute_open`).

## 2016-02-13 07:57: review comment

on #15 detection for mknod pipes, file maybe/syscall_filters.py ([on GitHub](https://github.com/p-e-w/maybe/pull/15#discussion_r52824960))

> Instead of having a separate method, call `format_mknod` with `S_IFIFO` :sunglasses:

## 2016-02-13 07:51: review comment

on #15 detection for mknod pipes, file maybe/syscall_filters.py ([on GitHub](https://github.com/p-e-w/maybe/pull/15#discussion_r52824897))

> Instead of this, it might make more sense to simply check whether the path exists and return `None` if it does, as `mknod` will fail anyway in this case and we need not intercept it.

## 2016-02-13 07:43: comment

on #17 Update virtualenv link ([on GitHub](https://github.com/p-e-w/maybe/pull/17#issuecomment-183616839))

> Hi, the [virtualenv GitHub repo](https://github.com/pypa/virtualenv) gives the same URL that I do. Any reference for your proposal being the "official" homepage?

## 2016-02-11 20:16: comment

on #15 detection for mknod pipes ([on GitHub](https://github.com/p-e-w/maybe/pull/15#issuecomment-183046164))

> As for the PEP8 error concerning indentation in `SYSCALL_FILTERS`, I ignored that on purpose because indenting there would just create a lot of useless whitespace at the start of hundreds of lines.

## 2016-02-11 20:14: comment

on #15 detection for mknod pipes ([on GitHub](https://github.com/p-e-w/maybe/pull/15#issuecomment-183045569))

> > I checked for persistence of named pipes and it seems they behave like regular files only. Means they exist permanently on disk.
> 
> Whoa... you're right. What I meant is that data passing though named pipes does not persist, but you are correct in pointing out that the _node_ still remains, and can affect other programs by making future calls to `mknod` fail. This means we _definitely_ need to block `mknod` & friends!
> 
> I've added a few comments to your code. Once those are addressed this PR should be looking pretty good :+1:

## 2016-02-11 20:03: review comment

on #15 detection for mknod pipes, file maybe/syscall_filters.py ([on GitHub](https://github.com/p-e-w/maybe/pull/15#discussion_r52658587))

> Just like in `format_open`, we should only log if an actual action would be taken, that is if the path does not exist (as otherwise the call will simply fail).

## 2016-02-11 19:58: review comment

on #15 detection for mknod pipes, file maybe/syscall_filters.py ([on GitHub](https://github.com/p-e-w/maybe/pull/15#discussion_r52657790))

> The color should be cyan just as it is for the existing create file/directory/link output.

## 2016-02-10 20:45: issue

#16 Block all syscalls that might permanently modify the system ([on GitHub](https://github.com/p-e-w/maybe/issues/16))

> Among others:
> - `utime`, `utimes`
> - `futimes`, `lutimes`
> - `utimensat`, `futimens`

## 2016-02-10 20:38: comment

on #14 Error tracing process: ptrace(cmd=1, pid=31271, 140728292737024L, 0) error #5: Input/output error ([on GitHub](https://github.com/p-e-w/maybe/issues/14#issuecomment-182573778))

> Thank you for reporting this, can you reproduce either of these errors without running as a superuser (with different commands, probably, as these two require root)?

## 2016-02-10 20:23: comment

on #15 detection for mknod pipes ([on GitHub](https://github.com/p-e-w/maybe/pull/15#issuecomment-182567792))

> Thank you for looking into this. There is a lot of complexity surrounding Unix special files, and some care is needed to make sure we do the right thing here.
> 
> First, named pipes are not persistent and calling `mknod` on an existing path will simply fail with `EEXIST`, so creating a named pipe with `mknod` (or `mknodat`, `mkfifo`, `mkfifoat`) cannot actually make any permanent change to the system. I therefore do not think that this is an action that `maybe` should block.
> 
> Things are a bit different with character and block files. Technically, it would be possible for the underlying device driver to translate operations on special files to disk writes on a normal file system. I do not know whether such a driver actually exists. Most programs don't need to create special files so blocking these calls should not interfere with proper operations usually. If my understanding is correct it might be a good idea to indeed block such calls, but I would appreciate some input on this from someone who can explain the details a little better.
> 
> In any case, there is a more dangerous invocation of `mknod` that we should handle first: Reading the manpages I was surprised to see that `mknod`, with the `S_IFREG` type, can apparently also be used to create an _ordinary disk file!_ I have no idea why a process would call `mknod` instead of `open` in this case, but this is definitely a loophole allowing an operation that `maybe` is supposed to prevent.
> 
> I will need a few days to think this over. Again, thank you for pointing me in this direction with your PR.
> 
> As a side note, I try to keep all code in this repository PEP8-compliant, which your PR is currently not. A tool like Flake8 can fix this for your automatically.

## 2016-02-09 20:05: comment

on #11 Be able to call Aliases as well ([on GitHub](https://github.com/p-e-w/maybe/issues/11#issuecomment-182037731))

> Thank you for bringing this up; there is actually a bit more to this issue than it may seem.
> 
> Aliases are managed by the shell, for example using bash's `alias` mechanism. Running an alias is therefore easily accomplished with e.g.
> 
> ```
> maybe bash -c "alias"
> ```
> 
> What you are asking for is for `maybe` to do this automatically.
> 
> There are two ways this could work: The first would involve `maybe` detecting the shell and parsing its aliases to determine which command to actually run. I don't like the sound of that as it would add a lot of complexity on top of what we are currently doing.
> 
> The other approach is `maybe` _always_ invoking the shell, that is, wrapping every command with something like `bash -c`. This would also add some boilerplate as we cannot just use bash but have to detect the shell first, which isn't pretty either, but there is another problem: If commands are always launched using the shell, every invocation of `maybe` will result in the actual command being invoked as a subprocess of the shell, and python-ptrace does not support tracing subprocesses on FreeBSD and OpenBSD, so we would essentially lose support for these platforms entirely and be reduced to Linux only.
> 
> Alternative suggestions and thoughts are very welcome. It seems that `sudo` does the right thing, I'd be interested to know how. I just glanced through the source code but the magic puzzle piece appears to elude me.

## 2016-02-09 19:48: comment

on #9 bash: program: No such file or directory ([on GitHub](https://github.com/p-e-w/maybe/issues/9#issuecomment-182029507))

> I'm closing this as the problem seems to have been solved for the OP and the original issue cannot be determined anymore.

## 2016-02-07 18:02: comment

on #5 tracing errors in various programs ([on GitHub](https://github.com/p-e-w/maybe/issues/5#issuecomment-181067421))

> The first problem has been fixed in https://github.com/p-e-w/maybe/commit/7511ab9fb6bfdaa6704a3b63fd69d53d7674da56. Please update `maybe` to 0.3.0.
> 
> As for the second error, I am currently in the dark about that one.

## 2016-02-07 17:58: comment

on #7 Error tracing process: invalid literal for int() with base 0 .... ([on GitHub](https://github.com/p-e-w/maybe/issues/7#issuecomment-181065723))

> Fixed in https://github.com/p-e-w/maybe/commit/7511ab9fb6bfdaa6704a3b63fd69d53d7674da56. Please update `maybe` to version 0.3.0.

## 2016-01-30 19:37: comment

on #4 If an uncaught exception occurs in get_operations, all following syscalls get executed ([on GitHub](https://github.com/p-e-w/maybe/issues/4#issuecomment-177281848))

> Fixed in https://github.com/p-e-w/maybe/commit/4e80ecbbde820285c525261b99be732712bf7eb9.

## 2016-01-30 19:36: comment

on #2 Support FreeBSD and OpenBSD ([on GitHub](https://github.com/p-e-w/maybe/issues/2#issuecomment-177281753))

> Fixed in https://github.com/p-e-w/maybe/commit/d6ebbf6982a529d2724f0486492a0c5844e4f804.

## 2016-01-27 20:21: comment

on #1 Support Python 3 ([on GitHub](https://github.com/p-e-w/maybe/issues/1#issuecomment-175836006))

> Fixed in https://github.com/p-e-w/maybe/commit/c9469d8df5e50ca50dd135b82075daba46a2d174.

## 2016-01-27 18:56: issue

#4 If an uncaught exception occurs in get_operations, all following syscalls get executed ([on GitHub](https://github.com/p-e-w/maybe/issues/4))

> (empty)

## 2016-01-27 18:55: issue

#3 Support OS X ([on GitHub](https://github.com/p-e-w/maybe/issues/3))

> (empty)

## 2016-01-27 18:54: issue

#2 Support FreeBSD and OpenBSD ([on GitHub](https://github.com/p-e-w/maybe/issues/2))

> (empty)

## 2016-01-27 18:53: issue

#1 Support Python 3 ([on GitHub](https://github.com/p-e-w/maybe/issues/1))

> (empty)

# krill: his posts

14 posts by Weidmann, newest first. [All repositories](README.md)

## 2015-10-03 10:39: comment

on #8 Added user agent to make Reddit less cranky ([on GitHub](https://github.com/p-e-w/krill/pull/8#issuecomment-145235884))

> :+1: Thank you for pointing this out!
> 
> I just [switched krill's HTTP stuff from urllib to Requests](https://github.com/p-e-w/krill/commit/a1031ea42ae2073c5264eb2614dd08e968f01e3b) in order to fix #5, and incorporated the user agent in the process (with the format suggested by Wikipedia for bots).
> 
> Incidentally, urllib requests _do_ have a user agent set already (`Python-urllib`), but as mentioned in the document you linked to Reddit restricts clients keeping the default agent to encourage programs being more specific.

## 2015-10-03 10:30: comment

on #5 Is it possible to use authentication? ([on GitHub](https://github.com/p-e-w/krill/issues/5#issuecomment-145235653))

> Switched to Requests in https://github.com/p-e-w/krill/commit/a1031ea42ae2073c5264eb2614dd08e968f01e3b. Could you give it a try and confirm that authentication works now?

## 2015-09-12 07:28: comment

on #5 Is it possible to use authentication? ([on GitHub](https://github.com/p-e-w/krill/issues/5#issuecomment-139738350))

> @waynew: Did it work?

## 2015-09-12 07:21: comment

on #6 color configuration ([on GitHub](https://github.com/p-e-w/krill/issues/6#issuecomment-139738097))

> I have no intention of implementing this, sorry. krill is supposed to be minimal above all else. Cosmetic configuration options do not fall under my definition of that I'm afraid.
> 
> Of course, there is always the source, which makes it almost as easy to change the colors as having an external config file would...

## 2015-09-12 07:15: comment

on #7 Windows 7 ([on GitHub](https://github.com/p-e-w/krill/issues/7#issuecomment-139737889))

> Duplicate of https://github.com/p-e-w/krill/issues/3.

## 2015-08-23 08:11: comment

on #5 Is it possible to use authentication? ([on GitHub](https://github.com/p-e-w/krill/issues/5#issuecomment-133798813))

> requests and urllib3 are both powerful, but they don't seem to allow one to specify credentials in the URL directly. How should credentials for a URL be encoded the the sources file?

## 2015-08-19 17:20: comment

on #4 Source specific filtering ([on GitHub](https://github.com/p-e-w/krill/pull/4#issuecomment-132700687))

> @kyokley: Your argument is sound. I now believe that per-source filtering can indeed provide a lot of value. I think the syntax
> 
> ```
> URL filter,filter;filter,filter
> ```
> 
> where `,` means **AND** and `;` means **OR** (and **AND** binds more strongly than **OR**), is relatively intuitive and most importantly backwards compatible with the current one.

## 2015-08-19 17:14: comment

on #4 Source specific filtering ([on GitHub](https://github.com/p-e-w/krill/pull/4#issuecomment-132698945))

> @ejamesbeckham-plt: Specifying multiple URLs is standard Python `argparse` syntax and clearly documented in the README. It cannot be changed without using a different library, and having more than one parameter with the same prefix would also break 30 years of command line tradition, so that's definitely a no go. As for source-specific filters, this is indeed not supported at the moment, as discussed in this issue.
> 
> Can you elaborate a bit what you mean by separator? The output _is_ separated, by a blank line, and has every item prefixed by a date. How would you like it to look (please file a separate issue for this)?
> 
> krill _does_ run on Mac. I've tested it multiple times in the standard OS X Terminal and it worked flawlessly. If you nevertheless experience problems on Mac, please file separate issues for those.
> 
> In fact, krill even works on Windows, if you have a proper terminal emulator and a curses implementation such as that provided by Cygwin. It does not work in the Windows "command prompt", but the same is true for just about every other native *NIX program.

## 2015-08-19 16:58: comment

on #5 Is it possible to use authentication? ([on GitHub](https://github.com/p-e-w/krill/issues/5#issuecomment-132695090))

> Authentication (I assume you are talking about basic HTTP AUTH) is currently not supported as `urllib` does not support specifying credentials as part of the URL. I've been trying to find a Python library that allows this but without success, so this would have to be added either through an `AbstractBasicAuthHandler` or by switching to a more powerful library (suggestions welcome!).

## 2015-08-18 17:35: comment

on #4 Source specific filtering ([on GitHub](https://github.com/p-e-w/krill/pull/4#issuecomment-132290279))

> Parsing does not have to be complex because as I said I do not intend to support arbitrary Boolean circuits. The simple rule "**AND** binds more strongly than **OR**" covers every practical use case, which is pretty much what we have already, plus the option to **AND** some patterns together (no parentheses though). By dropping some flexibility that nobody really needs (can you think of a real-world use case for a `A and (B or C)` pattern?) we can keep things minimal yet powerful.
> 
> The more I look at it the clearer it becomes that whitespace as a pattern separator is not an acceptable option. The use case `new horizons` is far too common to force people to write it as `new\shorizons`, which by the way isn't even equivalent. Look at this, however:
> 
> ```
> https://twitter.com/nasa new horizons,pluto;orion;iss,atv
> ```
> 
> Even without any instructions, it is pretty obvious what is being filtered for and what the operators mean. Yes, the comma has a special meaning in some regexes, but none of these I can see having any use for filtering news items. The guiding principle has to be to never require regular expression syntax for standard searches, which whitespace separation certainly falls under.
> 
> ## 
> 
> Of course, any of this would come at the price of _some_ increase in complexity and quite a bit of additional explanation needed. Stepping back from the issue, I wonder if it is worth it at all, and indeed if per-source filters have any appreciable benefit. Please share your thoughts here, can you actually think of a common use case for these? I do want to keep krill minimal and elegant above all else and I'm not sure I am convinced of the value of this feature anymore.

## 2015-08-16 05:36: comment

on #4 Source specific filtering ([on GitHub](https://github.com/p-e-w/krill/pull/4#issuecomment-131491958))

> Thank you for your interest!
> 
> I have considered implementing source-specific filters from the start and I really like the idea of having them be part of the source file. Unfortunately, the proposed implementation breaks some things in its current state. Note that `_read_file` is also used for loading the filters file, in which case a `list`, not `dict`, is expected, so this simply throws an error if a filters file is loaded (an option I definitely want to keep, as it's certainly the more common use case).
> 
> The parsing of source lines into source + filters should therefore happen after loading the lines from the file. This has the additional advantage that sources passed inline with `-s` can be processed as well, allowing per-source specifications on the command line.
> 
> Another enhancement that I've been pondering for a while is allowing users to combine filters with **AND** in addition to the current **OR**. People might want to filter out items containing both _NASA_ and _Pluto_ in whatever order and no matter how far apart. My idea was to split filter strings on a delimiter and assume all items to be linked by **AND**, while retaining the **OR** linking between filter lines, which should allow for very flexible specifications (though not arbitrary Boolean operations). The delimiter to be used is a crucial decision. I feel that using space as a delimiter might not be optimal, as it's very common to have a filter like "new horizons", which by your code would be considered two filters unless the space is escaped somehow (e.g. by replacing it with its Unicode code point). Space definitely _should_ be used to separate the URL from the filter list, because it is just about the only character that cannot be part of a URL. ~~For the list itself, how about using commas `,` to link filters with **AND** and semicolons `;` for **OR** (the role taken by line breaks in the filters file)? We could then also have commas as **AND** separators in the filters file and provide much more powerful filtering everywhere.~~
> 
> **Update:** Scratch the above. I just realized that commas are used in regexes like `.{1,3}`. Is this a problem or are such regexes useless as real-world text filters anyway?

## 2015-08-12 18:24: comment

on #3 Curses/Blessings unsupported on windows ([on GitHub](https://github.com/p-e-w/krill/issues/3#issuecomment-130401179))

> Thank you for the input. I do not have access to a Windows machine so supporting Windows is not really on my agenda, but I hear there are proper terminal emulators for Windows too (e.g. one based on PuTTY) that have no problem with ANSI escape codes. Alternatively, Cygwin has a curses implementation that should work as well.
> 
> I don't quite understand why blessings requires curses in the first place though. What little terminal features it offers could easily be provided with raw escape sequences.

## 2015-08-09 16:56: comment

on #2 throws error with opml ([on GitHub](https://github.com/p-e-w/krill/issues/2#issuecomment-129216905))

> It seems that the feed, not the OPML is the actual issue here.
> 
> Can you post the OPML file in question? If you do not want to make it public, you can also send it to me by mail (find my email by cloning this repo and running `git log`). Alternatively, you could also debug it yourself by looking for which feed URL it throws the error.

## 2015-08-09 16:42: comment

on #1 OPML i/o ([on GitHub](https://github.com/p-e-w/krill/issues/1#issuecomment-129214848))

> OPML import is [now supported](https://github.com/p-e-w/krill/commit/e400e1152b398137fb5f72a66853718100e25cbb) in the latest version 0.3.0!
> 
> To use it, just load a sources file with the `-S` option as usual. If the filename ends with `.opml`, krill will process it as an OPML list and import all XML URLs automagically :fireworks:
> 
> Let me know if anything doesn't work as expected.

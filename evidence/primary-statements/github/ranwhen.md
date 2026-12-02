# ranwhen: his posts

6 posts by Weidmann, newest first. [All repositories](README.md)

## 2016-12-11 05:26: comment

on #4 Access to oldest log (fix proposed) - Ubuntu 16.04 ([on GitHub](https://github.com/p-e-w/ranwhen/issues/4#issuecomment-266264275))

> Not sure if that's actually a fix. If `wtmp` log rotation works as I expect, `/var/log/wtmp.1` would actually be missing the most recent login entries. Please correct me if I've misunderstood.

## 2013-06-04 18:22: comment

on #3 Run on mac os ([on GitHub](https://github.com/p-e-w/ranwhen/issues/3#issuecomment-18928846))

> It's currently looking pretty bleak then. My only advice is you could try to install a custom version of `last`, maybe by compiling from source the version Linux uses.
> 
> Alternatively, ranwhen could parse the data file used by last (`wtmp`) directly. That would requite a major upgrade to ranwhen, though.

## 2013-06-03 15:26: comment

on #3 Run on mac os ([on GitHub](https://github.com/p-e-w/ranwhen/issues/3#issuecomment-18848981))

> I don't have a Mac myself so I can't test it... in principle, ranwhen should work on any platform that provides `last`.

## 2013-05-28 16:00: comment

on #2 Updated readme: Python >= 3.2 ([on GitHub](https://github.com/p-e-w/ranwhen/pull/2#issuecomment-18560503))

> Merged, thanks.

## 2013-05-27 15:27: comment

on #2 Updated readme: Python >= 3.2 ([on GitHub](https://github.com/p-e-w/ranwhen/pull/2#issuecomment-18503777))

> Should also be updated in the source file itself

## 2013-05-09 05:16: issue

#1 Find a way to make ranwhen work on Arch ([on GitHub](https://github.com/p-e-w/ranwhen/issues/1))

> Arch Linux seems to not have the pseudo user "reboot" log in on each system start, despite this behavior being documented in Arch's `last` manpage.

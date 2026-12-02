# GTKDarkThemeVariantSetter: his posts

16 posts by Weidmann, newest first. [All repositories](README.md)

## 2017-09-30 05:16: comment

on #10 Avoid short lag when switching tabs ([on GitHub](https://github.com/p-e-w/GTKDarkThemeVariantSetter/pull/10#issuecomment-333284609))

> I no longer have Sublime Text installed on my system so I can't test this, but it looks reasonable. Thanks!

## 2017-03-05 03:26: comment

on #9 Does not effect menu color ([on GitHub](https://github.com/p-e-w/GTKDarkThemeVariantSetter/issues/9#issuecomment-284202373))

> That's because Sublime uses GTK+ 2, which doesn't support theme variants at all. The window manager has nothing to do with either GTK+ 2 or 3, so GTK+ 3 sets the `GTK_THEME_VARIANT` window property to `dark` when a dark theme is used to instruct the window manager to draw dark decorations. The same can be done for GTK+ 2 windows, which is exactly what this package does.
> 
> The menu, however, is part of the client area and subject to the GTK+ theme. GTK+ 2 themes don't have light/dark variants, so you have a choice to either hide the menu bar or use a GTK+ 2 theme that is dark by default.

## 2016-05-29 18:21: comment

on #8 ([on GitHub](https://github.com/p-e-w/GTKDarkThemeVariantSetter/issues/8#issuecomment-222374888))

> Since the plugin works fine with Adwaita, I suspect that the fault lies with Arc somehow. Unfortunately, the only thing I know about GTK+ themes is that the underlying API changes every six months so I'm afraid that's all I can say here. :disappointed:

## 2016-05-29 18:16: comment

on #2 IndexError: list index out of range in get_pid_from_window_id ([on GitHub](https://github.com/p-e-w/GTKDarkThemeVariantSetter/issues/2#issuecomment-222374631))

> Fixed in https://github.com/p-e-w/GTKDarkThemeVariantSetter/pull/7.

## 2016-05-29 18:12: comment

on #4 Fixed uncommon index out of range issue ([on GitHub](https://github.com/p-e-w/GTKDarkThemeVariantSetter/pull/4#issuecomment-222374460))

> Closing in favor of the simpler solution https://github.com/p-e-w/GTKDarkThemeVariantSetter/pull/7.

## 2016-05-29 18:11: comment

on #7 Fix error when a window ID doesn't have a _NET_WM_PID ([on GitHub](https://github.com/p-e-w/GTKDarkThemeVariantSetter/pull/7#issuecomment-222374388))

> Merged! Thanks for the fix & sorry for the delay. :+1:

## 2016-02-07 16:04: comment

on #6 Menubar still bright ([on GitHub](https://github.com/p-e-w/GTKDarkThemeVariantSetter/issues/6#issuecomment-181039276))

> This is impossible to fix because Sublime Text uses GTK+ 2, which does not support dark themes so only the title bar will change color, not any of the UI elements including the menu bar.

## 2015-09-12 07:13: comment

on #2 IndexError: list index out of range in get_pid_from_window_id ([on GitHub](https://github.com/p-e-w/GTKDarkThemeVariantSetter/issues/2#issuecomment-139737809))

> Thank you very much for posting those details, @erasmo-marin. However, I still do not understand what is happening here. As the output from your console commands shows, the approach works fine on your system. So what causes the Python code to fail?

## 2015-08-12 18:29: comment

on #2 IndexError: list index out of range in get_pid_from_window_id ([on GitHub](https://github.com/p-e-w/GTKDarkThemeVariantSetter/issues/2#issuecomment-130403251))

> I would really like to merge the proposed fix, but not without understanding what is actually going on (I still cannot reproduce). Could someone affected by this issue please post the output of the individual commands from the README?

## 2015-06-05 16:25: comment

on #2 IndexError: list index out of range in get_pid_from_window_id ([on GitHub](https://github.com/p-e-w/GTKDarkThemeVariantSetter/issues/2#issuecomment-109352396))

> @erasmo-marin: Could you please post the output of the individual commands that the script runs (explained in [this section](https://github.com/p-e-w/GTKDarkThemeVariantSetter#how-it-works)) so I can see what the issue is?

## 2015-05-17 15:45: comment

on #5 add subl3 to the list of supported program names ([on GitHub](https://github.com/p-e-w/GTKDarkThemeVariantSetter/pull/5#issuecomment-102816064))

> Merged! Thank you.

## 2015-05-17 15:43: comment

on #4 Fixed uncommon index out of range issue ([on GitHub](https://github.com/p-e-w/GTKDarkThemeVariantSetter/pull/4#issuecomment-102815961))

> How can I reproduce the issue? What exactly does `xprop` return?

## 2015-03-02 17:39: comment

on #3 For Mac ([on GitHub](https://github.com/p-e-w/GTKDarkThemeVariantSetter/issues/3#issuecomment-76759304))

> The basic problem is that features such as "dark themes" are intended to be enabled by the application that creates the window, in which case passing a simple flag is enough. Sublime Text does not allow interception of the window creation process, but it turns out there is a way to hack this _from outside_ using X.org properties. I doubt that such a possibility exists on Cocoa.

## 2014-10-14 08:05: comment

on #2 IndexError: list index out of range in get_pid_from_window_id ([on GitHub](https://github.com/p-e-w/GTKDarkThemeVariantSetter/issues/2#issuecomment-59003921))

> Hmm... `subl` is definitely on the list of supported executable names. The only advice I have to offer is to run the shell commands executed by the Python scripts "by hand" and look at their output to see where the problem lies.

## 2014-09-23 17:43: comment

on #2 IndexError: list index out of range in get_pid_from_window_id ([on GitHub](https://github.com/p-e-w/GTKDarkThemeVariantSetter/issues/2#issuecomment-56559897))

> What is the name of your Sublime Text executable?

## 2014-08-19 19:08: comment

on #1 Add subl to the program name ([on GitHub](https://github.com/p-e-w/GTKDarkThemeVariantSetter/issues/1#issuecomment-52683470))

> Implemented in https://github.com/p-e-w/GTKDarkThemeVariantSetter/commit/2e351a56557d1d51f27ea6bd8983ea4088dfdf53. Less than 40 minutes from request to fix :)

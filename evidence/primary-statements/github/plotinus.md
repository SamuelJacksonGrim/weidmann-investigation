# plotinus: his posts

61 posts by Weidmann, newest first. [All repositories](README.md)

## 2021-03-10 05:15: comment

on #47 DBus service not found ([on GitHub](https://github.com/p-e-w/plotinus/issues/47#issuecomment-794895085))

> Did you start the D-Bus service, as described in the README?

## 2021-01-23 04:56: comment

on #45 Plotinus isn't going to die, is it? ([on GitHub](https://github.com/p-e-w/plotinus/issues/45#issuecomment-765867328))

> Plotinus isn't dead, it's done. It does what I created it to do and I'm not aware of any major bugs.
> 
> Unfortunately, [GTK4 has dropped support for modules](https://github.com/p-e-w/plotinus/issues/35), which means Plotinus neither works nor can be made to work in its current form on GTK4. As you may imagine, this has somewhat curbed my enthusiasm for adding new features to Plotinus.
> 
> But Plotinus still works on GTK3 and should continue to do so, since the GTK3 API has been frozen for a long time. Vala likewise hasn't seen breaking changes in quite a while, so I don't expect any problems there either.

## 2018-10-26 05:43: comment

on #35 Implications of upstream dropping support for GTK3_MODULES ([on GitHub](https://github.com/p-e-w/plotinus/issues/35#issuecomment-433293170))

> Thank you for contributing to this discussion, @lestcape! Unfortunately, all of these options have severe downsides, not the least of them being that they would all essentially require a complete rewrite of Plotinus :disappointed:
> 
> I currently have no plans to port Plotinus to GTK4 at all. I'm happy with the way it works on GTK3 and chasing APIs just because they exist is not my cup of tea.
> 
> That being said, Plotinus is certainly not going away – because GTK3 isn't. So far, the main "feature" of GTK4 seems to be that it constitutes yet another giant API break, like GTK3 did back in 2011. Third-party developers are already pretty tired of throwing away perfectly functioning code just to keep up with the latest trend in API design. With GIMP and Inkscape still using GTK**2** and Firefox and LibreOffice only moving to GTK3 recently, I doubt any of them will be in a hurry to adopt GTK4 any time soon (not to mention that GTK4 hasn't even been released yet).
> 
> In summary, I fully expect GTK3 to remain the dominant GTK version for another 3-5 years at least. By the time this changes, it might well be that the above-mentioned designs have indeed made it into GTK core – at which point Plotinus will be no longer needed.

## 2018-09-08 11:50: comment

on #40 Failed to load module "appmenu-gtk-module" ([on GitHub](https://github.com/p-e-w/plotinus/issues/40#issuecomment-419636263))

> Apparently your system already has a GTK+ module set, whose path is overridden by the environment variable.
> 
> The solution is to remove the line from `/etc/environment`, then check the value of `GTK3_MODULES`, then set `GTK3_MODULES` to contain *both* Plotinus and whatever other path was already there by default.
> 
> Note also that there should not be any square brackets around the path.

## 2018-05-12 09:03: comment

on #37 Application Conflict ([on GitHub](https://github.com/p-e-w/plotinus/issues/37#issuecomment-388541392))

> > I noticed it doesn't work on Firefox-Nightly, Thunderbird-Nightly,
> 
> Those applications don't use GTK+ widgets, so there's nothing I can do about that.
> 
> > it works with GIMP-GTK3 branch however a keybinding for GIMP needs to be unset (Is it possible to supersede application keybindings?)
> 
> Overriding application keybindings sounds like a bad idea. Plotinus is an optional enhancement, over which application logic should always take precedence, otherwise some applications might not work correctly anymore. 
> 
> > I guess it doesn't work in LibreOffice
> 
> Yes, it does! (Assuming you are running a GTK+ 3.0 build.)

## 2018-02-25 10:16: comment

on #35 Implications of upstream dropping support for GTK3_MODULES ([on GitHub](https://github.com/p-e-w/plotinus/issues/35#issuecomment-368297962))

> Thank you *very* much for pointing this out!
> 
> I have posted a question to gtk-devel-list [here](https://mail.gnome.org/archives/gtk-devel-list/2018-February/msg00038.html), which already has received a reply from a GTK+ core developer.
> 
> The bottom line, if I understood the reply correctly, is that Plotinus will continue to work in GTK+ 3.0, but not in GTK+ 4.0 unless introspection APIs are added to GTK+, which would probably mean a complete rewrite of Plotinus.
> 
> I'm not sure yet what the best course of action is so I'll think about it for a while. Any updates will be posted to this issue thread.

## 2018-02-11 12:54: comment

on #34 Stuck in login loop after installation ([on GitHub](https://github.com/p-e-w/plotinus/issues/34#issuecomment-364749649))

> Please file an issue with the downstream Arch package. The problem is almost certainly there as Plotinus touches nothing even remotely related to login.

## 2018-02-11 12:46: comment

on #33 Installed but not launching ([on GitHub](https://github.com/p-e-w/plotinus/issues/33#issuecomment-364749146))

> Great to hear, closing this then!

## 2018-02-03 08:39: comment

on #32 add column for checkboxes/radiobuttons/menu icons ([on GitHub](https://github.com/p-e-w/plotinus/pull/32#issuecomment-362790966))

> These features look really cool at first, so it is with a heavy heart that I must tell you that I will not merge this PR. I had considered adding both check/radio indicators and icons myself in the past, and ultimately decided against it.
> 
> First, the radio buttons. Those just don't make sense when combined with a filterable list. The purpose of radio buttons is to represent a group of mutually exclusive options. Filtering and re-sorting destroys that group association, and can give the confusing impression that items from multiple radio groups are mutually exclusive, or that multiple radio buttons from the same group are active at the same time.
> 
> Menu item icons are something I associate with the early 2000s, and I believe it's for a good reason that GNOME hides them by default now. Menus are a list of text options. Action icons are for buttons. If this UI split had been clearer from the start, something like Plotinus might have been built into GTK+ years ago, since text = searchable.
> 
> This leaves only checkboxes then. I do see some value in indicating state for those, but I really don't like the idea of adding another column *just* for checkboxes. Also, indicating check but not radio state makes no sense. So overall, I prefer the layout to stay as it is now.
> 
> I really am very sorry to reject this effort so outright. It is for reasons such as these that the README request any additions be discussed in an issue before creating a PR.

## 2018-02-03 06:38: comment

on #33 Installed but not launching ([on GitHub](https://github.com/p-e-w/plotinus/issues/33#issuecomment-362785033))

> Looks like you are missing a leading slash: `usr/local/...` -> `/usr/local/...`.

## 2017-11-05 13:24: comment

on #31 Uninstalling Plotinus ([on GitHub](https://github.com/p-e-w/plotinus/issues/31#issuecomment-341972921))

> `sudo make install` installs 3 files: `libplotinus.so` (the GTK+ module), `plotinus` (the D-Bus service), and `com.worldwidemann.plotinus.gschema.xml` (the GSettings schema). If you delete these files, Plotinus is gone. The paths to these files should be in the output of `sudo make install`.

## 2017-09-30 03:36: comment

on #30 Updating Plotinus ([on GitHub](https://github.com/p-e-w/plotinus/issues/30#issuecomment-333280310))

> Just pull the changes from GitHub, repeat the build steps and you're done! 😃

## 2017-09-30 03:27: comment

on #29 Install problem ([on GitHub](https://github.com/p-e-w/plotinus/issues/29#issuecomment-333279788))

> @olejorgenb: I can't reproduce this. It works with Vala 0.34 on Ubuntu 16.10. Could you provide more details?

## 2017-06-25 14:23: comment

on #29 Install problem ([on GitHub](https://github.com/p-e-w/plotinus/issues/29#issuecomment-310905547))

> This is a Vala compiler bug, as evidenced by the fact that the error occurs in GCC, thus Vala generated invalid C code.
> 
> The good news is that the bug has already been fixed in Vala 0.34, so upgrading Vala should resolve the problem. Alternatively, if you are not interested in the D-Bus service, you can just compile from the `v0.2.0` tag which doesn't trigger the bug.

## 2017-06-04 05:15: comment

on #28 gnome doesnt start ([on GitHub](https://github.com/p-e-w/plotinus/issues/28#issuecomment-306018971))

> I'm closing this because it relates to an unofficial AUR package that I cannot support. Please report this problem to the package's maintainer, or, if you can also reproduce with manual installation, file a new issue here with more details.

## 2017-06-04 05:11: comment

on #25 Install as user (without root) ([on GitHub](https://github.com/p-e-w/plotinus/issues/25#issuecomment-306018830))

> @lestcape: Plotinus now [has a D-Bus API](https://github.com/p-e-w/plotinus#d-bus-api).

## 2017-05-28 05:42: comment

on #27 Not working in Eclipse ([on GitHub](https://github.com/p-e-w/plotinus/issues/27#issuecomment-304494346))

> Eclipse is not a GTK+ application. Plotinus supports only applications using the GTK+ 3 toolkit.

## 2017-05-27 05:03: comment

on #26 Unable to set hotkeys ([on GitHub](https://github.com/p-e-w/plotinus/issues/26#issuecomment-304428017))

> The correct syntax is
> 
> ```
> gsettings set com.worldwidemann.plotinus:/com/worldwidemann/plotinus/default/ hotkeys '["<Primary><Shift>P"]'
> ```
> 
> The double quotes need to be hidden from the shell, which is easiest to do by surrounding the entire argument with single quotes.

## 2017-05-13 19:06: comment

on #25 Install as user (without root) ([on GitHub](https://github.com/p-e-w/plotinus/issues/25#issuecomment-301268365))

> @bill-mavromatis: No idea, sorry. My knowledge of CMake is limited. What is the problem with `libplotinus.so` being placed in `~/.local/lib`?
> 
> @GNOME-IS-LIFE: Please don't do that.

## 2017-05-13 18:59: comment

on #13 Does not open in WINE (gtk3) ([on GitHub](https://github.com/p-e-w/plotinus/issues/13#issuecomment-301267899))

> Closing as invalid.

## 2017-05-13 18:55: comment

on #20 Submit to distro repos ([on GitHub](https://github.com/p-e-w/plotinus/issues/20#issuecomment-301267633))

> @JoshStrobl: Cool! 😎
> 
> You should use `GTK3_MODULES` instead of `GTK_MODULES` to avoid problems with GTK+ 2 applications. The accessibility issue mentioned in the packaging thread is a good example of how hard it is to get global environment variables right on Linux.

## 2017-05-06 05:37: comment

on #13 Does not open in WINE (gtk3) ([on GitHub](https://github.com/p-e-w/plotinus/issues/13#issuecomment-299617530))

> Reading a bit more about this, it appears that this feature of Wine is nothing more than a theme designed to emulate the GTK+ theme used. If that is indeed the case, there is no bug here.

## 2017-05-06 05:32: comment

on #24 Does not activate radio items ([on GitHub](https://github.com/p-e-w/plotinus/issues/24#issuecomment-299617319))

> Fixed! Thank you for reporting this important issue!

## 2017-04-29 14:53: comment

on #4 Make shortcut configurable ([on GitHub](https://github.com/p-e-w/plotinus/issues/4#issuecomment-298173743))

> I am happy to announce that not only is the shortcut now configurable, it is configurable *per application*!
> 
> See the README for details. Don't forget that building Plotinus now requires `sudo make install`.

## 2017-04-29 14:47: comment

on #12 Support start-of-word characters nonspaced ([on GitHub](https://github.com/p-e-w/plotinus/issues/12#issuecomment-298173398))

> I'm closing this as "won't fix" as I have realized I just don't want this behavior in Plotinus. Typing "file" should ***not*** match "Find In Line (Extended)".

## 2017-04-29 14:40: comment

on #16 Does not work in libreoffice 5.3 with notebookbar and hidden menubar ([on GitHub](https://github.com/p-e-w/plotinus/issues/16#issuecomment-298173035))

> I have pondered the issue some more and decided that this behavior is as intended. Plotinus makes searchable what you see. Thus I am closing this as "won't fix".

## 2017-04-29 14:37: comment

on #17 Not working in Gnumeric ([on GitHub](https://github.com/p-e-w/plotinus/issues/17#issuecomment-298172811))

> I have tested Plotinus with Gnumeric on Fedora 25 and found it working without problems. What distro and version of Gnumeric are you on?

## 2017-04-29 14:32: comment

on #5 Placement is wrong under wayland ([on GitHub](https://github.com/p-e-w/plotinus/issues/5#issuecomment-298172500))

> @fmoralesc: The Xorg issue is now fixed!
> 
> This was a tough nut to crack. Eventually I noticed that the problem disappeared when I made `PopupWindow` inherit from `Gtk.Dialog` instead of `Gtk.Window` (though that introduced other problems). In https://github.com/GNOME/gtk/blob/master/gtk/ui/gtkdialog.ui I then found the key missing property:
> 
> ```
> type_hint = Gdk.WindowTypeHint.DIALOG;
> ```
> 
> Of course, the whole thing still reeks of a GTK+ bug, but at least it's working now in both Wayland and X11!

## 2017-04-23 16:38: comment

on #5 Placement is wrong under wayland ([on GitHub](https://github.com/p-e-w/plotinus/issues/5#issuecomment-296455598))

> Looks like this needs deeper investigation. I hope this doesn't indicate a limitation for GTK+ modules somehow. The placement is weird, it's vertically centered but not horizontally.
> 
> Thank you very much for your help so far!

## 2017-04-23 16:11: comment

on #5 Placement is wrong under wayland ([on GitHub](https://github.com/p-e-w/plotinus/issues/5#issuecomment-296453883))

> Does adding back the line
> 
> ```
> window_position = Gtk.WindowPosition.CENTER_ON_PARENT;
> ```
> 
> that was removed by the commit fix the issue?
> 
> I also notice a font issue in your first screenshot. The arrow symbol that is used to separate menu hierarchy levels appears to have been substituted by a placeholder of sorts. What is your UI font?
> 
> Beautiful desktop, by the way! 👍

## 2017-04-23 15:58: comment

on #5 Placement is wrong under wayland ([on GitHub](https://github.com/p-e-w/plotinus/issues/5#issuecomment-296453125))

> What desktop is this?
> 
> What happens when you open a standard modal dialog (e.g. Nautilus' "About" dialog)?

## 2017-04-23 15:54: comment

on #15 Support QT apps? ([on GitHub](https://github.com/p-e-w/plotinus/issues/15#issuecomment-296452830))

> @satai: I honestly don't see how it would even be possible to support Qt short of rewriting all of Plotinus for Qt.
> 
> "Integrating" Qt support into Plotinus would involve Qt dependencies, and that is indeed something for which I would not even accept a patch. If someone wants to make a Plotinus clone/analogue for Qt though, they certainly have my blessing.

## 2017-04-23 15:45: comment

on #5 Placement is wrong under wayland ([on GitHub](https://github.com/p-e-w/plotinus/issues/5#issuecomment-296452226))

> @fmoralesc: How? Modal windows work the same across Xorg and Wayland (at least all others do).
> 
> Can you provide a screenshot of what you are seeing?

## 2017-04-23 15:38: comment

on #20 Submit to distro repos ([on GitHub](https://github.com/p-e-w/plotinus/issues/20#issuecomment-296451778))

> @bmeznarsic: Thank you for your effort! You can now find both a tarball and a Git tag [here](https://github.com/p-e-w/plotinus/releases).

## 2017-04-23 15:22: comment

on #22 Added option to prevent destroying the window when focus is lost when PLOTINUS_UNFOCUSED_PREVENT_CLOSE=true ([on GitHub](https://github.com/p-e-w/plotinus/pull/22#issuecomment-296450700))

> Thank you for pointing this out!
> 
> As of https://github.com/p-e-w/plotinus/commit/d52b395cfa35d9e7336b4068fce8ef646f67f573, the popup window is no longer destroyed when it loses focus, so this is not an issue anymore.

## 2017-04-23 15:21: comment

on #21 Option to prevent destroying the window when focus is lost ([on GitHub](https://github.com/p-e-w/plotinus/issues/21#issuecomment-296450596))

> Thank you for pointing this out!
> 
> As of https://github.com/p-e-w/plotinus/commit/d52b395cfa35d9e7336b4068fce8ef646f67f573, the popup window is no longer destroyed when it loses focus, so this is not an issue anymore.

## 2017-04-23 15:16: comment

on #5 Placement is wrong under wayland ([on GitHub](https://github.com/p-e-w/plotinus/issues/5#issuecomment-296450269))

> Since Wayland apparently does not support `CENTER_ON_PARENT` at all (you can see the same issue in many GNOME core apps, e.g. the preference dialog in Gedit), I decided to make the popup window modal.
> 
> This matches the behavior of Atom's command palette and solves this and several other Wayland issues.

## 2017-04-16 15:04: comment

on #20 Submit to distro repos ([on GitHub](https://github.com/p-e-w/plotinus/issues/20#issuecomment-294356345))

> The biggest issue with any sort of automatic installation is [getting the environment variable right](https://github.com/p-e-w/plotinus#enabling-plotinus-in-applications).
> 
> We would need to set `GTK3_MODULES` globally, while respecting existing modules already found in it, then remove it again when uninstalling.
> 
> If you have any suggestions how to do that reliably, I'm all ears.

## 2017-03-12 17:13: comment

on #18 `ctrl-shift-p` enabling ([on GitHub](https://github.com/p-e-w/plotinus/issues/18#issuecomment-285958831))

> > I'm developing a dependency.
> 
> That's by design, sorry. Therefore, I'm forced to close this issue as "won't fix". 😺

## 2017-03-05 03:33: comment

on #16 Does not work in libreoffice 5.3 with notebookbar and hidden menubar ([on GitHub](https://github.com/p-e-w/plotinus/issues/16#issuecomment-284202689))

> Plotinus only looks at visible widgets. This behavior could easily be changed, but there is a risk that it would lead to UI elements being picked up that are not intended to be presented to the user (e.g. unfinished menus that are populated in reaction to some event).

## 2017-03-02 02:24: comment

on #15 Support QT apps? ([on GitHub](https://github.com/p-e-w/plotinus/issues/15#issuecomment-283536610))

> I have no plans to support Qt, sorry. 😞

## 2017-03-02 02:20: comment

on #13 Does not open in WINE (gtk3) ([on GitHub](https://github.com/p-e-w/plotinus/issues/13#issuecomment-283536043))

> Could you provide concrete steps for reproducing this with a simple application in Wine?

## 2017-01-29 04:28: comment

on #14 Does not support GTK2 apps ([on GitHub](https://github.com/p-e-w/plotinus/issues/14#issuecomment-275893230))

> I've thought long and hard about this, and decided that I'm not going to add GTK2 support.
> 
> The only major apps that still use GTK2 by default are Inkscape, GIMP and Chrome, and all three have had GTK3 branches for years. The solution here is that these projects get their act together and update their toolkit, rather than a newly written program like Plotinus supporting a library that has been obsolete since 2011.
> 
> I know this sucks, but riddling Plotinus' source code with `#ifdef`s would do more harm than good. Besides, not being able to use Plotinus is just one of the many issues GTK2 apps have on a modern desktop. Moving them to GTK3 is the only way forward.

## 2017-01-29 04:15: comment

on #10 [Suggestion] Plotinus as Synapse addon ([on GitHub](https://github.com/p-e-w/plotinus/issues/10#issuecomment-275892823))

> Wiki is still down, and judging from the Launchpad page the project is almost dead. So on second thought, this is not something that I intend to implement.

## 2017-01-29 04:09: comment

on #11 Doesn't work with GIMP (GTK3) ([on GitHub](https://github.com/p-e-w/plotinus/issues/11#issuecomment-275892679))

> This should now be fixed! 🎉

## 2017-01-29 04:06: comment

on #7 Does not open in Libreoffice (gtk3) ([on GitHub](https://github.com/p-e-w/plotinus/issues/7#issuecomment-275892597))

> I am happy to announce that following a major architectural change, Plotinus no longer requires a GtkApplication (though it can still make use of it if there is one). This means that *all* LibreOffice apps are supported now, along with many others! 🎉 🎆

## 2017-01-21 16:17: comment

on #12 Support start-of-word characters nonspaced ([on GitHub](https://github.com/p-e-w/plotinus/issues/12#issuecomment-274271161))

> Thanks for the flowers! 😊
> 
> I'm aware that this is what Sublime and its offspring do, but to be honest I've always found this to be the weirdest aspect of their command palettes. I guess I just don't think of commands in terms of their acronyms, and I remember seeing an "unintentional acronyms" bug somewhere on the Atom issue tracker, which they worked around by complicating their sort heuristics.
> 
> Overall I'm a bit on the fence with this one, but I'll consider it as a future addition.

## 2017-01-21 16:03: comment

on #11 Doesn't work with GIMP (GTK3) ([on GitHub](https://github.com/p-e-w/plotinus/issues/11#issuecomment-274270227))

> > I'm not sure if they're going to implement GtkApplication
> 
> So GIMP, literally the application that GTK+ was originally written for, does *not* use GtkApplication?!? This sucks...
> 
> If true, this would make it the same issue as #7. An alternative to binding keys via GtkApplication might be to use [keybinder](https://github.com/engla/keybinder), which I actually experimented with at the beginning. However, that approach has its own problems, notably requiring IPC as there can be multiple GTK+ apps, each with its own instance of Plotinus, but only one global keybinding.

## 2017-01-21 15:49: comment

on #10 [Suggestion] Plotinus as Synapse addon ([on GitHub](https://github.com/p-e-w/plotinus/issues/10#issuecomment-274269459))

> Interesting idea and thank you for the compliment! 😃
> 
> Is the Synapse plugin API documented somewhere? The Synapse Wiki is currently down...

## 2017-01-21 15:41: comment

on #9 Keyboard shortcut conflicts with existing functionality for major web browsers (Chrome/Chromium + Firefox) ([on GitHub](https://github.com/p-e-w/plotinus/issues/9#issuecomment-274269001))

> Merging this into #4.
> 
> As a side note, even without the conflict none of Firefox, Chrome and Inkscape would work. Firefox uses custom (non-GTK) widgets, Inkscape is still on GTK+ 2 and Chrome has *both* these problems.

## 2017-01-21 15:32: comment

on #6 Doesn't work with changed gtk-key-theme ([on GitHub](https://github.com/p-e-w/plotinus/issues/6#issuecomment-274268499))

> Thanks for the feedback. I'm closing this in favor of #4 as it basically turns out to be a keybinding conflict, which will be a non-issue once the shortcut is configurable.

## 2017-01-21 15:27: comment

on #4 Make shortcut configurable ([on GitHub](https://github.com/p-e-w/plotinus/issues/4#issuecomment-274268236))

> @jaszhix: Chrome is not a GTK+ 3 application, so it's not expected to work. There are experimental GTK+ 3 builds, but even if they became the default Plotinus would still be unable to display any commands because Chrome's widgets are all custom, so there is nothing that can be automatically extracted.
> 
> A solution going forward might be to eventually augment Plotinus with a DBus API that can be used to provide commands. Then, a Chrome extension would pipe Chrome commands to Plotinus via the API, allowing the UI and filtering logic to be reused.

## 2016-11-27 06:09: comment

on #8 Make original names (before translation) searchable ([on GitHub](https://github.com/p-e-w/plotinus/issues/8#issuecomment-263104443))

> I don't intend to implement this. The idea is that Plotinus makes what you see in the UI searchable. If the UI is translated, Plotinus will search the translated strings. Anything else would make that simple idea suddenly a lot more complex.
> 
> I might expand the search itself to be more fuzzy at some point. This could include things like making "u" match "ü" or similar.

## 2016-11-27 06:01: comment

on #7 Does not open in Libreoffice (gtk3) ([on GitHub](https://github.com/p-e-w/plotinus/issues/7#issuecomment-263104232))

> Yeah, not quite sure what to do here. The problem is that Plotinus needs to register a global shortcut within the host application. I do not know of any reliable way to do that other than using a GtkApplication.
> 
> Besides that, everything is already in place, and LibreOffice has been using native GTK menus for a year or so. Therefore, if the shortcut problem were solved, the menu entries should appear immediately.

## 2016-11-27 05:56: comment

on #6 Doesn't work with changed gtk-key-theme ([on GitHub](https://github.com/p-e-w/plotinus/issues/6#issuecomment-263104112))

> I can't reproduce this. I used GNOME Tweak Tool to change the key theme to "Emacs", then rebooted. However, Plotinus continued working as before, with the same shortcut.
> 
> Can you provide more details about your setup?

## 2016-11-27 05:53: comment

on #2 doesn't work with Pantheon-Files ([on GitHub](https://github.com/p-e-w/plotinus/issues/2#issuecomment-263104014))

> I have made several improvements to command extraction after debugging some Elementary applications. Plotinus should now find many more commands than before.

## 2016-11-27 05:49: comment

on #3 Theming not quite right with in elementary OS ([on GitHub](https://github.com/p-e-w/plotinus/issues/3#issuecomment-263103915))

> All theming issues in elementary that I could find have now been fixed.

## 2016-11-14 03:17: comment

on #3 Theming not quite right with in elementary OS ([on GitHub](https://github.com/p-e-w/plotinus/issues/3#issuecomment-260239860))

> Plotinus already tries to adapt to the theme by using for the command path (first column) the theme's foreground color at 40% alpha and for the accelerators (last column) the theme's selection background color.
> 
> That text in both these columns is invisible leads me to believe the Elementary theme might not define those colors at all. Further investigation is needed here.
> 
> The other issue is the missing margin around the search entry in the header bar. I had assumed at least some margin must be present in all themes, else apps like Nautilus would look really weird (path bar).

## 2016-11-14 03:08: comment

on #4 Make shortcut configurable ([on GitHub](https://github.com/p-e-w/plotinus/issues/4#issuecomment-260238919))

> The same shortcut is used by both Sublime Text and Atom, so I think it makes sense to keep it as the default.
> 
> However, I do intend to make the shortcut configurable in the future.

## 2016-11-14 03:04: comment

on #2 doesn't work with Pantheon-Files ([on GitHub](https://github.com/p-e-w/plotinus/issues/2#issuecomment-260238459))

> While I can't reproduce this, I have found a potential problem in the code and pushed a fix. Could you try whether this change resolves the issue for you?

## 2016-11-13 15:24: issue

#1 README screencasts ([on GitHub](https://github.com/p-e-w/plotinus/issues/1))

> ![nautilus](https://cloud.githubusercontent.com/assets/2702526/20246717/454a1a9a-a9e3-11e6-8b19-4db092348793.gif)
> 
> ![gedit](https://cloud.githubusercontent.com/assets/2702526/20246718/5397bed6-a9e3-11e6-8023-aa9a318820e3.gif)

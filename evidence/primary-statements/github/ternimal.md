# ternimal: his posts

32 posts by Weidmann, newest first. [All repositories](README.md)

## 2025-12-29 13:36: comment

on #24 Runtime error: `thread 'main' panicked at 'assertion failed: ((0_1 <= start) && (start < TWO_PI))', :0:0` ([on GitHub](https://github.com/p-e-w/ternimal/issues/24#issuecomment-3696555145))

> `mrustc` appears to be an alternative Rust implementation that has significant shortcomings compared to the official Rust compiler. I'm not convinced that this is a bug in Ternimal.

## 2018-11-17 06:12: review comment

on #20 Add duration parameter, file ternimal.rs ([on GitHub](https://github.com/p-e-w/ternimal/pull/20#discussion_r234398316))

> I don't see an issue with this: If we have already spent more time than our budget, we need to exit. That part is exactly as it should be IMO.
> 
> What I don't like is that a duration of zero is accepted, which never makes sense. The default duration should be zero, meaning "run forever".

## 2018-11-03 07:00: review (changes_requested)

on #20 Add duration parameter ([on GitHub](https://github.com/p-e-w/ternimal/pull/20#pullrequestreview-171318788))

> FWIW, I quite like the name `duration`.

## 2018-11-03 06:59: review comment

on #20 Add duration parameter, file ternimal.rs ([on GitHub](https://github.com/p-e-w/ternimal/pull/20#discussion_r230547057))

> Typo in "simulation".

## 2018-11-03 06:57: review comment

on #20 Add duration parameter, file ternimal.rs ([on GitHub](https://github.com/p-e-w/ternimal/pull/20#discussion_r230547036))

> This check probably belongs at the start of the rendering loop. Otherwise we are rendering another frame even though the elapsed time has already exceeded `duration`. Although in that case, we would exit the loop when the cursor is placed at the top of the canvas, which creates other problems... Not sure what the best solution is here.
> 
> I also don't think a duration of zero should be applied. If only a single frame is desired, this should be achieved using a separate `frames` parameter.

## 2018-10-13 10:35: comment

on #19 Parameter for stopping the program after a given number of seconds/frames ([on GitHub](https://github.com/p-e-w/ternimal/issues/19#issuecomment-429530406))

> @BK1603 Cool, feel free to do so! But I must warn you that I am pretty short on time for the foreseeable future, so it might be quite a while until I get a chance to review this. I won't forget about it though.

## 2018-04-15 13:55: issue

#19 Parameter for stopping the program after a given number of seconds/frames ([on GitHub](https://github.com/p-e-w/ternimal/issues/19))

> (empty)

## 2018-04-15 13:48: issue

#18 "ternimal help" should print documentation for each parameter ([on GitHub](https://github.com/p-e-w/ternimal/issues/18))

> (empty)

## 2018-04-15 13:45: issue

#17 Invalid parameter names should give an error ([on GitHub](https://github.com/p-e-w/ternimal/issues/17))

> (empty)

## 2018-04-15 13:41: comment

on #10 Eyes ([on GitHub](https://github.com/p-e-w/ternimal/issues/10#issuecomment-381407545))

> Closing in favor of #16.

## 2018-04-15 13:31: issue

#16 Feature: Two-dimensional, animated gradient ([on GitHub](https://github.com/p-e-w/ternimal/issues/16))

> The idea is to extend the current gradient syntax of
> 
> ```
> DISTANCE:COLOR[,...]
> ```
> 
> to
> 
> ```
> X1;Y1;X2;Y2[;...]:COLOR[,...]
> ```
> 
> Where the x(n)/y(n) coordinates are locations in a 1x1 square whose coloring is determined using a combination of a [Delaunay mesh](https://en.wikipedia.org/wiki/Delaunay_triangulation) and [Barycentric interpolation](https://en.wikipedia.org/wiki/Barycentric_coordinate_system).
> 
> The program then cyclically animates the movement of each point to the next location x(n+1)/y(n+1) every `tick` seconds (new parameter).
> 
> This idea would dramatically enhance the texturing and animation capabilities of Ternimal.

## 2018-04-15 13:06: issue

#15 Feature: Animated brightness change along spine ([on GitHub](https://github.com/p-e-w/ternimal/issues/15))

> This could use the same Fourier system as the thickness function.

## 2018-04-15 12:58: issue

#14 Cursor hidden permanently if Ctrl+C is pressed at the wrong moment ([on GitHub](https://github.com/p-e-w/ternimal/issues/14))

> Ternimal hides the cursor while drawing a frame to suppress flickering. If Ctrl+C is pressed during this time, Ternimal exits but the cursor remains hidden.

## 2018-04-15 12:54: comment

on #12 Clarify Windows support in README ([on GitHub](https://github.com/p-e-w/ternimal/issues/12#issuecomment-381404438))

> I'm going to keep this issue open as I'm still not sure exactly which versions of PowerShell are actually supported. Unfortunately, there appears to be zero official documentation on the subject of ANSI escape sequence support in PowerShell (I'd love to be proven wrong on this!).

## 2018-04-15 12:45: issue

#13 Bug in radius calculation ([on GitHub](https://github.com/p-e-w/ternimal/issues/13))

> ```
> ./ternimal thickness=15
> ```
> 
> runs fine, but
> 
> ```
> ./ternimal thickness=15 padding=0
> ```
> 
> gives
> 
> ```
> Insufficient arena size for path generation: For the configured radius and padding, either width or height must be at least 96.
> ```
> 
> In other words, making *more* space (`padding=0`) somehow results in less space.

## 2018-04-15 12:37: comment

on #12 Clarify Windows support in README ([on GitHub](https://github.com/p-e-w/ternimal/issues/12#issuecomment-381403430))

> Not sure what to say here. I haven't been anywhere near a Windows system in years so I have to rely on others for questions about Windows support.
> 
> In [this issue](https://github.com/p-e-w/ternimal/issues/4), I was informed that PowerShell was working, with a screenshot to prove it. That's all the information I have.

## 2018-02-25 09:41: comment

on #10 Eyes ([on GitHub](https://github.com/p-e-w/ternimal/issues/10#issuecomment-368296097))

> I have plans for adding 2D texturing, which would make this (and much more) possible.

## 2018-02-25 09:35: comment

on #11 Nice to have: Cargo support ([on GitHub](https://github.com/p-e-w/ternimal/issues/11#issuecomment-368295816))

> I will not be adding Cargo support. This is an aesthetic choice as discussed before in #3.

## 2018-02-03 07:42: comment

on #8 How did you make that amazingly smooth gif? ([on GitHub](https://github.com/p-e-w/ternimal/issues/8#issuecomment-362787663))

> Sorry for the late reply. The GIFs were made using the wonderful [Peek](https://github.com/phw/peek) screen recorder, with the framerate set to 20 FPS. That's all there is to it, Peek just works *that* well.

## 2017-11-12 04:07: comment

on #3 Cargo ([on GitHub](https://github.com/p-e-w/ternimal/issues/3#issuecomment-343712014))

> Based on the information in this issue, I have decided not to add Cargo support at this time.
> 
> I like the minimal repository layout too much and I just don't feel the advantages of Cargo outweigh that for me.

## 2017-11-12 04:00: comment

on #4 Works fine on windows using the Windows Linux Subsystem ([on GitHub](https://github.com/p-e-w/ternimal/issues/4#issuecomment-343711826))

> Thanks for the feedback everyone! I have added this information to the README.

## 2017-11-12 03:53: comment

on #6 include license text ([on GitHub](https://github.com/p-e-w/ternimal/issues/6#issuecomment-343711624))

> License text added. Tarball available on the [Releases](https://github.com/p-e-w/ternimal/releases) page.

## 2017-11-11 07:27: comment

on #6 include license text ([on GitHub](https://github.com/p-e-w/ternimal/issues/6#issuecomment-343646764))

> > I'm actually packaging it ;)
> 
> Ternimal in my favorite distro? Is that really happening?!? I'm so excited! 🎆 🔥 🍾 
> 
> Give me a day or so and you'll have a license file as well as an official release with a versioned tarball.
> 
> I hope that `%{__global_rustflags}` includes `-O` (optimize). Ternimal is math-heavy and runs up to **ten times slower** when not compiled with optimization.

## 2017-11-11 07:08: comment

on #5 Can it work in background and interact with other characters being outputted? ([on GitHub](https://github.com/p-e-w/ternimal/issues/5#issuecomment-343646044))

> Yeah, but that would be a bit out of scope for this project ;)

## 2017-11-11 05:23: comment

on #5 Can it work in background and interact with other characters being outputted? ([on GitHub](https://github.com/p-e-w/ternimal/issues/5#issuecomment-343642046))

> Cool idea, but unfortunately impossible to implement. Terminal emulators do not provide a way for programs to read characters at terminal cells, so Ternimal cannot "see" those walls.

## 2017-11-11 05:13: comment

on #6 include license text ([on GitHub](https://github.com/p-e-w/ternimal/issues/6#issuecomment-343641691))

> Is there a concrete intent to package or is this just a general recommendation?
> 
> The license (GPLv3) is already clear for any human user, being stated and linked to in both the README and the source code, so the only reason to include the full license text would be a distro's packaging policy.
> 
> If you intend to package for Fedora and the only thing stopping you is the missing license file, I'll happily add it. Otherwise, I'm going to wait until someone is actually about to package it.
> 
> Incidentally, from a packaging perspective, what is the preference for Cargo vs. non-Cargo projects? Is buildability with Cargo a requirement for packaging Rust projects? See the discussion in #3.

## 2017-11-11 04:59: comment

on #4 Works fine on windows using the Windows Linux Subsystem ([on GitHub](https://github.com/p-e-w/ternimal/issues/4#issuecomment-343641065))

> @rmbreak Really? I didn't know PowerShell supports ANSI escape sequences. Does it render true color also or just 256 colors? Could you post a screenshot?

## 2017-11-05 12:49: comment

on #3 Cargo ([on GitHub](https://github.com/p-e-w/ternimal/issues/3#issuecomment-341970675))

> Perhaps I'm missing something – what exactly would be the benefit here?
> 
> There are no dependencies to fetch, nothing to incrementally compile (as there is only one source file), no tests to run... AFAICT the only difference would be that you compile with `cargo build --release` instead of `rustc -O ternimal.rs`.
> 
> That being said, running this on Redox sounds exciting. Please post screenshots if you get it to work!

## 2017-11-05 12:42: comment

on #4 Works fine on windows using the Windows Linux Subsystem ([on GitHub](https://github.com/p-e-w/ternimal/issues/4#issuecomment-341970212))

> Thanks!

## 2017-11-05 12:32: comment

on #2 It's not as straightforward as the readme says (at least on Xubuntu 16.04 LTS) ([on GitHub](https://github.com/p-e-w/ternimal/issues/2#issuecomment-341969741))

> @rautamiekka I've taken the liberty of removing the output of `cat`ing the entire source code from this issue, as it adds nothing but another 1000+ lines to a report that is already overly long.

## 2017-11-05 12:24: comment

on #2 It's not as straightforward as the readme says (at least on Xubuntu 16.04 LTS) ([on GitHub](https://github.com/p-e-w/ternimal/issues/2#issuecomment-341969254))

> Glad to hear it is working for you now. The README actually does state that Rust >= 1.20 is required for building. It's right there in the build instructions.

## 2017-11-04 11:03: issue

#1 README screencasts ([on GitHub](https://github.com/p-e-w/ternimal/issues/1))

> ![ternimal](https://user-images.githubusercontent.com/2702526/32404757-c4ee3230-c14e-11e7-9b5d-b48bd0fd2dab.gif)
> 
> ![anaconda](https://user-images.githubusercontent.com/2702526/32404762-e5643794-c14e-11e7-81b2-bfa37809b128.gif)
> 
> ![swarm](https://user-images.githubusercontent.com/2702526/32404773-0e0a154c-c14f-11e7-8344-64e1d0e22617.gif)
> 
> ![rainbow](https://user-images.githubusercontent.com/2702526/32404777-339d841a-c14f-11e7-97ee-b5f7a5ea87e3.gif)
> 
> ![black-hole](https://user-images.githubusercontent.com/2702526/32404779-59c94552-c14f-11e7-8eea-d1786ff29e31.gif)
> 
> ![cool-retro-term](https://user-images.githubusercontent.com/2702526/32404792-886a820e-c14f-11e7-9994-f27a0d048e39.gif)

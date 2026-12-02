# savage: his posts

15 posts by Weidmann, newest first. [All repositories](README.md)

## 2023-04-06 09:33: comment

on #45 trace, transpose, nullspace, eigenvals, eigenvecs ([on GitHub](https://github.com/p-e-w/savage/pull/45#issuecomment-1498764993))

> Thank you very much for the PR! I haven't had much time for Savage recently so I'm super happy that someone is willing to contribute.
> 
> > Are you open to merging even if the solution is rather complex?
> 
> Absolutely. A general symbolic algorithm for eigenvalues etc. will necessarily be very complex. Even a partial implementation that only covers some cases (e.g. low dimensions, where the characteristic equation can be solved analytically) would certainly be of interest.

## 2022-06-09 08:17: comment

on #7 may there be a comparision with eigenmath? ([on GitHub](https://github.com/p-e-w/savage/issues/7#issuecomment-1150817163))

> IMO, the author of the (now deleted) comment quoted above was way out of line. The last thing the open source world needs is self-appointed sheriffs policing their made-up "ethics" in other people's repositories.
> 
> No ethics violation of any kind occurred here. I appreciate @wuyudi pointing out that repository, which was previously unknown to me. It is completely irrelevant whether or not they contributed to that repo in the past. Free software is neither politics nor academia, and what is and isn't acceptable is determined by the community, not by "software engineering ethics researchers".

## 2022-04-04 06:39: issue

#13 Identifiers like `true_value` are highlighted incorrectly ([on GitHub](https://github.com/p-e-w/savage/issues/13))

> (empty)

## 2022-04-04 06:37: issue

#12 `?` (help) symbol is not recognized by input highlighter ([on GitHub](https://github.com/p-e-w/savage/issues/12))

> (empty)

## 2022-04-04 06:35: issue

#11 Variable substitution should be performed only once, not on each evaluation step ([on GitHub](https://github.com/p-e-w/savage/issues/11))

> The current implementation can cause infinite loops and infinite recursion, for example with this input:
> 
> ```
> f(x) = x
> f(x)
> ```
> 
> The problem here is that the substituted expression is itself a variable with the same identifier as the variable it is substituted for, so substitution continues forever.

## 2022-04-04 06:25: comment

on #10 Non integer exponents appear not to work ([on GitHub](https://github.com/p-e-w/savage/issues/10#issuecomment-1087165316))

> Thank you for reporting this. The root cause is this upstream issue: https://github.com/rust-num/num-rational/issues/102

## 2022-03-18 06:56: comment

on #9 Does not show help as entered `?` ([on GitHub](https://github.com/p-e-w/savage/issues/9#issuecomment-1072082615))

> Duplicate of #5.

## 2022-03-15 06:41: comment

on #4 Potential improvements ([on GitHub](https://github.com/p-e-w/savage/issues/4#issuecomment-1067621944))

> @cmpute 
> 
> Your crates look very promising! I'm surprised I didn't notice those until now, since I have done a very thorough survey of math crates on crates.io, and have looked at almost every crate that depends on `num`. Somehow, your crates didn't show up, or maybe they did and I overlooked them.
> 
> I've filed a few issues against `num_prime` based on reviewing the docs. My gut feeling is that the crates are perhaps split too finely, that is, instead of having `num_prime`, `num_modular`, `num_irrational` etc., you might be better off with just a single crate integrating all number-theoretic functionality. The reason is that I expect a lot of helper functions will be used by all crates, so you are faced with the choice of either code duplication, or creating yet more helper crates, or exporting functions that shouldn't really be part of the public API for third-party crates.
> 
> But either way, I will probably use all of those crates eventually! They are quite well documented and I like the number of tests they already have.
> 
> Are you planning to add more number-theoretic functionality? GCD, LCM, Euler's totient function etc.?
> 
> > I'm personally working on a CAS system as well, but my target is to build it as a rust powered Python package, and it's mainly for number theoretic calculations.
> 
> That's interesting, what is your motivation? Are existing packages with Python bindings not fast enough? And how will your CAS work exactly – standalone REPL, integration into Sage, library-only?

## 2022-03-15 05:51: issue

#8 Investigate replacing `Box<T>` with `Rc<T>` basically everywhere ([on GitHub](https://github.com/p-e-w/savage/issues/8))

> We don't need mutation but we clone a lot, so this could improve performance and memory usage.

## 2022-03-15 05:47: comment

on #6 Symbolic  differential support ([on GitHub](https://github.com/p-e-w/savage/issues/6#issuecomment-1067587843))

> Indeed, support for symbolic differentiation and integration is planned.
> 
> And `egg` is a fascinating project, which was first pointed out to me on Reddit a few days ago. I absolutely intend to explore integrating it into Savage!

## 2022-03-14 06:35: comment

on #4 Potential improvements ([on GitHub](https://github.com/p-e-w/savage/issues/4#issuecomment-1066430511))

> It looks like you implemented your own multi-precision arithmetic system. That's cool, but why didn't you use `num`? All numbers in Savage are stored as `num` types, so different base types don't really work for me.
> 
> I also care a lot about code quality and reliability. Looking at the `number-theory` codebase in its current form, there are far too few tests considering the breadth of functionality it implements, no benchmarks (despite making strong claims about its performance), no CI, meaningless commit messages, missing documentation, and the code isn't even formatted properly. That's a non-starter for me. By contrast, `num` has thousands of tests, benchmarks, fuzzing, sophisticated CI, and highly detailed documentation. Those things are much, much more important to me than having cutting-edge performance, or algorithms implementing the latest advances from theoretical research.
> 
> I suspect we simply have different philosophical approaches to the systems we are building, which was already evident from our exchange on Reddit yesterday. And that's fine. And to be clear, I believe there is a lot of value in software that focuses on the fastest and most optimal way of doing something. But Savage isn't that kind of software. It aims to be a better calculator, perhaps a better Python for some tasks, a tool for doing everyday math, targeting engineers, students, and scientists – not research mathematicians pushing the boundaries of what computers can compute.

## 2022-03-14 06:01: comment

on #5 Unable to enter ? for help ([on GitHub](https://github.com/p-e-w/savage/issues/5#issuecomment-1066410075))

> Help isn't implemented yet, sorry for that. It will almost certainly be in the next release, though.

## 2022-03-13 03:43: issue

#3 Continuation prompt in multi-line editing mode ([on GitHub](https://github.com/p-e-w/savage/issues/3))

> Currently it's impossible to distinguish whether Savage is "thinking" or waiting for more input.
> 
> This is an upstream issue, since the PR implementing rectangular prompts was reverted in RustyLine, see https://github.com/kkawakam/rustyline/pull/355.

## 2022-03-13 03:33: issue

#2 Ability to cancel evaluations in REPL ([on GitHub](https://github.com/p-e-w/savage/issues/2))

> The welcome message promises that this will happen when you press `Ctrl+C`, but that isn't actually implemented yet.
> 
> The plan is to spin off a subprocess that does the evaluation, and kill that process when the user cancels. Turning `evaluate` into an `async fn` isn't possible, because functionality like integer multiplication is provided by the `num` crate as synchronous functions.

## 2022-03-12 06:28: issue

#1 README screenshot ([on GitHub](https://github.com/p-e-w/savage/issues/1))

> ![Screenshot](https://user-images.githubusercontent.com/2702526/158006796-7d3aad2a-217f-421a-b3f8-20498d32b0f0.png)

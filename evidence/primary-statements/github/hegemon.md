# hegemon: his posts

35 posts by Weidmann, newest first. [All repositories](README.md)

## 2020-05-10 06:37: comment

on #25 Releases? ([on GitHub](https://github.com/p-e-w/hegemon/issues/25#issuecomment-626281821))

> Hegemon isn't ready for prime time, it's a work in (currently slow) progress. I intend to publish official releases once it stabilizes enough to be usable without major caveats, but not before.

## 2020-03-19 06:22: comment

on #24 Add cpu package temp. ([on GitHub](https://github.com/p-e-w/hegemon/pull/24#issuecomment-601009241))

> Thanks for the PR!

## 2020-02-23 05:01: comment

on #22 Add sub-second intervals ([on GitHub](https://github.com/p-e-w/hegemon/pull/22#issuecomment-590027424))

> Thank you for those high quality PRs. Much appreciated!

## 2020-02-23 04:35: comment

on #20 Add net provider ([on GitHub](https://github.com/p-e-w/hegemon/pull/20#issuecomment-590025842))

> Thank you, this is really good to have!

## 2020-02-22 06:22: review comment

on #20 Add net provider, file src/providers/net.rs ([on GitHub](https://github.com/p-e-w/hegemon/pull/20#discussion_r382890722))

> ```suggestion
>     fn test_bandwidth_stream_provider() {
> ```

## 2020-02-22 06:20: review comment

on #20 Add net provider, file src/providers/net.rs ([on GitHub](https://github.com/p-e-w/hegemon/pull/20#discussion_r382890637))

> Please use more descriptive identifiers. What does `rate` actually do? It doesn't return a rate, because the return type is a function. Also, what is its argument? `f` doesn't tell me anything.

## 2020-02-22 06:11: review comment

on #20 Add net provider, file src/providers/net.rs ([on GitHub](https://github.com/p-e-w/hegemon/pull/20#discussion_r382890189))

> Please rename this file to `network.rs`.

## 2020-02-22 06:10: review comment

on #20 Add net provider, file src/providers/net.rs ([on GitHub](https://github.com/p-e-w/hegemon/pull/20#discussion_r382890073))

> ```suggestion
>             for network in networks.values() {
> ```

## 2020-02-22 06:08: review comment

on #20 Add net provider, file src/providers/net.rs ([on GitHub](https://github.com/p-e-w/hegemon/pull/20#discussion_r382890028))

> ```suggestion
>                     format!("{}Rx", name),
> ```
> 
> This more closely aligns with the existing streams. Same applies for the Tx stream of course. I'm exploring alternative naming schemes for streams and this might change in the future, but for now we need to remain consistent.

## 2020-02-22 05:50: comment

on #23 Remove clear::All to fix screen flicker ([on GitHub](https://github.com/p-e-w/hegemon/pull/23#issuecomment-589922026))

> I am trying to remember whether there was a specific reason this clear was there. But nothing comes to mind really. We overwrite everything on each update, so this should be safe to remove.
> 
> Please satisfy Travis, then this is good to go!

## 2020-02-22 05:42: review (changes_requested)

on #21 Enlarge expanded graphs ([on GitHub](https://github.com/p-e-w/hegemon/pull/21#pullrequestreview-363011467))

> Although I won't be changing the default height, I really like how this PR cleans up and generalizes the code!
> 
> Please mind Travis.

## 2020-02-22 05:31: review comment

on #21 Enlarge expanded graphs, file src/view.rs ([on GitHub](https://github.com/p-e-w/hegemon/pull/21#discussion_r382888339))

> I definitely want to keep the default as it is.

## 2020-02-22 05:22: review comment

on #22 Add sub-second intervals, file src/model.rs ([on GitHub](https://github.com/p-e-w/hegemon/pull/22#discussion_r382887877))

> ```suggestion
>                 Interval::new(200, 10),
> ```

## 2020-02-22 05:19: review comment

on #22 Add sub-second intervals, file src/view.rs ([on GitHub](https://github.com/p-e-w/hegemon/pull/22#discussion_r382887717))

> I don't think formatting sub-second durations as "100 ms" makes for a good UX. It's probably better to restrict intervals to multiples of 100 ms and then format as "0.2 s" and so on.

## 2020-02-22 05:15: review comment

on #22 Add sub-second intervals, file src/view.rs ([on GitHub](https://github.com/p-e-w/hegemon/pull/22#discussion_r382887509))

> ```suggestion
>     let mut milliseconds = duration.as_millis();
> ```
> 
> I prefer fully writing out everything.

## 2020-01-11 03:36: comment

on #19 ⇅ unicode characters not displayed properly ([on GitHub](https://github.com/p-e-w/hegemon/issues/19#issuecomment-573276675))

> Your font is missing those glyphs, this has nothing to do with the terminal. What font are you using?
> 
> I am aware of the character `21C5`, but while in principle that is exactly the symbol we want here, some fonts render it wider than a single cell despite being "monospaced", causing alignment issues.

## 2020-01-08 07:01: comment

on #18 cannot compile hegemon ([on GitHub](https://github.com/p-e-w/hegemon/issues/18#issuecomment-571918156))

> The systemstat crate broke its API in a pre-1.0.0 patch release. This is allowed under the Semantic Versioning specification; however, `cargo install` still thinks it is OK to *automatically* bump the patch version.
> 
> I believe that Cargo's version compatibility semantics are at fault here, and have filed https://github.com/steveklabnik/semver/issues/198, where discussion is ongoing. I have also changed the installation instructions in the README to recommend cloning the Git repository instead, since I cannot retroactively fix the crate release.

## 2019-12-07 09:48: comment

on #17 Make hegemon buildable with Rust 1.38 ([on GitHub](https://github.com/p-e-w/hegemon/pull/17#issuecomment-562834815))

> I have bumped the minimum Rust version to 1.34 and the build passes now. Thanks for the PR!

## 2018-12-08 07:48: comment

on #3 macOS support ([on GitHub](https://github.com/p-e-w/hegemon/issues/3#issuecomment-445440104))

> @hawkins Thank you for your interest! There are two things that need to be done here:
> 
> 1. Allow Hegemon to build without libsensors (#16). I am already working on this.
> 2. Improve macOS support in [systemstat](https://github.com/myfreeweb/systemstat). This is the main task. systemstat does have [macOS platform code](https://github.com/myfreeweb/systemstat/blob/master/src/platform/macos.rs) but currently, most of the functions are placeholders. Working macOS code can be found in the [sysinfo](https://github.com/GuillaumeGomez/sysinfo) crate, but keep in mind that sysinfo is MIT-licensed while systemstat aims to be public domain. I have studied both of these crates in detail and while sysinfo's cross-platform support is more mature, I found systemstat to have the better overall design, and its API to be a much better match for Hegemon's requirements.

## 2018-09-30 15:39: issue

#16 Allow building without libsensors ([on GitHub](https://github.com/p-e-w/hegemon/issues/16))

> (empty)

## 2018-09-30 15:35: issue

#15 Additional data streams ([on GitHub](https://github.com/p-e-w/hegemon/issues/15))

> - [ ] GPU usage/memory/temperature
> - [ ] HDD temperature
> - [ ] Disk I/O
> - [ ] Network I/O
> - [ ] Other CPU metrics
> - [ ] Other memory metrics

## 2018-09-30 15:29: issue

#14 Replace deprecated chan/chan-signal dependencies ([on GitHub](https://github.com/p-e-w/hegemon/issues/14))

> (empty)

## 2018-09-30 15:24: issue

#13 Light theme ([on GitHub](https://github.com/p-e-w/hegemon/issues/13))

> (empty)

## 2018-09-30 15:20: issue

#12 StreamWrapper.values grows without limit ([on GitHub](https://github.com/p-e-w/hegemon/issues/12))

> (empty)

## 2018-09-30 14:59: issue

#11 Allow stream providers to carry updatable state ([on GitHub](https://github.com/p-e-w/hegemon/issues/11))

> In `CPUStreamProvider` the streams for each core currently have to retrieve the full CPU statistics whenever `value` is called.
> 
> This work duplication could be reduced if stream providers were themselves invoked once per update cycle. The statistics could be retrieved by the provider then, and shared by all individual streams belonging to it.

## 2018-09-30 14:47: issue

#10 Parallel updates ([on GitHub](https://github.com/p-e-w/hegemon/issues/10))

> Data streams are completely independent of each other, so there is no reason not to update them in parallel.

## 2018-09-30 14:41: issue

#9 Asynchronous updates ([on GitHub](https://github.com/p-e-w/hegemon/issues/9))

> Updates currently block the main thread, and thus user interaction. This should not be the case.

## 2018-09-30 14:33: issue

#8 Mouse control ([on GitHub](https://github.com/p-e-w/hegemon/issues/8))

> - [x] Wheel to select up/down
> - [ ] Click on stream to select it
> - [ ] Double click on stream to select and expand/collapse it

## 2018-09-30 14:26: issue

#7 Configuration persistence ([on GitHub](https://github.com/p-e-w/hegemon/issues/7))

> - [ ] Active streams (#6)
> - [ ] Expanded streams
> - [ ] Update interval

## 2018-09-30 14:20: issue

#6 Stream selection ([on GitHub](https://github.com/p-e-w/hegemon/issues/6))

> (empty)

## 2018-09-30 14:16: issue

#5 Scrolling bugs ([on GitHub](https://github.com/p-e-w/hegemon/issues/5))

> Scrolling a list with variable-height items is a nontrivial task, and there are still some things that don't work as they should when the terminal is resized or streams are expanded/collapsed.

## 2018-09-30 14:13: issue

#4 BSD support ([on GitHub](https://github.com/p-e-w/hegemon/issues/4))

> (empty)

## 2018-09-30 14:11: issue

#3 macOS support ([on GitHub](https://github.com/p-e-w/hegemon/issues/3))

> (empty)

## 2018-09-30 14:07: comment

on #2 error[E0658]: inclusive range syntax is experimental ([on GitHub](https://github.com/p-e-w/hegemon/issues/2#issuecomment-425723346))

> Inclusive range syntax was stabilized in Rust 1.26. As stated in the README, that is the minimum version supported by Hegemon.

## 2018-09-22 05:08: issue

#1 README screencast ([on GitHub](https://github.com/p-e-w/hegemon/issues/1))

> ![screencast](https://user-images.githubusercontent.com/2702526/45913619-818f1100-be53-11e8-8138-6ddfe42e15af.gif)

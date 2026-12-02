# language-javascript-semantic: his posts

36 posts by Weidmann, newest first. [All repositories](README.md)

## 2018-06-23 03:27: comment

on #43 Use tree-sitter ([on GitHub](https://github.com/p-e-w/language-javascript-semantic/issues/43#issuecomment-399626974))

> Atom used to support only TextMate-style grammars. Now, Atom supports TextMate-style grammars and Tree Sitter grammars.
> 
> But to my knowledge, there is still no public API for letting arbitrary code do the parsing, so we are still blocked.

## 2016-12-11 05:13: comment

on #37 Not installing with Atom 1.12.5 and Windows 7 Pro x64 SP1 ([on GitHub](https://github.com/p-e-w/language-javascript-semantic/issues/37#issuecomment-266263946))

> This project is *on hold* pending resolution of [atom#8669](https://github.com/atom/atom/issues/8669). I'm tired of chasing an undocumented private API.
> 
> Because the token data structure is not part of Atom's public API, it can (and does) get modified even between minor releases. I will not be updating this package anymore until that fundamental problem has been solved. There needs to be an "official" method for using non-regex-based tokenizers.

## 2016-12-11 05:12: comment

on #34 Not working with Atom 1.0.19 and Windows 7 x64 ([on GitHub](https://github.com/p-e-w/language-javascript-semantic/issues/34#issuecomment-266263916))

> This project is *on hold* pending resolution of [atom#8669](https://github.com/atom/atom/issues/8669). I'm tired of chasing an undocumented private API.
> 
> Because the token data structure is not part of Atom's public API, it can (and does) get modified even between minor releases. I will not be updating this package anymore until that fundamental problem has been solved. There needs to be an "official" method for using non-regex-based tokenizers.

## 2015-09-12 07:04: comment

on #3 Fix Grammar import hack ([on GitHub](https://github.com/p-e-w/language-javascript-semantic/issues/3#issuecomment-139737555))

> Fixed.

## 2015-09-12 07:03: comment

on #2 Enable as default for Javascript files? ([on GitHub](https://github.com/p-e-w/language-javascript-semantic/issues/2#issuecomment-139737474))

> This is now implemented.

## 2015-09-12 06:59: comment

on #32 Semantic Highlighter not working in latest build of Atom? 1.0.11 ([on GitHub](https://github.com/p-e-w/language-javascript-semantic/issues/32#issuecomment-139737308))

> Apparently, Atom modified its internal line representation again. I'm getting tired of adapting my code to match an ever-changing, poorly documented internal format. Please add your voice to https://github.com/atom/atom/issues/8669 and push for a proper API that will enable packages like this to become stable and reliable.

## 2015-07-20 16:31: comment

on #24 Update Acorn for ES6 users ([on GitHub](https://github.com/p-e-w/language-javascript-semantic/issues/24#issuecomment-122941333))

> `acorn-modified.js` is based on `acorn.js` from Acorn's commit `7f0f07e1f9c227d61147f2962f3418149b55e66a`. If you diff the two you should see exactly what has been changed.
> 
> It boils down to the two points mentioned in the README:
> - Support for tokenizing unterminated multi-line comments (required to allow incremental, i.e. line-by-line, tokenizing)
> - Reverting to regex- rather than eval-based keyword recognition to work around Atom Shell's CSP restrictions
> 
> Of course, I will happily accept any pull request that advances the project! :+1:

## 2015-07-20 16:24: comment

on #25 Uncaught TypeError: undefined is not a function ([on GitHub](https://github.com/p-e-w/language-javascript-semantic/issues/25#issuecomment-122938889))

> 0.187.0 is quite old. Does this error still occur with the latest version of Atom?

## 2015-07-20 16:22: comment

on #6 Mute Methods - Avoiding the Christmas Tree Effect ([on GitHub](https://github.com/p-e-w/language-javascript-semantic/issues/6#issuecomment-122937852))

> Regrettably, this is not possible with the current setup as Acorn only gives us the scope `name`, not whether it refers to a method or variable. We could get much, much more information if we were able to let Acorn _parse_ instead of just tokenize, but the Atom API demands that grammars be able to process source line-by-line, which is not compatible with Acorn's parsing model.

## 2015-06-05 19:22: comment

on #23 Object.Object.defineProperty.get is deprecated. ([on GitHub](https://github.com/p-e-w/language-javascript-semantic/issues/23#issuecomment-109411839))

> Fixed in v0.2.1. Please update.

## 2015-06-05 19:21: comment

on #22 Deprecated Atom APIs will be removed June 1st ([on GitHub](https://github.com/p-e-w/language-javascript-semantic/issues/22#issuecomment-109411174))

> Fixed in v0.2.1. Please update.

## 2015-06-05 19:20: comment

on #20 Package.getStylesheetsPath is deprecated. ([on GitHub](https://github.com/p-e-w/language-javascript-semantic/issues/20#issuecomment-109410435))

> Fixed in v0.2.1. Please update.

## 2015-06-05 19:18: comment

on #18 Failed to activate the language-javascript-semantic package ([on GitHub](https://github.com/p-e-w/language-javascript-semantic/issues/18#issuecomment-109410146))

> Fixed in v0.2.1. Please update.

## 2015-06-05 19:18: comment

on #17 Atom.Object.defineProperty.get is deprecated. ([on GitHub](https://github.com/p-e-w/language-javascript-semantic/issues/17#issuecomment-109409902))

> Fixed in v0.2.1. Please update.

## 2015-06-05 19:17: comment

on #16 Atom.Object.defineProperty.get is deprecated. ([on GitHub](https://github.com/p-e-w/language-javascript-semantic/issues/16#issuecomment-109409849))

> Fixed in v0.2.1. Please update.

## 2015-06-05 19:17: comment

on #15 Atom.Object.defineProperty.get is deprecated. ([on GitHub](https://github.com/p-e-w/language-javascript-semantic/issues/15#issuecomment-109409703))

> Fixed in v0.2.1. Please update.

## 2015-06-05 19:17: comment

on #14 Atom.Object.defineProperty.get is deprecated. ([on GitHub](https://github.com/p-e-w/language-javascript-semantic/issues/14#issuecomment-109409606))

> Fixed in v0.2.1. Please update.

## 2015-06-05 19:16: comment

on #11 Atom.Object.defineProperty.get is deprecated. ([on GitHub](https://github.com/p-e-w/language-javascript-semantic/issues/11#issuecomment-109408880))

> Fixed in v0.2.1. Please update.

## 2015-06-05 19:14: comment

on #7 Enable as default for Javascript files ([on GitHub](https://github.com/p-e-w/language-javascript-semantic/pull/7#issuecomment-109407363))

> With https://github.com/p-e-w/language-javascript-semantic/commit/43f804a60ef0c9218b8ce27c8339035be798b9f2, language-javascript-semantic is now the default JavaScript grammar as desired :fireworks:

## 2015-06-05 17:46: comment

on #21 Rename semantic-colors.less to semantic-colors.atom-text-editor.less ([on GitHub](https://github.com/p-e-w/language-javascript-semantic/pull/21#issuecomment-109377000))

> Merged! Thank you for fixing this.

## 2015-05-17 16:45: comment

on #19 Change stylesheets directory name to "styles" ([on GitHub](https://github.com/p-e-w/language-javascript-semantic/pull/19#issuecomment-102822184))

> Merged, thanks!

## 2015-05-17 16:42: comment

on #12 The second argument isn't used ([on GitHub](https://github.com/p-e-w/language-javascript-semantic/pull/12#issuecomment-102822048))

> OK, merged! Thanks for pointing this out.

## 2015-03-02 18:27: comment

on #13 Atom.Object.defineProperty.get is deprecated. ([on GitHub](https://github.com/p-e-w/language-javascript-semantic/issues/13#issuecomment-76770761))

> That's a pretty cool and sensible feature, didn't know about it :smile:

## 2015-03-02 18:13: comment

on #9 Not applying semantic highlighting after switching the grammar ([on GitHub](https://github.com/p-e-w/language-javascript-semantic/issues/9#issuecomment-76767038))

> Thanks, so it might be as simple as prefixing that line with `::shadow`?

## 2015-03-02 17:52: comment

on #12 The second argument isn't used ([on GitHub](https://github.com/p-e-w/language-javascript-semantic/pull/12#issuecomment-76762071))

> Does this cause an error? Has the signature changed?

## 2015-03-02 17:50: comment

on #13 Atom.Object.defineProperty.get is deprecated. ([on GitHub](https://github.com/p-e-w/language-javascript-semantic/issues/13#issuecomment-76761677))

> **Exact** duplicate of https://github.com/p-e-w/language-javascript-semantic/issues/11. Was this reported using a deprecation auto-detect script of some kind?

## 2015-03-02 17:47: comment

on #7 Enable as default for Javascript files ([on GitHub](https://github.com/p-e-w/language-javascript-semantic/pull/7#issuecomment-76761042))

> I'm not going to merge this ATM, sorry.
> 
> Too much is going on in the internals of Atom currently (every API is being deprecated all the time). I want to wait for a stable version of Atom to come out before I touch this code again and make it stable enough to be used as default for JS files. Currently, it should be considered experimental due to the many issues, more of a "tech demo" than anything else.

## 2015-03-02 17:42: comment

on #9 Not applying semantic highlighting after switching the grammar ([on GitHub](https://github.com/p-e-w/language-javascript-semantic/issues/9#issuecomment-76759956))

> What changes are necessary for this to work with Shadow DOM?

## 2015-03-02 17:41: comment

on #10 Formatting issues when pasting code ([on GitHub](https://github.com/p-e-w/language-javascript-semantic/issues/10#issuecomment-76759719))

> No idea, sorry :disappointed:

## 2014-12-07 11:17: comment

on #8 Breaks jshint and refactor packages ([on GitHub](https://github.com/p-e-w/language-javascript-semantic/issues/8#issuecomment-65933933))

> @impinball: Semantic highlighting _does_ require full text parsing and, as such, a grammar. There is just no shortcut here. My guess is that the reason jshint and refactor-js fail is actually that this package uses the grammar name `js-semantic` rather than simply `js` like the default JavaScript grammar that ships with Atom.

## 2014-07-11 16:30: comment

on #5 Scope analysis ([on GitHub](https://github.com/p-e-w/language-javascript-semantic/issues/5#issuecomment-48752438))

> I agree, but this is unfortunately impossible with Acorn as it does not really support incremental parsing (I just hacked it so it "kind of" does).

## 2014-06-17 16:31: comment

on #4 Recommendations for Syntax Highlighting Themes ([on GitHub](https://github.com/p-e-w/language-javascript-semantic/issues/4#issuecomment-46331660))

> Hmm... I tested with the default light and dark themes, as well as Solarized light and dark, and they all worked just fine. Can you name me a theme that did not work well?

## 2014-06-14 08:24: issue

#3 Fix Grammar import hack ([on GitHub](https://github.com/p-e-w/language-javascript-semantic/issues/3))

> No longer needed now that [this PR](https://github.com/atom/first-mate/pull/20) is merged.

## 2014-06-14 08:22: comment

on #2 Enable as default for Javascript files? ([on GitHub](https://github.com/p-e-w/language-javascript-semantic/issues/2#issuecomment-46081810))

> In a future release, this is what will happen by default.

## 2014-06-14 08:20: comment

on #2 Enable as default for Javascript files? ([on GitHub](https://github.com/p-e-w/language-javascript-semantic/issues/2#issuecomment-46081779))

> You have to play with `getScore` for that (https://github.com/p-e-w/language-javascript-semantic/blob/master/lib/javascript-semantic-grammar.coffee#L28). See https://github.com/atom/first-mate/blob/master/src/grammar.coffee#L178 for a `Grammar` that actually does scoring simply based on the file name. While there will of course be a conflicting grammar (the regular JavaScript grammar) you could add 1 to the score to give yours priority.

## 2014-06-08 07:59: comment

on #1 NPM can pull down git repos ([on GitHub](https://github.com/p-e-w/language-javascript-semantic/issues/1#issuecomment-45431008))

> Thanks, I didn't know that :+1:
> 
> Effectively, though, the version included in this package _is_ a fork of Acorn on GitHub, and as long as this package is the only consumer for it, not much would be gained from factoring it out. Notably, we would still not automatically get upstream updates.
> 
> But it's probably a step in the right direction still.

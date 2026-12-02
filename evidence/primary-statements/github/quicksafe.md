# quicksafe: his posts

18 posts by Weidmann, newest first. [All repositories](README.md)

## 2015-01-15 08:43: comment

on #9 it's good to have a MAC after encrypt, or using AES-GCM-256 mode ([on GitHub](https://github.com/p-e-w/quicksafe/issues/9#issuecomment-70055296))

> In the README, there is a [paragraph explaining why quicksafe doesn't use a MAC](https://github.com/p-e-w/quicksafe#potential-security-issues). IMO, it's not much of a problem because where text notes are concerned, data corruption will be immediately noticable since it produces non-text, and maliciously altering ciphertext in a way that produces legible (and thus potentially confusing) plaintext is infeasible without knowing the key.
> 
> Of course, if we had the option to use GCM (or the patent-encumbered OCB) and thus get MAC "for free" we should certainly do so, but PyCrypto supports neither. https://github.com/bozhu/AES-GCM-Python is the only implementation I'm aware of, and would entail bringing in a module twice the size of quicksafe, _in addition to retaining the PyCrypto dependency_.

## 2015-01-15 08:28: comment

on #8 for proper view of saved utf-8 text ([on GitHub](https://github.com/p-e-w/quicksafe/pull/8#issuecomment-70053938))

> Merged. Thank you for your contribution! I have also added your second fix in https://github.com/p-e-w/quicksafe/commit/8ebecd84dd605edd16f0bcd5474746303771a45d.
> 
> Looking at the code, it now feels Unicode handling is wrong somehow. There are too many `encode`s and `decode`s for such a simple task. This should be revisited in the future, but for now, what matters is that the program works on all platforms.

## 2015-01-13 06:12: comment

on #8 for proper view of saved utf-8 text ([on GitHub](https://github.com/p-e-w/quicksafe/pull/8#issuecomment-69700135))

> Interesting. On my Fedora 21 box with Python 3.4.1, Unicode works without problems, so it must be a Windows issue. Regrettably, I don't have access to a Windows box.
> 
> Is there also anything that needs to be done to support Unicode _passwords_ in your configuration? Could you test whether you can open a file protected using a Unicode password in Python 2.7 with Python 3.4 and vice versa? I know it works on Linux, but everything seems different in the Windows world.

## 2015-01-10 06:41: comment

on #8 for proper view of saved utf-8 text ([on GitHub](https://github.com/p-e-w/quicksafe/pull/8#issuecomment-69445709))

> Since https://github.com/p-e-w/quicksafe/commit/96c7ca0f503a6ece81986b414960b5d272cdcab6, Unicode text works for me already. Can you provide instructions for producing a problem that your PR fixes?

## 2014-12-29 16:37: comment

on #2 [OS X] Key presses are doubled in "Set password" dialog ([on GitHub](https://github.com/p-e-w/quicksafe/issues/2#issuecomment-68273005))

> Upstream bug filed at https://bugs.python.org/issue23128.

## 2014-12-28 05:42: comment

on #7 [OS X] NameError ([on GitHub](https://github.com/p-e-w/quicksafe/issues/7#issuecomment-68199004))

> Fixed in https://github.com/p-e-w/quicksafe/commit/dbff5c76371cb1018374985c90a6e44944cb27a8. Thank you for reporting this issue!

## 2014-12-28 04:57: comment

on #7 [OS X] NameError ([on GitHub](https://github.com/p-e-w/quicksafe/issues/7#issuecomment-68198483))

> I'll leave this open for now, I want to fix it properly.

## 2014-12-28 04:53: comment

on #7 [OS X] NameError ([on GitHub](https://github.com/p-e-w/quicksafe/issues/7#issuecomment-68198431))

> On my system, `re` is imported through `Tkinter`. Does adding
> 
> ```
> import re
> ```
> 
> to the top of the file fix the problem for you?
> 
> _Note to self: Always use explicit imports rather than wildcard ones!_

## 2014-12-26 15:58: comment

on #6 Potential catastrophic data loss if error occurs while encrypting ([on GitHub](https://github.com/p-e-w/quicksafe/issues/6#issuecomment-68146169))

> Fixed in https://github.com/p-e-w/quicksafe/commit/f1d626afd8ceb16e7e17353773a595fe7bf5513a.

## 2014-12-26 09:53: issue

#6 Potential catastrophic data loss if error occurs while encrypting ([on GitHub](https://github.com/p-e-w/quicksafe/issues/6))

> If an error is thrown inside the encryption routine (e.g. stream issues) and the program terminates as a result, **all text in the file, _including text that was already stored before starting the program,_** is destroyed because the write operation can not finish.

## 2014-12-26 09:49: comment

on #5 "UnicodeEncodeError: 'ascii' codec can't encode characters" when text contains Unicode characters ([on GitHub](https://github.com/p-e-w/quicksafe/issues/5#issuecomment-68133551))

> Fixed in https://github.com/p-e-w/quicksafe/commit/96c7ca0f503a6ece81986b414960b5d272cdcab6.

## 2014-12-26 09:48: comment

on #4 Support Python 3 ([on GitHub](https://github.com/p-e-w/quicksafe/issues/4#issuecomment-68133531))

> Implemented in https://github.com/p-e-w/quicksafe/commit/96c7ca0f503a6ece81986b414960b5d272cdcab6.

## 2014-12-25 17:48: issue

#5 "UnicodeEncodeError: 'ascii' codec can't encode characters" when text contains Unicode characters ([on GitHub](https://github.com/p-e-w/quicksafe/issues/5))

> (empty)

## 2014-12-25 17:15: comment

on #1 Use PBKDF2 as a key derivation function rather than SHA-256 ([on GitHub](https://github.com/p-e-w/quicksafe/issues/1#issuecomment-68108503))

> Implemented in https://github.com/p-e-w/quicksafe/commit/fae27e05afd734d609ab6fbc7506ca38a93f0702.

## 2014-12-25 13:58: issue

#4 Support Python 3 ([on GitHub](https://github.com/p-e-w/quicksafe/issues/4))

> While Python 2 is the default version on most platforms today, this will likely change soon. quicksafe should support both Python 2 and Python 3 to ensure text stored in it will remain easily readable for the foreseeable future.

## 2014-12-25 13:54: issue

#3 Text is not saved if program is terminated by means other than closing the window ([on GitHub](https://github.com/p-e-w/quicksafe/issues/3))

> E.g. `Ctrl+C` in the terminal, or using OS X's native "Quit" command from the application menu.

## 2014-12-25 13:50: issue

#2 [OS X] Key presses are doubled in "Set password" dialog ([on GitHub](https://github.com/p-e-w/quicksafe/issues/2))

> On OS X, the `WM_DELETE_WINDOW` handler doubles all key presses, resulting in the password "abc" becoming "aabbcc". This is likely a Tkinter bug, but should be possible to work around.

## 2014-12-25 13:45: issue

#1 Use PBKDF2 as a key derivation function rather than SHA-256 ([on GitHub](https://github.com/p-e-w/quicksafe/issues/1))

> Common AES implementations are so fast that dictionary-based password brute forcing is a big security threat if low-quality passwords are used. PBKDF2 (which is supported by PyCrypto) can drastically reduce the rate at which passwords can be brute-forced and thus essentially make exhaustion of the entire AES key space the only avenue for brute-force attacks.

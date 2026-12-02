# envy: his posts

8 posts by Weidmann, newest first. [All repositories](README.md)

## 2017-05-06 05:21: comment

on #8 Failed to reload the envy package stylesheets ([on GitHub](https://github.com/p-e-w/envy/issues/8#issuecomment-299616841))

> Thank you for reporting this. The problem should be fixed now.

## 2017-04-22 11:26: issue

#7 README images ([on GitHub](https://github.com/p-e-w/envy/issues/7))

> ![screencast](https://cloud.githubusercontent.com/assets/2702526/25304025/4a1e3a0e-274e-11e7-9504-3cf802405cbe.gif)
> 
> ![keymap](https://cloud.githubusercontent.com/assets/2702526/25304030/6ce2d1b2-274e-11e7-9e4e-a3910a8b6765.png)

## 2017-04-16 15:25: issue

#6 Add case-insensitive match selection with Alt modifier ([on GitHub](https://github.com/p-e-w/envy/issues/6))

> (empty)

## 2017-04-09 17:07: issue

#5 Rotate selections: Adjacent selections are merged when rotating an empty text into one of them ([on GitHub](https://github.com/p-e-w/envy/issues/5))

> Note that due to the way selections work in Atom, this cannot be fixed without introducing global state.
> 
> ### Test
> 
> ```
> <|a|><|a|> <||>a
> ---
> does not merge adjacent selections when rotating an empty text into one of them
> ---
> envy:rotate-selections-forward
> envy:rotate-selections-forward
> envy:rotate-selections-forward
> ---
> <|a|><|a|> <||>a
> ---
> ```

## 2017-04-09 17:01: issue

#4 Bracket selection: Current selection is kept when selecting all bracket pairs, even if it is not a bracket pair ([on GitHub](https://github.com/p-e-w/envy/issues/4))

> ### Test
> 
> ```
> (a) <||> <|(a)|>
> ---
> does not keep the current selection when selecting all bracket pairs, unless that selection is a bracket pair
> ---
> envy:select-all-brackets
> ---
> <|(a)|>  <|(a)|>
> ---
> ```

## 2017-04-09 16:57: issue

#3 Bracket selection: Selections are expanded to non-matching bracket pairs ([on GitHub](https://github.com/p-e-w/envy/issues/3))

> ### Test
> 
> ```
> ("a" <||> "a")
> ---
> expands selections only to matching bracket pairs
> ---
> envy:select-surrounding-brackets
> ---
> (<|"a"  "a"|>)
> ---
> ```

## 2017-04-09 16:55: issue

#2 Block selection: Initial block type is not remembered when selecting all blocks ([on GitHub](https://github.com/p-e-w/envy/issues/2))

> ### Test
> 
> ```
> "a"
> a
> a <|a|>
> ---
> selects all words
> ---
> envy:select-all-blocks
> ---
> "<|a|>"
> <|a|>
> <|a|> <|a|>
> ---
> ```

## 2017-04-09 16:52: issue

#1 Align selections: Adjacent selections are merged ([on GitHub](https://github.com/p-e-w/envy/issues/1))

> ### Test
> 
> ```
> <|a|> <|a|>
> <|a|><|a|>
> ---
> does not merge adjacent selections when inserting spaces
> ---
> envy:left-align-selections
> ---
> <|a|> <|a|>
> <|a|> <|a|>
> ---
> ```

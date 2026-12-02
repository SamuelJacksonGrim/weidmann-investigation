# wd2sql: his posts

3 posts by Weidmann, newest first. [All repositories](README.md)

## 2024-04-13 06:37: comment

on #12 error[E0004]: non-exhaustive patterns: `_` not covered ([on GitHub](https://github.com/p-e-w/wd2sql/issues/12#issuecomment-2053527594))

> Fixed upstream.

## 2024-04-06 06:18: comment

on #12 error[E0004]: non-exhaustive patterns: `_` not covered ([on GitHub](https://github.com/p-e-w/wd2sql/issues/12#issuecomment-2040986239))

> Try `cargo install --locked wd2sql` instead. It appears that the `wikidata` crate has published a change that violates the SemVer contract.

## 2023-02-06 08:07: comment

on #7 error when installing: please compile with a simd compatible CPU ([on GitHub](https://github.com/p-e-w/wd2sql/issues/7#issuecomment-1418666986))

> Try to build one of the examples from the [simd-json](https://github.com/simd-lite/simd-json) repository. If you encounter the same problem, you should file a bug against simd-json. If those examples compile, please post more information about your setup, such as detailed CPU and OS info, Rust version etc.
> 
> If all you want is to get `wd2sql` working, you can try adding the `allow-non-simd` Cargo feature as described in the simd-json README, which should allow the crate to compile, though performance will be significantly slower.
> 
> If you don't mind me asking, how did you find out about this project?

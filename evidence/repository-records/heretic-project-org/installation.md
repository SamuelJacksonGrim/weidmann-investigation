# Installation | Heretic

- Live page: https://heretic-project.org/installation
- Saved: 2026-12-01T23:19:04Z

## Installation ​

There are many sources you can install Heretic from. This is a conscious design feature of the Heretic project infrastructure, intended to make the project resilient against disruptions and to ensure Heretic is always available to anyone who wants to install it.

### PyPI ​

Prepare a Python 3.10+ environment with PyTorch 2.6+ installed as appropriate for your hardware. Then run:

```
pip install -U heretic-llm
```

This will install the latest stable release of Heretic.

### Git ​

Installing Heretic from Git ensures that you get the latest features and model compatibility updates, though there may sometimes be regressions compared to the stable release.

#### GitHub ​

```
pip install git+https://github.com/p-e-w/heretic.git
```

The Heretic GitHub repository has also been archived by Software Heritage:

#### Codeberg ​

If for some reason you are unable to install from GitHub, you can use the official Codeberg mirror instead:

```
pip install git+https://codeberg.org/p-e-w/heretic.git
```

The Heretic Codeberg repository has also been archived by Software Heritage:

### Release archives ​

The official Heretic release archives are available through various channels. You can install Heretic from such an archive by extracting the contents to a folder, then running

```
pip install .
```

from that folder.

TIP

All release archives are cryptographically signed and easily verifiable. See Security for more information and verification instructions.

#### GitHub ​

Every official release on the releases page on GitHub comes with an attached release archive and signature file.

#### Internet Archive ​

Some Heretic releases have been uploaded to the Internet Archive.

#### IPFS ​

All Heretic releases and their signatures are available over IPFS, enabling decentralized retrieval. The CIDs are:

Please pin those files if you happen to run an IPFS node, to help keep them available for everyone!

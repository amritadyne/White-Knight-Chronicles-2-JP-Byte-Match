# Original game files

Copy your own decrypted executable here as `orig/EBOOT.elf`:

- Game: 白騎士物語 -光と闇の覚醒- (White Knight Chronicles II), Japan, **BCJS30042**
- Version: **v01.01**, the disc release (the official patches start from it:
  `PATCH0101TO0102` up to v01.15)
- File: `PS3_GAME/USRDIR/EBOOT.BIN` from the disc, decrypted to an ELF
- SHA-1 of the decrypted ELF: **to be recorded** (`python tools/elf_facts.py`
  prints it) in `tools/common.py` (`ORIG_SHA1`) and here

The tools refuse to run against any other file once the SHA-1 is recorded.
Nothing in this directory is committed: the game's code belongs to its
publisher.

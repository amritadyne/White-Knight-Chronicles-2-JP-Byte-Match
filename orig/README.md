# Original game files

Copy your own decrypted executable here as `orig/EBOOT.elf`:

- Game: 白騎士物語 -光と闇の覚醒- (White Knight Chronicles II), Japan, **BCJS30042**
- Version: **v01.15**, the final official patch
- File: the patched `EBOOT.BIN`, decrypted to an ELF. In RPCS3: install the
  official patches in order (`PATCH0101TO0102` through `PATCH0114TO0115`;
  if RPCS3 refuses the first one because no game data is installed, first
  copy the disc's `PARAM.SFO` to `dev_hdd0/game/BCJS30042/`), then
  Utilities > Decrypt PS3 Binaries on
  `dev_hdd0/game/BCJS30042/USRDIR/EBOOT.BIN`
- SHA-1 of the decrypted ELF: `4c5d77516c2bfe14e9cf4936a5129f010bc2687a` (21,143,360 bytes)

The tools refuse to run against any other file.

The project first targeted the disc release, v01.01 (SHA-1
`4a94084c1e2a08bf9ef8b04d8fdba3297466e0a9`, 20,319,984 bytes); the commits
up to "19,213 functions match: permuter" match that version. Keeping its ELF
in `orig/1.01/` is optional.

Nothing in this directory is committed: the game's code belongs to its
publisher.

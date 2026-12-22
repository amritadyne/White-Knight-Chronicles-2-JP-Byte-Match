# Squirrel 2.2.3 (altered)

The game's script engine. The original program contains release 2.2.3; these
files are Alberto Demichelis's release 2.2.4 (as bundled with SuperTux 0.3.3)
changed back to what the program shows, under Squirrel's own licence
([COPYRIGHT](COPYRIGHT)), not this repository's. The sources are in
`src/game/squirrel/`, the addresses in `config/symbols.txt`.

Changes to the released files:

- `sqvm.cpp`: `StartCall` fills default parameters the 2.2.3 way (no check
  that enough of them exist); `_OP_LINE` calls the debug hook with `'r'`.
  Fifteen unused declarations stand in for the ones the SDK's headers had:
  GCC hands out stack slots by numbers that count declarations.
- `sqlexer.cpp`: the game copies Shift-JIS character pairs in strings whole
  (lead bytes 0x81-0x9f and 0xe0 up).
- `sqmem.cpp`: the game counts its blocks and bytes.
- The C library's headers are replaced by `libc/`, which declares what the
  sources use the way the original compiler saw it (Dinkumware's inline
  `<ctype.h>`, `_Setjmp`, a `throw()` placement new and its
  `operator delete`).
- Files the program doesn't use (the standard library but `sqstdaux`) are left
  out.

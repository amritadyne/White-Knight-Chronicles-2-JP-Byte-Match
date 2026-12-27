# Middleware strategy (Havok 6.6.0), resumed 2026-12-27

Where it stands at 34,733 matches, 0xc80000-0x1000000 (approximate edges):
4,744 of 7,255 functions, but only 11.6% of the bytes.

| Size | Matched |
|---|---|
| under 128 | 3,564 of 3,771 |
| 128-255 | 811 of 1,246 |
| 256-511 | 314 of 938 |
| 512-1,023 | 54 of 610 |
| 1,024 and up | 1 of 690 (77% of the bytes that are left) |

## What pays, in order

1. **Copies.** `python tools/research/copies.py` lists neighbouring open
   functions that are the same code (C1/C2, D1/D2, templates): 155 pairs, 121
   of them of 256 bytes or more, few of those tried. Solve one, map both. Look
   just before a destructor pair for its deleting destructor (D0).
2. **A whole class at once.** When one member function matches, read every open
   function next to it: they share the layout and the helpers. The constraint
   builder gave 14 (`src/game/hkpConstraintConstructionKit.cpp`).
3. **The logic from a public decompilation**: github.com/momusdigital/fnv_decomp
   (CC0, Havok 7.1.0; ours is 6.6.0, so layouts can differ). Read it for logic
   and class layout, write our own C++, and credit it in the file. Never use
   leaked Havok source or SDK files. An agent whose access to it was refused
   works without it.
4. **Functions of 1 KB and more** need a new method. One wrong register loses
   the whole function, so start from classes whose small functions all match.

## How to work on one

- Flags: `-O3 -fno-strict-aliasing -fno-exceptions`. The first matching line in
  `config/flags.txt` wins, so put a file's own line above the broad ones.
- Read the constants with `tools/research/lits.py ADDR`, then write literals.
- Write the class, not lifted code: real base classes, inline accessors and
  destructors. Compare the size first, then the order of the instructions,
  and the registers last.
- Map C1, C2, D0, D1, D2 and external template instances in
  `config/symbols.txt`, or the build warns.
- Stop after a few rounds when only registers differ. Put the draft in
  `docs/research/hk_leads/` with its addresses in the first line.

## Recipes

All are in `docs/handoff-history.md`: grep "Warden (" for the batches of
2026-12-23. The ones used most:

- Take a member array by reference first (`hkArray<T>& m = t->m;`).
- `d[n++] = t;` with a vector class that has its own `operator=`.
- Growth: `if (n < 2 * cap) n = 2 * cap;` on the parameter itself.
- Matrix columns through `col(i)` returning `(&c0)[i]`; transforms copied
  through `hkVector4*` pointers.
- A vector from floats: a union in the constructor.
- An extra alignment `nop` in only one copy: `-ffunction-sections`.
- Constants: a literal, not `extern const float`; a plain `extern float` when
  the original reads it again in every iteration.
- `memcpy` of an odd size is the assignment of a class with tail padding.

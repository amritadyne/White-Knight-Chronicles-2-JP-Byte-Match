# White Knight Chronicles II (JP v1.15): Byte Match

A **matching decompilation** of the Japanese release of White Knight
Chronicles II (白騎士物語 -光と闇の覚醒-, PS3, **BCJS30042**): readable C and
C++ source that, compiled with the same compiler Sony shipped to developers,
produces **byte-for-byte the same machine code** as the game's own executable.

**Target: version 1.15**, the final official patch (`EBOOT.BIN` after
installing every update, 1.02 through 1.15). The disc release, 1.01, is not
a target.

This continues the work of
[White-Knight-Chronicles-2-Byte-Match](https://github.com/WK2D/White-Knight-Chronicles-2-Byte-Match)
(USA, BLUS30784) on the Japanese version, for long-term support. It uses the
same compiler, tools, layout and workflow; only the executable, and so every
address, is different.

![Progress map: one square per unit of the game's code, filling in green as its functions match](progress/map.svg)

<sub>Each square is a unit of the game's code, sized by how much code it
holds. It fills in from the bottom: **green** is code that compiles to identical
bytes, **blue** is partly matched, **grey** is not started yet. The map is
redrawn from `progress/report.json` with every progress update.</sub>

## Status

- **Compiler:** carried over from the USA project: Sony's PPU GCC
  `4.1.1 (SDK310, $Rev: 3320 $)`, rebuilt from its published GPL source by
  [`tools/build_compiler.sh`](tools/build_compiler.sh). The JP executable
  carries the same version string (608 times), and the rebuilt compiler
  matches its code byte for byte.
- **Compiler flags:** `-O2`, as in the USA release; to be confirmed.
- **Executable:** BCJS30042 **v01.15**, the final official patch, built from
  `/project/PS3/shirokishi/program(jpn2)_1_15/`. See [orig/README.md](orig/README.md).
  The project began on the disc release, v01.01 (19,213 functions matched
  there by commit `c6ac5a5`), and moved to v01.15 on 2026-12-11: about 87%
  of v01.01's functions are unchanged in v01.15 apart from addresses.
- **Code:** 51,929 functions in 17.0 MB of PowerPC code (not counting 3,232
  linker stubs), found by [`tools/find_functions.py`](tools/find_functions.py).
  **34,990 match** (21.28% of the code; 1,541 units complete; 12 of them up to loop-alignment `nop`s, `check.py --strict` leaves them out):
  - 8,678 small functions written by [`tools/gen_simple.py`](tools/gen_simple.py)
    from their instruction shape;
  - the rest lifted to C from their machine code by [`tools/lift.py`](tools/lift.py),
    4,191 of them once [`tools/permute.py`](tools/permute.py) or randperm found the source
    form GCC wants (statement order, if/else layout, parameter types, `||`),
    and 89 constructors by [`tools/classgen.py`](tools/classgen.py);
  - 32 copied from a matched sibling of the same shape by
    [`tools/clone.py`](tools/clone.py) (address and constants swapped);
  - 321 functions by [`tools/hkgen.py`](tools/hkgen.py): 302
    destructors written as C++ classes (hkArray and other members, Havok's
    inline `operator delete`), 19 inlined `hkArray::pushBack` wrappers;
  - 2 Havok reflection static initializers by
    [`tools/hkclsgen.py`](tools/hkclsgen.py);
  - 120 matched by hand (`src/game/`);
  - 109 of the functions built at -O0 decompiled by
    [`tools/research/lift_o0.py`](tools/research/lift_o0.py) (`src/game/o0/`);
  - 8 ported from the USA project by [`tools/port_usa.py`](tools/port_usa.py):
    its source compiled and compared with every JP function not matched
    otherwise (including the USA project's hand-matched functions).

  Every one is verified byte for byte like any other.
- **Units:** 4,662, inferred by [`tools/make_units.py`](tools/make_units.py)
  (3,483 named after RTTI classes).

Want to help? Pick a task from [docs/help-wanted.md](docs/help-wanted.md).
[Collaborating](CONTRIBUTING.md#collaborating) says how to
send your work; [HANDOFF.md](HANDOFF.md) has the open leads.

## Getting started

You need Docker, Python 3 and your own copy of the game.

1. Copy your decrypted executable to `orig/EBOOT.elf` (see
   [orig/README.md](orig/README.md); the tools check its SHA-1).
2. Build the compiler once: `sh tools/build_compiler.sh` (about ten minutes).
3. Check everything: `python tools/check.py -v`. This compiles `src/`, compares
   each mapped function with the original, and writes `progress/report.json`.
4. Redraw the map: `python tools/progress_map.py`.

To re-infer units: `python tools/classes.py`, then `python tools/make_units.py`.

## Matching a function

Using an AI coding agent? Point it at [AGENTS.md](AGENTS.md) (Claude Code
reads it through `CLAUDE.md` automatically).

See [CONTRIBUTING.md](CONTRIBUTING.md) for setup on Windows and Linux, the
hand-matching loop (`tools/lift.py --one`, `tools/try.py -d`) and where
hand-written code goes (`src/game/`). In short:

1. Pick a function that does not match yet (`build/check.log` after a check).
2. Write it as `fn_<address>` in `src/game/<unit>.cpp`, starting from
   `python tools/lift.py --one <address>`.
3. Run `python tools/try.py src/game/<unit>.cpp -d` until it says `MATCH`.

The checker masks only the fields a linker fills in: call and branch targets
to other functions and 16-bit address or TOC offsets. Everything else, every
register and every instruction, has to be identical.

## Layout

| Path | What it holds |
| --- | --- |
| `src/` | Decompiled source, one file per unit |
| `src/game/` | Hand-matched source (never regenerated) |
| `include/` | Shared headers |
| `config/functions.txt` | Every function's address and size in the original `.text` |
| `config/units.txt` | Unit boundaries (inferred; edit freely) |
| [`docs/help-wanted.md`](docs/help-wanted.md) | Tasks for outside contributors; the project's own agents stay off them |
| `config/symbols.txt` | Which compiled function stands for which original address |
| `progress/` | The objdiff-format progress report and the map drawn from it |
| `tools/` | Compiler build, checker, class and unit inference, bulk generator, lifter, map scripts |
| `tools/common.py` | The executable's binary facts (SHA-1, `.text`, OPD, ...): set these first |
| `src/gen/` | Generated small functions, one file per unit |
| `src/lift/` | Functions lifted to C from the machine code, one file per unit |
| `src/perm/` | Lifted functions that match once their statements are reordered |
| `src/cls/` | Constructors written as C++ classes (`tools/classgen.py`) |
| `src/usa/` | USA project source whose functions compile to JP functions (`tools/port_usa.py`, mapped in `config/symbols_usa.txt`) |
| [`HANDOFF.md`](HANDOFF.md) | State, workflow and pitfalls for whoever picks this up next |
| [`docs/usa-handoff.md`](docs/usa-handoff.md) | The USA project's handoff: techniques and pitfalls learned there |
| `orig/` | Your own game files (never committed) |

## Legal

This repository contains no game code, data or assets. You need your own copy
of the game. The project's own source and tools are under the
[MIT license](LICENSE). GCC and binutils are GPL software; the compiler is
built from Sony's published GPL source package, which keeps its own license.
The Squirrel script engine in `src/game/squirrel/` and `include/squirrel/` is
Alberto Demichelis's, altered, under
[its own license](include/squirrel/COPYRIGHT).
The logic and class layouts of some Havok functions were read with the help of
the [Fallout: New Vegas decompilation](https://github.com/momusdigital/fnv_decomp)
(CC0); those files in `src/game/` say so at the top. The code here is our own.

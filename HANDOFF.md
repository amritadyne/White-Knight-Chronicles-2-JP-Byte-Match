# Handoff

Read this first if you are an AI or a new contributor picking up this
repository. It is kept current with every progress commit.

_Last updated: 2026-12-11._

## What this is

A matching decompilation of **White Knight Chronicles II**, Japanese release
(白騎士物語 -光と闇の覚醒-, PS3, **BCJS30042**). The goal is C/C++ source that
compiles, with the game's own compiler, to the exact bytes of the original
`EBOOT.elf`. Progress is measured per function and drawn as the units map in
the README.

It continues the USA project,
[WK2D/White-Knight-Chronicles-2-Byte-Match](https://github.com/WK2D/White-Knight-Chronicles-2-Byte-Match)
(BLUS30784 v01.00, 19,256 of 50,844 functions matched at commit `3cadc6f`).
Its tools were copied here unchanged except that the executable's binary
facts now live in one place (`tools/common.py`). Its handoff, with everything
learned about the compiler, the lifter and the pitfalls, is kept as
[docs/usa-handoff.md](docs/usa-handoff.md): read it before working on the
tools.

## Current state

- Matched: **19,213 of 50,094 functions** (4.92% of code, 541 of 4,567
  units complete), compared with 19,256 in the USA project:
  - `tools/gen_simple.py`: 8,411 (`src/gen/`, 8,458 generated, 47 pruned);
  - lifter: 8,667 (`src/lift/`), plus 2,083 that `permute.py` matched in
    another statement order (`src/perm/`, from 232,187 variants of 13,058
    near-misses); `classgen.py` matched no constructors (3,117 variants of
    436 functions);
  - `tools/port_usa.py`: 52 (`src/usa/`, `config/symbols_usa.txt`),
    including the USA project's hand-matched `src/game/` files.
  Before the permuter, `port_usa.py` contributed 1,945; the permuter now
  reproduces almost all of those from the JP code itself.
- `tools/port_usa.py` (new): clones of the USA repository go in
  `build/usa-repo`. It renames every `fn_<USA address>` to `u_<USA address>`,
  compiles all USA sources in `build/usa/` (never `build/obj`, which
  check.py owns), and compares each function with every JP function of the
  same size not already matched. Run before the lifter, it found 6,221 USA
  functions equal to exactly one JP function and 13,315 equal to several;
  after the lifter 1,945 remain, after the permuter 52. A
  function equal to several JP functions (identical small ones) goes to the
  free candidate nearest the position predicted from the closest unique
  match by USA address: the bytes are the same either way. Rerun it after
  each pipeline run; it only adds what nothing else matched (its own earlier
  output does not count as matched: the 2026-12-11 version did count it,
  found nothing and emptied src/usa/; restore with git if that happens).
- Compiler proven: the rebuilt GCC matches the JP code byte for byte.
- `tools/common.py` binary facts are set (SHA-1, `.text`, `.opd`,
  `_Unwind_Resume`).
- Function list: `tools/find_functions.py` (new; the USA list came from the
  recompiler). Starts are the 50,070 `.opd` code addresses, 24 call targets
  without a descriptor (entry points inside hand-written assembly around
  `0x97c000`-`0x986000`) and 2,653 linker stubs; sizes run to the next start
  minus trailing nop padding (a nop after a call is kept). Cleanup tails
  never become starts, so `merge_pieces.py` finds nothing to merge.
- Units: 4,567 from `classes.py` + `make_units.py` (3,397 named after classes).

## First steps (once the game data is here)

1. ~~**Executable.**~~ Done 2026-12-11: the disc's **v01.01**, decrypted with
   RPCS3 to `orig/EBOOT.elf`.
2. ~~**Binary facts.**~~ Done 2026-12-11 with `python tools/elf_facts.py`
   (table below). The decrypted ELF has section headers but no section
   names and no `.comment` (not loaded, so not in the SELF); the script
   names `.text`/`.opd`/`.toc` from the entry descriptor.
3. ~~**Confirm the compiler.**~~ Done 2026-12-11. The data holds
   `4.1.1 (SDK310, $Rev: 3320 $)` 608 times, the USA release's compiler;
   the rebuilt one (rev 3364) matched 8,411 of 8,458 generated functions on
   the first check.
4. ~~**Function list.**~~ Done 2026-12-11 (`tools/find_functions.py --write`).
   `_Unwind_Resume` is `0xb06db4` (an unwinder frame saving every register,
   about 3,900 callers passing the exception in r3), reached directly or
   through the stubs `0xb1f290`/`0xb23b40`; `UNWIND_RESUME` is the set of all
   three and `classgen.py` tests membership. `0xb19bc8`, called the same way
   from frameless tails, is `__cxa_call_unexpected` (it reads the exception
   header's handler fields).
5. ~~**Units.**~~ Done 2026-12-11.
6. ~~**Bulk matching.**~~ Done 2026-12-11: `gen_simple`, `lift_all`,
   `permute_all` (about 45 minutes), then `port_usa.py --write` again. Repeat
   that cycle after any lifter improvement.
7. ~~Port the hand-matched USA functions.~~ Done by `port_usa.py`
   (`src/usa/game/`; `CPostEffectManager.cpp` keeps its `-fno-ivopts`
   override in `config/flags.txt`).
8. **Real file names.** `tools/source_paths.py` lists the 95 source paths in
   the data and the functions that load them (74 are used): 5 game files
   (`src/system/movie/*.cpp`, `src/system/havok/HavokApp.cpp`), Level-5 mx
   engine, SGX sound and Havok files. Some files span two inferred units
   (`MovieAudio.cpp`: `auto_000e43d8` + `auto_000e4834`). Rename and merge
   those units in `config/units.txt` when no pipeline is running.
9. On Windows pass `python` to the shell pipelines (`sh tools/lift_all.sh
   python`): their default `python3` is the Microsoft Store stub there.

## Environment

- **Original:** the user's own decrypted `orig/EBOOT.elf`. It is never
  committed. The patch `.pkg` files sit in `WKC2 JP patches/` in the working
  folder, which is ignored by git.
- **Compiler:** `sh tools/build_compiler.sh` builds GCC 4.1.1 + binutils 2.17
  for `ppu-lv2` into `tools/ppu-gcc/`, in Docker (`ubuntu:14.04`). See the
  USA handoff for why.
- **On Windows** the tools run the Linux compiler through Docker
  automatically. Docker was not on this machine's PATH on 2026-12-11; install
  Docker Desktop before building.
- **Python 3**, standard library only.

## Workflow

```sh
python tools/elf_facts.py       # SHA-1, sections, .text/.opd, TOC bases, .comment of orig/EBOOT.elf
python tools/check.py -v        # compile src/, compare with orig/EBOOT.elf, write progress/report.json
python tools/progress_map.py    # redraw progress/map.svg (the README map)
python tools/classes.py         # RTTI classes -> build/classes.json, build/vtables.json
python tools/make_units.py      # infer config/units.txt (needs classes.py first)
python tools/shapes.py 40       # survey small functions by instruction shape
python tools/gen_simple.py      # (re)write src/gen/ from the original; then check, then --prune
python tools/diff.py ADDR       # original vs compiled, side by side (after check.py)
python tools/lift.py            # lift functions to src/lift/; then check, then
                                # "lift.py --prune build/check.log" (repeat until stable)
sh tools/lift_all.sh [python]   # all of the above until nothing more is pruned
sh tools/build_all.sh [python]  # gen_simple (pruned) and then lift_all: regenerate everything
sh tools/permute_all.sh [python] # unpruned check, permute.py, classgen.py, lift_all
python tools/classgen.py        # constructors as C++ classes -> src/cls/, config/symbols_cls.txt
python tools/permute.py LOG     # other statement orders and if/else inversions -> src/perm/
python tools/lift.py --one ADDR # print one lifted function (and why it failed, if it did)
python tools/try.py FILE [-d]   # compile one file and compare its fn_<addr> functions
python tools/find_functions.py [--write]  # function starts and sizes -> config/functions.txt, linker_stubs.txt
python tools/port_usa.py [--write]  # USA source that compiles to JP functions -> src/usa/, config/symbols_usa.txt
python tools/source_paths.py    # source paths in the data -> the functions/units that load them (build/source_paths.txt)
```

## Binary facts

| Item | Value |
| --- | --- |
| Title | BCJS30042 |
| Version | v01.01 (disc release) |
| `.text` | `0x10240`–`0xfafcd4` (size `0xf9fa94`, 16.4 MB; USA `0xfb95fc`) |
| Functions | to be found |
| OPD (function descriptors) | `0x12b97f0`, size `0x71b48`: 58,217 descriptors `{u32 code, u32 toc}` (USA 58,481) |
| TOC bases | `0x1333338` (35,053 descriptors), `0x1343274` (21,988), `0x1353270` (1,176); `.toc` at `0x132b338`, size `0x20dd0` |
| Entry | descriptor `0x12b9800`: code `0x10240`, TOC `0x1333338` |
| Source paths | game: `/project/PS3/shirokishi/program(jpn2)/src/...` (USA `program_usa2_release`); Havok `hk660r1_SDK310` |
| ABI | lv2: 64-bit registers, 32-bit pointers (`sizeof(void*) == 4`) |

## Conventions (same as the USA project)

- Commits as WK2D (`WK2D <WK2D@users.noreply.github.com>`, set in this
  repository's git config). Progress commits are titled
  `N functions match: <what changed>`.
- Every progress commit: run the pipeline to convergence, compare the matched
  set with the last commit (lost/gained), redraw the map, update the README
  and HANDOFF numbers.
- Text files are UTF-8 with LF line endings (`.gitattributes` enforces LF;
  shell scripts and the compiler sources break on CRLF).
- The report is large; commit it compact. CI has no EBOOT: it only compiles
  (`--compile-only`) and uploads the committed report as `BCJS30042_report`.

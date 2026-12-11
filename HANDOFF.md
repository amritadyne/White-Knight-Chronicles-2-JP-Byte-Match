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

- Repository set up; no executable yet, so nothing is matched.
- `config/functions.txt`, `units.txt`, `linker_stubs.txt`, `symbols.txt` are
  empty (headers only).
- `tools/common.py` binary facts (`ORIG_SHA1`, `TEXT`, `OPD`,
  `UNWIND_RESUME`) are `None`; the tools stop with a message until they are
  set. The USA values are in comments next to them, for reference only.

## First steps (once the game data is here)

1. ~~**Executable.**~~ Done 2026-12-11: the disc's **v01.01**, decrypted with
   RPCS3 to `orig/EBOOT.elf`.
2. ~~**Binary facts.**~~ Done 2026-12-11 with `python tools/elf_facts.py`
   (table below). The decrypted ELF has section headers but no section
   names and no `.comment` (not loaded, so not in the SELF); the script
   names `.text`/`.opd`/`.toc` from the entry descriptor.
3. **Confirm the compiler.** The data holds `4.1.1 (SDK310, $Rev: 3320 $)`
   608 times, the USA release's compiler. Still to do: build it and match
   one small function by hand with `tools/try.py` to prove it.
4. **Function list.** The USA list came from the static recompiler's
   analysis, with no tool here to regenerate it. Build `config/functions.txt`
   for the JP ELF (from OPD entries plus call targets, sizes to the next
   function), drop nop-only padding, write `config/linker_stubs.txt`
   (`std r2,40(r1); addis r2; addi r2; b`), find `_Unwind_Resume`'s stub for
   `UNWIND_RESUME`, then run `tools/merge_pieces.py`.
5. **Units:** `python tools/classes.py`, `python tools/make_units.py`.
6. **Bulk matching:** `sh tools/build_all.sh`, then `sh tools/permute_all.sh`
   (see the workflow below), `python tools/progress_map.py`, update README
   and this file, commit.
7. Port the six hand-matched USA functions (`src/game/` there) where the JP
   code has the same functions.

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

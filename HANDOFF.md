# Handoff

Read this first; it is short on purpose. Everything older is in
[docs/handoff-history.md](docs/handoff-history.md) (about 300 KB): **grep it
for an address or a form name, don't read it.** The rules are in
[AGENTS.md](AGENTS.md).

## What this is

A matching decompilation of **White Knight Chronicles II**, Japanese release
(PS3, **BCJS30042**), **version 1.15**, the only target: C/C++ that compiles
with the game's own compiler (GCC 4.1.1, SDK310) to the exact bytes of the
decrypted `EBOOT.elf`. It continues the USA project; what that one learned
about the compiler and the lifter is in
[docs/usa-handoff.md](docs/usa-handoff.md) (grep it too).

## Current state

**43,083 of 51,929 functions match** (39.02% of the code, 2,273 units
complete), 2026-12-24. Update this number and the README's with every push.

What is left, by how close the lifted code gets (functions, KB of code;
`python3 tools/research/remaining.py` prints it again):

| Area | 80%+ | 60-80% | 40-60% | under 40% | does not lift |
| --- | --- | --- | --- | --- | --- |
| Game, below 0xbd0000 | 198 (43) | 397 (85) | 805 (169) | 10,387 (3,339) | 6,437 (6,688) |
| Havok and libraries | 26 (6) | 98 (24) | 67 (10) | 1,772 (556) | 2,139 (3,608) |

By size, the unmatched game functions are 620 of up to 64 bytes, 1,471 of
65-128, 5,186 of 129-256, 5,015 of 257-512 and 5,312 larger.

## What pays

0. **Beam search** (`tools/beam.py`, forms in `tools/forms.py`): chains single
   source forms, steered by an instruction-sequence distance, so forms that
   each fix one part of a function find each other. The fuzzy % is misleading:
   one inserted instruction ruins it, and many functions "under 40%" are one
   form away. Look at what remains with `--show OUT ADDR`, solve one by hand,
   add the missing form to `forms.py`, run again.
1. **Same-length survey, then a `permute.py` form.** Take near-misses as long
   as the original, group them by which instructions differ
   (`tools/deltas.py`), solve one by hand, generalize. Forms that change
   types, declarations or control flow pay more than reordered statements.
2. **Copies of matched functions.** Compare bytes with registers and branch
   targets masked, matched against unmatched (`tools/clone.py`;
   `tools/research/twin2.py`). Check the TOC slots before mapping a copy.
3. **Havok and library classes as real C++** (`tools/research/README_hk.md`):
   constructors, destructors and finish functions depend on the number of
   inheritance levels. One wrong level shows up as swapped registers.
   Open again (job in `config/jobs.txt`). Strategy: [docs/research/middleware.md](docs/research/middleware.md).
4. **Open-source libraries: compile the real source.** Squirrel 2.2.3
   (`src/game/squirrel/`, `include/squirrel/README.md`) matched all but one of
   its functions. `tools/research/libmap.py` finds a library's functions by calls.

Exhausted, don't repeat: single and paired compiler flags over all
near-misses, `randperm.py` below 80%, plain statement reordering, and a full
permute straight after restricted runs (it adds about 1).

## Open leads

Grep the history for an address before you start on it.

**Libraries with public source**
- GCC 4.1.1's runtime (`libsupc++`, `unwind-dw2*.c`), 0xba7000-0xbc8000: a
  rough configuration already gives 47 exact functions. Its source is GPL
  (with the runtime exception), so **the maintainer has to decide** whether it
  may be in this MIT repository; nothing of it is committed.
- `dlmalloc`'s `malloc` (00b9e8e8; reserved, `docs/help-wanted.md`), Havok's quicksorts (about 21 left): operand order, grep "SSA numbering" and "Tenth round".
- Squirrel's last one (reserved, `docs/help-wanted.md`): `SQCompiler::Compile` (00c5a19c, 2 words: bb-reorder
  copies the loop test's load).

**Game code**
- **Look-alikes of matched functions** pay best: `python3 tools/research/resemble.py 10240 a1ff20 0.9` lists them with their source; copy it with its flags, edit what the listing diff shows (over half match at once).
- **Landing pads**: 1,300 unmatched functions call `_Unwind_Resume` (0xbc3340)
  as they hold objects with destructors, mostly in pairs. List: `kin.py -p`;
  read: `asm.py`; write the *class* as a template and search it with `climb.py`
  (all in `tools/research/`). **Then `tools/research/eh/`** (`wt.py`, `thr.py`): `throw()` on the right callees decides most of them. **`bws.py` there works on any draft whose blocks or argument registers are in the wrong order** (conditions through inline `bool` methods, callees that return a value), and `stx.py` finishes drafts that are one to three lines off. **`rlwinm r,r,32-n,1,31; rotlwi r,r,n` is a flag word (`w &= ~(1 << n)`)**, and `volatile` when it is read again after each store: many drafts below 0xa1ff20 have invented bitfields there. Rules: grep "Heron". Handles (about 120 open, the best family now; grep "refcounted-handle family"):
  `include/wkc2_ref.h`; a callee in the same file: a noinline stub. About 330 use the
  allocator's handle, `K(tag)`: `src/game/pool_*.cpp`. 12 static initializers left (`tools/staticinit.py`).
- **Near misses below 0xa1ff20** (250 within 5%): `pc.py`, `en.py`, `sig.py` and `flall.py` in `tools/research/menu/`, then by hand (history: "Finish the near misses"). **Menu setup functions**: `tools/research/menu/README.md`.
- `member_arrays_at`: 326 have the shape, 13 matched. Close: fn_0068b4c4, fn_003fa8b8.
- **Inlined vector maths** (1,400 functions, Sony vectormath and Havok): solve
  one by hand, put its helper in `include/wkc2_vmath.h` and its data flow in
  `tools/vmath.py`; the lifter then uses it everywhere. Next: node matrices
  in larger functions (0018fb7c, 004d105c), a transform's inverse (00b65280).
- **Small functions by hand** pay well: `tpl.py` templates (45% at the first try), then `tools/research/tplflags.py`. **What stops within 0.1 goes to `tools/research/tplrand.py`** (random mutations; solves about 4 of 10). Now by families: `tools/research/families.py` (alike shapes; `-c`: a shared callee), `vslot.py` (users of one class) and `resemble.py`. Idioms and open families: grep the history for "the smallest functions by hand". Single ones: 165 bytes and up.
- **Functions of 1-4 KB: `tools/research/regsolve/README.md`** (score, recipe, idioms). Repetitive ones first, written by script from the listing: 9 of 11 exact in 25 minutes (history: "long, regular ones").
- **Large functions, written instead of lifted** (`src/game/script_*.cpp`: the
  script commands, `int f(script_value* v, int n)`, 0x4ef468-0x508658, and
  `cache_*.cpp`): 160 unmatched functions inline the same sorted-cache
  lookup; about 30 are left. Take a matched command and write the new tail.
- Block layout comes from branch prediction: a member, parameter or return
  value that is a pointer is expected not to be null, a u32 is not.
- **Only an operand order differs** (`add`, `cmplw`): it follows the number of
  declarations before the function. Sweep `header_decls<N>`, N 1-479
  (`script_0050655c.cpp`). Or an inline accessor (`record_params`).
- `ptr_hoists` has not run below 0xbd0000 (56 near-misses). **500 bytes and up, unclear why it differs:** `tools/research/doctor/logic.py` names the block at fault.

**Havok and libraries**
- Unmatched constructor and destructor pairs: `tools/research/pairs.py`
  lists about 150. Small ones: 0xfdc5f8 (32 bytes), 0xd8ce1c, 0xd869f8,
  0xd8a830.
- **Groups of identical functions**: `tools/research/hkgroups.py` lists about
  450 groups (1,000 functions); solve one with `tools/research/tpl.py` and
  the copies follow. Use `-fno-section-anchors` for any Havok file that
  defines its own globals.
- Timers: about 300 functions read `mftb`; most don't lift yet. Needed: the
  two-name begin, a struct-typed thread-local, a stream pointer read before
  the `if` (`include/wkc2_hktimer.h`).
- Reflection files (`tools/hkrefl.py --dry -v`): 8 left, grep "round two".
- **C++ library, 0x101c000-0x1058000** (`python3 tools/research/unm.py
  101c000 1058000` lists what is left). It is Dinkumware's source: write the published shape at plain `-O2` with
  `include/wkc2_xstring.h`. Streams, files and most locale facets are done (grep "locale facets", "Streams, files, facets", "money facets").
  Close: 102fb0c (4 lines), collate do_transform 104ebb4/102f4b8 (grep
  "do_transform"). Not solved: 101f608 (6,776 bytes), 1023548 and its three sisters.
- **Only an operand or compare order differs?** Name a side (`nmb.py`) or add a dead statement (`deadst.py`); both in
  `docs/research/fern_wip` on the branch `claude/gallant-ramanujan-mn3yum`, grep "Naming one or both sides".
- **Unsolved templates are in `docs/research/hk_leads/`** (35 files; the first
  lines name the addresses, most have copies). Copy one to `build/try/hk/`
  and run `python3 tools/research/tpl.py FILE -d`; `-i` installs a match.
- **Vtable pointer in the wrong register?** r0 is one class level, r9 two, r11
  three, then r10, r8: add empty bases (`lvl.py`, grep "counts the class levels").
- **Havok** (Fern): `copies.py` pairs, then `hj.py` (`tools/research/fast/`). Grep "Havok, first batch" and "come in two copies" (near misses) and "vector functions as methods" (write vector code in the `pm.py` style with `so.py`'s lists of alternatives, grep "lists of alternatives"; look a function up by its strings in fnv_decomp first, grep "looked up by their strings" and "collision agents after fnv_decomp", about 45 left; a draft that jumps with one pass off (`nlo.sh`) names the pass to avoid; tools in the branch's `docs/research/fern_wip/havok/`). **Sorted caches 0xbe0000-0xc0c000** (Fern): 14 members left, grep "sorted cache". **std::string/map**: `wkc2_gstring.h`, `wkc2_gtree.h`, grep "std::map, the string class". **Lists, small vectors, pools 0xbd0000-0xc3a000**: `wkc2_olist.h`, `wkc2_gvector.h`; open 00bd3268 00c38a88 00c30f04 00c39560 (near), 00c34560. Nearest matched function for each open one: grep "nnd.py". Handles, sorts, shared buffers: grep "block handles". k-d tree queries 1022538-1023918: grep "k-d tree".
- **SGX sound code 0xa2a31c-0xac0000 (`-O2`)**, reserved for contributors (`docs/help-wanted.md`): `un.py`, `fixnop.py`, grep "Sixth round", "Seventh round", "Tenth round". Near miss: `rt2.py`, `mix.py`, `conv.py`; big ones: `decls.py`.
- **The middleware (0xa1ff20-0xa2a31c, 0xae88ac-0xb8b000, 0xc5f000-0x1016000)
  is built at `-O3`** (`config/flags.txt`). 0xae88ac-0xb8b000 is reserved for contributors (`docs/help-wanted.md`); near
  misses are listed in the history (grep "Closest left"). Try `const T&`, field
  types of stored zeros, start-address padding (Havok not yet retried).

## Pitfalls

- `permute.py` is one namespace: a new helper with an existing name silently
  replaces it (it cost matches on main once). Grep for the name first.
- After changing what `lift.py` writes, run `hkgen.py` and check that nothing
  in `src/hk/` was deleted: the generators parse the lifter's text.
- Wrong callees and wrong constants (floats, strings, addresses) still match, but are a `warning:` in `check.py` and stop a landing; `try.py` shows them too. None are left. Tables count in full: fill in a small one, name a big one's placeholder by its address (`g_011b78b8`).
- Compare matched **sets**, not totals: `tools/research/lost.sh`, or
  `matchset.py` when one address has two results (check.py keeps the last).
- Extra typedefs in `include/wkc2.h` change operand order elsewhere; use a
  separate header.
- A class with no virtual of its own emits its vtable, destructors and thunks
  and can override real matches: give it an out-of-line key function.
- On Windows pass `python` to the shell scripts, and write files with LF.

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
python tools/lift_try.py <addr>  # lift one function to build/try/f_<addr>.cpp and diff it (start of any hand match)
python tools/beam.py ADDRS|LO-HI -o OUT  # beam search over source forms -> src/perm/ (or --show / --install)
python tools/deltas.py build/nearmiss_check.log [N]  # near-misses grouped by instruction difference (see AGENTS.md)
```

## Binary facts

| Item | Value |
| --- | --- |
| Title | BCJS30042 |
| Version | **v01.15** (final patch); SHA-1 `4c5d77516c2bfe14e9cf4936a5129f010bc2687a` |
| `.text` | `0x10240`–`0x10579b4` (size `0x1047774`, 17.0 MB; v01.01 `0xf9fa94`, USA `0xfb95fc`) |
| OPD (function descriptors) | `0x137ab38`, size `0x76b50`: 60,778 descriptors `{u32 code, u32 toc}` (v01.01 58,217, USA 58,481) |
| TOC bases | `0x13f9688` (35,834 descriptors), `0x1409670` (22,205), `0x1419654` (2,739); `.toc` at `0x13f1688`, size `0x22748` |
| Entry | descriptor `0x137ab48`: code `0x10240`, TOC `0x13f9688` |
| `_Unwind_Resume` | `0xbaae64` (3,963 calls), through stubs `0xbc80b0` and `0xbc3340` (v01.01: `0xb06db4`) |
| Source paths | game: `/project/PS3/shirokishi/program(jpn2)_1_15/src/...` (v01.01 `program(jpn2)`, USA `program_usa2_release`); Havok `hk660r1_SDK310` |
| ABI | lv2: 64-bit registers, 32-bit pointers (`sizeof(void*) == 4`) |

## Conventions (same as the USA project)

- The maintainer's commits are authored as amritadyne (set in this
  repository's git config). Contributors commit as themselves. Progress
  commits are titled `N functions match: <what changed>`.
- Every progress commit: run the pipeline to convergence, compare the matched
  set with the last commit (lost/gained), redraw the map, update the README
  and HANDOFF numbers.
- Text files are UTF-8 with LF line endings (`.gitattributes` enforces LF;
  shell scripts and the compiler sources break on CRLF).
- The report is large; commit it compact. CI has no EBOOT: it only compiles
  (`--compile-only`) and uploads the committed report as `BCJS30042_v1.15_report`.

# Fast scoring of hand-written variants

These score about 130-160 variants a second on 4 cores (a single `try.py`
takes most of a second), because a batch of variants goes into one
compilation unit, each in its own namespace.

    mkdir -p build/fast/hkok build/fast/keep
    export S=$PWD/build/fast PYTHONPATH=tools:tools/research/fast FL="-O2"

`FL` holds the flags to score with, `$S/hkok` collects the matches and
`$S/keep` the best attempts.

- `tg.py ADDR...`: a compact listing of the target with call and branch
  targets. `tocs.py ADDR...`: what its TOC loads point to.
- `fx.py`: the main tool. A module describes each function as a template
  (`V(template, [alternatives for @0], [for @1], ...)`), with the callees
  declared by `X(addr, 'ret fn_x(args)', ...)`, which looks at the target to
  decide between a plain `extern "C"` and a same-file stand-in. `run(n)`
  scores all, prints the closest diff and keeps the matches.
  `example_fios.py` is a real module.
- `bauto.py -t SECS ADDR=FILE...`: random mutations of a near miss.
- `pad.py ADDR=FILE...`: adds unused declarations before the function. Two
  operands in the wrong order can depend on their number alone.
- `bat.py`: the scorer itself (`score`, `sweep_`, `show`).
- `twin.py -t SECS ADDR=FILE...`: reads a pointer through two types (a base
  and a derived struct), split over its uses at random. For a target that
  copies one pointer into two registers.
- `desc.py`: `desc(addr, {name: [forms]}, gen, secs)`, coordinate descent over
  named alternatives in a template. `climb.py`: the same for the order of
  statements in several bodies at once.
- `rj.py`: `go(addr, header, body, {name: [forms]}, secs)`, joint random
  sampling of named alternatives (`@{name}` in the templates, also for struct
  member types). It prints the first compile error, the best score with the
  chosen forms, a histogram and the closest diff, and keeps a match. The
  quickest way to a first draft: one minute per run, then change the forms the
  diff points at. `h0.py` is its prelude, `ce.py` prints compile errors.
  Globals defined in the file share `.bss` across a batch, so their offsets
  differ there: score such a candidate alone (`bat.score(addr, [src])`).
- `tyord.py -t SECS ADDR=FILE...`: joint random walk over the member types of
  the structs and the order of simple statements, keeping ties.
- `hd.py ADDR...`: the target on one line with the names of vtables, strings and
  callees; the quickest way to read a Havok constructor.
- `hj.py`: `go(addr, symbol, body, {name: [forms]}, secs, more=[(symbol,
  addr)], hk=HK)`, `rj.py`'s joint sampling for real C++ symbols, with
  `Perm([...])` as a form for statement orders. It resumes from
  `$S/keep/hj_ADDR.json` (delete it after changing the forms) and checks a match
  with `try.py`, with padding when needed. `hk1.py` holds the Havok prelude
  `HKV` and its options `O1` (pass both).

## Havok helpers

`base.body` holds the shared source pieces (vector class, timers, chunk
allocator, statistics, virtual fillers) that the Havok batches start with;
`gg.py` takes the last version of a function's line out of earlier `m*.body`
files, replaces text in it and adds options. A batch is `cat base.body
new_lines > mN.body`, turned into a script for `hj.py`.

Second look at near misses (Havok, `$S/keep/hj_ADDR.cpp`):

- `ptype.py ADDR...` pointer and reference parameters as `u32`/`u64`
- `ptype2.py ADDR...` the body as an inline helper behind a wrapper
- `auto2.py ADDR...` random climb with `bat.py`; `kp.py` verifies and keeps
- `alt2.py` `R(addr, [(old, [new, ...]), ...])` tries every combination of edits
- `lvl.py ADDR...` inserts 1-4 empty class levels above each class of a kept
  source. Use it when only the register of a stored vtable pointer differs.
- `sib.py build/check.log`: which unmatched functions are already emitted by
  one of our objects under an unmapped name (destructor and constructor copies,
  functions with twins). Takes a minute; map the name or copy the file.
- `fixnop.py FILES` compares the calls of a kept source with the original's:
  callees called without a nop become static noinline stubs, others externs.
- `nn.py`, `nb.py` list the nearest matched function of each unmatched one
  (byte and mnemonic distance); `un.py LO HI MIN MAX` lists what is unmatched.
- `mlv.py` varies the class levels of several classes at once; `seq.py`
  applies chains of `permute.py` forms to one kept source.

`rt2.py FILES` toggles the declared return types of the callees, `rt3.py` the
way a global is declared (`extern` or defined with a value), `rt4.py` the
parameter types too, `ss.py` moves statements inside straight runs, `mt.py`
changes member types and shares equal returns. All take
candidate files that end in `// as SYMBOL ADDRESS`, score them with `bat.py`
and write to `$S/rtok/` (`S`: a scratch directory that also holds
`m_land14.txt`, a list of matched addresses to skip).

`mix.py FILES` searches types, statement order and operand order together
(`RND` rounds, `NP` candidates a round, `MXT` seconds, `SEED`) and writes to
`$S/tym/`: `ADDR.cpp` is a match, `p0_ADDR.cpp` one that needs
`-fpermissive` (`fixcast.py` inserts the casts), `pN_ADDR.cpp` the best near
miss. `al.py` tries alias forms and second copies, `tym.py` types only,
`clm.py` is a statement-order climber to import. `retag.py FILES` rewrites
the `// as` lines from the compiler's own symbols; `best.py` lists the best
candidate per unmatched address.

`conv.py LO HI [K/N]` tries other pointer qualifiers, `void*` and `u32` for
parameters and `volatile` members on the near misses of an address range
(`MN` and `MX` bound the score), `thr.py LO HI` adds `throw()` to the callees,
`fl3.py LO HI` scores with other compiler flags, and `inl.py LO HI` lists
unmatched functions that contain the body of a matched one. `tryd.py` has
`score(addr, sources, flags)` through `tools/try.py -d`.

`decls.py ADDR FILE LO HI STEP FLAGS` puts LO to HI unused declarations before
a function: big functions change registers, operand order and block order with
that number. `ret.py LO HI [K/N]` tries other return and parameter types for
the callees, `wr.py LO HI` and `wrapg.py ADDR` move the body into an inline
function or turn early returns into a result variable (`MX`: highest score).

Operand order that no declaration count changes: `python3 -c "from tdmp import
dump; dump(open('FILE').read(), 'NAME')"` writes every tree pass to
`$S/dmp/NAME`, `frees.py NAME` lists the SSA names each pass frees and
creates (new names reuse freed versions, last freed first), and
`md.py FUNCTION ADDR FILE [FLAGS]` prints the differences with register
numbers masked. `swd.py` compiles one variant (`compf`);
`wrl.py` puts extra wrapper functions around inline helpers.

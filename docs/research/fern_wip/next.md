# Fern: next (updated 30 Dec, after the last landing)

`havok/` = docs/research/fern_wip/havok on this branch; `$S` = the scratch folder. If the scratch folder is gone: copy `havok/*` into a new one, unpack `sw_drafts.tar.xz` (qout/, qsyms.txt), `open_drafts.tar.xz` (hp/ = exact and open drafts) and `p1_drafts.tar.xz` (p1/ = bases and option grids, pg_ADDR.cpp = best by score, pm_ADDR.cpp = best by operations).
Every shell: `export S=...; export PYTHONPATH=tools:$S:$S/u2; exec </dev/null`.

1. Nothing finished is waiting: 00f43d50 and 00e29a98 landed on 30 Dec. (`prep.py` does not overwrite a file that exists: copy a changed one by hand.)
2. **Agent-track family, same inlines** (exact sources in hp/: 00e81f58, 00e824c8, 00f426c0, 00f43d50): 00e83010 (0xafc, best 710/8 ops, p1/3010i.cpp; retry with a found flag in the loop condition and with helper inlines), 00e81728 (108/0, p1/e17j.cpp), then 00e83b10, 00e842a8 (process agent, reference hkpagentnnmachine_rtm_variant.cpp), 00e84f88, 00e867d0; callers of 00f43d50: 00f31278 (0x199c), 00f32c18 (0x1904); callers of 00e83010: 00e431a8, 00e43d60, 00e44bb8, 00e46f90, 00e47d08; 00eea938 (0x1298), 00e2f5c8 (0x1720).
3. **Near misses with 0 or 1 wrong operation**: 00ee53b0 (8, p1/e53k.cpp; not a tie, 532 variants tried in eb.py), 00d78788 (2), 00d32830 (5, lvd_), 00cc7338 (10, pd_), 00dfa410 (20, rs_), 00fd1d68 (87, p1/fd1.cpp), 00f829c0 (108, p1/), 00f93780 (210), 00cc7a28 (308, pg_), 00e7abb0 (370, p1/abb3.cpp), 00e87250 (382, pg_), 00e31b30 (1688, p1/b30j.cpp), 00f02a38 (1392, pg_). New for these: `prio.py LREG "a,b c,d"` prints the register priorities from an lreg dump (ties go to the lower pseudo number); a tie is broken by splitting a loop into inline helpers, by `T& r = x.y;` aliases, or by any extra temporary later in the function.
4. Then `python3 $S/todo.py 45` (regular functions by size), and 00dbd918 (0x98c, credit fnv_decomp) with its base 00db94c0.
5. Method that pays: draft from `tocs.py` + `vv.sh ADDR`, 2-3 rounds of `TOP=8 pgm.py ADDR BASE SPEC.py` (SPEC has `gen(text)` yielding (name, text)), `sbs.py ADDR SYM FILE 0 3000 | grep " \* "` for what is left, `ofs.py`/`sq.py` with RX=... to see which variants give one wanted instruction, `jt.py BASE SPEC` for several functions in one file. Queue with `q.sh ADDR` (must print MATCH); twins need a second line in qsyms.txt.
6. `land.py` compares constants behind TOC loads: -0.42 had to be `-0.6f * 0.7f` (00d780b8).

Stay off 0xa2a31c-0xac0000, 0xae88ac-0xb8b000, 00b9e8e8 and 00c5a19c. Landings at least an hour apart.

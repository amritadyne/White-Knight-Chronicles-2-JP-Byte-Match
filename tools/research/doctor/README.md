# The difference doctor

Tools for near-misses of 500 bytes and up, where the byte diff is too noisy
to read. Run from the repository's root (they keep their files in
`build/doctor/`, so `mkdir -p build/doctor` first).

- `logic.py ADDR OBJ -v`: does each basic block do the same work (stores,
  calls, branches), whatever its registers and order? Prints what differs.
  Start here. "All blocks the same" means only types, declarations and
  statement order are left. `differs` is a real mistake in the source. It
  can miss a difference in float registers and same-block load/store order.
- `why.py ADDR SOURCE.cpp`: GCC's register dumps next to the original's
  registers. Values that swap places: look at how they are declared.
- `vt.py`: `variants('ADDR', {name: source})` compiles all, scores them
  (0 is a match) and runs `logic.py` on the best.
- `fixup.py`: puts the original's strings in place of the lifter's `g_..._N`
  names, and defines globals in the file.
- `phrase.py ADDR...` (set `PYTHONHASHSEED=0`): matched functions that contain
  the same runs of instructions.
- `auto.py`: the doctor's findings as automatic forms (one name per global,
  real strings, case order, flags as bitfields), then `auto.py stack LIMIT`:
  `permute.py`'s forms on top of the drafts that got closer.

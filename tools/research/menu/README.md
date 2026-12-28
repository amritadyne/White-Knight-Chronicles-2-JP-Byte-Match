# Menu and UI setup functions: converter and search

About 790 open functions (1.3 MB) call the menu API (`fn_0004dfc8`, `fn_00048e64`, `fn_00bc8110`, `fn_00bc8c70`).
They are long and regular, and the lifter gets their meaning right but not their form. Run everything from the
repository root; working files go to `build/menu/`.

1. `mkdir -p build/menu/src; python3 tools/research/menu/conv.py ADDR` lifts a function and rewrites the draft as a
   `tools/research/tpl.py` template in `build/menu/src/ADDR.cpp`. `run.py 0 9999` does a list (`LIST`: a file with a
   header line, then one address a line; `OUT`: scores; `J`: jobs).
2. `python3 tools/research/menu/vary.py build/menu/best build/menu/src/ADDR.cpp ...` tries source forms and flags
   one after another and keeps what lowers the distance (`J`, `ROUNDS`, `BEAM=0` for the quick greedy search).
   Exact ones go to `build/try/ti/done/`.
3. What is left under about 0.1 goes to `tools/research/tplrand.py`, or is a few minutes by hand.

What the converter does, in order of what it brought:

- `loops.py`: GCC copies a loop's exit test and its steps into every branch, and the lifter shows that as `for (;;)`
  with a `break` in each. `rawloops` folds the copies back into a counted loop; `dce` first drops registers that
  only carry a dead value round the loop.
- The window `w` goes to the API as a second pointer type (`WW* d = (WW*)w`), to functions of the same file as `w`.
- `argc.json` (made by `argc.py` from all call sites): the lifter passes leftover registers as extra last arguments.
  A literal last argument is real and is kept.
- `walk.py`: a table search ending at -1 (`for (T* p = tab; p->a != -1; p++, i++) { int k = p->a; if (k == (short)x
  && p->b == (short)y) ...`), 14 functions.
- `(short)f` for a float, one-bit fields, `abs(a ^ b) - 1 >> 31` as `==`.
- `absx.py`: `(((abs(x ^ K) - 1) >> 30) & 2) + 1` is `x != K ? 1 : 3`; the same `return E;` written several times is
  one exit. Flag bytes only set or compared with 0 and 1 are tried as `bool`.
- `rob.py`: when a draft doesn't compile, address arithmetic in `u32`.

Single steps to run on their own (`OUTDIR FILE...`): `pad.py` (struct padding type, `bool` members, return type),
`adall.py` (index sums through an inline helper), `addfix.py` (operand order of index sums). `minz.py SOLVED BASE`
takes the random search's needless changes out of a solved template.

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

## Any lifted draft, not only menus

`run.py` over a list of open functions falls back to the lifter's own draft (`rawt.py`) when its converted form
doesn't compile or is farther off, so every function that lifts gets a score. `follow.py OUTFILE LOG MAX` runs `greedy.py`
on each as it arrives. `greedy.py OUTDIR FILE...` tries these rewrites, keeps the best and repeats:

- `arr.py`: `FIELD(T, base + (i << k) + off, 4)` is an array element (`ARR` template); the largest gain of all.
- `pw.py`: a pointer stepped beside the loop index is an array element; a table defined in this file instead of `extern`.
- `zf.py`: a zero register of its own that only feeds `stw` belongs to float members.
- `fld.py`: struct member reads, so GCC doesn't hoist `p + 6` out of a loop.
- `clr.py`: `mr r9,r31; lwzu r0,228(r9); rlwinm; stw r0,0(r9)` is `s->m &= ~2` on the whole word.
- `cut.py`: fewer arguments, when the draft loads argument registers the original doesn't.
- `lvec.py`: a float read from a stack vector that a call filled is `vec_extract(l, 1)`.

- `chain.py`: `if (S* r = f(..)) return r;` for every try and `return 0` at the end, with a typed pointer; also the flat
  `r = f(); if (!r) r = g();`. `typ.py`: class pointers instead of `void*`, members only read as `s16(..)` are signed.
- `tailm.py`: two branches that end alike are one shared ending after an `if/else`.
- `phi.py`: branches that end in the same call or `return` with one value different are one exit with a variable
  (`r = X; goto out; ... out: f(a, r);`); `&&`, `||`; operand order.
- `shp.py`: `if` chains on one value as a `switch`; inverted `if/else`; `void` results; `u8`/`u16` parameters; callee types.
- `sel.py`: an `if/else` that only picks a value is `v = B; if (c) v = A;` or a ternary.
- `sml.py`: results kept in `u8`/`u16`, `bool` stores, neighbouring stores swapped (near misses only).
- `alc.py`: the allocator handle of `fn_0002b48c` is a 12-byte class passed by value (`f(K(n), size, 0)`).
- `inl.py`: a local that only holds a loaded value written out at its uses, or the reverse; shifts added up as a product.
- `ret2.py`: the function's own return type, first of all `void` (a draft that "returns" its first argument or a call result by accident).
- `ssa.py`: GCC orders the operands of `+ * == &` by the age of the values: a parameter copied to a local first (`float g = f;`), or
  one operand read into a local before the statement. `ixs.py`: one index sum at a time as `(int)f() + i`; needless copies dropped.
- `adda.py`: an argument the lifter dropped because it was already in its register. `loc.py`: a member read into a `u64`/`u16`/`u8`
  local. `hrd.py`: a member read once, right after its object is known. `bbf.py`: `(x >> N) & 1` as a one-bit `bool` field.
- `hand.py`: helper for hand-written versions: `T(address, declarations, function, flags)` tries every combination of
  `@{a@|b@}` alternatives and flags and keeps the best; `st()` writes the same-file callees.
- `zst.py`: runs of constant stores in every order, with 0/1 bytes as `bool`. `flg.py`: one known flag more or less; one `if` as a
  one-case `switch`; call results as class pointers. `lpt.py`: loop counter types. `garr.py`: a walked table as an indexed array.
- `ptr.py`: tested values as pointers (a member and the parameter it goes to together).
- `beam2.py LOG FILE...`: two forms at a time, for near misses where no single form helps. `hk2.py`: tally of what is left.

- `dv.py`: which callee takes the derived layout pointer `D1* d` and which its base copy; `lh.py`: the same with a second copy
  in a small handle struct. `hc.py`: statement orders between two markers. `xs.py`: variants ranked by differing lines.
- `co.py` `const` on extern tables, `hp.py` parameters passed to the first virtual call, `cd.py` a downcast copy of a parameter.
- `db.py` derived-to-base copies, `inv.py` store orders, `rv.py` results dropped by the caller, `fo.py` flag-word class.

`un.py` wraps each scalar member in a union (its accesses then alias everything) and keeps what helps. `iv.py` turns guards round (which arm comes first), `ku.py` loads a call argument into a u64 earlier. `fast.py` keeps scorers loaded (`fast.run(text, diff)`): 0.1 s a template instead of 0.4 s with `tpl.py`.

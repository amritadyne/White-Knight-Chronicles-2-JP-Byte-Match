# Tools for functions with cleanup code (`-fexceptions`)

Drafts live in `build/uk/ADDR.cpp`. The first lines are `// for: ADDR`,
`// flags: -O2 -fexceptions`, `//BODY`, `// game`, then the source. Run
everything from the repository root.

- `wt.py`: `exec(open('tools/research/eh/wt.py').read())`, then
  `W('ADDR', body, alts=[('@@a', [form1, form2]), ...])` compiles every
  combination of the alternatives, keeps the best, then tries `throw()` on
  each callee and prints the lines that differ. `stub(ret, addr, types)`
  writes a callee of the same file; `False` as last argument: it can't throw.
- `nsc.py ADDR...`: the lines that differ with register numbers masked. The
  score is 1000 x masked lines + raw lines; 0 needs confirming with
  `tools/try.py` (branch targets aren't compared).
- `thr.py ADDR...`: toggles `throw()` on the callees, greedily.
- `mix.py MIN MAX SECONDS ADDR...` (`NS=1`, `CH` chains, `W` threads, `J`
  processes): random search over unions, constants passed by reference,
  statement order, member types and `throw()`. `clean.py ADDR...` then removes
  what the search added without need.
- `rv2.py MIN MAX [ADDR...]`: tries `void` and `int` as the return type of every
  callee whose result is dropped; it changes the order of the arguments.
- `bws.py MIN MAX SECONDS [ADDR...]`: wraps single conditions in an inline
  `bool` function (block layout), gives `void` callees a return value (order
  of the argument registers) and toggles `throw()`.
- `stx.py ADDR SECONDS`: for the last one to three lines. Tries every small edit
  (constant stores through `stc_()`, swapped neighbours, split declarations,
  swapped operands) singly, in pairs and triples; accepts only a full match.
- `uni2.py MIN MAX ADDR...`: anonymous unions around single members.

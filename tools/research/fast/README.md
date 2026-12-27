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

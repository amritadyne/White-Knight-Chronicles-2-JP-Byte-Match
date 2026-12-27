# Large functions (1-4 KB), one at a time

The method is adapted from [boktai3-decomp](https://github.com/moozilla/boktai3-decomp)
(MIT): a score that shows what kind of thing is still wrong, and a draft written
the way a person would have written it.

| Tool | Use |
| --- | --- |
| `ra.py ADDR FILE [-v]` | score of a draft; `-v` lists the differences side by side |
| `var.py` | `from var import *; var('0054a34c', {'name': source, ...})` scores a batch, best first, and writes `build/instr/<addr>.best.cpp` |
| `grind.py SECONDS ADDR=FILE` | random small edits, only for the last few instructions |

The score is **wrong / moved / registers**: instructions one side lacks with
registers ignored, the same instruction in another place, the same instruction
with other registers or stack slots. 0/0/0 is done; confirm it with `tools/try.py`.

## Recipe

1. Read the original listing and *write* the function: structs, classes, arrays,
   loops. Don't polish the lifter's draft; use it for callees and offsets.
2. Get "wrong" and "moved" to 0 with batches of shape variants. Ignore registers:
   nearly all of them fall into place by themselves.
3. `grind.py` for a minute when "wrong" is 0 and a handful is left. Further out it
   finds nothing.

## Result of the trial (2026-12-27)

Ten functions of 1-2.5 KB (one of 3.1 KB), taken from the closest of a survey, so
easier than average: **8 exact** (`src/game/rs_*.cpp`, 11.9 KB). `leads/` has the two others:
007b0888 (0/0/2 of 781: only `clrldi r11,r11` against `r10` at a pair of `stvx`) and
00199384 (shape done; the four temporaries sit in other stack slots, `ra.py -v`).
0054a34c (2,264 bytes) and 00486a30 (2,504) went fastest: long, but regular.

Survey of 200 random open functions of 1-4 KB (140 lift): the raw draft has a median of 52%
wrong, 23% moved, 24% registers. Forcing the original's registers made none exact. So the
shape is the obstacle, not the register allocation. The compiler with controls used for this is a
patch to GCC (GPL) and is not in this repository. `ra.py` uses it when it is in
`build/instr/ppu-gcc`; our own agents find it in the private repository (`gcc-instr/README.md`).

## What the original's listing says about the source

- `fn_00bc3e60(obj, table, table, 0)` is `__dynamic_cast`: write a real `dynamic_cast`.
- Sixty calls behind one flag byte are a function-local `static` table with
  non-constant initializers. Every offset off by 8: another static precedes it. `u32 t[][2]` and
  an array of structs differ in the address arithmetic.
- A run of `if (p) {bytes} else {zeros}`, the zero side out of line: write both sides as
  statements in the same order; `p ? p[i] : 0` per field is different.
- Loop test `cmpwi i,23` *before* the wrap of a column counter: the wrap test stands
  at the *top* of the loop (`for (..; i++, col++) { if (col > 5) {..} ..`).
- `cmpdi cr7,rN,k`: the counter is u32 or s64, not int.
- Whole blocks in another place: a tested *pointer* is expected to be non-null, a u32 is not.
  Change the field's type (00199384: 98 moved to 10).
- `*o = f(..)` with the result's address set before the arguments' `fmr`/`extsw`, and
  `li r3,1` in between: not a function returning a struct but a constructor,
  `*o = T(..)`.
- A callee with floats after ints: each float skips a general register, so `r5` for the first int
  after one float is right. Wrong argument order shows as `extsw` into other registers.
- An if/else that shows as moved: put the other branch first.
- `k = i; k += x;` and `k = i + x;` differ in `add` operand order.
- `rldicl rA,rS,N,63; cmpwi`: a `bool f : 1`. A field read twice, stores in strict order: `volatile`.
- `addi rN,r29,24` to reach a global: it is defined in the file, not `extern`.
- Arguments without a `li`/`extsw`/`mr` of their own were invented by the lifter: drop them.
- Slot order on the stack: order of the local declarations.

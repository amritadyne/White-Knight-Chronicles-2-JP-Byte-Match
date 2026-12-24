p='/home/user/land/docs/handoff-history.md'; s=open(p).read()
m='  - Swapping adjacent statements automatically still pays on old near misses\n'; assert s.count(m)==1
t='''  - **A `const T&` for the object instead of a pointer changes the order of
    loads and stores.** `const V& w = *v;` and reading the arguments through
    `w` took 00b835f8 from 9 to 0, `f(O& o)` did it for 00b82c60 and an
    inlined `go(O& o)` for 00b83ecc. Worth trying on every old near miss.
  - **SDK command helpers match when written as in the SDK**: `u8` parameters
    in the SDK's argument order (wraps, wrapt, wrapr, unsigned, zfunc,
    gamma), `c->cur += n` after each command (00b826fc). The texture setter
    needs its five words as `const u32` locals after the space check, and the
    format as `u32 lo = t->loc + 1 | 8; (lo | (fmt << 8)) | ((cube << 2) |
    (dim << 4) | (mip << 16))` (00b82aa4). Floats go through a union, one
    `o[4]` and one `s[4]`, written twice (00b83b18, 00b835f8).
  - The type of a stored zero decides the schedule: with `Cx* w140; u32 w148`
    the constructor's stores split into two groups around the reload of the
    pointer; two `u32` interleave (00b84464).
  - A table of function pointers compared with an empty function,
    `if (tb[i] != fn_none) tb[i]();`, unrolls into address compares and
    calls (00b82c60, 00b83ecc).
  - `(k & 1) == 0 ? 1 : 3` gives `neg`, mask, `addi 1`; `(k & 1) ? 3 : 1`
    gives `addi -1`, mask, `addi 3` (00b7d904, 30 left).
  - Read the base before the store: `u32 b = p->first; cur = o + n; if (cur -
    b > p->size)` (00b7e050, 00b7df9c).
  - MD5 update functions: a byte copy with `if (n)` around it as a macro
    (00b8ae2c, 00b8a748). 00b8abe8 is hand-written assembly.
  - Factory `T* t = new T; t->cp(*s); *out = t;` (00b7abd4); an object that
    takes its number under a mutex (00b7ae68); a derived-to-base pointer
    keeps a second copy of a register (00b7e1f8); the vertical blank wait
    (00b7a270); a format test as `switch` returning bool (00b775dc).
    Closest left here: 00b8a930 2 (at -O2), 00b89d40, 00b89f90, 00b84fa0 and
    00b76a1c 4, 00b84c0c 14, 00b7bf50 16, 00b7a4e0 and 00b89b98 18, 00b8afdc
    25, 00b7d904 30. 00b8313c (surface setter, 1,212 bytes) has the right
    shape; what is missing is a second test of the chosen target.
'''
open(p,'w').write(s.replace(m,t+m))

p='/home/user/land/docs/handoff-history.md'; t=open(p).read().split('\n')
i=next(k for k,l in enumerate(t) if l.startswith('  - **The script commands**'))
j=next(k for k,l in enumerate(t) if k>i and 'last call left in r3: 0045d908' in l)
new='''  - **The script commands** (about 565 open functions that read values with
    `fn_00041b4c` int, `fn_00041bd0` string, `fn_00041b94` float, and store
    them in a list of records): by hand in `src/game/alloc_table_*`,
    `read_fields_*`. What makes them match:
    - the list allocator, an inlined helper: `u32 s = n * sizeof(T); list =
      (T*)get(h, s); if (s) memset(list, 0, s);` (00478104 and about 60 more);
    - a member that gets the value last, before the epilogue, is a **union**
      (`union { int i; char c[4]; }`): its store aliases everything, a plain
      `int` lets the scheduler move the epilogue loads above it (00428ce8,
      004346c0, 0044c9b4, 004947e0); a `u8` store does the same, a `bool` or
      an enum member has its own alias class (00453200);
    - a part of a record chosen by state comes from an inlined accessor that
      returns the part or 0: `T* p = 0; switch (state) { case 12: case 13: p =
      &r->part; } if (p) p->set(...)` (0045f554, 0045f8e8, 00461198); sign: an
      address with an offset is compared with 0;
    - `mode ? &m->a[m->i] : &m->b[m->j]` as an inline accessor, or both
      branches written out (0044c434, 0044ca60, 004505ec);
    - a null test GCC lays out as unlikely is a test of a pointer, not of an
      int (004b30f0: fn_0037a3c4 returns a pointer);
    - no `extsw` of r3 before `blr`: the function returns `bool`;
    - `cmpdi` on a loop counter: it is a 64-bit integer (00450a14).
  - **Forms:** `shared_tails` (`if (c) {A; T; return} B; T; return` is `if (c)
    {A} else {B} T;`, GCC duplicates short endings: 0046c11c) and
    `forgotten_returns` (a `bool` function that ends without a return gives
    back what its last call left in r3: 0045d908).'''.split('\n')
t[i:j+1]=new; open(p,'w').write('\n'.join(t))

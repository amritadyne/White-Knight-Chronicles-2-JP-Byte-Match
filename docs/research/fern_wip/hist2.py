p='docs/handoff-history.md'; s=open(p).read()
k='  - Swapping adjacent statements automatically still pays on old near misses\n'
assert k in s
n='''  - **Small never-tried -O3 functions are the cheapest matches left below
    Havok.** Writing the 60-250 byte ones by hand from the assembly matched
    more than half within one or two rounds of a few variants each. Forms that
    decided them:
    - an enum map that ends in "no value" returns 1, not 0
      (`switch (x) { case 2: return 2; case 7: return 4; } return 1;`,
      00b48344, 00b4ac74 as an inline helper);
    - a switch whose range test is `cmplwi` takes a `u32` (00b84f38, 00b4848c,
      00b48604);
    - a search returns the index or 0, not a pointer (00b5cbfc, 00b5cc58);
      an inner search is an inline helper `g(t, m, *k++)` (00b5afb8);
    - `u32 i = c; c = i + 1; p[k][i] = ...` instead of `p[k][c++]` (00b29f58);
    - a packet header's third word is a pointer of the type loaded next
      (`O* c`), which keeps the load behind the store (00b02d1c, 00b031c0);
    - a struct aligned to 128 changes the split of large array offsets
      (`t->a[t->n++] = t->s`, 00b457c8, 00b411b0);
    - `if (a) { k = ~63; q = n + 63; } else { k = ~31; q = n + 31; }` for
      `and` with a register mask (00b76e9c);
    - the bump allocator as an inline member with a local for the current
      pointer (00b6bae4, 00b5cd30).
    `add r0,r3,r0` for `this + offset` needs an inline member `char* rel(int o)
    { return (char*)this + o; }` (00b5dcb0).
    Near: 00b63984 7, 00b661f8 2 and 00b42744/00b426f8 (4-vector copy that moves the
    vector at +48 first), 00b63690 4, 00b45b34 6, 00b321c8 8, 00b329e8 8 (two
    zero registers), 00b2a000 17, 00b02c68 26, 00b5b10c/00b5b158/00b5b088/
    00b5b1c0/00b5b244 (`lhzu` copy of 12-byte records) 26-37.
'''
open(p,'w').write(s.replace(k,n+k,1))

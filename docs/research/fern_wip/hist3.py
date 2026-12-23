p='docs/handoff-history.md'; s=open(p).read()
k='  - Swapping adjacent statements automatically still pays on old near misses\n'
assert k in s
n='''  - **Packet builders (callers of fn_00c62684, 0xb02894-0xb06074).** All write
    `struct Hd { short a, b; union { struct { u32 v; int e, d; } i; struct
    { short c, d; int e, g; } s; } u; }` (id, size, 12-byte union payload) and
    derived data at +16; then `o = h->o; o->b = false; o->cur = o->beg + size`.
    Stores through the union alias everything, so they stay ahead of the load
    of `h->o` while the header stores move past it. A vector argument is a
    union too, copied with `for (i < 4) p->v.u[i] = v->u[i]`. This took six
    functions from 40 off to a match (00b02fd8 00b02c68 00b02ba4 00b02a2c
    00b02b08 00b030b0). Sign of a union elsewhere: a register order that is
    right only with -fno-strict-aliasing, and other parts that are then wrong.
    Left: 00b027c4/00b03420 8 (`stvx` two places early), 00b02894, 00b02e4c,
    00b03334 and 00b034f0 (vmx transpose), 00b03614, 00b03954, 00b01f0c,
    00b0230c, 00b03c10, 00b042d8, 00b044a8, 00b04790, 00b06074.
'''
open(p,'w').write(s.replace(k,n+k,1))
p='HANDOFF.md'; s=open(p).read()
i=s.index('- **The middleware (0xa1ff20-0xa2a31c'); j=s.index('\n- ',i+5); print(s[i:j])

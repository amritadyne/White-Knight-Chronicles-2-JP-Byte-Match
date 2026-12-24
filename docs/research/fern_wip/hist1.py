p='/home/user/land/docs/handoff-history.md'; s=open(p).read()
m='  - Swapping adjacent statements automatically still pays on old near misses\n'; assert s.count(m)==1
t='''  - Member offsets split at the struct's alignment. `t->a[i]` at offset 140
    gives `idx*4+128; extsw; add; lwz 12(r)`: the part that is a multiple of
    the offset alignment (16 by default) goes into the index, the rest stays
    a displacement. A displacement of 16 or more after `extsw; add` means a
    larger alignment: `struct T { ... } __attribute__((aligned(128)))` or 256.
    `extsw` on the index is an array member, `clrldi` after the `add` is
    pointer arithmetic. It solved the dirty lists: `a[i] = v; u32 o = b[id];
    u32 k = o & c; b[id] = 0; c += o & 1; q[k] = id;` (00b69540, 00b78894).
  - Command buffer, inlined in most writers of 0xb00000-0xb07000:
    `if (!b->fit(n)) grow(); return b->get(n);`, solved in 00c62684. The new
    node must be made with placement new whose operator has no `throw()`.
    Packet writers on it: 00b0516c, 00b069a8, 00b05714, 00b05294, 00b05404,
    00b05dc8, 00b05f0c, 00b06554, 00b06858, 00b04be8. Their packet header
    needs a union (`u32` or two `short`s at +4), and reading `base` and
    `last` into a local before the packet pointer. Not solved: 00b05574 and
    00b066c4 (39/42; 48-byte copy, `grow` moved to the end), 00b04db4 13.
  - libgcm writers: `if (c->c + 2 > c->e) { if (c->cb(c, 2) != 0) return; }
    u32* q = c->c; q[0] = m; q[1] = v; c->c += 2;` with method header
    `(1 << 18) | reg` (00b898f4, 00b796a4, 00b79a40, 00b78a4c, 00b48770).
  - Reference-counted classes store three vtables: `struct Ro : Rb`,
    `Mi : Ro`, `De : Mi`, with inline constructors and Rb's in 00b2dde8.
  - `cmplw` puts the value that was read first on the left, so reading the
    other operand into a local earlier flips it. `if (p == 0) p = x;` on a
    pointer counts as unlikely and moves to the end; on a `u32` it doesn't
    (00b6bc08). `signed char` shifted left gives `rlwinm 4,20,27`, `u8`
    gives `0,27`. A `bl` with no `nop` after it calls the same file.
  - Hill climbing over statement order finds stores the scheduler ties
    (00b649bc): swap or move one statement, keep the best, compile 30 a round.
    Closest left: 00b6a984 2, 00b415c8 2, 00b2ee00 2, 00b63c9c 2, 00b2e4dc 1,
    00b6bb54 4, 00b0d338 and 00b0d7a8 4, 00b20f0c and 00b212f8 3, 00b5b528 8,
    00b26e04 10, 00b332a4 10.
'''
open(p,'w').write(s.replace(m,t+m))

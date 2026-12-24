import re,sys
p='/home/user/land/docs/handoff-history.md'; s=open(p).read()
m='  - Swapping adjacent statements automatically still pays on old near misses\n'; assert s.count(m)==1
t='''  - Where `if (!fit) grow();` lands depends on what follows. When the code
    after the join runs straight to the return, GCC's "early return" guess
    keeps the block inline; when more blocks follow (even a loop that is
    unrolled later), it moves to the end. So a grow block at the end of
    00b05574 meant that the 48-byte copy is a loop, `for (int i = 0; i < 3;
    i++) *d++ = *s++;`, which also gives its odd addressing (00b05574,
    00b066c4, 00b034f0). `g++ -O3 -fdump-tree-all` shows the guesses in the
    `.profile` file.
  - Two members of one struct never alias, so `d->x = s->x; d->y = s->y;`
    loads everything first; `a[0] = s[0]; a[1] = s[1];` on `u32*` keeps load,
    store, load, store (00b027c4, 00b03420).
  - `(f & 0x20) ? 1 : 2` gives `cntlzw`, `((f & 0x20) == 0) + 1` gives
    `xori`/`subfic` (00affcec's sibling 00affbfc, 10 left).
  - The mx library (0xb76000-0xb8b000) keeps its debug strings, which name the
    helpers: a mutex class whose lock and unlock print through an ostream and
    carry on (00b7f018, 00b7eec4), a counted handle (00b7e554, 00b7e84c,
    00b7e3bc, 00b7e6b4), `do/while` around `mftb` as one asm with its own
    `beq-`, an assertion ending in `while (flag) {}` (00b7c474) or
    `for (;;) {}` (00b7b0e8). A `bl` followed by `ld r2,40(r1)` is an
    import and counts as one with a `nop`.
  - `while (gt(t, fn()))` with an inline `t->w > *p` puts `t->w` on the left
    of the compare; `*fn() < t->w` puts it on the right (00b7a5e4).
    Closest left here: 00b7bf50 16 (two registers swapped), 00b5eb54 and
    00b5ed70 4, 00b5c894 5, 00b0af38 and two copies 8, 00aff8e4 and 00b007cc
    28, 00b04db4 8, 00b82e10 12, 00af37ec 31, 00b5eab8 4.
'''
open(p,'w').write(s.replace(m,t+m))

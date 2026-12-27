R='/home/user/land/'; p=R+'docs/handoff-history.md'; s=open(p).read()
s=s.replace('190 functions, 277 more by 06:00**','190 functions, 277 more by 06:00, 105 more by 08:00**',1)
k='00edeea8 6, 00fc66b0 00e655ec 12, 00e36e28 14, 00c87920 18.\n'; assert s.count(k)==1
H='''    - **Third round, functions of 300-500 bytes (27 December, 06:00-08:00 UTC):
      105 more**, 10 of them reflection initialisers (`tools/hkrefl.py` now
      reads the member table through a non-const `extern u32` and allows
      classes with several second bases) and 4 the hand-written initialisers
      `hkt_sing_00c8ab28.cpp` and `hkt_sing_00c916b8.cpp`.
      - *Collector classes must be root classes* (no base): that alone solved
        eight flip-cast wrappers (00daebcc 00db0eec 00db1080 00db2e50 00db3224
        00db35c0 00db7c68 00dbbc74); the derived collector sets `m_4` again
        (00dbedf8 00dbf6ec 00dbf530 00dbff64). *Agent factories* need one
        class between the agent and hkReferencedObject (00dc5a20 00dc58a8
        00da56d8 00dccae8).
      - *Chunk allocator* (00cb8010 00cb9b60 00fce540): one row per size
        class, a pop that returns a reference. With `return *r` the raw and
        the `clrldi` copy both stay live (`new`: 00e52434 00d164bc, close).
      - *A virtual call through a second base* loads the vtable from
        `lwz r10,16(r11)` with `addi r3,r3,16`: write the shape as `struct Ms
        : Base, Container` and call `m_32->cs()` (00ddc510).
      - *Array loops in destructors* read the size through a member function
        (`sz()`), inner `for (j < 3)` loops are unrolled (00e5f2ec 00effe38
        00d7a508 00e897e8 00dd7400); reverse loops are `m[n - 1 - i]`
        (00dd3ea8 00dd3be8 00dd3d48 00dff558).
      - *A second copy of `this` or of an array* (`mr r30,r3` twice) comes
        from a local reference (`Ca& q = m_28;`) placed just before its first
        use, or from a padded aligned pointer member (00f9a300 00e6d4b8).
      - *Statistics functions* share one template: `sa(c, "Name", array)`
        with `if (capacity >= 0)` (00ef60ec 00df2e98 00edeffc).
      - A two-result function that returns an enum or hkBool avoids the
        null-pointer branch guess; `__builtin_expect` only shows which way a
        branch must go, a different return type usually gives it for free
        (00ca6630 00f3c0d8 00e0bed8: `push` that stores before the size).
      - Ray caster family: order of the input struct's assignments (00d7ea70
        00fdcea0 00fdd00c 00fdd164), a local caster with a two-level virtual
        destructor (00e06a60 00e072c4).
      - Index writers 00d76408/00d75fb8: `p[i] = (u16)(b + i)` against
        `*p++` in the second loop; packed values are `(x & 0xc0ffffff) / 16`
        through a union (00ddc510).
      - Close (instructions): 00e644c0 1, 00ef6988 00f03408's sibling 2,
        00d36e70 00d36fe8 3, 00e520d8 00c947a8 00e54268 00fcd760 00f963d8
        00e89660 00fd5730 00fd5ac4 4, 00d164bc 00ced9a8 00cedb60 6, 00f586f8
        7, 00d15508 8, 00d16af8 00e52434 9, 00d78c20 15, 00de4f68 00ca9c70
        17, 00fdeae8 00e71f80 21, 00e07700 25, 00df6570 30, 00e51ef4 31,
        00e29a98 33. Far: 00e716a0 117, 00df1760 113 (a tail call to itself),
        00d77ec8 148.
'''
H=H.replace(" 00f03408's sibling","")
s=s.replace(k,k+H); open(p,'w').write(s)
p=R+'tools/research/fast/README.md'; s=open(p).read()
if 'base.body' not in s:
  s=s.rstrip('\n')+'''

## Havok helpers

`base.body` holds the shared source pieces (vector class, timers, chunk
allocator, statistics, virtual fillers) that the Havok batches start with;
`gg.py` takes the last version of a function's line out of earlier `m*.body`
files, replaces text in it and adds options. A batch is `cat base.body
new_lines > mN.body`, turned into a script for `hj.py`.
'''
  open(p,'w').write(s)

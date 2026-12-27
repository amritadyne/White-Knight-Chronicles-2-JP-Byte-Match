import sys,re,os,shutil; N=sys.argv[1]; S=os.environ['S']
R='/home/user/land/'; p=R+'docs/handoff-history.md'; s=open(p).read()
m=re.search(r'(\d+) more by 18:00\*\*',s); assert m; s=s.replace(m[0],'%s more by 18:00, %s more by 20:00**'%(m[1],N),1)
i=s.index('    - **Eighth round, FIOS'); m=re.search(r'\n(?=  - |#)',s[i:]); j=i+m.start()+1
H='''    - **Ninth round, register copies and qualifiers (27 December,
      18:00-20:00 UTC): %s more**, 0xa20000-0xb8b000 and some Havok.
      - **Two registers for one pointer come from a pointer type that changes
        its qualifiers.** GCC 4.1 does not propagate a copy across a
        conversion from `volatile T*`, `const T*`, `void*` or `u32` to `T*`,
        so the original's extra `mr` or `clrldi` is an inline function (or a
        parameter) with another pointer type. `conv.py` (new,
        `tools/research/fast/`) tries it on every near miss: 00a38cd0
        00a3ddc8 00b58fe0 00b5b7a0 00c9b110 00d36e70 00d36fe8 00b25fc0.
        A constructor that clears its members in an inline `volatile` method
        has fewer uses of `this`, which swaps the saved registers (00b23a90
        00b23cfc; near 00b23d9c 00b23e40 2, the last store moves up).
      - **A member loaded twice in a row is `volatile`** (00b2f3c0 00b2f4a0
        00b2fad0).
      - **Two `lwz` joined by `rldicr rX,rX,32,31; or`** are one read of a
        `u64` with 4-byte alignment (`typedef u64
        __attribute__((aligned(4))) ua;`), also as an array member: the index
        is then `extsw; add` (near 00a3224c 16, 00a5c9c4 6).
      - **`throw()` on the last callee** lets GCC move instructions before
        the call (`thr.py`); `-fno-strict-aliasing` and `-O3` units inside
        -O2 code were found by scoring with other flags (`fl3.py`: 00a462b4
        00a5d7f8 00a8a16c, 0xb2e000-0xb42000).
      - **Look for a matched function inlined into an unmatched one**:
        00b23834 00b238c8 00b23960 00b239f8 are `fn_00b23260` with constants
        and 00b2f1e4 is `fn_00b2f264` with 16.
      - `goto` gives other branch hints (`bne-`, `beq+`) than an early
        `return` (near 00a5dabc 2).
      - The ring allocator (00b3f180 00b3f6dc 00b3fa38): structs copied to
        locals and a two-pass retry loop. Its static initialiser (00b2efd8)
        needs a plain global array beside separate globals, not one struct,
        and template static members.
      - `int` loop counter with an `int` limit: GCC then keeps the counter
        instead of the limit after the loop.
      - `tryd.py` scores through `tools/try.py -d`: slower than `bat.py`, but
        right for static initialisers and several globals.
''' % N
s=s[:j]+H+s[j:]; open(p,'w').write(s)
D=R+'tools/research/fast/'
for f in ('conv.py','fl3.py','thr.py','tryd.py','fixcast.py','bat.py','inl.py'): shutil.copy(S+'/'+f,D)
p=D+'README.md'; t=open(p).read().rstrip('\n')
t+="""

`conv.py LO HI [K/N]` tries other pointer qualifiers, `void*` and `u32` for
parameters and `volatile` members on the near misses of an address range
(`MN` and `MX` bound the score), `thr.py LO HI` adds `throw()` to the callees,
`fl3.py LO HI` scores with other compiler flags, and `inl.py LO HI` lists
unmatched functions that contain the body of a matched one. `tryd.py` has
`score(addr, sources, flags)` through `tools/try.py -d`.
"""
open(p,'w').write(t)
p=R+'HANDOFF.md'; t=open(p).read(); assert '"Eighth round".' in t; t=t.replace('"Eighth round". Near miss: `rt2.py`, then `mix.py`.','"Ninth round". Near miss: `rt2.py`, `mix.py`, `conv.py`.'); open(p,'w').write(t)

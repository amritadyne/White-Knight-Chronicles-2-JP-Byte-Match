import sys,re,os,shutil; N=sys.argv[1]; S=os.environ['S']
R='/home/user/land/'; p=R+'docs/handoff-history.md'; s=open(p).read()
m=re.search(r'(\d+) more by 14:00\*\*',s); s=s.replace(m[0],'%s more by 14:00, %s more by 16:00**'%(m[1],N),1)
i=s.index('    - **Sixth round, the SGX sound'); m=re.search(r'\n(?=  - |#)',s[i:]); j=i+m.start()+1
H='''    - **Seventh round, sound and network middleware of 200-440 bytes by hand
      (27 December, 14:00-16:00 UTC): %s more**, 0xa28000-0xab0000, same
      flags and file names. Forms that opened many functions:
      - **The declared return type of every callee matters**, even when the
        result is unused: `void`, `int` and `void*` give a different argument
        order and register copies, and a pointer result is predicted non-null.
        `rt2.py` in `tools/research/fast/` toggles them all (`rt4.py` also
        parameter types). Try it first on any near miss.
      - **A global defined in the file with a value** (`St g = {0};`, not
        `extern`, not common) is reached from a base register at offset 0
        (00a96658 00a9b854 00a8080c 00a89220 00aac1c4 00aa4ce4 00a8010c
        00aa747c); passing `(void**)&g.m_12` through a cast then keeps the
        `clrldi r3,r3,32` (00a42198 00a43094). Automated in `rt3.py`.
      - **`and r3,r3,r0` with a constant before the epilogue** (the OR of all
        return codes) and `clrldi r4,rN,61` are GCC's masks for bits known to
        be zero: the source is a plain `return r;` (00a45bbc 00a45980
        00a41ac4 00a4944c 00a496e8 00a49848).
      - **Separate variables for the early return and the result**:
        `u32 e = lock(); if (e) return e; u32 r = 2; ...` gives
        `cmpdi r3,0; mr r0,r3` (00a4a61c 00a3c3fc 00a40a50 00a46514).
      - **Iterators of 0xa56000-0xa5e000** (tables g_01354784_ g_013547b8_
        g_0135441c_): `struct { union { struct { int a, b; }; u64 v; }; }`,
        returned through an explicit out-pointer, passed by value, copied by
        fields (00a5c8a8 00a58548).
      - **A 64-bit id passed by value** (struct of two ints) kept in its home
        slot (`std` on entry, `ld` at a later call, no register copy): the two
        reads go through different alias forms, `*(const u64*)&p` in one
        inline and the same with a `may_alias` u64 in the other
        (00a3da6c 00a3d7b4 00a3d614). Not solved: 00a3e0ac 00a332d8.
      - **Error blocks laid out in another order** (serialisers
        0xa410f8-0xa4189c): the cursor member is a **pointer** compared with
        a `u32` limit (`s->end <= (u32)s->cur`), which sets the prediction of
        `if (!s->cur)`. A pointer-typed member or argument also explains
        `bne+` and a then-branch placed out of line (00a57f30 00a2fed8).
      - **The same `return K` both inline and shared**: `goto bad;` with
        `bad: return K;` at the end (00a58134 00a582d4 00a57f30).
        `mt.py` tries member types, shared returns and swapped comparisons.
      - The order of stack declarations gives the slots (later = lower);
        `*(int may_alias*)o = 0` for the first `*out = 0`; `m.tot = l; m.tot
        += n;` for the operand order of `add` (00a4b1fc 00a4b480 00a4a7c4);
        small `__builtin_memset` for `std/std/stw` of zero; an `int` instead
        of `s8` local for the operand order (00a83d88); `goto` to the last of
        two equal `return` blocks (00a619ec).
      - `ss.py` (new) climbs over statement moves inside straight runs; it
        solved 3 of 100 near misses, so statement order is mostly right.
      - **SGX flag words of 48 bits** (three `u16` of the voice registers read
        through a `u16*` cast): `z = (((p[1] << 16) | ((u64)p[2] << 32)) |
        p[0]) | m`, then three stores of `z`, `z >> 16`, `z >> 32`
        (00aa6dcc 00aa6e64 00aa7214 00a9db64).
      - **`volatile` members changed by another thread** keep the store order
        and put a load after the store before it: ring counters of the SGS
        file slots (00ab3764), list links of the SGX threads (00a7a020 open).
      - **A tail call or `bl` + `nop`** before the epilogue tells whether the
        callee is local: `extern "C" fn_` for `bl`/`nop`, a static `stub_`
        for `b` (00aa6dcc 00aa6e64 00aa65d0).
      - **`s64` for a result only passed on** (no `extsw` between the call and
        the use): callee, variable and callback parameter all `s64`
        (00ab0d38 00ab4bac 00a4db34; `s64` function for 00aae458 00aaf37c).
      - `u32 m = 1 << b; if (p[i] & m)` keeps `slw`/`and` (00a457f0);
        `if (!cond) { log; return 0; } return x;` with the error branch first
        (00aa97c4); a handle check written out in the function with an
        assignment inside the condition (00ab2c48 00ab3f0c).
      - 0xaa0000-0xab8000, near: 00aa81d8 58, 00aa9c3c 41, 00aa85ec 17,
        00aabe78 8, 00aae648 4, 00aaecdc 24, 00ab1400 61, 00ab1768 4,
        00ab1e44 54, 00ab2160 8, 00ab2c48 2, 00ab5204 10.
      - Near (words that differ), 0xa28000-0xa60000: 00a5e114 1,
        00a2ffc4 00a3103c 00a385dc 00a3ddc8 00a3dfa0 00a43938 00a58744
        00a5dabc 2, 00a33aa8 00a3e0ac 00a40e04 00a41c68 00a41d8c 00a463cc
        00a53d40 00a540fc 00a586d4 00a5bacc 4, 00a3232c 6, 00a57f30-style
        candidates: 00a3d21c 12.
''' % N
s=s[:j]+H+s[j:]; open(p,'w').write(s)

D=R+'tools/research/fast/'
for f in ('rt2.py','rt3.py','rt4.py','ss.py','mt.py'): shutil.copy(S+'/'+f,D)
p=D+'README.md'; t=open(p).read().rstrip('\n')
t+="""

`rt2.py FILES` toggles the declared return types of the callees, `rt3.py` the
way a global is declared (`extern` or defined with a value), `rt4.py` the
parameter types too, `ss.py` moves statements inside straight runs, `mt.py`
changes member types and shares equal returns. All take
candidate files that end in `// as SYMBOL ADDRESS`, score them with `bat.py`
and write to `$S/rtok/` (`S`: a scratch directory that also holds
`m_land14.txt`, a list of matched addresses to skip).
"""
open(p,'w').write(t)
T=sys.argv[2]; Q=sys.argv[3]
for n in ('HANDOFF.md','README.md'):
    t=open(R+n).read(); t=t.replace('38,801',T).replace('27.07%',Q); 
    if n=='HANDOFF.md': t=t.replace('grep "Sixth round".','grep "Sixth round", "Seventh round". Near miss: `rt2.py` first.')
    open(R+n,'w').write(t)

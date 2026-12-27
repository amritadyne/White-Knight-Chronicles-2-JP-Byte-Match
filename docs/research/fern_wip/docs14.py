import sys,re,os,shutil; N=sys.argv[1]; S=os.environ['S']
R='/home/user/land/'; p=R+'docs/handoff-history.md'; s=open(p).read()
m=re.search(r'(\d+) more by 12:00\*\*',s); s=s.replace(m[0],'%s more by 12:00, %s more by 14:00**'%(m[1],N),1)
i=s.index('    - **Fifth round, functions of 440-700'); m=re.search(r'\n(?=  - |#)',s[i:]); j=i+m.start()+1
H='''    - **Sixth round, the SGX sound and file code by hand (27 December,
      12:00-14:00 UTC): %s more**, nearly all of 0xa1ff20-0xac0000, plain
      `-O2`, `src/game/sg_*.cpp` (classes with constructors:
      `x2_*.cpp`, `-O2 -fno-exceptions`). What made it fast: a driver that
      compiles 5-40 variants of a body in one file and scores them all.
      - **A call with a nop behind it leaves the source file, one without
        stays in it.** Same-file callees need a `static noinline` stub with an
        asm body, or the registers around the call differ. `fixnop.py` in
        `tools/research/fast/` reads the original's calls and turns the
        declarations into stubs (or back). `ld r2,40(r1)` counts as the nop.
      - **alloca**: `mr r31,r1`, `ld r0,0(r1)`, `stdux rX,r1,rN` =
        `__builtin_alloca(n)`; in an inner block a C99 array `T a[n]` (about
        30 functions).
      - **Intrusive lists**: `clrldi r9,r11; lwz r0,8(r9); cmpwi; blt` = a node
        type that differs from the element type, `struct Nd { Nd *m_0, *m_4;
        int m_8; }` with a negative id at the end, and `template<class T> T*
        nxt(Nd* s) { Nd* n = s->m_4; if (n->m_8 < 0) return 0; return
        (T*)n; }`. A loop that may unlink fetches the next node first
        (untyped `nx`). Game functions with the loop: 000837ec 0012b1a0
        002769a4 00440cc4; larger ones here: 00a7de30 00a859ac 00a9baf0
        00aa150c 00b8e298 00cf46c8 00cf5100 00cf7938.
      - **volatile fields**: the same field loaded again without a call in
        between (00a89738 00aaec08).
      - **Clamps**: `int q = -128; if (x > -129) { q = x; if (x > 128) q =
        128; }`; a constant one off the limit marks this form. For floats
        `if (!(v < 1.0f)) ... else if (v < 0.0f)` avoids the `cror`.
      - **s64 returns**: a result moved without `extsw`, or tested with
        `cmpdi`, comes from a function that returns 64 bits; `cmpdi` on a
        pointer parameter is a reference (`if (&p)`).
      - `clrldi rX,rY,61`, or `rlwinm rX,rY,0,30,30`, before a return is a
        u32 result whose constants use only those bits (`return 5`, `return
        2`), not a mask in the source.
      - `switch (k) { case 16: case 17: ... }` puts a call inline that a range
        `if` moves to the end (00aa6520). `__builtin_memset(&t, 0, n)` for
        `vxor; stvx` zeros.
      - **Aligned structs with unions**: `addi rX,rX,656; extsw; add; std
        r0,48(r9)` (one offset in two parts, no `stdx`) = an array of unions
        in a struct with `aligned(16)`/`aligned(128)` (00a90180 00a921c4
        00a9f080).
      - **48-bit register masks** (`lhz; mr r7,rP; lhzu r9,2(r7); mr r8,rP;
        lhzu r0,4(r8)`): three u16 read and written through three pointers or
        references, `static inline s64 g(const u16& a, const u16& b, const
        u16& c) { return (b << 16) | ((s64)c << 32) | a; }` (00aa6dcc
        00aa733c; open: 00aa6e64 00aa7214 00a83318).
      - **A check with a log line that several functions share** is an inline
        `static inline bool ck(int i) { if ((u32)i > 3) { log; return false; }
        return true; }`; written out, the argument set-up moves (00aa1344
        00aa2440 00aa254c 00aa2654 00a9f080).
      - A `pure` strcmp lets loads leave a loop (00a93978). A parameter
        `const void*` that is returned as another type stays in r3
        (00a9360c).
      - *Constant function tables* (`const_globals` in `permute.py`, off by
        default): `extern const` globals, 40 reflection callbacks at
        0xa68978-0xa6b4e8.
      - Closest left: 00a90388 6, 00a8a16c 2 (store order), 00a97090 6,
        00a89420 6, 00aa50d4 6, 00aa747c 5, 00aadeb8 2, 00aabe78 8, 00ab1fd0 2,
        00a419b0 30, 00a41f6c 8, 00a42010 15, 00b2f3c0 14, 00b329e8 8,
        00b332a4 10, 00b45b80 6, 00b6a984 2, 00a5ea68 00a5e978 00a54274
        00a964e4 2, 00a9dde4 4; 00aa4ce4 00aa4d38 00aa509c 00a8833c 00aa4d84
        (a branch that GCC turns into arithmetic for me).
'''%N
s=s[:j]+H+s[j:]; open(p,'w').write(s)
for f in ('fixnop.py','nn.py','nb.py','mlv.py','un.py','seq.py'): shutil.copy(S+'/'+f,R+'tools/research/fast/'+f)
p=R+'tools/research/fast/README.md'; t=open(p).read().rstrip('\n')+"""
- `fixnop.py FILES` compares the calls of a kept source with the original's:
  callees called without a nop become static noinline stubs, others externs.
- `nn.py`, `nb.py` list the nearest matched function of each unmatched one
  (byte and mnemonic distance); `un.py LO HI MIN MAX` lists what is unmatched.
- `mlv.py` varies the class levels of several classes at once; `seq.py`
  applies chains of `permute.py` forms to one kept source.
"""
open(p,'w').write(t)
p=R+'HANDOFF.md'; t=open(p).read(); k='- **The middleware (0xa1ff20-0xa2a31c,'; assert k in t
t=t.replace(k,"""- **SGX sound/file code, 0xa2a31c-0xac0000 (`-O2`), by hand pays best now**: small
  ones are easy; stubs by `fixnop.py`, grep "Sixth round". Left: `un.py a20000 b8b000 12 400`.
"""+k,1)
# keep it short
k='- **Havok** (Fern) pays best: `copies.py` pairs and small singles with `hj.py` in\n  `tools/research/fast/`; FIOS is down to hard ones. Grep "Havok, first batch".\n'
assert k in t; t=t.replace(k,'- **Havok** (Fern): `copies.py` pairs, then `hj.py` (`tools/research/fast/`). Grep "Havok, first batch".\n')
open(p,'w').write(t); print(len(t.split('\n')))

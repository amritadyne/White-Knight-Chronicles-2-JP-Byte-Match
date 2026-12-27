import sys,re,os,shutil; N=sys.argv[1]; S=os.environ['S']
R='/home/user/land/'; p=R+'docs/handoff-history.md'; s=open(p).read()
m=re.search(r'(\d+) more by 16:00\*\*',s); s=s.replace(m[0],'%s more by 16:00, %s more by 18:00**'%(m[1],N),1)
i=s.index('    - **Seventh round, sound'); m=re.search(r'\n(?=  - |#)',s[i:]); j=i+m.start()+1
H='''    - **Eighth round, FIOS, resource classes and render code by hand
      (27 December, 16:00-18:00 UTC): %s more**, 0xab0000-0xb8b000, -O2.
      - **Types and statement order have to be searched together**: `mix.py`
        (new, `tools/research/fast/`) climbs over both, plus operand order
        and field types. 312 near misses at 60 s each gave about 5%%
        (00b6bb54 00b33998 00b321c8 00a43938 00ab1fd0 00a332d8 00a3fa6c
        00a41d8c 00a4d6a4 00e427ac 00f963d8 00b47e14). `al.py`, `tym.py` and
        `clm.py` do the parts; `retag.py` repairs the `// as` tags and
        `fixcast.py` turns a result that needs `-fpermissive` into valid C++.
      - **A union member access has alias set 0** in GCC 4.1: the render-state
        cache writes through `d->m_52.v = s->v` (a union), and the command
        cursor load then has to stay after the store (00b45b80 00b45f44; near
        00b45c4c 12, 00b45d0c 6, 00b45e64 10).
      - **`volatile` state words** switched on after they are stored: `s->m_16
        = a; switch (s->m_16)`, mapped by an inline function (00b47e14; near
        00b48040 2).
      - **`u32 n = h->count; while (n--)`** gives `clrldi rN,rN,32` before
        `mtctr`; every `for` form gives `,48` for a `u16` count (00b5dd18
        00b5c5f8). **An inline function that takes the fields by value**
        (`at(t, t->m_8, t->m_16)`) fixes the operand order of the address sum
        (00b5de60 00b5dc0c 00b63984 00b41084).
      - **A search helper with a `u16` count, called with an `int` copy of the
        count** (`int n = t->m_50; return find(p, n, id);`) gives the extra
        `mr` of the count (00b60a50 00b60d44 00b63c9c).
      - **A pointer kept in a `u32` or `int` member and cast** loses GCC's
        guess that pointers are not null: `if (!h->p) return 0;` then stays
        in line and the main path moves behind it (00b63f0c 00b63fa8).
      - A search over children starts from its own result: `Nn* r = eq(name) ?
        t : 0; if (!r) loop` (00b69814).
      - A member container used through a reference with inline `begin()` and
        `end()` gives `addi rX,this,off` and loads from it (00b661f8
        00b69ab8).
      - Destructor and constructor families match as real C++ classes with
        inline base classes (00ac15ec 00ac1718 00ac185c, 00abf810-00abfff4,
        0xb0c440-0xb0d7a8: two vtable stores are two inline derived classes).
      - A **second copy of a parameter** (`T* q = p;`) used in half of the
        function explains an extra `mr` (00a79f8c 00aac5b8).
      - `n * 12` written `(n << 4) - (n << 2)` for the operand order
        (00b3270c 00b33998); byte fields packed with masked shifts,
        `((k->b[2] << 16) & 0xff0000)` (00b45ed8); a cursor allocator needs a
        `char*` cursor with `u32` limits (00b6ba78 00b6b9e4).
      - `bat.py` does not see `nop`s or the operand order of some `add`s: a
        zero there still needs `check.py` (00ac076c is a false zero).
      - Near: 00b49c4c 6, 00b60c30 27, 00b59ccc 17, 00b58fe0 26,
        00b4aecc and 00b4b034 10, 00b426f8 24, 00b5b7a0 14,
        00b41b28 4, 00b24f4c and 00b25138 2.
''' % N
s=s[:j]+H+s[j:]; open(p,'w').write(s)
D=R+'tools/research/fast/'
for f in ('al.py','tym.py','clm.py','mix.py','retag.py','fixcast.py','best.py'): shutil.copy(S+'/'+f,D)
p=D+'README.md'; t=open(p).read().rstrip('\n')
t+="""

`mix.py FILES` searches types, statement order and operand order together
(`RND` rounds, `NP` candidates a round, `MXT` seconds, `SEED`) and writes to
`$S/tym/`: `ADDR.cpp` is a match, `p0_ADDR.cpp` one that needs
`-fpermissive` (`fixcast.py` inserts the casts), `pN_ADDR.cpp` the best near
miss. `al.py` tries alias forms and second copies, `tym.py` types only,
`clm.py` is a statement-order climber to import. `retag.py FILES` rewrites
the `// as` lines from the compiler's own symbols; `best.py` lists the best
candidate per unmatched address.
"""
open(p,'w').write(t)
T=sys.argv[2]; Q=sys.argv[3]
for n in ('HANDOFF.md','README.md'):
    t=open(R+n).read(); assert '39,033' in t; t=t.replace('39,033',T).replace('27.46%',Q)
    if n=='HANDOFF.md': t=t.replace('"Seventh round". Near miss: `rt2.py` first.','"Seventh round", "Eighth round". Near miss: `rt2.py`, then `mix.py`.')
    open(R+n,'w').write(t)

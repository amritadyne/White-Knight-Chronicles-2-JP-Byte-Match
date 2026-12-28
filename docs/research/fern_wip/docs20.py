import sys,re,os,shutil; N=sys.argv[1]; S=os.environ['S']
R='/home/user/land/'; p=R+'docs/handoff-history.md'; s=open(p).read()
m=re.search(r'(\d+) more by 20:00\*\*',s); assert m; s=s.replace(m[0],'%s more by 20:00, %s more by 22:00**'%(m[1],N),1)
i=s.index('    - **Ninth round, register copies'); m=re.search(r'\n(?=  - |#)',s[i:]); j=i+m.start()+1
H='''    - **Tenth round, the allocator (27 December, 20:00-22:00 UTC): %s
      more**, most of 0xb9c4f0-0xba1074 and the sound and socket code.
      - **`dlmalloc` 2.8.3** (public domain, from the copy in the
        `libffi-sys` crate): `src/game/dlmalloc.c` with
        `include/wkc2_dlmalloc.h` and `wkc2_dlmalloc_body.h` holds the whole
        allocator, compiled as **C** at -O2: 21 functions, `free` (3,588
        bytes, 00b9dac4) among them. Sony's check functions return 1 instead
        of stopping, every call ends in a trace record (00b9d070) and memory
        comes from system calls. `mparams` is **static**: an extern one
        reloads its members in the trace loop.
      - **GCC 4.1 visits variables in the order of their declaration
        numbers** (a hash of `DECL_UID`, so mostly modulo a prime such as
        251). In big functions the *number of declarations in the file*
        therefore decides register names, operand order of `add`/`or`, loop
        rotation and block order. `free` went from 95 differing lines to 0 by
        that number alone; where the declarations stand hardly matters.
        `decls.py` (new, `tools/research/fast/`) sweeps it. Small functions
        do not move. Before giving up on a big function whose only
        differences are registers and operand order, sweep.
      - **MALLOC**: 00b9e8e8 (6,896 bytes) is at 45 of 1,724; every line but four is right for some number. Those
        four: `cmpw r26,r0` of `m == mparams.gm` (twice; a `volatile` read
        fixes it) and `lwz` before `add` in the loop over segments. Also near:
        00ba0988 (one `clrldi` two places early).
      - **A cast on a call's result keeps an extra register copy**: declare
        the callee with the right return type (`ret.py`: 00a4ac80 00a4b704
        00a4ba44 00a61604).
      - **Mixed `int` and `u32` operands stop GCC from regrouping** `a | b |
        c`: 00a2de14 needs `(u32)(b << s) | a` (near 00a2dff4 4).
      - `(u8)(1 << j) & m[i]` keeps the shift, `1 << j` becomes `m >> j & 1`;
        a class whose constructor clears it with `memset(this, 0, n)` gives
        the `stvx` run (near 00a4c2dc 22).
      - `memcpy(p, array, 35)` from an `extern const char a[35]` is a byte
        copy (00a2d238).
      - `n = x = 0` in one statement shares one zero register; `u32 h =
        o->m_0` read before an indirect call keeps the original's load order
        (00a49ecc). Its bigger sibling 00a499a8 (1,316 bytes) is at 170: the
        pointer parameter and its per-part copies swap r28 and r31.
''' % N
s=s[:j]+H+s[j:]; open(p,'w').write(s)
D=R+'tools/research/fast/'
for f in ('ret.py','wr.py','wrapg.py','u2/decls.py','bat.py'): shutil.copy(S+'/'+f,D)
p=D+'README.md'; t=open(p).read().rstrip('\n')
t+="""

`decls.py ADDR FILE LO HI STEP FLAGS` puts LO to HI unused declarations before
a function: big functions change registers, operand order and block order with
that number. `ret.py LO HI [K/N]` tries other return and parameter types for
the callees, `wr.py LO HI` and `wrapg.py ADDR` move the body into an inline
function or turn early returns into a result variable (`MX`: highest score).
"""
open(p,'w').write(t)
p=R+'HANDOFF.md'; t=open(p).read()
a=t.index('- `dlmalloc` 2.8.3 (public domain; libffi ships it)'); b=t.index('- Squirrel\'s last one')
t=t[:a]+'''- `dlmalloc` (0xb9c4f0-0xba1074) is matched but for `malloc` (00b9e8e8, 45 of
  1,724 lines) and 00ba0988; history, "Tenth round".
'''+t[b:]
assert '"Ninth round". Near miss: `rt2.py`, `mix.py`, `conv.py`.' in t
t=t.replace('"Ninth round". Near miss: `rt2.py`, `mix.py`, `conv.py`.','"Tenth round". Near miss: `rt2.py`, `mix.py`, `conv.py`; big ones: `decls.py`.'); open(p,'w').write(t)

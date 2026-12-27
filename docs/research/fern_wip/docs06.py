import re
R='/home/user/land/'; p=R+'docs/handoff-history.md'; s=open(p).read()
i=s.index('**Havok, first batch'); s=s[:i]+s[i:].replace('**Havok, first batch (27 December): 190 functions**','**Havok, first batch (27 December): 190 functions, 277 more by 06:00**',1)
m=re.search(r'      3, 00f770b0 2, 00f983d0 4\.\n',s); assert m
H='''      3.
    - **Second round, functions of 130-300 bytes (27 December, 04:00-06:00
      UTC): 277 more.** Same table method, two to three rounds of options each.
      - *Inlining depth decides `mr` or `clrldi`*: a pointer that reaches a
        call through zero or one inline function is passed raw, through two or
        more as `clrldi rN,rM,32`. An extra empty class or inline step fixes it
        (00f237a4, 00df6268, 00dbc134). The other way round, a virtual call
        without `clrldi r3` goes through a base reference (`const Sh& s =
        *this; s.f()`, 00d8a13c, 00de1690, 00d8a020).
      - *Two live copies of one parameter* (`mr r31,r5; mr r30,r5`) where the
        original has one: take the parameter by its base type (`hkJob&`) and
        cast it to the derived one in the body (00e36834, 00fe1e20).
      - *The vtable register of `new X(...)`* drops by one (r11, r10, r8, r7)
        for each class between X and hkReferencedObject (agents: 00db250c
        00db2458 00dba35c 00db9f2c 00db6168 00db5dcc 00da5620 00dafae0).
      - *Agent dispatch*: `m_2464[t].f[k](...)`; read both shape types into
        const locals before choosing the table, with `int t`, not `u8`
        (00dcc3e8 00dcc9d4 00d7cff4). Transform agents: 00dd13cc 00dd1e58.
      - *Timers*: the monitor stream is a second thread variable (offset
        -28092): `if (s->m_48 > s->m_16) { e = (E*)s->m_16; e->n = "Tt..";
        e->t = mftb; s->m_16 = e + 1; }`; "Et" ends one, "Lt"/"St" is 16
        bytes (00e36834 00e519d8 00fe1e20).
      - hkArray: `operator=` keeps the capacity in `const int m = c &
        0x3fffffff` (00e582a0 00e5de10 00f2d920); a push that builds in place
        is `T& r = d[n]; n++; return r;` (00cf23bc, 00f577b8) or `return
        d[n++]` (00cee93c, 00cf219c); index-of and remove is a loop in the
        function with int casts (00dd3808 00f54ba4 00e70550).
      - Maps: insert with the empty test after the compare and an `eq()`
        helper, `*(E*)(i * (int)sizeof(E) + (int)d)` for the operand order
        (00cb91c8 00cb96d8). The same `(Bx*)(a * 16 + (int)o)` idea: `Bx* q =
        a + o; ... q++` (00fd6038).
      - A dot product stored and read back as a float: `union { V4 q; float
        f[4]; }`, not hkV `(0)` (00d73f08). An enum with a larger spare value
        stops `x == 0 || x == 3` from becoming a range test (00e22ce0). A
        float argument takes an integer register slot too (00e57fd4). A float
        zero stored with `li r0,0; stw` is an integer-typed zero (00cc3a74).
      - A destructor chain D1/D2 whose base is external: `virtual ~Bs()
        __asm__("._ZN...D1Ev")` (00e5d9a0 00e5dc30 00edf800).
      - `if (n < 0)` and `if (a >= b) B else A` layouts, the order of `m_a =`
        stores and `if (x) if (y)` against `&&` are worth an option each
        every time; most of the last two-instruction differences were one of
        these.
      - Close (instructions): 00ca38bc 1, 00ede9d8 00f55438 00fe56e8 00decb28
        00e60814 00f48cc4 00f492e8 00cb92e4 00cb97f4 00dd5068 00e02e80
        00f026c8 00e67470 00c87d00 00c87c1c 2, 00cf31c0 00eef7f4 00cc3a74
        00cc5600 4, 00fcb048 00dd0ba0 00dd1c38 00dd1d48 5, 00f59718 00f5bb38
        00edeea8 6, 00fc66b0 00e655ec 12, 00e36e28 14, 00c87920 18.
'''
s=s[:m.start()]+H+s[m.end():]; open(p,'w').write(s)

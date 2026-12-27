import sys,re; N=sys.argv[1]
R='/home/user/land/'; p=R+'docs/handoff-history.md'; s=open(p).read()
m=re.search(r'(\d+) more by 10:00\*\*',s); s=s.replace(m[0],'%s more by 10:00, %s more by 12:00**'%(m[1],N),1)
i=s.index('    - **Fourth round, a second look at the near misses'); m=re.search(r'\n(?=  - |#)',s[i:]); j=i+m.start()+1
H='''    - **Fifth round, functions of 440-700 bytes (27 December, 10:00-12:00
      UTC): %s more**, about 75 by hand in `src/game/hk3_*.cpp`, 22
      reflection files.
      - **The register of a stored vtable pointer counts the class levels.**
        Every empty constructor or destructor level above the class leaves a
        dead vtable store that takes the next register: one level r0, two r9,
        three r11, then r10, r8, r7. If only that register differs, add empty
        classes: `struct L : Base { virtual ~L() {} };` for destructors, a
        class with forwarding constructors for constructors. `lvl.py` in
        `tools/research/fast/` tries 1-4 levels above every class of a kept
        source; the first 40 candidates gave 14 matches that had resisted for
        two days (00c947a8 00e54268 00d15508 00e5f6a0 00e5f7e8 00e5f918
        00dae888 00dae5a0 00dd0268 00fd35d8; agents 00db0590 00db08d4
        00dbd188). It should hold for the game's own classes too.
      - *Reflection reader, round two* (`tools/hkrefl.py`): members whose enum
        or class is a loaded extern pointer, aligned members with an
        out-of-line constructor, attributes with hkBool members and range
        attributes. The attribute definitions come in an order the reader
        can't see: a random search found it (`ORDERS` in the tool). Still
        failing: 00d957cc 93%%, 00deaac8 90%%, 00dfea98 (one register),
        00c897d8 00cee480 00ca973c, and 00d747c0 00d862f4 (another layout).
      - *Thread memory* (00c8e590 00c8f588 00c8fc00 00c8fe78 00c90108
        00c90408 00c90708): PRE inserts expressions in the order they first
        appear, so the big-block call goes last; `const int t = m_36` read
        once; objects built in place use ONE pointer variable.
      - *Stack arrays* (hkLocalArray, 00f54d0c, 00e423d0): `~La()` gives the
        memory back and then runs `~Ar()`; the array's fields are set
        `d, c, s`. Near: 00e4223c 39, 00f7cc68 31 (`mr` of the thread
        pointer).
      - *A member array read more than once*: take `hkArray<T>& a = m_336;`
        first; the original then addresses it by `addi rN,this,off`
        (00ca7ca8 00e029c0). `m_data[m_size++] = t` is another form.
      - *Agent dispatch*: `const Fe& fe = table->get(a, b); fe.f0(a, b, in,
        0)`, with the collidables as `const Co& a = m_16` (00e6b8a0 00fe1008
        00e03c80).
      - *Queued world operations*: a base class with the type byte and one
        class per operation, built on the stack; one struct for all of them
        moves the stack slots (00df4a30; 00df9d50 is at 35).
      - *Inline system calls* (`sc` with r11): semaphores 102/104/108
        (00fd4258), usleep 141 (00c924ac), event queues and ports 100 101 105
        138 (00fd4078 00fd4360 00cb67b8); `lwarx %%0,%%y1` with
        `mfocrf %%0,0x80` for the atomic loops (00cb67b8 00cb6708).
      - *Interleaved bases*: a first base without a virtual is moved behind
        the polymorphic one; give it a virtual (00e4e9c8).
      - *Statistics* (`calcContentStatistics`): `extern const Kl g_...;` and
        `&g_...` for the class object (00dd4cd4 00ddb990 00e1fc6c); a complete
        8x8 unroll (00d77a80).
      - *fnv_decomp* gave the statement order of hkMapBase::remove (00cb8570
        00cb86e0).
      - *A switch over motion types with placement new* (00df6f54): define
        `min`/`max` operands in the order x, y, z but call `max(y, z)`; one
        `break` per case, `default` last.
      - Closest left: 00dec434 6, 00dde680 14, 00e2df98 4 (`add` order in a sort with a function
        pointer), 00e0a100 2 (`mr r30,r4` for a pointer parameter), 00f59a08
        8 (f0/f13), 00c86b80 4, 00f6c15c 00f6c228 5, 00d14500 74,
        00cbb118 63, 00e41650 103 (block order), 00caa088 14, 00fdf7b0 42.
'''%N
s=s[:j]+H+s[j:]; open(p,'w').write(s)

p=R+'tools/research/fast/README.md'; t=open(p).read().rstrip('\n')+"""
- `lvl.py ADDR...` inserts 1-4 empty class levels above each class of a kept
  source. Use it when only the register of a stored vtable pointer differs.
"""
open(p,'w').write(t)
p=R+'HANDOFF.md'; t=open(p).read(); k='- **Havok** (Fern) pays best:'; assert k in t
t=t.replace(k,"""- **Vtable pointer in the wrong register?** r0 is one class level, r9 two, r11
  three, then r10, r8: add empty bases (`lvl.py`, grep "counts the class levels").
"""+k,1)
i=t.index('- Reflection files (`tools/hkrefl.py'); j=t.index('- **C++ library',i)
t=t[:i]+'- Reflection files (`tools/hkrefl.py --dry -v`): 8 left, grep "round two".\n'+t[j:]
open(p,'w').write(t)

import sys,re; N=sys.argv[1]
R='/home/user/land/'; p=R+'docs/handoff-history.md'; s=open(p).read()
s=s.replace('106 more by 08:00**','106 more by 08:00, %s more by 10:00**'%N,1); assert '%s more by 10:00'%N in s
i=s.index('    - **Third round, functions of 300-500 bytes'); m=re.search(r'\n(?=  - |#)',s[i:]); j=i+m.start()+1
H='''    - **Fourth round, a second look at the near misses (27 December,
      08:00-10:00 UTC): %s more.** 450 kept sources, three cheap passes, all in
      `tools/research/fast/`: `ptype.py` (each pointer or reference parameter
      as `u32` or `u64`), `ptype2.py` (the body moved into an `always_inline`
      helper behind a wrapper with other parameter types) and `auto2.py` (a
      short random climb per function on `bat.py`, 20 rounds of 30 variants).
      Score a thread variable's `lwz; add r,r,r13` and `addis; addi` as
      equal, or the linker's relaxation hides finished functions (00e52434).
      - *Parameter types*: `mr` where ours has `clrldi rN,rM,32` is a `u32`
        parameter cast back in the body (00f58980 00f59f68 00d8d348 00dfd61c
        00e67470 00f008a0 00f53d30), or `u64` (00f5cc38 00f5cc88).
      - *Dispatch table entry*: a struct with named function members, not an
        array of them, keeps `&table[k]` in a register and calls through
        offset 4/8/12 (00dd0ba0 00dd1c38 00dd1d48).
      - *A condition through a method that returns `hkBool`* stops the tree
        optimiser from merging later loads and null checks (00f3aec0).
      - *Operand order of an `add`*: first put the base pointer in a local of
        the element type (`E80* b = (E80*)p; b + k`, 00f55438).
      - *`clrldi r3,r3,63` on a result* is a two-valued enum (hkResult), not
        bool (00c93cb0). A member stored late among zeros is a float
        (00f48cc4 00f492e8).
      - Free-list allocation that uses its result again (00e525f0 00e52838
        00f3ac88 00f3b118): `void* p = q->h; if (p) { q->n--; q->h = ...; }
        else p = slow(k, s); return p;`.
      - Transform copy: class `Tf` with `col(i)` and a `do { } while (--i >=
        0)` loop (00db6ddc 00dd0e58); aabb growth as two helper calls, min
        then max (00d80ef0); ring buffer `setCapacity` (00f3ac88); array
        assignment that compares `n` with `cap & 0x3fffffff` (00f27c58).
      - *One class per vtable store* also holds for shape constructors
        (00ddc874) and agents with all work in the root class (00dd1090).
      - Same-file callee without `nop`: a `static noinline` stub (00d15af8).
      - Order from fnv_decomp: hkpWorldCinfo (00e1f200 00e1f44c).
      - Close: 00df3ff4 35 and 00df3c54 28 (entity listeners: a second load
        of `m_220` that only the RTL passes remove), 00fd1408 69 and 00fd11b8
        89 (swept transform lerp, stack slot order), 00f266fc 84 (dashpot),
        00e1fdfc 00e20258 41 (hkpWorldObject), 00d83b70 28.
      - *Reflection files*: `tools/hkrefl.py` skipped initializers that test
        the priority with `xoris; cmpwi -1` instead of `lis; ori; cmpw`; it
        now reads both (7 more: 00cb768c 00d88a10 00df62f8 00f03bcc 00f45278
        00f46698 00f6bc28). 21 others still fail; `--dry -v` says why.
      - *A function that calls itself* (sine and cosine, 00c8c0e8 00c8c9e0):
        write the recursion for negative arguments; GCC inlines it 8 deep.
'''%N
s=s[:j]+H+s[j:]; open(p,'w').write(s)
p=R+'tools/research/fast/README.md'; t=open(p).read().rstrip('\n')+'''

Second look at near misses (Havok, `$S/keep/hj_ADDR.cpp`):

- `ptype.py ADDR...` pointer and reference parameters as `u32`/`u64`
- `ptype2.py ADDR...` the body as an inline helper behind a wrapper
- `auto2.py ADDR...` random climb with `bat.py`; `kp.py` verifies and keeps
- `alt2.py` `R(addr, [(old, [new, ...]), ...])` tries every combination of edits
'''
open(p,'w').write(t)

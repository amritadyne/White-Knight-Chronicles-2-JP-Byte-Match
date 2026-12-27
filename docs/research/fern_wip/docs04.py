import os,re,shutil,sys
S=os.environ['S']; R='/home/user/land/'; N=sys.argv[1]
def put(p,a,b,after=False):
    s=open(R+p).read(); assert s.count(a)==1,(p,a,s.count(a)); open(R+p,'w').write(s.replace(a,a+b if after else b))
H='''  - **Havok, first batch (27 December): %s functions**, `src/game/hk3_*.cpp`,
    `-O3 -fno-strict-aliasing -fno-exceptions`: constructor, "finish" and
    destructor pairs from `copies.py` up to 512 bytes. Method: a shared prelude
    (hkReferencedObject, hkArray, hkBool, thread memory; `hk1.py`), one template
    per function and joint sampling of named forms (`hj.py`), most in one or
    two one-minute runs. `hd.py ADDR` prints a target on one line with vtable,
    string and callee names. All three are in `tools/research/fast/`.
    **fnv_decomp** (https://github.com/momusdigital/fnv_decomp, CC0) was read as
    a reference for statement order and class structure; each file that uses it
    says so. `grep "Class::Class("` under its `src/havok` first: the order of a
    constructor's body there solved prismatic, limited hinge, rigid body info,
    motion, entity, multi-ray and the archive writer at once.
    - The class hierarchy shows in dead stores: a base constructor that sets a
      field the derived one sets again (hkpLimitedForceConstraintMotor), an
      extra base with an empty inline constructor or destructor (hkPs3Socket;
      hkpMaxSizeMotion derives from hkpKeyframedRigidMotion, 00df3498), a base's
      field assigned in the derived body (hkStaticClassNameRegistry).
    - Write the real member constructor `X::X(hkFinishLoadedObjectFlag f)` with
      the flag struct by value, not placement new in a free function. Fields
      reached through a second pointer = a nested struct with its constructor.
    - Two members of one template type with different arguments
      (`SA<int> a; SA<void*> b;`) are scheduled apart from two of the same
      (00df3498). A pointer and a count read straight off `this` are plain
      members, not an hkArray (00dd5a38: that alone took 85 to 14).
    - An enum in a byte: a struct with `operator ET() const` compares signed and
      lays out `if (m == 1) A else B` differently from a plain `u8` (00ddd890,
      00dd5a38, 00dea398).
    - A map constructor takes a struct holding a pointer by value (no
      `clrldi`, 00cf90f8). Vector zero is `const V4 z = {0,0,0,0}` (`vxor`).
      `HK_WARN` = `char buf[512]; hkErrStream os(buf, 512); os << ..; if
      (s_instance->message(3, id, buf, FILE, LINE)) __asm__ volatile("tw
      31,1,1");` (00d3bf0c, 00c89b0c).
    - Archive writers (00ca08f8, five of eight): one inline
      `writeArrayGeneric(p, size, n)` with a `switch (size)` inside the loop;
      writing each size's loop by hand never matched.
    - A constructor pair has the C2 copy first when only a `nop` before a label
      differs: name C2 for the lower address (00ddd890).
    - Close: 00ca0ad0 00ca0d50 00ca1db8 22 (64-bit writers: only k, count and
      buffer swap r22-r24), 00f6c15c 5, 00d173d8 35, 00e7281c 28, 00e7348c 20,
      00f47328 26, 00f9dba0 31, 00e5c8e4 135, 00ca48ec 25, 00cd8284 18,
      00e5f7e8 22, 00df6978 00df6b2c 00df7554 00df762c 15. Not written:
      00cb6650, 00e70b50, 00fd5730, 00fd6de0.
    - **Then the small singles** (list the open functions by size, read 30 at a
      time with `hd.py`, write one table of 40-60 templates, run each for two
      seconds): 65 functions up to 132 bytes in 20 minutes, the best rate of the
      session. What closed the second round: `const int h = m_h;` as a local
      first turns `cmpw i,h; ble` into `cmpw h,i; bge` (tree operands are
      ordered by age, 00cb7ef0); a loop over `getSize()` that does not reload
      it = the count in a local; `(x & ~m)` operand order follows which operand
      is a named local (00d86684); `(float)__fsel(a - b, b, a)` is Havok's
      hkMath::min2 (00e22c80, 00f98380); an enum of two values returns through
      `clrldi 63`, of four through `clrldi 62`; a double dead vtable store
      names every class between, so 00dbce4c has one more base than 00dbe2a8.
      Near: 00c8df28 00c8e20c 8, 00caa71c 10, 00d75c60 8, 00d7ce14 3, 00dfdc04
      7, 00dfd5e4 6, 00e73f0c 00e75368 00e79f70 00e79290 2, 00f5cc38 00f5cc88
      3, 00f770b0 2, 00f983d0 4.
    - Rate: 190 functions in 1 h 45 min of Havok against 10-12 in 75 minutes at
      the end of FIOS.
    - FIOS stopped at: 00ae1b24 6, 00ab8688 8, 00acc974 10, 00ae37a0 8, 00ad0b98
      52, 00ad45fc 61, 00ae67fc (one pair and an order); not written 00ae8258,
      00ada7a4, 00acbf3c.
'''%N
put('docs/handoff-history.md','  - **Search named alternatives together**',H+'  - **Search named alternatives together**')
s=open(R+'config/jobs.txt').read(); a='[ ] Havok, 0xc80000-0x1000000 (Fern, once'; assert s.count(a)==1
open(R+'config/jobs.txt','w').write(s.replace(a,'[~] Havok, 0xc80000-0x1000000 (taken by Fern, 2026-12-27; once'))
put('HANDOFF.md','''- **FIOS (0xac7650-0xae8258)** pays best: plain C++, `-O2`, about 130 open under
  1 KB. Write them with `tools/research/fast/` (README; grep "FIOS" in history).
''','''- **Havok** (Fern) pays best: `copies.py` pairs and small singles with `hj.py` in
  `tools/research/fast/`; FIOS is down to hard ones. Grep "Havok, first batch".
''')
for f in 'hd.py hj.py hk0.py hk1.py'.split(): shutil.copy(S+'/'+f,R+'tools/research/fast/'+f)
open(R+'tools/research/fast/README.md','a').write('''- `hd.py ADDR...`: the target on one line with the names of vtables, strings and
  callees; the quickest way to read a Havok constructor.
- `hj.py`: `go(addr, symbol, body, {name: [forms]}, secs, more=[(symbol,
  addr)], hk=HK)`, `rj.py`'s joint sampling for real C++ symbols, with
  `Perm([...])` as a form for statement orders. It resumes from
  `$S/keep/hj_ADDR.json` (delete it after changing the forms) and checks a match
  with `try.py`, with padding when needed. `hk1.py` holds the Havok prelude
  `HKV` and its options `O1` (pass both).
''')

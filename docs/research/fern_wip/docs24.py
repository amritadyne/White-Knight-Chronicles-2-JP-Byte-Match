# run in the landing tree: history entry, HANDOFF leads, tools
import os,shutil
S=os.environ['S']
h=open('docs/handoff-history.md').read()
E='''- **Fern, the sorted cache's own functions (2026-12-28): since 39,763**
  - **One class template, about 35 functions of 1.2-3.4 KB** (0xbd4e7c-0xc0c000 and 0x53fbc-0x5199a0): `insert(key, value)` with
    `reserve()` inlined in it, `reserve(n)` with `insert` inlined in it, and callers with both. Exact now: 00bd4e7c 00bd579c 00bd60bc
    00bd69dc 00be8d74 00bec7f8 00c097ec 00c2ac0c 00053fbc 00055504 00057334 005199a0 00bee708 00bf0320 002063b8 (one-word and one-byte values), 00bf0c84
    00c0ab88 00c0b534 00c0a108 (structs), 00c0018c 00c0102c 00c03730 (counted references, `init` out of line), 00c07110 00c079f4
    00c082d8 00bef0f0 00bef9a0 (`reserve`), 0022fb8c (reserve 90, then load a script). Start from `src/game/sg_00bd4e7c.cpp`
    (insert), `sg_00c07110.cpp` (reserve), `sg_00c0018c.cpp` (references).
  - **What decided the last 10 instructions was SSA numbering.** `tree_swap_operands_p` puts the name with the lower version first in
    `a < b` and `a + b`. Names made by jump threading, `ch` and PRE reuse *released* versions, last freed first, so what small
    inline helpers leave behind decides the order. No declaration count changes that. What does: another shape of a
    helper (a reference parameter, a temporary, `while` or `for`), a second read through a `const T&` accessor, or a cast in the
    compare (`u32 i; (int)i < size - 1` keeps `i` first). `tools/research/fast/tdmp.py` dumps the tree passes, `frees.py`
    lists the names each pass frees and creates, `md.py` diffs with register numbers masked.
  - **Wrapper depth decided the last three** (00bee708 00bf0320 002063b8): the same helper called through one to four more inline
    functions that only pass their arguments on. Each layer uses a few names, so the free list turns. `wrl.py` adds the layers as search axes; try
    it on any near miss whose one difference is an operand order.
  - **How it was searched:** each place with several plausible spellings is one axis (about 15 axes with 3 to 40 forms), a climber
    changes one to four axes at a time and starts from the solutions of the copies already matched. A new value type was usually exact within
    a minute once its fields were right.
  - Field types show in the scheduling: a load that moves above the store of a `u32` is a pointer, a `u8` member makes GCC read
    other members again (it may alias), a `bool` does not. 64-bit members move a struct's stack slot to an 8-byte boundary; a pair of
    words copied byte by byte is `__attribute__((packed))`.
  - `max(count, n)`: `cmplwi r0,90; bgt` with `li r29,90` before it is `int m = 90; if (count > (u32)m) m = count;` (0022fb8c).
    The order of the stack slots of inlined temporaries follows `always_inline`: without it on `init` the order is release, alloc, free.
  - Left, with the differences that remain: @LEFT@
'''
LEFT=open(S+'/left24.txt').read().strip()
k='## Sessions\n\n'; assert k in h and 'Fern, the sorted cache' not in h
h=h.replace(k,k+E.replace('@LEFT@',LEFT),1); open('docs/handoff-history.md','w').write(h)
o=open('HANDOFF.md').read()
a="  quicksort (about 21 left, 1.5-2.4 KB each).\n"; assert a in o
o=o.replace(a,"  quicksort (about 21 left, 1.5-2.4 KB each). Both differ only in operand order: see \"SSA numbering\" (Fern, 12-28).\n")
a="- **Havok** (Fern): `copies.py` pairs, then `hj.py` (`tools/research/fast/`). Grep \"Havok, first batch\".\n"; assert a in o
o=o.replace(a,a.rstrip('\n')+" **Sorted caches 0xbe0000-0xc0c000** (Fern): about 15 members left, grep \"the sorted cache's own functions\".\n")
open('HANDOFF.md','w').write(o); print('handoff lines',o.count('\n'))
for f in ('frees.py','tdmp.py','md.py','swd.py','wrl.py'): shutil.copy(S+'/u2/'+f,'tools/research/fast/'+f)
r=open('tools/research/fast/README.md').read()
if 'frees.py' not in r:
    r=r.rstrip('\n')+'''

Operand order that no declaration count changes: `python3 -c "from tdmp import
dump; dump(open('FILE').read(), 'NAME')"` writes every tree pass to
`$S/dmp/NAME`, `frees.py NAME` lists the SSA names each pass frees and
creates (new names reuse freed versions, last freed first), and
`md.py FUNCTION ADDR FILE [FLAGS]` prints the differences with register
numbers masked. `swd.py` compiles one variant (`compf`);
`wrl.py` puts extra wrapper functions around inline helpers.
'''
    open('tools/research/fast/README.md','w').write(r)

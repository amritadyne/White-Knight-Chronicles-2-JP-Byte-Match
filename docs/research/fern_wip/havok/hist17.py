import os,re; S=os.environ['S']
new=open(S+'/histnew.txt').read().rstrip().split('\n')
add='''- **`-fno-section-anchors` also for the hand-written static initialisers** (00cee480, 00d957cc): two objects defined in one file then each get their own TOC slot. Every class level of the hierarchy has to be there (its dead vtable store still uses up a register), and the instance pointer and the create function must be of the class's type and cast at the call. Open in the same way: 00c897d8 (40 %: a three-column matrix copy, all loads first), 00dfea98 (the first vtable address sits in r26, ours in r0), 00deaac8 00d747c0 00fc569c 00f259b4 00d862f4 (const pointers read at run time).
- **Container destructors in one go**: `docs/research/fern_wip/ehd.py ADDR...` reads the offsets, element sizes and shared element types from the listing and writes the file; 8 of 8 matched (00c823bc 00c828c8 00c82b7c 00c82f68 00c83538 00c83b94 00c83e30 00c841fc).
- Pointer-typed member instead of `u32` in a null test changes the branch prediction (00d114a8).
- `T& r = d[n]; n++; return r;` is the right expandOne (00edebf0).
- Member-wise `operator=` that loads everything into locals and then stores gives the batched `lwz`/`stw` copies (00ef67e8, 00ee32a0).
- `__asm__("" : "+r"(v))` after a computation stops GCC from sinking it (00d8dd30).
- Shape collection containers: multiple inheritance (`struct Sc : Shape, Container`, both with a vtable) gives the second `this` (00d7ddc0).
- A loop with the action inside (`for ... if (match) { ...; return; }`) and event and result in one local struct (00e6cac0).
- `x += a; x += b + c; x += d;`: separate statements decide how the sums associate (00f8c630).
- `swp.py` with `WALK=1` (annealing over small source changes, 60 s per function) on drafts within about 10 lines solves roughly one in five; it can change a prototype so that the definition loses its asm name, so make both identical before queueing.'''.split('\n')
e='''- **Fern, Havok near misses, container destructors and static initialisers (2026-12-29).** Exact now, 42 functions:
  ADDRS.
  17 of them by midnight on the 28th, the rest from 18:00 on the 29th to 00:50 UTC, so about 18 an hour; 40 from 23:45 to 00:50 alone (the 4x4 matrix file). Then 11 until 02:05 (13 written), and 45 between 02:05 and 03:15 with the grid method on the base library (strings, streams, reflection, start-up), then 35 more by 04:30 (class-member walkers, statistics trees, self-recursive functions written one inline level at a time). From 04:30 to 06:06 another 33, among them the world and island statistics (4.6 KB), a vehicle clone and four pairs of large constructors. From 06:25 to 07:23 another 12, of which 5 KB is one start-up function (timer colours) and the rest agent, world and serialization code. From 07:36 to 08:30 another 12 (24 KB): the agent tracks' destroy and append code, the dispatcher's quality set-up, finding and building powered chains, and the byte swaps of agent entries, tracks and contact entries (8.5 KB).
  What solved them:
'''
ad=sorted(set(re.findall(r'[0-9a-f]{8}',' '.join(l.split()[0] for l in open(S+'/qsyms.txt') if l.strip() and os.path.exists(S+'/qout/'+l.split(':')[0].split('/')[-1])))))
al=[' '.join(ad[i:i+12]) for i in range(0,len(ad),12)]
e=e.replace('42 functions','%d functions'%len(ad)).replace('ADDRS','\n  '.join(al))+'\n'.join('  '+l for l in add+new)+'\n\n'
p='docs/handoff-history.md'; h=open(p).read(); m='## Sessions\n\n'
i=h.index(m)+len(m)
if '**Fern, Havok near misses, container' in h: j=h.index('- **Fern, Havok near misses, container'); k=h.index('\n\n',j)+2; h=h[:j]+h[k:]
h=h[:i]+e+h[i:]; open(p,'w').write(h)

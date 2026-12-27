src=open(__import__('os').environ['S']+'/u2/rq24.py').read(); a=src.index('L=[]'); b=src.rindex('for l in L:')
TT=src[b:]; exec(src[:a]); L=[]
for d in ('Op* i = a.d; Op* e = i + a.n;','Op* e = a.d + a.n; Op* i = a.d;'):
 for c in ('{ void* p = i->p; if (p) stub_00b0f3a0(p, n); }','if (i->p) stub_00b0f3a0(i->p, n);'):
  for l in ('for (; i != e; ++i) C','for (; e != i; ++i) C','if (i != e) do { C ++i; } while (e != i);','if (i != e) for (;;) { C ++i; if (e == i) break; }','if (i == e) goto o; do { C ++i; } while (e != i); o:;','while (i != e) { Op* k = i++; void* p = k->p; if (!p) continue; stub_00b0f3a0(p, n); }','while (i != e) { void* p = i->p; ++i; if (p) stub_00b0f3a0(p, n); }','for (; i != e; ) { void* p = i->p; ++i; if (!p) continue; stub_00b0f3a0(p, n); }'):
   L.append(d+' '+l.replace('C',c))
exec(TT)
import re
z=open(S+'/u2/last_00b112d0.cpp').read(); open(S+'/fx/o3_00b112d0.cpp','w').write(z)

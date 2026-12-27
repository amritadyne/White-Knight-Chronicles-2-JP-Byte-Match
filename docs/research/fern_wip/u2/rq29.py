import os,sys
S=os.environ['S']
sys.path.insert(0,S+'/u2')
from rp1 import *
z=open(S+'/keep/zz_00b112d0.cpp').read(); z='__asm__(".text\\n");\n'+z.replace('__asm__(".text\\n");\n','') if 0 else z
o='each(a.d, a.d + a.n, Cf(n));'; assert o in z
z=z.replace('struct Br : Ar {','struct Rr { void* p; Rr(void* q) : p(q) {} void go(int n) const { if (p) stub_00b0f3a0(p, n); } bool ok() const { return p != 0; } };\nstruct Ob { void* p; void* g() const { return p; } bool ok() const { return p != 0; } void* operator->() const { return p; } };\nstruct Br : Ar {')
V=[]
for c in ('{ void* p = (*i).p; if (p) stub_00b0f3a0(p, n); }','if ((*i).p) stub_00b0f3a0((*i).p, n);','{ Op& r = *i; if (r.p) stub_00b0f3a0(r.p, n); }','{ Ob& r = *(Ob*)&*i; if (r.ok()) stub_00b0f3a0(r.g(), n); }','Rr((*i).p).go(n);','if (void* p = (*i).p) stub_00b0f3a0(p, n);','{ Op r = *i; if (r.p) stub_00b0f3a0(r.p, n); }','{ Op* r = &*i; void* p = r->p; if (!p) continue; stub_00b0f3a0(p, n); }'):
 for d in ('It e = a.en(); for (It i = a.bg(); i != e; ++i)','It i = a.bg(); It e = a.en(); for (; i != e; ++i)','for (It i = a.bg(), e = a.en(); i != e; ++i)','It e(a.d + a.n); for (It i(a.d); i != e; ++i)','It i(a.d); It e(i.p + a.n); for (; i != e; ++i)'):
  V.append(z.replace(o,d+' '+c))
import tryd
r=tryd.score('00b112d0',V,['-O3']); print([x[0] for x in r]); m=min(range(len(V)),key=lambda i:r[i][0]); print('\n'.join(r[m][1])[:2500]); print(V[m][-260:])
if r[m][0]==0: open(S+'/gm/o3_00b112d0.cpp','w').write(V[m])

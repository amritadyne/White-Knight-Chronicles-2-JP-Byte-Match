from rf1 import *
import tryd,itertools,sys
h='''#include "wkc2.h"
struct Sb;
extern "C" { void fn_0105b108(void*)TH; void fn_0105b068(void*)TH; void fn_0105af08(MT, u64)TH; void fn_0105af28(MT)TH; int fn_00b31d50(HT); void fn_00b3227c(ST); int fn_00bcdc80(const char*); }
struct Mx { u64 x[3]; LL };
struct Sb { u32 z[4]; int m_16; u32 y[6]; HM m_44; u32 w[3]; void ck() { if (fn_00b31d50(m_44) == 0) { fn_00bcdc80("global SharedBuffer object!!! "); __asm__ volatile ("tw 31,1,1"); } } void dst() { ck(); fn_00b3227c(CS this); } };
extern u32 rw_; extern Sb g_b[31]; extern Mx g_m;
u32 rw_; Sb g_b[31]; Mx g_m;
Sb* q0(u32 i) { rw_ = 0; return g_b + i; }
'''
V=[];N=[]
for th in ('',' throw()'):
 for mt,ll in (('u32','void lk() { fn_0105af08((u32)x, 0); } void ul() { fn_0105af28((u32)x); }'),('void*','void lk() { fn_0105af08(x, 0); } void ul() { fn_0105af28(x); }'),('void*','void lk() { fn_0105af08(this, 0); } void ul() { fn_0105af28(this); }')):
  for ht,st,cs in (('u32','u32','(u32)'),('u32','void*',''),('u32','u64','(u32)')):
   for w in ('g_m.lk(); s->dst(); g_m.ul();','Mx* m = &g_m; m->lk(); s->dst(); m->ul();','Mx& m = g_m; m.lk(); Sb* t = s; t->dst(); m.ul();','g_m.lk(); s->ck(); fn_00b3227c(CS s); g_m.ul();','u32 t = (u32)s; g_m.lk(); s->ck(); fn_00b3227c(TT t); g_m.ul();'):
    x=(h+'void f(Sb* s) { '+w+' }\n// as ._Z1fP2Sb 00b2f3c0\n')
    for a,b in (('TH',th),('MT',mt),('LL',ll),('HT',ht),('HM',ht),('TT','(void*)' if st=='void*' else ''),('ST',st),('CS',cs)): x=x.replace(a,b)
    V.append(x); N.append((th,ll[:40],st,w))
r=tryd.score('00b2f3c0',V,['-O3']); print([x[0] for x in r]); i=min(range(len(V)),key=lambda i:r[i][0]); print(N[i],'; '.join(r[i][1])[:900]); open(S+'/u2/f3c0.cpp','w').write(V[i])

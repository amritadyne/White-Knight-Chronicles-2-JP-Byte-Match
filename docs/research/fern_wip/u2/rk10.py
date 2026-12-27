from rf1 import *
import tryd
h='''#include "wkc2.h"
struct Sb { u32 z[4]; int m_16; u32 y[6]; void* m_44; u32 w[3]; };
extern "C" { void fn_0105b108(void*); void fn_0105b068(void*); void fn_0105af08(void*, u64); void fn_0105af28(void*); int fn_00b31d50(void*); void fn_00b3227c(Sb*); int fn_00bcdc80(const char*); }
extern GRW; extern Sb g_b[31]; extern u64 g_m[3];
GRW; Sb g_b[31]; u64 g_m[3];
Sb* q0(u32 i) { rw_ = 0; return g_b + i; }
'''
BD='if (fn_00b31d50(s->m_44) == 0) { fn_00bcdc80("global SharedBuffer object!!! "); __asm__ volatile ("tw 31,1,1"); } '
V=[]
for mt in ('void*','u64*'):
  for bd in (BD+'fn_00b3227c(s); ',BD+'if (s) fn_00b3227c(s); ','if (!fn_00b31d50(s->m_44)) { fn_00bcdc80("global SharedBuffer object!!! "); __asm__ volatile ("tw 31,1,1"); } fn_00b3227c(s); '):
    for w in ('fn_0105af08(g_m, 0); BD fn_0105af28(g_m);','void* m = g_m; fn_0105af08(m, 0); BD fn_0105af28(m);','Lk l(g_m); BD','Lk2 l(g_m); BD'):
      V.append(h.replace('GRW','u32 rw_')+'struct Lk { void* m; Lk(void* p) : m(p) { fn_0105af08(m, 0); } ~Lk() { fn_0105af28(m); } }; struct Lk2 { u64* m; Lk2(u64* p) : m(p) { fn_0105af08(m, 0); } ~Lk2() { fn_0105af28(m); } };\nvoid f(Sb* s) { '+w.replace('BD',bd)+' }\n// as ._Z1fP2Sb 00b2f3c0\n')
V=V[:12]
r=tryd.score('00b2f3c0',V,['-O3']); print([x[0] for x in r]); i=min(range(len(V)),key=lambda i:r[i][0]); print(i,'; '.join(r[i][1])[:1200]); open(S+'/u2/f3c0.cpp','w').write(V[i])
# 00b2f4a0
W=[]
for v in V:
  a=v.index('void f(Sb* s) {'); body=v[a:v.index('\n//')]
  W.append(v[:a]+body.replace('void f(','static inline void rl(')+'\nvoid f(Sb* s) { fn_0105b108(&rw_); int n = --s->m_16; fn_0105b068(&rw_); if (n == 0) rl(s); }\n// as ._Z1fP2Sb 00b2f4a0\n')
r=tryd.score('00b2f4a0',W,['-O3']); print([x[0] for x in r]); i=min(range(len(V)),key=lambda i:r[i][0]); print(i,'; '.join(r[i][1])[:1200]); open(S+'/u2/f4a0.cpp','w').write(W[i])

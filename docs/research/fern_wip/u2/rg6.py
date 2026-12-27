from rf1 import *
h='''#include "wkc2.h"
extern "C" { int fn_0105af08(void*, u64); int fn_0105af28(void*); int fn_0105b108(void*); int fn_0105b068(void*); int fn_00b31d50(void*); void fn_00b3227c(void*); int fn_00bcdc80(const char*); }
struct Gm { u64 rw[225]; char z[64]; u64 m[3]; };
Gm g_01550498_;
struct Sb { u32 z[4]; int m_16; u32 y[6]; void* m_44; };
'''
B='if (!fn_00b31d50(s->m_44)) { fn_00bcdc80("global SharedBuffer object!!! "); TW } fn_00b3227c(s); '.replace('TW',TW)
V=[]; W=[]
for m in ('u64* m = g_01550498_.m; fn_0105af08(m, 0); BB fn_0105af28(m);','fn_0105af08(g_01550498_.m, 0); BB fn_0105af28(g_01550498_.m);','mb(g_01550498_, s);'):
 for x in ('','static inline void mb(Gm& g, Sb* s) { fn_0105af08(g.m, 0); BB fn_0105af28(g.m); }\n'):
  if ('mb(' in m) != bool(x): continue
  V.append(h+x.replace('BB',B)+'void f(Sb* s) { '+m.replace('BB',B)+' }\n// as ._Z1fP2Sb 00b2f3c0\n')
  for r in ('fn_0105b108(g_01550498_.rw); int n = --s->m_16; fn_0105b068(g_01550498_.rw); if (n) return; ','fn_0105b108(g_01550498_.rw); int n = s->m_16 - 1; s->m_16 = n; fn_0105b068(g_01550498_.rw); if (n == 0) '):
   for il in (0,1):
    W.append(h+x.replace('BB',B)+('static inline void rl(Sb* s) { '+m.replace('BB',B)+' }\nvoid f(Sb* s) { '+r+' rl(s); }' if il or 'if (n == 0)' in r else 'void f(Sb* s) { '+r+m.replace('BB',B)+' }')+'\n// as ._Z1fP2Sb 00b2f4a0\n')
g3('00b2f3c0',V); g3('00b2f4a0',W)

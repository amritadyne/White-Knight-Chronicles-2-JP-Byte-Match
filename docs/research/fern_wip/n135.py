import os,sys,itertools; sys.path.insert(0,os.environ['S'])
from kp import *
a='00ddbe74'; J=[]
E='#include "wkc2.h"\nstruct E { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void* v6(void*); };\n'
for o in ('struct O0 { u32 z[4]; }; struct O : O0, E { };','struct O0 { virtual void q(); u32 z[3]; }; struct O : O0, E { };','struct O0 { virtual void q(); u32 z[3]; }; struct O : O0, E { void* w(void* k) { return v6(k); } };'):
  for b in ('return t->m_32->v6(t->m_36[i]);','E* e = t->m_32; return e->v6(t->m_36[i]);','E& e = *t->m_32; return e.v6(t->m_36[i]);','return t->g(i);','return t->m_32->w(t->m_36[i]);'):
   for rt in ('void*','u32'):
    J.append((E+o+' struct T { u32 z[8]; O* m_32; void** m_36; void* g(int i) { return m_32->v6(m_36[i]); } }; %s f_%s(T* t, int i) { %s }\n'%(rt,a,b.replace('return ','return (%s)'%rt)),(o,b,rt)))
sy='_Z10f_%sP1Ti'%a; R=run(a,sy,J,HF); keep(a,sy,'hk3',R,J)
a='00a41f6c'; x=open(S+'/x9_%s.cpp'%a).read(); i=x.index('extern "C" u32 fn_'); J=[]
for k in range(8):
  for t in ('if (e->a != 0) return 0; if (e->c != 0) return 0; return 2;','if (e->a == 0) { if (e->c == 0) return 2; } return 0;','if (e->a) return 0; if (e->c == 0) return 2; return 0;','if (e->a == 0 && e->c == 0) return 2; return 0;','if (e->a == 0) { if (e->c != 0) return 0; return 2; } return 0;'):
    for w in range(2):
      b='if (!p) return 2; *p = 0; if (G.m_8 != 1) return 5; if (%s) return 5; if (%s) return 5; if (G.m_20 <= a) return 2; if (G.m_24 <= b) return 2; En* e = &G.m_12[b + a * G.m_24]; *p = e; %s'%('unlikely(!G.m_12)' if k&1 else '!G.m_12','unlikely(!G.m_16)' if k&2 else '!G.m_16',t)
      if k&4: b=re.sub(r'return (\d);',r'return \1 & 7;',b)
      if w: b=b.replace('if (!p)','if (unlikely(!p))')
      J.append((x[:i]+'extern "C" u32 fn_00a41f6c(u32 a, u32 b, En** p) { %s }\n'%b,(k,t,w)))
sy='fn_'+a; R=run(a,sy,J,['-O2']); keep(a,sy,'u2',R,J)

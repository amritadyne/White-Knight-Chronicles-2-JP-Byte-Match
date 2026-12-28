import os,sys,itertools; sys.path.insert(0,os.environ['S'])
from kp import *
a='00c8e940'; J=[]
H='#include "wkc2.h"\nstruct Rf { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); u32 z; int m_8; void ad() { m_8++; } void rl() { if (--m_8 == 0) v5(); } }; extern __thread Rf* tls_00c8e940;\n#define T tls_00c8e940\n'
for b in ('if (p) p->ad(); Rf* o = T; if (o) { if (--o->m_8 == 0) { o->v5(); T = p; return; } } T = p;','if (p) p->ad(); Rf* o = T; if (!o || --o->m_8 != 0) { T = p; return; } o->v5(); T = p;','if (p) p->ad(); if (T) { if (--T->m_8 == 0) { T->v5(); T = p; return; } } T = p;','if (p) p->ad(); Rf* o = T; if (o && --o->m_8 == 0) { o->v5(); T = p; } else T = p;'):
    J.append((H+'void f_00c8e940(Rf* p) { %s }\n'%b,b))
sy='_Z10f_00c8e940P2Rf'; R=run(a,sy,J,HF); keep(a,sy,'hk3',R,J)
x=open(S+'/x9_00cda9b8.cpp').read(); a='00cda9b8'; J=[]
base=open(S+'/ty/00cda9b8_004.cpp').read(); base=base.split('\n',1)[1] if base.startswith('// flags') else base
i=base.index('bool f_00cda9b8')
for t in ('int','u32','R'):
  for b in ('t->v13(); return t->m_24->w7(t->v7(), b) == 0;',):
    for md in range(5):
      y=base[:i].replace('virtual bool w7',['virtual %s w7','virtual %s w7','virtual %s w7','virtual %s w7','virtual %s w7'][md]%t).replace('struct W ','enum R { R0, R1 }; struct W ',1)
      if md==0: y+='bool f_00cda9b8(T* t, const void* b) { %s }\n'%b
      if md==1: y+='static inline bool nz(const W* w, const void* a, const void* b) { return ((W*)w)->w7(a, b) == 0; }\nbool f_00cda9b8(T* t, const void* b) { t->v13(); return nz(t->m_24, t->v7(), b); }\n'
      if md==2: y=y.replace('virtual %s w7(const void*, const void*);'%t,'virtual %s w7(const void*, const void*); bool eq(const void* a, const void* b) { return w7(a, b) == 0; }'%t)+'bool f_00cda9b8(T* t, const void* b) { t->v13(); return t->m_24->eq(t->v7(), b); }\n'
      if md==3: y+='bool f_00cda9b8(T* t, const void* b) { t->v13(); W* w = t->m_24; const void* k = t->v7(); return w->w7(k, b) == 0; }\n'
      if md==4: y=y.replace('virtual %s w7(const void*, const void*);'%t,'virtual %s w7(const void*, const void*); static bool sq(%s r) { return r == 0; }'%(t,t))+'bool f_00cda9b8(T* t, const void* b) { t->v13(); return W::sq(t->m_24->w7(t->v7(), b)); }\n'
      J.append((y,(t,md)))
sy='_Z10f_00cda9b8P1TPKv'; R=run(a,sy,J,HF); keep(a,sy,'hk3',R,J)

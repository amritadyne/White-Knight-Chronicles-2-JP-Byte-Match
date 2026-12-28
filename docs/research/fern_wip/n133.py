import os,sys,itertools; sys.path.insert(0,os.environ['S'])
from kp import *
a='00cda9b8'; base=open(S+'/ty/00cda9b8_004.cpp').read(); base=base.split('\n',1)[1] if base.startswith('// flags') else base
i=base.index('bool f_00cda9b8'); J=[]
for t in ('int','u32'):
  for n in ('static inline bool nt(int b) { return b ? 0 : 1; }','static inline int nt(int b) { if (b) return 1; return 0; }','static inline bool nt(int b) { return b != 0; }','static inline hkBool nt(bool b) { return b; }','static inline hkBool nt(int b) { return b != 0; }'):
    for r in ('return nt(t->m_24->w7(t->v7(), b));','return !nt(t->m_24->w7(t->v7(), b));','return nt(t->m_24->w7(t->v7(), b)) ? 0 : 1;','bool q = t->m_24->w7(t->v7(), b); return !q;','bool q = t->m_24->w7(t->v7(), b) != 0; return q ? 0 : 1;','hkBool q = t->m_24->w7(t->v7(), b); return q.m_bool == 0;','hkBool q = t->m_24->w7(t->v7(), b) == 0; return q.m_bool;','hkBool q = t->m_24->w7(t->v7(), b) != 0; return !q.m_bool;'):
      for q in ('bool','int','hkBool','u8'):
        J.append((base[:i].replace('virtual bool w7','virtual %s w7'%t)+n+q+' f_00cda9b8(T* t, const void* b) { t->v13(); %s }\n'%(r if 'hkBool' not in n else r.replace('b))','b)).m_bool')),(t,n[14:],r,q)))
sy='_Z10f_00cda9b8P1TPKv'
for f in (HF,['-O2','-fno-strict-aliasing','-fno-exceptions']): R=run(a,sy,J,f); keep(a,sy,'hk3',R,J)
a='00ddbe74'; x=open(S+'/x9_%s.cpp'%a).read(); J=[]
for b in ('E* e = &t->m_32->m_16; return e->v6(t->m_36[i]);','return (&t->m_32->m_16)->v6(t->m_36[i]);','O* o = t->m_32; E* e = &o->m_16; return e->v6(t->m_36[i]);','E& e = t->m_32->m_16; return e.v6(t->m_36[i]);','return t->m_32->g()->v6(t->m_36[i]);','return t->m_32->h().v6(t->m_36[i]);'):
  J.append((x.replace('return t->m_32->m_16.v6(t->m_36[i]);',b).replace('E m_16; }','E m_16; E* g() { return &m_16; } E& h() { return m_16; } }'),b))
sy='_Z10f_%sP1Ti'%a; R=run(a,sy,J,HF); keep(a,sy,'hk3',R,J)

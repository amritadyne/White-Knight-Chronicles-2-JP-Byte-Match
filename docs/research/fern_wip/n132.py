import os,sys,itertools; sys.path.insert(0,os.environ['S'])
from kp import *
a='00cda9b8'; base=open(S+'/ty/00cda9b8_004.cpp').read(); base=base.split('\n',1)[1] if base.startswith('// flags') else base
i=base.index('bool f_00cda9b8'); J=[]
for t in ('bool','u8','s8'):
  for n in ('static inline int nt(bool b) { if (b) return 0; return 1; }','static inline bool nt(bool b) { return b ? 0 : 1; }','static inline bool nt(int b) { return !b; }','static inline bool nt(int b) { if (b) return 1; return 0; }','static inline int nt(int b) { return b; }','static inline bool nt(int b) { return b != 0; }','static inline hkBool nt(bool b) { return b; }','static inline bool nt(int b) { return b == 0; }'):
    for r in ('return nt(t->m_24->w7(t->v7(), b));','return !nt(t->m_24->w7(t->v7(), b));','return nt(t->m_24->w7(t->v7(), b)) ? 0 : 1;','int q = t->m_24->w7(t->v7(), b); return q == 0;','return (int)t->m_24->w7(t->v7(), b) == 0;'):
      for q in ('bool','int'):
        J.append((base[:i].replace('virtual bool w7','virtual %s w7'%t)+n+q+' f_00cda9b8(T* t, const void* b) { t->v13(); %s }\n'%(r if 'hkBool' not in n else r.replace('b))','b)).m_bool')),(t,n[14:],r,q)))
sy='_Z10f_00cda9b8P1TPKv'; R=run(a,sy,J,HF); keep(a,sy,'hk3',R,J)

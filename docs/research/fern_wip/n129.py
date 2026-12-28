import os,sys,itertools; sys.path.insert(0,os.environ['S'])
from kp import *
x=open(S+'/x9_00cda9b8.cpp').read(); a='00cda9b8'; J=[]
for ty in ('int','u32','R','long','u8','s8'):
 for r in ('bool','int','hkBool'):
  for b in ('t->v13(); return t->m_24->w7(t->v7(), b) == 0;','t->v13(); W* w = t->m_24; return w->w7(t->v7(), b) == 0;','t->v13(); TY r = t->m_24->w7(t->v7(), b); return r == 0;','t->v13(); if (t->m_24->w7(t->v7(), b) == 0) return true; return false;','t->v13(); return ok(t->m_24->w7(t->v7(), b));'):
   for K in ('const void*','u32'):
    y=x[:x.index('bool f_00cda9b8')].replace('virtual bool w7','virtual TY w7').replace('virtual const void* v7','virtual K7 v7').replace('w7(const void*, ','w7(K7, ').replace('K7',K)+'static inline bool ok(TY r) { return r == 0; }\n%s f_00cda9b8(T* t, const void* b) { %s }\n'%(r,b)
    y=y.replace('TY',ty).replace('struct W ','enum R { R0, R1 }; struct W ',1)
    J.append((y,(ty,r,b,K)))
sy='_Z10f_00cda9b8P1TPKv'; R=run(a,sy,J,HF); keep(a,sy,'hk3',R,J)
a='00c8e940'; J=[]
H='#include "wkc2.h"\nstruct Rf { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); u32 z; int m_8; void ad() { m_8++; } void rl() { if (--m_8 == 0) v5(); } }; extern __thread Rf* tls_00c8e940; static inline Rf*& gt() { return tls_00c8e940; } struct Tp { u32 a; Rf* p; }; struct Sp { Rf* m_p; void set(Rf* p) { if (p) p->ad(); if (m_p) m_p->rl(); m_p = p; } }; extern __thread Sp sp_00c8e940;\n'
for b in ('if (p) p->ad(); if (tls_00c8e940) tls_00c8e940->rl(); tls_00c8e940 = p;','if (p) p->ad(); if (gt()) gt()->rl(); gt() = p;','sp_00c8e940.set(p);','if (p) p->ad(); Rf* o = tls_00c8e940; if (o) o->rl(); tls_00c8e940 = p;','if (p) { p->ad(); } if (tls_00c8e940) { tls_00c8e940->rl(); } gt() = p;'):
  for c in (0,1): 
    J.append((H+'void f_00c8e940(Rf* %s) { %s }\n'%('p' if not c else 'p0', b if not c else 'Rf* p = p0; '+b),(b,c)))
sy='_Z10f_00c8e940P2Rf'
for f in (HF,['-O2','-fno-strict-aliasing'],['-O3']):
  R=run(a,sy,J,f); keep(a,sy,'hk3',R,J) if f==HF else 0

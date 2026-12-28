import os,sys,itertools; sys.path.insert(0,os.environ['S'])
from kp import *
a='00a7b280'; J=[]
for b in ('if (p->m_0 == 0x300) return p; for (N* q = p->m_16; q; q = q->m_12) { N* r = fn_00a7b280(q); if (r) return r; } return 0;','if (p->m_0 != 0x300) { for (N* q = p->m_16; q; q = q->m_12) { N* r = fn_00a7b280(q); if (r) return r; } return 0; } return p;','if (p->m_0 == 0x300) return p; N* q = p->m_16; while (q) { N* r = fn_00a7b280(q); if (r) return r; q = q->m_12; } return 0;'):
    J.append(('#include "wkc2.h"\nstruct N { u16 m_0; u32 z[2]; N* m_12; N* m_16; }; extern "C" N* fn_00a7b280(N* p) { %s }\n'%b,b))
R=run(a,'fn_'+a,J,['-O2']); keep(a,'fn_'+a,'u2',R,J)
a='00b26048'; s=rd('sg_00b25fc0').replace('00b25fc0',a); i=s.index('void f_'+a); J=[]
for q in ('bool','int','u32'):
  for e in ('(T20_%s*)(b + t->m_4)'%a,'(T20_%s*)(t->m_4 + b)'%a):
    for k in range(6):
      g=['u32 b = fn_00b2efc0(this); Tn_X* t = (Tn_X*)(b + m_4); if (t->m_0 <= i) return 0; return (EE)[i].a != 0;','int r = 0; u32 b = fn_00b2efc0(this); Tn_X* t = (Tn_X*)(b + m_4); if (t->m_0 > i) r = (EE)[i].a != 0; return r;','u32 b = fn_00b2efc0(this); Tn_X* t = (Tn_X*)(b + m_4); if (t->m_0 > i) return (EE)[i].a != 0; return 0;','u32 b = fn_00b2efc0(this); Tn_X* t = (Tn_X*)(b + m_4); return t->m_0 > i && (EE)[i].a;','u32 b = fn_00b2efc0(this); Tn_X* t = (Tn_X*)(b + m_4); T20_X* z = i < t->m_0 ? &(EE)[i] : 0; return z ? z->a != 0 : 0;','u32 b = fn_00b2efc0(this); Tn_X* t = (Tn_X*)(b + m_4); if (t->m_0 > i) { T20_X* z = EE; z += i; return z->a != 0; } return 0;'][k].replace('EE',e).replace('X',a)
      for q2 in ('bool','int'):
        J.append((s[:i].replace('bool pos(u32 i)','%s p2(u32 i) { %s } bool pos(u32 i)'%(q2,g))+'%s f_%s(Ob_%s* p, u32 i) { return p->m_8.p2(i); }\n'%(q,a,a),(q,q2,k,e[-8:])))
sy='_Z10f_%sP11Ob_%sj'%(a,a); R=run(a,sy,J,['-O2']); keep(a,sy,'u2',R,J)

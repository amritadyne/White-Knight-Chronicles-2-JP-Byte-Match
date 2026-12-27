exec(open(__import__('os').environ['S']+'/u2/qh1.py').read().split("s=open(S+'/gm/u2_00b33d60")[0])
from clm import climb
a='00b5b10c'; best=99
for tx in ('char*','u32'):
 for ty in ('char*','u32'):
  for e in (0,1,2):
   if tx=='u32'==ty: continue
   h='#include "wkc2.h"\nstruct E { u16 t; u32 a, b; }; struct Sr { char z[16]; %s m_16; char y[12]; %s m_32; u32 m_36; char x[8]; %s m_48; char w[12]; E e[8]; };\nstruct Ou { %s m_0; %s m_4; %s m_8; u32 m_12; u16 h[1]; u32 a[1], b[1]; };\n'%(tx,tx,tx,ty,ty,ty)
   Q='(char*)s + (u32)s->m_16'
   if e==0: L=['o->m_0 = (%s)q;'%ty,'o->m_4 = (%s)(q + (u32)s->m_48);'%ty,'o->m_8 = (%s)(q + (u32)s->m_32);'%ty]; pre='char* q = %s; '%Q
   elif e==1: L=['o->m_0 = (%s)((u32)s + (u32)s->m_16);'%ty,'o->m_4 = (%s)((u32)o->m_0 + (u32)s->m_48);'%ty,'o->m_8 = (%s)((u32)o->m_0 + (u32)s->m_32);'%ty]; pre=''
   else: L=['o->m_0 = (%s)((u32)s + (u32)s->m_16);'%ty,'o->m_4 = (%s)((u32)s + (u32)s->m_16 + (u32)s->m_48);'%ty,'o->m_8 = (%s)((u32)s + (u32)s->m_16 + (u32)s->m_32);'%ty]; pre=''
   L+=['o->m_12 = s->m_36;','o->h[0] = e->t;','o->a[0] = e->a;','o->b[0] = e->b;']
   src=h+'void f(Sr* s, Ou* o) { %sconst E* e = &s->e[0]; @@ }\n// as ._Z1fP2SrP2Ou %s\n'%(pre,a)
   b,z=climb(a,src,L,5,seed=e)
   if b<best: best=b; open(S+('/keep/hj_%s.cpp' if b else '/gm/u2_%s.cpp')%a,'w').write(z)
   if b==0: raise SystemExit

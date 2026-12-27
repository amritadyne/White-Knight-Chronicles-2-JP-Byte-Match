exec(open(__import__('os').environ['S']+'/u2/qh1.py').read().split("s=open(S+'/gm/u2_00b33d60")[0])
from clm import climb
# addr: list of (src elem idx, half off, a off, b off)
F={'00b5b10c':[(0,16,20,24)],'00b5b158':[(0,16,20,28),(1,18,24,32)],'00b5b088':[(0,16,24,36),(1,18,28,40),(2,20,32,44)],'00b5b1c0':[(0,18,28,40),(1,20,32,44),(2,16,24,36)],'00b5b244':[(0,16,28,48),(1,18,32,52),(2,20,36,56),(3,22,40,60),(4,24,44,64)]}
for a,L in F.items():
  n=len(L); best=99
  O=['u32 m_0, m_4, m_8, m_12; u16 h[%d]; u32 a[%d], b[%d];'%(n,n,n)]
  for vf in (0,1,2):
   for bt in ('u32','char*'):
    h='#include "wkc2.h"\nstruct E { u16 t; u32 a, b; }; struct Sr { char z[16]; u32 m_16; char y[12]; u32 m_32, m_36; char x[8]; u32 m_48; char w[12]; E e[8]; };\nstruct Ou { u32 m_0, m_4, m_8, m_12; u16 h[%d]; u32 a[%d], b[%d]; };\n'%(n,n,n)
    if vf==2: h+='static inline void ge(const E* e, u16* h, u32* a, u32* b) { *h = e->t; *a = e->a; *b = e->b; }\n'
    if bt=='u32': h0=['u32 q = (u32)s + s->m_16;','o->m_0 = q;','o->m_4 = q + s->m_48;','o->m_8 = q + s->m_32;','o->m_12 = s->m_36;']
    else: h0=['char* q = (char*)s + s->m_16;','o->m_0 = (u32)q;','o->m_4 = (u32)(q + s->m_48);','o->m_8 = (u32)(q + s->m_32);','o->m_12 = s->m_36;']
    B=[]
    for i,hh,aa,bb in L:
      k=(hh-16)//2
      if vf==0: B+=['o->h[%d] = s->e[%d].t;'%(k,i),'o->a[%d] = s->e[%d].a;'%(k,i),'o->b[%d] = s->e[%d].b;'%(k,i)]
      elif vf==1: B+=['{ const E* e = &s->e[%d]; o->h[%d] = e->t; o->a[%d] = e->a; o->b[%d] = e->b; }'%(i,k,k,k)]
      else: B+=['ge(&s->e[%d], &o->h[%d], &o->a[%d], &o->b[%d]);'%(i,k,k,k)]
    for od in (0,1):
      ST=h0+B if od==0 else [h0[0]]+h0[4:]+B+h0[1:4]
      src=h+'void f(Sr* s, Ou* o) { %s }\n// as ._Z1fP2SrP2Ou %s\n'%(' '.join(ST),a)
      r,D=bat.score(a,[src],fl=['-O2'])
      if r[0]<best: best=r[0]; open(S+('/keep/hj_%s.cpp' if best else '/gm/u2_%s.cpp')%a,'w').write(src); BD=D[0]; tag=(vf,bt,od)
  print(a,best,tag); 
  if best: bat.show(a,BD,500)

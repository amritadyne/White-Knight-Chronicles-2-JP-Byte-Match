from alt import *
V=[];N=[]
ELT=[('Rg e[29];','p->e[%s + 4]','12'),('Rg e4[4]; Rg e[25];','p->e[%s]','12'),('struct { u32 w[4]; Rg r[25]; } q;','p->q.r[%s]','12'),('struct Hh { u32 w[4]; } q; Rg e[25];','p->e[%s]','12')]
GE=[]
for el,ac,_ in ELT:
 for how in range(5):
  pre='#include "wkc2.h"\nstruct Rg { u16 a, b; }; struct Ts { char z[12]; %s char y[%d]; u16 m_102; char x2[18]; u16 m_122; char x[8]; int m_132; }; extern "C" { extern u16 g_0141c66a_[]; }\n'%(el,102-12-29*4 if 0 else 1)
  # union to keep both overlays
  pre='#include "wkc2.h"\nstruct Rg { u16 a, b; }; struct Ts { union { struct { char z[12]; %s } ; struct { char y[102]; u16 m_102; char x2[18]; u16 m_122; char x[8]; int m_132; }; }; }; extern "C" { extern u16 g_0141c66a_[]; }\n'%el
  A=lambda i:ac%i
  if how==0: al='int q = p->m_132++; %s.a = K; %s.b = g_0141c66a_[K]; *w = q;'%(A('q'),A('q'))
  if how==1: al='int q = p->m_132++; Rg* g = &%s; g->a = K; g->b = g_0141c66a_[K]; *w = q;'%A('q')
  if how==2: al='int q = p->m_132; p->m_132 = q + 1; Rg& g = %s; g.a = K; g.b = g_0141c66a_[K]; *w = q;'%A('q')
  if how==3: al='int q = p->m_132++; Rg g = { K, g_0141c66a_[K] }; %s = g; *w = q;'%A('q')
  if how==4: al='u16 q = p->m_132++; %s.a = K; %s.b = g_0141c66a_[K]; *w = q;'%(A('q'),A('q'))
  gt=A('*w')+'.b'
  for K,off in ((5,102),):
   V.append(pre+'static inline void* at(Ts* p, u16* w) { if (*w > 15) { %s } return (char*)p + %s; }\nvoid f(Ts* p, u32 a) { *(u8*)at(p, &p->m_102) = (a & 1) << 3 | (a >> 8 & 1) << 2 | (a >> 16 & 1) << 1 | (a >> 24 & 1); }\n// as ._Z1fP2Tsj 00afffd0\n'%(al.replace('K',str(K)),gt))
run('00afffd0',V,900)

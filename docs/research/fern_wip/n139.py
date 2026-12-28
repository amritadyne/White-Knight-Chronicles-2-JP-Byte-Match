import os,sys,itertools; sys.path.insert(0,os.environ['S'])
from kp import *
a='00df2bd8'; x=open(S+'/x9_%s.cpp'%a).read(); sy='_Z10f_%sP2ObP2Oc'%a
J=[(x.replace('c.k == q','q == c.k'),0),(x.replace('c.k == q','c.k == (int)&b->m_16'),1),(x.replace('int k;','void* k;').replace('c.k == q','c.k == (void*)&b->m_16'),2)]
R=run(a,sy,J,HF); keep(a,sy,'hk3',R,J)
a='00bb0aa8'; J=[]; sy='fn_'+a
for b in ('n->n = g_01552cc0_; n->f = f; g_01552cc0_ = n;','n->f = f; n->n = g_01552cc0_; g_01552cc0_ = n;','N* o = g_01552cc0_; g_01552cc0_ = n; n->n = o; n->f = f;','N* o = g_01552cc0_; n->f = f; g_01552cc0_ = n; n->n = o;'):
 for t in ('N* n = (N*)fn_00b900b0(8); if (n) { BB }','N* n = (N*)fn_00b900b0(8); if (!n) return; BB','N* n = new (0) N(f); if (n) { n->n = g_01552cc0_; g_01552cc0_ = n; }','N* n = (N*)fn_00b900b0(sizeof(N)); if (n != 0) { BB } return RV;'):
  for h in ('if (g_01552cc0_ == 0)','if (!g_01552cc0_)'):
   for c in ('extern "C" void','extern "C" int','static'):
    if c=='static': continue
    if 'RV' in t and 'void' in c or c.endswith('int') and 'RV' not in t: continue
    for rv in ('0','n != 0','(int)n'):
     J.append(('#include "wkc2.h"\nextern "C" { int fn_00bb3234(void (*)()); void* fn_00b900b0(u32) throw(); void fn_00bb0c8c(); }\nstruct N { N* n; void* f; N(void* p) : f(p) {} void* operator new(__SIZE_TYPE__ s, int) throw() { return fn_00b900b0(s); } }; extern N* g_01552cc0_;\n%s fn_%s(void* f) { %s fn_00bb3234(&fn_00bb0c8c); %s }\n'%(c,a,h,t.replace('BB',b).replace('RV',rv)),(b,t,c,rv)))
for f in (['-O2'],['-O3'],['-O2','-fno-exceptions'],['-O2','-fno-strict-aliasing'],['-Os']):
  R=run(a,sy,J,f); 
  if R[0][0]==0: keep(a,sy,{'-O2':'u2','-O3':'o3'}.get(' '.join(f),'zz'),R,J); break
a='00b26b44'; J=[]; sy='_Z10f_%sP1Tj'%a
x=open(S+'/x9_%s.cpp'%a).read(); D=x[:x.index('void f_')]
for t in ('void f_X(T* t, u32 h) { HH }','static inline void go(W* w, u32 h) { KK }\nvoid f_X(T* t, u32 h) { go(t->m_0, h); }'):
 for i in ('u32 i = h >> 16; int k = h & 0xffff;','int k = h & 0xffff; u32 i = h >> 16;','union { u32 v; u16 s[2]; } u; u.v = h; u32 i = u.s[0]; int k = u.s[1];','u16 i = h >> 16; u16 k = h;'):
  for e in ('E* e = w->at(i);','E* e = 0; if (i < 128) e = w->m_776 + i;','E* e = w->at2(i);'):
   for c in ('e->m_2 != k','k != e->m_2'):
    for r in ('if (e->m_1 == 0) { fn_00b2ac1c(w->m_8, e->m_24); e->m_1 = 1; }','u32* q = w->m_8; if (e->m_1 == 0) { fn_00b2ac1c(q, e->m_24); e->m_1 = 1; }'):
     b='%s %s if (%s) __asm__ volatile("tw 31,1,1"); %s'%(i,e,c,r)
     J.append((D+t.replace('X',a).replace('HH','W* w = t->m_0; '+b).replace('KK',b),(t[:9],i,e,c,r[:4])))
for f in (['-O2'],['-O3','-fno-strict-aliasing']): R=run(a,sy,J,f); keep(a,sy,'u2',R,J) if f==['-O2'] else 0

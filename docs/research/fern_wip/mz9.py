import sys,re,os
import mz5; from mz5 import *
F.clear()
from mam import main
ok=open(os.environ['S']+'/hkok/00b691ec.cpp').read()
hdr=ok[ok.index('struct Ky'):ok.index('N* f(')]
P=[]
for T,g in (('N','n->k'),):
 for nn in ('u32','int'):
  for lp in ('for (NN i = 0; i < v->n; i++) if (EQ) return i; return -1;','for (NN i = 0; i < v->n; i++) { if (EQ) { return i; } } return -1;','const N* const* p = v->p; for (NN i = 0; i < v->n; i++, p++) if (EQ) return i; return -1;','NN n = v->n; for (NN i = 0; i < n; i++) if (EQ) return i; return -1;','NN i = 0; for (; i < v->n; i++) if (EQ) return i; return -1;'):
   for eq in ('eq(k, &v->p[i]->k)','eq(&v->p[i]->k, k)'):
    if '* p' in lp: eq=eq.replace('v->p[i]','(*p)')
    P.append(SA+hdr+'struct V { u32 c; NN n; N** p; }; struct O { u32 z[4]; V v; };\nstatic inline int fnd(const V* v, const Ky* k) { %s }\nint f(O* o, const Ky* k) { return fnd(&o->v, k); }'.replace('NN',nn)%lp.replace('NN',nn).replace('EQ',eq))
for a in ('00b0af38','00b0b2a4','00b0b3f0'): C(a,'P1OPK2Ky',*P)
P=[]
MS='extern "C" void* fn_00bc80a0(void*, int, u32);\nstruct T { u32 ty, v, n; u16 a, b, c, d, e; u32 data[1]; void f(u32, u32, u32); };\n#define TRAP __asm__ volatile("tw 31,1,1")\n'
A={3:'t->c = 0; t->d = 12; t->a = 20; t->b = 2;',7:'t->c = 0; t->a = 36; t->d = 12; t->e = 20; t->b = 3;',1:'t->a = 12; t->b = 1;'}
for i0 in ('t->n = n; t->ty = ty; t->v = v; t->a = 0; t->c = 0; t->d = 0; t->e = 0;','t->ty = ty; t->n = n; t->v = v; t->a = t->c = t->d = t->e = 0;'):
 for A7 in (A[7],'t->a = 36; t->c = 0; t->d = 12; t->e = 20; t->b = 3;','t->b = 3; t->c = 0; t->d = 12; t->e = 20; t->a = 36;'):
  for A3 in (A[3],'t->a = 20; t->c = 0; t->d = 12; t->b = 2;','t->b = 2; t->c = 0; t->d = 12; t->a = 20;'):
   for ch in ('if (ty == 3) { A3 } else if (ty == 7) { A7 } else if (ty == 1) { A1 }','if (ty == 3) { A3 } if (ty == 7) { A7 } if (ty == 1) { A1 }','switch (ty) { case 1: A1 break; case 3: A3 break; case 7: A7 break; }'):
    P.append(SA+MS+'void f(T* t, u32 ty, u32 n, u32 v) { if (n > 8) TRAP; %s %s fn_00bc80a0(t->data, 0, t->a * t->n); }'%(i0,ch.replace('A3',A3).replace('A7',A7).replace('A1',A[1])))
for a in ('00aff8e4','00b007cc'): C(a,'P1Tjjj',*P)
P=[]
import itertools as it
H='extern "C" { static __attribute__((noinline)) void fn_00ae97b8(void* p) { __asm__("" : : "r"(p)); stub_any(); } static __attribute__((noinline)) void fn_00ae7fb4(void* p) { __asm__("" : : "r"(p)); stub_any(); } }\nstruct Mm { u32 z[6]; inline Mm() { fn_00ae97b8(this); } };\n'
for B in ('struct B { virtual void v0(); u32 x; inline B(u32 a) : x(a) {} inline ~B() {} };','struct B { virtual ~B(); u32 x; inline B(u32 a) : x(a) {} }; inline B::~B() {}'):
 for M in ('struct M : B { virtual void v0(); inline M(u32 a) : B(a) {} };','struct M : B { virtual void v0(); u32 f8; inline M(u32 a) : B(a), f8(0) {} };'):
  for D in ('struct D : M { %s Mm m; u32 g40, g44, g48, g52, g56; virtual void v0(); D(u32 a); };\nD::D(u32 a) : M(a)%s { g56 = 0; g40 = 0; g44 = 0; fn_00ae7fb4(this); }','struct D : M { %s Mm m; u32 g40, g44, g48, g52, g56; virtual void v0(); D(u32 a); };\nD::D(u32 a) : M(a)%s, g40(0), g44(0) { g56 = 0; fn_00ae7fb4(this); }'):
   P.append(SA+H+B+'\n'+M+'\n'+D%(('u32 f8, fc;',', f8(0)') if 'f8' not in M else ('u32 fc;','')))
   P.append(SA+H+B+'\n'+M+'\n'+(D%(('u32 f8, fc;',', f8(0)') if 'f8' not in M else ('u32 fc;',''))).replace('fn_00ae7fb4(this);','fn_00ae7fb4(this); return;'))
K('00ae920c','D','j',*P); K('00ae9314','D','j',*P)
if __name__=='__main__': main()

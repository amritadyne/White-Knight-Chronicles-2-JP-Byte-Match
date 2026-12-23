import k4; from k4 import *
import re
F.clear()
SM='extern "C" { struct D { u8 a; char z[7]; u16 c, d; char y[2]; u8 e; u32 f, g; }; D* fn_00b63400(void*); u8 fn_00b7798c(int); struct Sm; void fn_00b7b0e8(void*, u8, Sm*); void fn_00b78d88(void*, Sm*); int fn_00b8313c(void*); }\nstruct SB { %s virtual ~SB() {} };\nstruct Sm : SB { u8 z, k; u32 a, b; u16 c, d; u8 e, g; %s virtual ~Sm() {} };\nstruct Q { int z[23]; char* p; };\nstruct T { int z; Q* q; int y[2]; Op h[4]; Op k; };\n'
i=0
C1='z = 0; k = fn_00b7798c(d->a & 159); g = (d->a & 32) ? 1 : 2; b = d->f; c = d->c; this->d = d->d; a = d->g; e = d->e;'
C2='k = fn_00b7798c(d->a & 159); g = (d->a & 32) ? 1 : 2; b = d->f; c = d->c; this->d = d->d; a = d->g; e = d->e; z = 0;'
C3='k = fn_00b7798c(d->a & 159); g = ((d->a & 32) == 0) + 1; b = d->f; c = d->c; this->d = d->d; a = d->g; e = d->e;'
for mode in range(4):
  for c in (C1,C2,C3):
    if mode==0: ct='Sm(D* d) { %s }'%c; mk='Sm s(fn_00b63400(p));'
    elif mode==1: ct='Sm() : z(0) {} void set(D* d) { %s }'%c; mk='Sm s; s.set(fn_00b63400(p));'
    elif mode==2: ct='Sm(D* d) : z(0) { %s }'%c; mk='D* d = fn_00b63400(p); Sm s(d);'
    else: ct='Sm() {} void set(D* d) { %s }'%c; mk='D* d = fn_00b63400(p); Sm s; s.set(d);'
    for sbs in ('',):
      for tail in ('Op(0)','(Rx*)0'):
        ad('00b585a0','._Z1fP1TiPv',SM%(sbs,ct)+'void f(T* t, int i, void* p) { Q* q = t->q; if (p) { '+mk+' fn_00b7b0e8(q, i, &s); } else fn_00b7b0e8(q, i, 0); fn_00b8313c(q->p + 104); t->h[i] = '+tail+'; }')
        ad('00b590c4','._Z1fP1TPv',SM%(sbs,ct)+'void f(T* t, void* p) { Q* q = t->q; if (p) { '+mk+' fn_00b78d88(q, &s); } else fn_00b78d88(q, 0); fn_00b8313c(q->p + 104); t->k = '+tail+'; }')
E48='struct E48 { int x; Ar<Kt<16> > a; int y; Ar<Op> b; int w[3]; };\n'
for ty in ('bool','u8','int'):
  for b in ('if (d) { for (u32 i = 0; i < n; i++) d[i].~T(); if (k) { n = 0; return; } fn_00b2e380(d, cap * sizeof(T)); cap = 0; d = 0; } n = 0;','if (d) { for (u32 i = 0; i < n; i++) d[i].~T(); if (!k) { fn_00b2e380(d, cap * sizeof(T)); cap = 0; d = 0; } } n = 0;','if (d) { for (u32 i = 0; i < n; i++) d[i].~T(); bool z = k; if (!z) { fn_00b2e380(d, cap * sizeof(T)); cap = z; d = (T*)(u32)z; } } n = 0;'):
    ad('00c63028','._Z1fP2ArI3E48E'+{'bool':'b','u8':'h','int':'i'}[ty],E48.replace('int y; Ar<Op> b;','int y; Ar<Op> b;')+'void f(Ar<E48>* a, %s k) { a->cl(k); }'%ty,p=PL2+OPD.replace('void clr() {','void cl(%s k) { %s } void clr() {'%(ty,b),1))
PO='extern "C" { extern struct St { int c; int t; } gs; void fn_00b2a538(void*); void fn_00bc8190(void*); }\ninline void operator delete(void* p) { fn_00bc8190(p); }\nstruct E48 { int z[2]; void* p; u32 n; int y[8]; ~E48() { if (p) { gs.t -= n; gs.c--; fn_00b2e380(p, n); } } };\nstruct B40 { int z; Ar<E48> a; int y[6]; };\nstruct P { int z[2]; char m[768]; B40 b[128]; ~P() { fn_00b2a538(m); } };\n'
for x in ('00b2811c','00b28c64'):
    ad(x,'._Z1fP1T',PO+'struct T { P* p; };\nvoid f(T* t) { delete t->p; }',PO+'struct T { P* p; ~T() { delete p; } };\nvoid f(T* t) { t->~T(); }',p=PL2+OPD)
W7='extern "C" { int fn_01059308(u32); int fn_01059408(u32); int fn_010591e8(u32); }\n#define TR __asm__ volatile ("tw 31,1,1")\nstruct W { int z; u32 h, g; int y[186]; %s int x[2]; %s int w; ~W() { if (p) { int r = fn_01059308(h); if (r) TR; r = fn_01059408(h); if (r) TR; fn_010591e8(g); if (r) TR; %s } %s } };\nstruct T { u32 n; int z[2]; W* d; };\n'
for a in (('void* p; u32 n;','void* q; u32 m;','fn_00b2e380(p, n); n = 0; p = 0;','if (q) { fn_00b2e380(q, m); q = 0; }'),):
  for b in ('if (t->d) { if (t->n) { for (u32 i = 0; i < t->n; i++) t->d[i].~W(); } fn_00b2e380(t->d, t->n * 784); t->d = 0; }','if (t->d) { for (u32 i = 0; i < t->n; i++) t->d[i].~W(); fn_00b2e380(t->d, t->n * sizeof(W)); t->d = 0; }'):
    ad('00b2afc8','._Z1fP1T',W7%a+'void f(T* t) { '+b+' }')

import pickle,os; K2=pickle.load(open(os.environ['S']+'/k2.pkl','rb'))
s=K2['00b25550'][0]
bf=re.search(r'struct Bf \{.*?\n',s)[0]
PS=re.sub(r'struct Bf \{.*?\n',lambda m:bf,PF,1)
V4='#include <altivec.h>\ntypedef vector float V;\nstruct M4 { V a, b, c, d; };\nextern "C" { extern V v0, v1, v2, v3; void fn_00b695b8(void*); void fn_00b64298(void*, void*, const Op&); }\nstruct Rx { int z[3]; char* s; };\nstruct T { int z[2]; Bf b; int y[4]; M4 m; char w[144]; %s T() { fn_00b695b8(this); } };\n'%NW
for k,a in enumerate(('if (s0) t->b.as2(s0, fn_00bc8710(s0) + 1);','if (s0) { u32 m = fn_00bc8710(s0) + 1; char* q = (char*)fn_00b2e4dc(m, 8); if (q) { fn_00bc87a0(q, s0); t->b.set(q, m); } }','t->b.asg(s0);')):
  for m in ('t->m.a = v0; t->m.b = v1; t->m.c = v2; t->m.d = v3;','M4& m4 = t->m; m4.a = v0; m4.b = v1; m4.c = v2; m4.d = v3;','M4 m4; m4.a = v0; m4.b = v1; m4.c = v2; m4.d = v3; t->m = m4;'):
    ad('00b645f8','._Z1fPvRK2Op',V4+'T* f(void* s, const Op& o) { T* t = new T; const char* s0 = o.p->s; '+a+' fn_00b64298(s, t, Op(o)); '+m+' return t; }',p=PS)
if __name__=='__main__': main()

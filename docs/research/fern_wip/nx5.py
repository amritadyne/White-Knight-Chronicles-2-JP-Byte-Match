import re,itertools,os,sys; from ng5 import *
from np7 import sc
from par import par
from stl import stf
F.clear()
z='#include "wkc2.h"\n'
VO='struct Ob { '+' '.join('virtual void v%d();'%i for i in range(20))+' };\n'
def ob(n,sig,cl='Ob',cnt=20): return 'struct %s { '%cl+' '.join(('virtual '+sig+';') if i==n else 'virtual void v%d();'%i for i in range(cnt))+' };\n'
HD='struct Hd { u16 i, g; Hd(u16 a, u16 b) : i(a), g(b) {} };\n'
TB='struct Tb { u32 vt; Ob* o[8]; u16 g[8]; };\n'
SC1='static inline void slp(int n) { register u64 p1 __asm__("3") = n; register u64 k __asm__("11") = 141; __asm__ volatile ("sc" : "+r"(p1), "+r"(k) : : "r0", "r4", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); }\n'
# 2484
for ps in ('void*, u32, void*, int','void*, u32, u32, u32'):
 for o in ('t->a = 0; t->b = 0;','t->b = 0; t->a = 0;'):
  for lp in ('while (t->h) { N* n = t->h; t->h = n->nx; t->al->v1(n, t->w4, 0, 0); }','while (N* n = t->h) { t->h = n->nx; t->al->v1(n, t->w4, 0, 0); }'):
   C('00ae2484','P1T',z+ob(1,'void v1(%s)'%ps,'Al')+'struct N { N* nx; }; struct T { Al* al; u32 w4; u32 w8; N* h; u32 a, b; };\nvoid f(T* t) { %s %s }'%(lp,o))
# 28a4
L='extern "C" { bool fn_00c5f30c(void*); bool fn_00c5f334(void*); void fn_00adfe40(void*); void fn_00adfd88(void*); }\nstruct Mx { u32 z; inline void lk() { fn_00adfe40(this); } inline void ul() { fn_00adfd88(this); } }; struct Lk { Mx& m; inline Lk(Mx& x) : m(x) { m.lk(); } inline ~Lk() { m.ul(); } };\nstruct P { char z[288]; Mx m; }; struct T { u32 z[2]; P* p; u32 z2[13]; s64 v; };\n'
for b in ('if (!fn_00c5f30c(t) || !fn_00c5f334(t->p)) return -1; X','s64 r = -1; if (fn_00c5f30c(t) && fn_00c5f334(t->p)) { Y } return r;','if (fn_00c5f30c(t) && fn_00c5f334(t->p)) { X } return -1;'):
  for x,y in (('Lk l(t->p->m); return t->v;','Lk l(t->p->m); r = t->v;'),('Mx* m = &t->p->m; m->lk(); s64 q = t->v; m->ul(); return q;','Mx* m = &t->p->m; m->lk(); r = t->v; m->ul();')):
    C('00ae28a4','P1T',z+L+'s64 f(T* t) { %s }'%b.replace('X',x).replace('Y',y))
# 3360 3450
for lp in ('while (l->g != 4096) slp(30);','while (*(volatile u32*)&l->g != 4096) slp(30);'):
  for v in ('','volatile '):
    C('00ae3360','Pv',z+SC1+stf('void','fn_00ae3564',['void*','u32'])+'struct Lb { %su32 p, g, r; }; extern "C" { Lb* fn_01058d68(); void* fn_01058d08(); void* fn_01058d28(); void fn_01058d48(void*, void*); }\nvoid f(void* c) { fn_00ae3564(c, 4096); __asm__ volatile("sync"); Lb* l = fn_01058d68(); l->p = 4096; %s void* a = fn_01058d08(); void* b = fn_01058d28(); fn_01058d48(a, b); }'%(v,lp))
    for ty in ('u32','void*'):
      C('00ae3450','Pvj',z+SC1+stf('void','fn_00ae34d0',['void*',ty])+stf('void','fn_00ae33f8',['void*'])+'struct Lb { %su32 p, g, r; }; extern "C" { Lb* fn_01058d68(); }\nvoid f(void* c, u32 v) { fn_00ae34d0(c, %s); fn_00ae33f8(c); Lb* l = fn_01058d68(); %s }'%(v,'v' if ty=='u32' else '(void*)v',lp.replace('4096','v').replace('l->g','l->r')))
# 3dfc
for hb in ('for (u32 i = 0; i < n / 2; i++) { u8 a = p[i]; p[i] = q[-i]; q[-i] = a; }','u32 h = n / 2; for (u32 i = 0; i < h; i++) { u8 a = p[i]; p[i] = p[n - 1 - i]; p[n - 1 - i] = a; }','for (u32 i = 0; i < n / 2; i++) { u8 a = p[i]; p[i] = *q; *q = a; q--; }','u8* e = p + n; for (u32 i = 0; i < n / 2; i++) { u8 a = *--e; *e = p[i]; p[i] = a; }','for (u32 i = 0; i < n / 2; i++) { u8 a = p[i]; u8 b = *q; p[i] = b; *q-- = a; }','for (u32 i = 0; i < n / 2; i++) { u8 a = *p; *p++ = *q; *q-- = a; }'):
  for dd in ('void* d','u8* d'):
    C('00ae3dfc','P2ObP'+('v' if 'void' in dd else 'h')+'j',z+ob(15,'u32 v15(%s, u32)'%dd[:-2]).replace(' };',' u32 y[2]; bool sw; };')+'u32 f(Ob* o, %s, u32 n) { u32 r = o->v15(d, n); if (o->sw) { u8* p = (u8*)d; u8* q = p + n - 1; %s } return r; }'%(dd,hb))
# 4488
for b in ('if (t->n <= o) return 0; if (o + k > t->n) k = t->n - o; fn_00ae5244(d, t->p + o, k); return k;','u32 r = 0; if (o < t->n) { r = o + k > t->n ? t->n - o : k; fn_00ae5244(d, t->p + o, r); } return r;','if (o < t->n) { if (o + k > t->n) k = t->n - o; fn_00ae5244(d, t->p + o, k); return k; } return 0;','if (o >= t->n) return 0; u32 r = o + k <= t->n ? k : t->n - o; fn_00ae5244(d, t->p + o, r); return r;'):
    C('00ae4488','P1TPvjj',z+stf('void','fn_00ae5244',['void*','const void*','u64'])+'struct T { u32 vt; u8* p; u32 n; };\nu32 f(T* t, void* d, u32 o, u32 k) { %s }'%b)
# 54ac 58d0
for b in ('for (int i = 0; i < 8; i++) if (!t->o[i]) { t->o[i] = o; u16 g = fn_00ae53b0(); t->g[i] = g; return Hd(i, g); } return Hd(0, 0);','for (int i = 0; i < 8; i++) { if (t->o[i] == 0) { t->o[i] = o; t->g[i] = fn_00ae53b0(); return Hd(i, t->g[i]); } } return Hd(0, 0);','int i; for (i = 0; i < 8; i++) if (!t->o[i]) break; if (i == 8) return Hd(0, 0); t->o[i] = o; u16 g = fn_00ae53b0(); t->g[i] = g; return Hd(i, g);'):
  for i_ in ('int i','u32 i','u16 i'):
   for rt in ('int','u16'):
    G53='extern "C" { static __attribute__((noinline)) %s fn_00ae53b0() { %s r; __asm__("" : "=r"(r)); stub_any(); return r; } }\n'%(rt,rt)
    C('00ae54ac','P2TbP2Ob',z+VO+HD.replace(' };',' Hd(const Hd& o) : i(o.i), g(o.g) {} };')+TB+G53+'Hd f(Tb* t, Ob* o) { %s }'%b.replace('int i',i_))
SY='extern "C" { static __attribute__((noinline)) Sy* fn_00ae582c() { Sy* r; __asm__("" : "=r"(r)); stub_any(); return r; } }\n'
for b in ('return fn_00ae54ac(fn_00ae582c(), fn_00ae582c()->v2(a));','Sy* s = fn_00ae582c(); return fn_00ae54ac(s, fn_00ae582c()->v2(a));','Sy* s = fn_00ae582c(); void* o = fn_00ae582c()->v2(a); return fn_00ae54ac(s, o);'):
    C('00ae58d0','i',z+'struct Hd { u16 i, g; Hd(); Hd(const Hd&); };\n'+ob(2,'void* v2(int)','Sy')+SY+'extern "C" { static __attribute__((noinline)) Hd fn_00ae54ac(Sy* s, void* o) { stub_any(); __asm__ volatile("" : : "r"(s), "r"(o)); return Hd(); } }\nHd f(int a) { %s }'%b)
if __name__=='__main__':
    for a in (sys.argv[1:] or list(F)): r=par(a,F[a],18); print([(x[0],x[2][-7:-4]) for x in r][:5])

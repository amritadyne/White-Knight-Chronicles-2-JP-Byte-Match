import my2; from my2 import *
import my2 as m2
P1=[s for _,s in F['00b01bf4']]; Q1=[s for _,s in F['00b01cbc']]
F.clear()
from mam import main
import itertools as it
def fx(s): return s.replace('void fn_00b00ec4(u32, void*);','static __attribute__((noinline)) void fn_00b00ec4(u32 a, void* b) { __asm__("" : : "r"(a), "r"(b)); stub_any(); }')
C('00b01bf4','P1Cb',*map(fx,P1)); C('00b01cbc','P1C',*map(fx,Q1))
P=[]
stm=['p->u.i.v = 0;','WW','p->n = 16;','p->u.i.e = i + 9;','p->t = 25;']
stm2=['p->u.s.c = 0; p->u.s.d = 0;']+stm[1:]
import random; random.seed(3)
HU=HV.replace('u32 v; int e; int d; } i; struct { short c, d;','u32 v; int e; int d; } i; struct { short c, d;')
cps=['u32* a = (u32*)d; const u32* s = v; a[0] = s[0]; a[1] = s[1]; a[2] = s[2]; a[3] = s[3];','((u32*)d)[0] = v[0]; ((u32*)d)[1] = v[1]; ((u32*)d)[2] = v[2]; ((u32*)d)[3] = v[3];']
for cp in cps:
 for ss in (stm,stm2):
  ps=list(it.permutations(ss)); random.shuffle(ps)
  for p in ps[:40]:
   P.append(SA+HV+'void f(C* c, u32 i, const u32* v) { void* d = fn_00b32654(c->b, 16); %s Pk* p = (Pk*)fn_00c62684(c, 32); %s %s }'%(cp,' '.join(p).replace('WW','((vf*)p)[1] = *(vf*)d;'),END%32))
C('00b027c4','P1CjPKj',*P)
# matrix 4x3 users
T2='struct M4 { vf a, b, c, d; }; struct M3 { vf a, b, c; };\nstatic inline void tr(M4* r, const M4* m) { vf t0 = vec_mergel(m->a, m->c), t1 = vec_mergel(m->b, m->d), t2 = vec_mergeh(m->a, m->c), t3 = vec_mergeh(m->b, m->d); r->d = vec_mergel(t0, t1); r->c = vec_mergeh(t0, t1); r->b = vec_mergel(t2, t3); r->a = vec_mergeh(t2, t3); }\nstatic inline void tr3(M3* r, const M4* m) { vf t0 = vec_mergel(m->a, m->c), t1 = vec_mergel(m->b, m->d), t2 = vec_mergeh(m->a, m->c), t3 = vec_mergeh(m->b, m->d); r->c = vec_mergeh(t0, t1); r->b = vec_mergel(t2, t3); r->a = vec_mergeh(t2, t3); }\n'
P=[]
CP=['*r = *(const M3*)&k;','vf* d = (vf*)r; const vf* s = (const vf*)&k; *d++ = *s++; *d = *s; d[1] = s[1];','vf* d = (vf*)r; const vf* s = (const vf*)&k; for (int i = 0; i < 3; i++) d[i] = s[i];','vf* d = (vf*)r; const vf* s = (const vf*)&k; for (int i = 0; i < 3; i++) *d++ = *s++;','vf* d = (vf*)r; const vf* s = (const vf*)&k; *d++ = *s++; *d++ = *s++; *d = *s;','vf* d = (vf*)r; const vf* s = (const vf*)&k; d[0] = s[0]; vf* e = d + 1; const vf* z = s + 1; e[0] = z[0]; e[1] = z[1];']
for k in ('M4 k; tr(&k, m);','M3 k; tr3(&k, m);'):
 for cp in CP:
   P.append(SA+'#include <altivec.h>\n'+HV+T2+'void f(C* c, const M4* m) { %s Pk* p = (Pk*)fn_00c62684(c, 16); M3* r = (M3*)fn_00b32654(c->b, 48); %s p->t = 22; p->n = 0; p->u.s.c = 0; p->u.s.d = 48; p->u.s.e = 0; p->u.s.g = (u32)r; %s }'%(k,cp,END%16))
C('00b034f0','P1CPK2M4',*P)
if __name__=='__main__': main()

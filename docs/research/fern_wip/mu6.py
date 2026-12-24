import mu5; from mu5 import *
from mu4 import V as V4
V5=mu5.V
F.clear()
from mam import main
V=[]
for m in MK:
 for s in ('inline void Tx::st(u32 i, u32 v) { a[i] = v; mk(g.j[i]); }\n','inline void Tx::st(u32 i, u32 v) { u32 id = g.j[i]; a[i] = v; mk(id); }\n'):
   V.append((PX%(m,m)).replace('struct G { u32 i[35], j[35]; };','struct __attribute__((aligned(256))) G { u32 i[35], j[35]; };')+s+'inline void Tx::s6(u32 v) { a[19] = v; mk(6); }\n')
C('00b78894','PvP1Djjj',*[w+'void f(void*, D* d, u32 i, u32 j, u32 v) { %s }'%b for w in V for b in ('Q* p = &d->p; Tx* x = &p->t[i]; x->st(j, v); p->mk(i);','d->p.t[i].st(j, v); d->p.mk(i);','Q* p = &d->p; u32 k = g.j[j]; Tx* x = &p->t[i]; x->a[j] = v; x->mk(k); p->mk(i);','Q* p = &d->p; Tx& x = p->t[i]; u32 k = g.j[j]; x.a[j] = v; x.mk(k); p->mk(i);')])
C('00b6a984','P1Tx',*['extern "C" void fn_00ae99c8(void*, long long);\nstruct T { char x[40]; %s b; };\nvoid f(T* t, long long v) { %s }'%(b2,bd) for b2 in ('u8','bool') for bd in ('if (t->b == (int)v) return; fn_00ae99c8(t, v); t->b = v;','if ((u32)v != t->b) { fn_00ae99c8(t, v); t->b = v; }')])
P=[]
import itertools as it
A='((a << 4) & 0xff0)'; B1='((mx << 7) & 0x7fff80)'; C1='(mn << 19)'
for A in ('((a << 4) & 0xff0)','((a & 255) << 4)'):
 for pre in ('u32 v = %s | %s; v |= %s; v |= e << 31;'%(C1,B1,A),'u32 v = (%s | %s) | %s; v = v | (e << 31);'%(B1,C1,A),'u32 v = %s; v |= %s | %s; v |= e << 31;'%(A,B1,C1),'u32 v = %s | (%s | %s); if (1) v |= e << 31;'%(A,B1,C1)):
  for r in ('u32 r = ((i & 255) * 32 + 6668) | 0x40000;',):
   for w in ('u32* p = c->p; p[1] = v; p[0] = r; c->p = p + 2;','u32* p = c->p; c->p = p + 2; p[1] = v; p[0] = r;','u32* p = c->p; p[0] = r; p[1] = v; c->p = p + 2;'):
    for o in (pre+r,r+pre): P.append(CB%''+'void f(void*, Cb* c, u32 i, u32 e, u32 mn, u32 mx, u32 a) { %s %s }'%(o,w))
BB='struct Rf { %s };\n'
for w in ('u32* p = c->p; p[1] = v; p[0] = r; c->p = p + 2;','u32* p = c->p; p[0] = r; p[1] = v; c->p = p + 2;'):
  P.append(CB%''+'union Rf { struct { u32 e : 1, mn : 12, mx : 12, a : 3, z : 4; } f; u32 u; };\nvoid f(void*, Cb* c, u32 i, u32 e, u32 mn, u32 mx, u32 a) { Rf x; x.u = 0; x.f.e = e; x.f.mn = mn; x.f.mx = mx; x.f.a = a; u32 v = x.u; u32 r = ((i & 255) * 32 + 6668) | 0x40000; %s }'%w)
C('00b45f44','PvP2Cbjjjjj',*P)
P=[]
H0='extern "C" void* fn_00bc8580(void*, const void*, %s);\n'
for ty in ('u32','int','unsigned long'):
 for nt in ('u32','int'):
  for z in ('n * 48','(u32)n * sizeof(M3)','n * 64 - n * 16'):
   for m in ('& ~15','& 0xfffffff0','/ 16 * 16','& -16'):
    P.append(H0%ty+'struct M3 { float f[12]; }; struct A { M3* p; u32 n; }; struct D { int x[4]; A a; }; struct Sk { char x[2660]; u32 n; char y[14]; bool d; }; struct T { char x[720]; Sk s; char y[312]; char m[3072]; };\nvoid f(T* t, D* d) { A* a = &d->a; Sk* s = &t->s; s->n = a->n; s->d = true; %s n = a->n; %s k = %s; k = k %s; if (n) fn_00bc8580(t->m, a->p, k); }'%(nt,ty,z,m))
C('00b4130c','P1TP1D',*P)
if __name__=='__main__': main()

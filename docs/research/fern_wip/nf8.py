import sys,os,itertools
import nf4; from nf4 import *
F.clear()
from mam import main
OO='struct O { u32 z[19]; void* p76; u32 tab[7]; u32 list[8]; u32 w140, n, w148; inline void mark(u32 i) { MK1 } };\nstruct H { u32 z; O o[8]; u32 tab[8]; u32 list[9]; u32 n; inline void mark(u32 i) { MK2 } };\n'
D2=D.replace('struct O { u32 z[35]; u32 w140, z1, w148; };\n',OO.replace('MK1','').replace('MK2',''))
tb_='static const Fn tb[] = { %s };\n'%L6
P=[]
for s in ('g.b = &o; g.a = o.w148; g.c = o.w140;','g.a = o.w148; g.c = o.w140; g.b = &o;','g.b = &o; g.c = o.w140; g.a = o.w148;','g.a = o.w148; g.b = &o; g.c = o.w140;','u32 a = o.w148; u32 c = o.w140; g.b = &o; g.c = c; g.a = a;'):
 for lp in ('for (int i = 0; i < 6; i++) if (tb[i] != fn_00b82aa4) tb[i]();','for (const Fn* p = tb; p != tb + 6; ++p) if (*p != fn_00b82aa4) (*p)();'):
  for ol in ('for (int i = 0; i < 8; i++) go(h->o[i]);','for (u32 i = 0; i < 8; i++) go(h->o[i]);','for (O* p = h->o; p != h->o + 8; p++) go(*p);'):
   P.append(SA+D2+tb_+'static inline void go(const O& o) { %s %s }\nvoid f(H* h) { %s }'%(s.replace('= &o','= (O*)&o'),lp,ol))
C('00b83ecc','P1H',*P)
P=[]
for s in ('g.b = &o; g.a = o.w148; g.c = o.w140;','g.a = o.w148; g.c = o.w140; g.b = &o;','g.b = &o; g.c = o.w140; g.a = o.w148;'):
 for il in ('for (u32 j = 1; j < o.n; j++) t2[o.list[j]]();','for (u32 j = 1; j < o.n; ++j) { u32 k = o.list[j]; t2[k](); }'):
  for e in ('fn_00bc80a0(o.tab, 255, 28); o.n = 1;','o.n = 1; fn_00bc80a0(o.tab, 255, 28);'):
   for e2 in ('fn_00bc80a0(h->tab, 255, 32); h->n = 1;','h->n = 1; fn_00bc80a0(h->tab, 255, 32);'):
    for wr in (0,1):
     dd=D2+'extern const Fn t2[7] __asm__("lbl_01367d04"); extern "C" void* fn_00bc80a0(void*, int, u32);\n'
     if wr: P.append(SA+dd+'static inline void go(O& o) { %s %s %s }\nvoid f(H* h) { for (u32 i = 1; i < h->n; i++) go(h->o[h->list[i]]); %s }'%(s,il,e,e2))
     else: P.append(SA+dd+'void f(H* h) { for (u32 i = 1; i < h->n; i++) { O& o = h->o[h->list[i]]; %s %s %s } %s }'%(s,il,e,e2))
C('00b84c0c','P1H',*P)
P=[]
mk=['u32 m = tab[i]; list[m & n] = i; n += m & 1; tab[i] = 0;','u32 m = tab[i]; tab[i] = 0; list[m & n] = i; n += m & 1;','list[tab[i] & n] = i; n += tab[i] & 1; tab[i] = 0;']
for m1 in mk:
 for cp in ('h->v[i] = *s;',):
  for ob in ('H2* q = &h->p->h;','H& q = h->p->h;'):
   for sq in ('q->o[i].p76 = &h->v[i]; q->o[i].mark(6); q->mark(i);','O& o = q->o[i]; o.p76 = &h->v[i]; o.mark(6); q->mark(i);','O* o = &q->o[i]; o->p76 = &h->v[i]; o->mark(6); q->mark(i);'):
    if 'H&' in ob: sq=sq.replace('q->','q.')
    P.append(SA+OO.replace('MK1',m1).replace('MK2',m1)+'struct V6 { u32 a[6]; }; struct Pq { u32 z[6]; H h; }; struct T { u32 z[24]; Pq* p; char z1[504-100]; V6 v[8]; };\nvoid f(T* h, u32 i, const V6* s) { %s %s %s }'%(cp,ob.replace('H2','H'),sq))
    P.append(P[-1].replace('struct V6 { u32 a[6]; }','struct V6 { u32 a, b, c, d, e, f; }'))
C('00b7a4e0','P1TjPK2V6',*P)
P=[]
for sg,ro in (('u8* p','p + y * 64'),):
 for bd in ('u8* a = R + 64 + x * 4; u8* b = R + 32 + x * 4; for (int k = 0; k < 4; k++) { u8 t = a[k]; a[k] = b[k]; b[k] = t; }','for (int k = 0; k < 4; k++) { u8 t = R[64 + x * 4 + k]; R[64 + x * 4 + k] = R[32 + x * 4 + k]; R[32 + x * 4 + k] = t; }','C4& a = ((C4*)(R + 64))[x]; C4& b = ((C4*)(R + 32))[x]; for (int k = 0; k < 4; k++) { u8 t = a.c[k]; a.c[k] = b.c[k]; b.c[k] = t; }','C4& a = ((C4*)(R + 64))[x]; C4& b = ((C4*)(R + 32))[x]; for (int k = 0; k < 4; k++) sw(a.c[k], b.c[k]);'):
  for ol in ('for (int y = 0; y < 16; y += 2) { u8* r = p + y * 64; for (int x = 0; x < 8; x++) { %s } }','for (int y = 0; y < 16; y += 2, p += 128) for (int x = 0; x < 8; x++) { %s }','for (u32 y = 0; y < 16; y += 2) { u8* r = p + y * 64; for (u32 x = 0; x < 8; x++) { %s } }'):
   P.append(SA+'typedef unsigned char u8; struct C4 { u8 c[4]; };\nstatic inline void sw(u8& a, u8& b) { u8 t = a; a = b; b = t; }\nvoid f(u8* p) { %s }'%(ol%bd.replace('R[','r[' if 'u8* r' in ol else 'p[').replace('R +','r +' if 'u8* r' in ol else 'p +')))
C('00b84fa0','Ph',*P)
if __name__=='__main__': main()

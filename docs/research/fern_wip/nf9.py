import sys,os,itertools
import nf8; from nf8 import *
B4=body(F['00b7a4e0'][2][1])
F.clear()
from mam import main
SS=['g.b = &o; u32 a = o.w148; u32 c = o.w140; g.a = a; g.c = c;','g.b = &o; u32 a = o.w148; u32 c = o.w140; g.c = c; g.a = a;','u32 a = o.w148; u32 c = o.w140; g.b = &o; g.a = a; g.c = c;','u32 c = o.w140; u32 a = o.w148; g.b = &o; g.a = a; g.c = c;','u32 c = o.w140; u32 a = o.w148; g.b = &o; g.c = c; g.a = a;','u32 a = o.w148; u32 c = o.w140; g.a = a; g.c = c; g.b = &o;','u32 a = o.w148; u32 c = o.w140; g.b = &o; g.c = c; g.a = a;','u32 a = o.w148; g.b = &o; u32 c = o.w140; g.c = c; g.a = a;','u32 a = o.w148; g.b = &o; u32 c = o.w140; g.a = a; g.c = c;','g.b = &o; u32 a = o.w148; g.c = o.w140; g.a = a;','g.b = &o; g.a = o.w148; g.c = o.w140;','set(&o, o.w148, o.w140);','set2(o.w148, &o, o.w140);']
D3=D2.replace('extern Gg g __asm__("lbl_G");','extern Gg g __asm__("lbl_G");\nstatic inline void set(O* o, u32 a, u32 c) { g.b = o; g.a = a; g.c = c; }\nstatic inline void set2(u32 a, O* o, u32 c) { g.a = a; g.b = o; g.c = c; }')
P=[]
for s in SS:
 for sg in ('const O& o','O& o','O* o'):
  s2=s
  if sg=='O* o': s2=s.replace('o.','o->').replace('&o','o')
  if 'const' in sg: s2=s.replace('&o','(O*)&o')
  for lp in ('for (int i = 0; i < 6; i++) if (tb[i] != fn_00b82aa4) tb[i]();','for (const Fn* p = tb; p != tb + 6; ++p) if (*p != fn_00b82aa4) (*p)();'):
   P.append(SA+D3+tb_+'static inline void go(%s) { %s %s }\nvoid f(H* h) { for (int i = 0; i < 8; i++) go(%sh->o[i]); }'%(sg,s2,lp,'&' if '*' in sg else ''))
C('00b83ecc','P1H',*P)
P=[]
for s in SS:
 for il in ('for (u32 j = 1; j < o.n; j++) t2[o.list[j]]();','for (u32 j = 1; o.n > j; j++) t2[o.list[j]]();'):
  for e in ('fn_00bc80a0(o.tab, 255, 28); o.n = 1;','o.n = 1; fn_00bc80a0(o.tab, 255, 28);'):
   for e2 in ('fn_00bc80a0(h->tab, 255, 32); h->n = 1;','h->n = 1; fn_00bc80a0(h->tab, 255, 32);'):
    for wr in (0,1,2):
     dd=D3+'extern const Fn t2[7] __asm__("lbl_01367d04"); extern "C" void* fn_00bc80a0(void*, int, u32);\n'
     if wr==1: P.append(SA+dd+'static inline void go(O& o) { %s %s %s }\nvoid f(H* h) { for (u32 i = 1; i < h->n; i++) go(h->o[h->list[i]]); %s }'%(s,il,e,e2))
     elif wr==2: P.append(SA+dd+'static inline void go(O& o) { %s %s }\nstatic inline void cl(O& o) { %s }\nvoid f(H* h) { for (u32 i = 1; i < h->n; i++) { u32 k = h->list[i]; go(h->o[k]); cl(h->o[k]); } %s }'%(s,il,e,e2))
     else: P.append(SA+dd+'void f(H* h) { for (u32 i = 1; i < h->n; i++) { O& o = h->o[h->list[i]]; %s %s %s } %s }'%(s,il,e,e2))
C('00b84c0c','P1H',*P)
P=[]
k=B4.index('void f('); hd=B4[:k]
cps=['h->v[i] = *s;','V6& d = h->v[i]; d = *s;','V6* d = &h->v[i]; *d = *s;','h->v[i].a[0] = s->a[0]; h->v[i].a[1] = s->a[1]; h->v[i].a[2] = s->a[2]; h->v[i].a[3] = s->a[3]; h->v[i].a[4] = s->a[4]; h->v[i].a[5] = s->a[5];','for (int j = 0; j < 6; j++) h->v[i].a[j] = s->a[j];']
sets=[]
for ob in ('H* q = &h->p->h;','H& q_ = h->p->h; H* q = &q_;',''):
 for a in ('q->o[i].p76 = &h->v[i];','q->o[i].p76 = (void*)&h->v[i].a[0];'):
  for r in ('q->o[i].mark(6); q->mark(i);','q->mark2(i);','O* o = &q->o[i]; o->mark(6); q->mark(i);','q->mark(i); q->o[i].mark(6);'):
   x=a+' '+r
   if not ob: x=x.replace('q->','h->p->h.')
   sets.append((ob,x))
   if a[-2]!=']' : sets.append((ob,'void* v = &h->v[i]; '+x.replace('= &h->v[i];','= v;')))
hd=hd.replace('struct Pq','struct Pq')
for cp in cps:
 for ob,x in sets:
  for hh in (hd,):
   h2=hh.replace('void f(','')
   i=h2.rindex('inline void mark(u32 i)'); h2=h2[:i]+'inline void mark2(u32 i) { o[i].mark(6); mark(i); } '+h2[i:]
   P.append(h2+'void f(T* h, u32 i, const V6* s) { %s %s %s }'%(cp,ob,x))
   P.append(h2+'void f(T* h, u32 i, const V6* s) { %s %s %s }'%(ob,cp,x))
C('00b7a4e0','P1TjPK2V6',*dict.fromkeys(P))
P=[]
for bd in ('for (int k = 0; k < 4; k++) { u8 t = R[64 + x * 4 + k]; R[64 + x * 4 + k] = R[32 + x * 4 + k]; R[32 + x * 4 + k] = t; }','C4& a = ((C4*)(R + 64))[x]; C4& b = ((C4*)(R + 32))[x]; for (int k = 0; k < 4; k++) { u8 t = a.c[k]; a.c[k] = b.c[k]; b.c[k] = t; }','C4& a = ((C4*)(R + 64))[x]; C4& b = ((C4*)(R + 32))[x]; for (int k = 0; k < 4; k++) sw(a.c[k], b.c[k]);','for (int k = 0; k < 4; k++) sw(R[64 + x * 4 + k], R[32 + x * 4 + k]);','for (int k = 0; k < 4; k++) { u8 t = R[32 + x * 4 + k]; R[32 + x * 4 + k] = R[64 + x * 4 + k]; R[64 + x * 4 + k] = t; }'):
  for ol in ('for (int y = 0; ; y += 2, p += 128) { for (int x = 0; x < 8; x++) { %s } if (y == 14) break; }','for (int y = 0; ; y += 2) { for (int x = 0; x < 8; x++) { %s } if (y == 14) return; p += 128; }','int y = 0; for (;;) { for (int x = 0; x < 8; x++) { %s } if (y == 14) break; y += 2; p += 128; }','for (int y = 0; y < 16; y += 2) { u8* r = p + y * 64; for (int x = 0; x < 8; x++) { %s } if (y == 14) break; }','for (int y = 0; ; y += 2) { u8* r = p + y * 64; for (int x = 0; x < 8; x++) { %s } if (y == 14) break; }','for (int y = 0; y < 16; y += 2) { for (int x = 0; x < 8; x++) { %s } if (y == 14) break; p += 128; }'):
   P.append(SA+'typedef unsigned char u8; struct C4 { u8 c[4]; };\nstatic inline void sw(u8& a, u8& b) { u8 t = a; a = b; b = t; }\nvoid f(u8* p) { %s }'%(ol%bd.replace('R[','r[' if 'u8* r' in ol else 'p[').replace('R +','r +' if 'u8* r' in ol else 'p +')))
C('00b84fa0','Ph',*P)
if __name__=='__main__': main()

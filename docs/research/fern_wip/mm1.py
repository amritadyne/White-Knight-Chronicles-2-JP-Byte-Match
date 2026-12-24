import ml1; from ml1 import cb
from mab import *; F.clear()
from mam import main
import itertools as it
CB=lambda o,h='': cb(o).split(' struct X')[0]+'\n%s\n'%h
FL='u32 r = v >> 3 & 1; if (v & 4) r |= 0x100; if (v & 2) r |= 0x10000; if (v & 1) r |= 0x1000000;'
P=[]
for ty,mk in (('u16','v & 0xfff0'),('int','v & 0xfff0')):
 for a in ('u32 lo = v & 15; if (s.v != lo) { s.v = lo; %s c->w(0x40324, r); } u32 hi = v & 0xfff0; if (s.h != hi) { s.h = hi; c->w(0x40370, hi); }'%FL,'s.a(c, v & 15); s.b(c, v & 0xfff0);','u32 hi = v & 0xfff0; u32 lo = v & 15; s.a(c, lo); s.b(c, hi);'):
  for w in (0,):
   P.append(CB(w,'struct St { int x[7]; u32 v; int y[10]; u16 h; void a(Cb* c, u32 v) { if (this->v == v) return; this->v = v; %s c->w(0x40324, r); } void b(Cb* c, u32 h) { if (this->h == h) return; this->h = h; c->w(0x40370, h); } }; struct T { int x[30]; St s; }; struct K { int x[2]; u32 v; }; struct X { int x[2]; char* q; };'%FL)+'void f(T* t, K* k, X* x) { St& s = t->s; Cb* c = (Cb*)(x->q + 8); u32 v = k->v; %s }'%a)
   P.append(P[-1].replace('Cb* c = (Cb*)(x->q + 8); u32 v = k->v;','u32 v = k->v; Cb* c = (Cb*)(x->q + 8);'))
C('00b46630','P1TP1KP1X',*P)
g5='switch (x) { case 2: return 2; case 3: return 3; case 4: return 4; case 5: return 5; } return 1;'
C('00b48040','P1Tjjj',*['struct T { int x[9]; u32 a, b, c; int y[2]; u32 d, e, g; };\nstatic inline u32 h(u32 x) { %s }\nvoid f(T* t, u32 a, u32 b, u32 c) { %s }'%(g5,b) for b in ('t->a = a; t->b = b; t->c = c; t->d = h(t->a); t->e = h(t->b); t->g = h(t->c);','t->a = a; t->b = b; t->c = c; t->d = h(a); t->e = h(b); t->g = h(c);')])
g8='switch (x) { %s } return 6;'%' '.join('case %d: return %d;'%(i,v) for i,v in enumerate((6,1,2,3,4,5,6,7)))
OT='struct Out { u32 t; u32 a, b, c; u8 d, e; int g; };\nstatic inline u32 h(u32 x) { %s }\n'%g8
C('00b493f0','P1IP3Out',*[OT+'struct I { u32 k; int a, b; };\nvoid f(I* i, Out* o) { %s }'%b for b in ('o->t = h(i->k); o->a = i->a; o->b = i->b; o->c = 0; o->d = 0; o->e = 0; o->g = 0;','o->t = h(i->k); o->b = i->b; o->a = i->a; o->e = 0; o->d = 0; o->c = 0; o->g = 0;','o->t = h(i->k); o->b = i->b; o->a = i->a; o->c = 0; o->g = 0; o->d = 0; o->e = 0;')])
X_='extern "C" int fn_00b76bc4(u32); extern "C" int fn_00b76bbc(u32); extern "C" int fn_00b76bec(u32);\nstruct T { int x[2]; u32 h; };\n'
C('00b492f4','P1IP1TP3Out',*[OT+X_+'struct I { u32 k; int a; };\nvoid f(I* i, T* t, Out* o) { %s }'%b for b in ('o->t = h(i->k); o->a = 0; o->b = i->a; o->c = 1; o->g = fn_00b76bc4(t->h); o->d = fn_00b76bbc(t->h); o->e = fn_00b76bec(t->h);','o->t = h(i->k); o->b = i->a; o->a = 0; o->c = 1; o->g = fn_00b76bc4(t->h); o->d = fn_00b76bbc(t->h); o->e = fn_00b76bec(t->h);','o->t = h(i->k); o->b = i->a; o->c = 1; o->a = 0; o->g = fn_00b76bc4(t->h); o->d = fn_00b76bbc(t->h); o->e = fn_00b76bec(t->h);')])
C('00b45cb4','P1TP2CbPi',*[CB(o,'struct T { int x[15]; int v; };')+'void f(T* t, Cb* c, int* k) { %s }'%b for o in (0,1) for b in ('if (t->v == *k) return; t->v = *k; c->w(0x4031c, *k); c->w(0x4037c, 0);','int v = *k; if (t->v == v) return; t->v = v; c->w(0x4031c, v); c->w(0x4037c, 0);')])
GT='extern u16 gt[] __asm__("lbl_011be370");\nunion Hv { int v; u16 s; u8 b[4]; };\n'
P=[]
for o in (0,1):
 for e in it.product(('gt[k->b[0]] | gt[k->b[2]] << 16','gt[k->b[2]] << 16 | gt[k->b[0]]'),('gt[k->b[1]] | gt[k->b[3]] << 16','gt[k->b[3]] << 16 | gt[k->b[1]]')):
  P.append(CB(o,GT+'struct T { int x[14]; int v; };')+'void f(T* t, Cb* c, Hv* k) { if (t->v == k->v) return; t->v = k->v; c->w3(0x80314, %s, %s); }'%e)
C('00b45bc8','P1TP2CbP2Hv',*P)
G2='struct Gt { u16 a[15]; u16 b[256]; }; extern Gt gt __asm__("lbl_011be370");\nunion Hv { int v; u16 s; u8 b[4]; };\n'
C('00b45c4c','P1TP2CbP2Hv',*[CB(o,G2+'struct T { char x[50]; u16 v; };')+'void f(T* t, Cb* c, Hv* k) { %s }'%b.replace('EE',e) for o in (0,1) for e in ('gt.b[k->b[0]] | gt.b[k->b[1]] << 16','gt.b[k->b[1]] << 16 | gt.b[k->b[0]]') for b in ('if (t->v == k->s) return; t->v = k->s; c->w(0x40320, EE);','u16 v = k->s; if (t->v == v) return; t->v = v; c->w(0x40320, EE);')])
if __name__=='__main__': main()

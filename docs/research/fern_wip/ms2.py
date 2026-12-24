import ms1; from ms1 import *
from mr9 import W,WS,UP,DD
O={k:list(v) for k,v in F.items()}; F.clear()
from mam import main
ACC=[('int a[256];','int a[256]; inline int* ar() { return a; }','t->ar()[h[0] + 128] = 1; t->ar()[h[0] + 144] = 0;'),
 ('int a[256];','int a[256]; inline int& at(int i) { return a[i]; }','t->at(h[0] + 128) = 1; t->at(h[0] + 144) = 0;'),
 ('int a[256];','struct Rg { int v; } a[256];','t->a[h[0] + 128].v = 1; t->a[h[0] + 144].v = 0;'),
 ('int a[256];','struct Rg { int v; inline void set(int x) { v = x; } } a[256];','t->a[h[0] + 128].set(1); t->a[h[0] + 144].set(0);'),
 ('int a[256];','int a[256];','int* z = t->a; z[h[0] + 128] = 1; z[h[0] + 144] = 0;'),
 ('int a[256];','int a[256];','int o1 = h[0] * 4 + 512; *(int*)((char*)t + o1 + 80) = 1; int o2 = h[0] * 4 + 576; *(int*)((char*)t + o2 + 80) = 0;'),
 ('int a[256];','int a[256]; inline void so(int o, int v) { *(int*)((char*)a + o) = v; }','t->so(h[0] * 4 + 512, 1); t->so(h[0] * 4 + 576, 0);'),
 ('int a[256];','int a[256]; inline void so(int o, int v) { a[o / 4] = v; }','t->so(h[0] * 4 + 512, 1); t->so(h[0] * 4 + 576, 0);'),
 ('int a[256];','int a[256]; inline void so(int o, int v) { a[o >> 2] = v; }','t->so(h[0] * 4 + 512, 1); t->so(h[0] * 4 + 576, 0);')]
HH='static inline void up(T* t, Cb* c, u8* h, u32 s, u32 o) { @ %s }\n'
for a in ('00b40f7c',):
  C(a,'P1TP2CbPhjj',*[(W%w).replace(x,y)+(HH%u).replace('@',z).replace('static inline void up','void f') for w in WS for x,y,z in ACC for u in UP[:5]])
P=[]
X1='if (t->h && !t->b) fn_00bcdc40(t->h);'; X2='if (t->h) { fn_0105ad68(t->h); if (!t->b) fn_00bcdc40(t->h); }'
for X3 in ('if (t->p) { fn_00b78b70(g, t->p); fn_00b31fa8(s); }','if (t->p) { fn_00b78b70(g, t->p); s->x(); }'):
 for i in ('Bs* s = t;','Bs* s = (Bs*)t;'):
  for cl in ('t->b = false; t->st = 0; t->h = 0; t->f44 = 0;','t->st = 0; t->h = 0; t->f44 = 0; t->b = false;','t->f44 = 0; t->h = 0; t->st = 0; t->b = false;','t->h = 0; t->f44 = 0; t->st = 0; t->b = false;','t->st = 0; t->b = false; t->h = 0; t->f44 = 0;','t->b = false; t->h = 0; t->f44 = 0; t->st = 0;','t->b = false; t->f44 = 0; t->h = 0; t->st = 0;'):
   P.append(D+'struct Bs { int x0; inline void x() { fn_00b31fa8(this); } };\n'+ST.replace('En st','u32 st').replace('struct T {','struct T : Bs {').replace('x[8]','x_[7]')+'void f(T* t) { %s if (t->st == 2) { %s } else if (t->st > 2) { %s } else if (t->st == 1) { %s } else %s %s }'%(i,X2,X3,X1,TRAP,cl))
   P.append(P[-1].replace('void f(T* t) {','static inline void cc(T* t) {')+'\nvoid f(T* t) { cc(t); }')
C('00b2ea18','P1T',*P)
if __name__=='__main__': main()

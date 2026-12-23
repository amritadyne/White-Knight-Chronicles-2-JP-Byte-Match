from h69 import *
W='#include "wkc2.h"\n'
E='extern "C" {\n'
T={}
for i,(l) in enumerate(['for (u64 i = 0; i < 40; i++) stub_00593cd8(&a[i], &b[i]);','for (long i = 0; i < 40; i++) stub_00593cd8(&a[i], &b[i]);']):
  T[str(i)]=W+E+'struct T { u32 w[11]; };\nstatic __attribute__((noinline)) void stub_00593cd8(T* a, const T* b) { __asm__ volatile ("" : : "r"(a), "r"(b)); }\nvoid fn_00595550(T* a, const T* b) { '+l+' }\n}\n'
sv(0x595550,T,2)
T={}
# 316bf4
for rt in ('u32','int','void*'):
 for m in ('virtual u32 f(void*, void*, u8, void*, void*, void*, u8, u8);',):
  for i,b in enumerate(['C* c = fn_002e4124(a->id); if (c) return c->f(b, d, e, f, g, h, i, j); return 0;','C* c = fn_002e4124(a->id); return c ? c->f(b, d, e, f, g, h, i, j) : 0;','C* c = fn_002e4124(a->id); u32 r = 0; if (c) r = c->f(b, d, e, f, g, h, i, j); return r;','C* c = fn_002e4124(a->id); if (!c) return 0; return c->f(b, d, e, f, g, h, i, j);']):
   T[rt+str(i)]=W+'struct C { '+' '.join(f'virtual void v{n}();' for n in range(58))+' '+m.replace('u32',rt)+' };\nstruct A { u32 p, id; };\n'+E+'C* fn_002e4124(u32);\n'+rt+' fn_00316bf4(A* a, void* b, void* d, u8 e, void* f, void* g, void* h, u8 i, u8 j) { '+b+' }\n}\n'
sv(0x316bf4,T,4)
T={}
for ty in ('u32 on : 1','bool on : 1','int on : 1'):
  for vt in ('bool','int','u32','u8'):
    for i,b in enumerate(['V v = true; if (n > 0) v = fn_00041b4c(p) != 0; G->on = v;','V v; if (n > 0) v = fn_00041b4c(p) != 0; else v = 1; G->on = v;','V v = n > 0 ? fn_00041b4c(p) != 0 : 1; G->on = v;','V v = 1; if (n > 0) v = I(p); G->on = v;','V v = n > 0 ? I(p) : true; G->on = v;','G->on = n > 0 ? I(p) : true;','G->on = n > 0 ? fn_00041b4c(p) != 0 : true;','V v = !(n > 0) || I(p); G->on = v;']):
      T[ty[:4]+vt+str(i)]=W+E+'int fn_00041b4c(void*);\nstruct P { char p[68]; u32 a : 6; '+ty+'; u32 c : 25; };\nstruct Q { P* p; }; struct R { char p[44]; Q* q; }; struct S { R* r; };\nextern S g;\nstatic inline bool I(void* p) { return fn_00041b4c(p) != 0; }\nint fn_00230978(void* p, int n) { '+b.replace('V ',vt+' ').replace('G->','g.r->q->p->')+' return 0; }\n}\n'
sv(0x230978,T,4)
T={}
for et in ('u8','int'):
 for i,l in enumerate(['for (int i = 0; i < 8; i++) e->b[i] = fn_00041b4c(&a[i]);','for (int i = 0; i < 8; i++) { e->b[i] = fn_00041b4c(a); a++; }','for (int i = 0; i < 8; i++, a++) e->b[i] = fn_00041b4c(a);','for (int i = 0; i < 8; i++) e->b[i] = I(&a[i]);','for (int i = 0; i < 8; i++) e->b[i] = fn_00041b4c(a++);']):
  for j,d in enumerate(['E* e = &m->list[m->n]; ','E* e = m->cur(); ','E* e = m->list + m->n; ']):
   for k,h in enumerate(['M* m = g; if (!stub_00436534(m, -1)) return 0; X return 1;','M* m = g; if (stub_00436534(m, -1)) { X return 1; } return 0;','M* m = g; bool r; if (stub_00436534(m, -1)) { X r = true; } else r = false; return r;']):
    T[et+str(i)+str(j)+str(k)]=W+E+'int fn_00041b4c(void*);\nstruct V { int a, b; };\nstruct E { char p[34]; '+et.replace('int','s8')+' b[8]; u16 z; };\nstruct M { char p[48]; E* list; u32 x; int n; inline E* cur() { return &list[n]; } };\nextern M* g;\nstatic inline u8 I(V* p) { return fn_00041b4c(p); }\nstatic __attribute__((noinline)) bool stub_00436534(M* a, int b) { bool r; __asm__ volatile ("" : "=r"(r) : "r"(a), "r"(b)); return r; }\nint fn_00437734(V* a) { '+h.replace('X',d+l)+' }\n}\n'
sv(0x437734,T,4)

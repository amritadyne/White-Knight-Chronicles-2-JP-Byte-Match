#include "wkc2.h"
typedef vector float V4;
extern "C" void fn_00c8dff4(V4* d, const V4* r, const V4* v);
struct St { V4 a, lv, av, x3, x4, r[3]; };
struct Tw { V4 a, b; };
struct Mo { V4 z[13]; V4 lv, av; };
struct En { char z[160]; u32 so; char y[60]; Mo m; };
struct Ea { En** d; int n; };
struct X { u32 z[3]; u32 st; u32 y[2]; Tw* tw; void xg(const Ea& e) __asm__("xg"); };
void X::xg(const Ea& e) { for (int i = 0; i < e.n; i++) { En* p = e.d[i]; Mo* m = &p->m; St* s = (St*)(st + p->so); s->lv = m->lv; const V4 k = s->r[0]; s->r[0] = tw[p->so / 128].b; fn_00c8dff4(&s->av, s->r, &m->av); s->r[0] = k; } }
// as .xg 00edeea8

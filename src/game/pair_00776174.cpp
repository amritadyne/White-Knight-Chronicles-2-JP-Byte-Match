#include "wkc2.h"
struct C { s16 cur; char y[54]; s16 c1; char y3[2]; s16 c2; };
struct T { char z[4]; int n; }; struct R { char z[91504]; T t; char z1[2444]; }; struct B { R r[2]; int cur; }; struct U { char z[404]; void* q; }; struct W { char z[540]; B* b; char z1[456]; U u; };
struct S { char y0[40]; W* w; char y1[534]; struct C c[1]; char y2[96302]; char buf[36864]; char y3[10508]; s16 mx; s16 ps; char y5[2]; char ob[4]; };
 static inline void sett(s16* p, s16 v) { *p = v; }
extern "C" { void* fn_00bc2f30(void*, int, u32); char* fn_00bc31f0(char*, const char*); int fn_00078894(const char*); int fn_00010764(R*); void fn_0004dbfc(U*, void*, int, int, int); void fn_006ae9b8(W*, U*, void*, int, int, int, int, void*); void fn_0004dfc8(U*, void*, int, int, bool);
extern "C" void fn_00776174(S* s, const char* nm) { U* u = &s->w->u; void* q = u->q; fn_00bc2f30(s->buf, 0, 36864); fn_00bc31f0(s->buf, nm); int k = fn_00078894(s->buf); int n = k + 1; s->mx = n - 10; if ((s16)s->mx < 0) s->mx = 0; fn_0004dbfc(u, q, 1840, 3, (u16)s->ps); if ((s16)s->mx > 0) fn_006ae9b8(s->w, u, q, 10, (u16)s->ps, (u16)n, 1840, s->ob); bool on = (s16)s->mx > 0; fn_0004dfc8(u, q, 1840, 1, on); fn_0004dfc8(u, q, 1839, 1, on); fn_0004dfc8(u, q, 1841, 1, on); s->c[0].c1 = s->mx + 1; s->c[0].c2 = s->mx + 1; if (s->c[0].cur > (s16)s->mx) s->c[0].cur = s->mx; } }

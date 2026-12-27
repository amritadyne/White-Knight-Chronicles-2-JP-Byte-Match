#include "wkc2.h"
struct X { int z; u32 id; }; struct T { char z[836]; int a; char z1[316]; u32 b0 : 2; u32 f2 : 1; u32 f3 : 1; u32 b4 : 1; u32 f5 : 1; u32 b6 : 26; }; struct S { char z[36]; int a; T t; };
extern "C" { int fn_00043300(void*, T*); X* fn_00043548(void*, int); void fn_000436f8(void*, u32); void fn_0004369c(void*, u32, int);
extern "C" void fn_006126f4(S* s, void* u, bool k) { if (u) { T* t = &s->t; t->a = s->a; X* x = fn_00043548(u, fn_00043300(u, t)); if (x && x->id) { t->f2 = !k; t->f5 = 0; t->f3 = 0; fn_000436f8(u, x->id); fn_0004369c(u, x->id, 0); } } } }

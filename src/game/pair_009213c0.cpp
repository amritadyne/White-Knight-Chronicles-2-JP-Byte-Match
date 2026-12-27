#include "wkc2.h"
#include "wkc2.h"
struct Mm { char z[404]; void* h; }; struct S { char p0[144]; int k; };
extern const float g_011af91c; extern "C" { s16 fn_00bca2a0(Mm*, void*, u32); void fn_00bca4b0(Mm*, void*, u32); void fn_00bca2d0(Mm*, void*, u32, s16, float, int); }
extern "C" void fn_009213c0(S* s, Mm* m, s16 y) { void* h = m->h; if (s->k != 3) return; if (fn_00bca2a0(m, h, 227) == y - 168) return; fn_00bca4b0(m, h, 227); fn_00bca2d0(m, h, 227, y - 168, g_011af91c, 8); }

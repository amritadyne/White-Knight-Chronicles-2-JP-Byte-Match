#include "wkc2.h"
#include "wkc2.h"
struct Mm { char z[404]; void* h; }; extern "C" void fn_00bc8110(Mm*, void*, u32, int, u8);
struct S { char p0[272]; Mm m; };
extern const int g_011bb9a0[19]; extern "C" void fn_00bc8580(void*, const void*, u32);
extern "C" void fn_00928868(S* s) { int a[19]; fn_00bc8580(a, g_011bb9a0, 76); Mm* m = &s->m; if (!m) return; void* h = m->h; for (int* p = a; *p >= 0; p++) fn_00bc8110(m, h, *p, 1, 0); }

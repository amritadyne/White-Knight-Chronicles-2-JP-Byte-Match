#include "wkc2.h"
struct X; struct Y; struct B;
extern "C" u32 fn_00048e64(B*, int, X*);
extern "C" void fn_0004fb48(B*, Y*, u32, float, float, float, int);
extern "C" void fn_00050358(B*, Y*, u32, s16, int, float, int);
extern float g_011af918; extern u16 g_011af914; struct B { char p[404]; Y* k404; }; struct S { char p[8]; B b; };
extern "C" void fn_005f2bc0(S* s, X* x, int z, u8 f) { B* b = &s->b; if (b) { Y* y = b->k404; u32 l[2] = { fn_00048e64(b, 116, x), 0 }; s16 k = f ? -1 : 1; if (l[0]) { float v = g_011af918; s16 n = k * (g_011af914 * 4); float w = v * 0.95; for (u32* p = l; *p; p++) { fn_0004fb48(b, y, *p, 0.2f, 1.0f, w, 4); fn_00050358(b, y, *p, n, 0, v, 8); } } } }

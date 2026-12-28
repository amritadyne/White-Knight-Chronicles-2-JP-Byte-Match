#include "wkc2.h"
struct V { virtual void a(u16, void*, void*, void*); }; struct D { int k; void* v; }; extern "C" { extern char g_002dfc80_0[]; u16 fn_002cd048(void*); u32 fn_002cd070(void*); u32 fn_002bde9c(u32); u32 fn_002bdea4(u32); u16 fn_002beacc(u16, u32, u32); }
extern "C" {
extern "C" void fn_002dfc80(void* s, void* a, V* v, D* d) { if (d->k == 1) return; u16 k = fn_002cd048(a); if (k == 0xffff) return; u32 x = fn_002bde9c(fn_002cd070(a)); u32 j = fn_002beacc(k, x, fn_002bdea4(fn_002cd070(a))); if (j == 0xffff) return; v->a(j, s, g_002dfc80_0, d->v); }
}
